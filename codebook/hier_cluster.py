# setup
import re, json, hashlib
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.cluster.hierarchy import linkage, fcluster, cophenet
from scipy.spatial.distance import squareform
from sklearn.metrics import adjusted_rand_score
from sentence_transformers import SentenceTransformer

ROOT = Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()
SRC = ROOT / "sources"
OUT = ROOT / "hier_cluster"
OUT.mkdir(exist_ok=True)

# constants
DOCS = ["ihra", "nexus", "jda"]
SPAN = {  # first paragraph kept, first paragraph dropped after it (None keeps to the end)
    "ihra": ("“Antisemitism is a certain", None),
    "nexus": ("Antisemitism consists", "The Nexus Task Force"),
    "jda": ("Antisemitism is discrimination", None),
}
MIN_WORDS = 4
MODELS = ["sentence-transformers/all-MiniLM-L6-v2", "sentence-transformers/all-mpnet-base-v2"]
SCOPES = ["item", "list"]  # item links neighbors inside one item, list links across items of one enumeration
WEIGHTS = [0, 0.1, 0.2, 0.3, 0.5]  # linked pairs get distance times (1 - w)
METHODS = ["average", "complete", "single"]
KS = [8, 12, 16, 24, 32, 48]  # number of clusters at each cut
N_SUB, FRAC, SEED = 100, 0.8, 0  # subsamples, share of sentences kept, seed
MAX_SINGLE_FRAC = 0.5  # drop results with more than this share of sentences in singleton clusters
MAX_LARGEST_FRAC = 0.4  # drop results with a cluster larger than this share of sentences
N_TOP, N_DETAIL = 10, 3

# parse texts
MARK = re.compile(r"^(•|\d{1,2}\.|[A-Za-z]\.)\s+")
BOUNDARY = re.compile(r"[.?!][\"”’)]*\s+(?=[A-Z“\"(])")
ABBR = {"e.g", "i.e", "etc", "cf", "vs"}


def paragraphs(doc):
    raw = (SRC / f"{doc}.txt").read_text(encoding="utf-8")
    return [re.sub(r"\s+", " ", p).strip() for p in re.split(r"\n\s*\n", raw) if p.strip()]


def is_heading(p):
    return not p.endswith((".", "”", '"', ":")) and len(p.split()) <= 30


def split_sentences(text):
    out, start = [], 0
    for m in BOUNDARY.finditer(text):
        words = text[start:m.start()].split()
        if words and words[-1].lower() in ABBR:  # e.g. and i.e. do not end a sentence
            continue
        out.append(text[start:m.end()].strip())
        start = m.end()
    out.append(text[start:].strip())
    return [s for s in out if s]


def tidy(s):
    if s.count(")") > s.count("("):
        s = re.sub(r"\)([.”\"]*)$", r"\1", s)  # drop the unmatched closing paren
    if s.count("(") > s.count(")"):
        s = s.lstrip("(")
    return s.strip()


def parse(doc):
    ps = paragraphs(doc)
    first, last = SPAN[doc]
    i0 = next(i for i, p in enumerate(ps) if p.startswith(first))
    i1 = next((i for i, p in enumerate(ps) if last and p.startswith(last)), len(ps))
    rows, section = [], None
    list_id = item_id = bullets = 0
    in_list, parent = False, ""
    for p in ps[i0:i1]:
        if is_heading(p):  # headings are kept as metadata only
            section, in_list = p, False
            continue
        m = MARK.match(p)
        if m:
            mk, body = m.group(1), p[m.end():]
            if not in_list:
                list_id, in_list = list_id + 1, True
            if mk == "•":
                bullets += 1
                label = f"b{bullets}"
            elif mk[0].isdigit():
                parent = label = mk.rstrip(".")
            elif mk[0].islower():
                label = f"{parent}{mk[0]}"
            else:
                label = mk.rstrip(".")
        else:
            list_id, in_list = list_id + 1, False  # a prose paragraph is its own enumeration
            label, body = "para", p
        if body.startswith("“") and body.endswith("”") and body.count("“") == 1:
            body = body[1:-1]
        item_id += 1
        for s in split_sentences(body):
            s = tidy(s)
            if s.endswith(":") or len(s.split()) < MIN_WORDS:  # lead-ins and fragments
                continue
            rows.append(dict(doc=doc, section=section, marker=label,
                             item_id=f"{doc}-{item_id}", list_id=f"{doc}-{list_id}", text=s))
    return rows


df = pd.DataFrame([r for d in DOCS for r in parse(d)]).reset_index(drop=True)
df.insert(0, "sid", range(len(df)))
n = len(df)
df.to_csv(OUT / "sentences.csv", index=False)
print(n, "sentences", df.doc.value_counts().to_dict())
assert n > 50, "too few sentences, check the source files and SPAN markers"

# links between neighboring sentences
doc_a, item_a, list_a = df.doc.values, df.item_id.values, df.list_id.values
link_rows = []
for i in range(n - 1):
    if doc_a[i] == doc_a[i + 1] and list_a[i] == list_a[i + 1]:
        link_rows.append(dict(sid_a=i, sid_b=i + 1, same_item=bool(item_a[i] == item_a[i + 1])))
pd.DataFrame(link_rows).to_csv(OUT / "links.csv", index=False)


def adjacency(scope):
    L = np.zeros((n, n))
    for r in link_rows:
        if scope == "list" or r["same_item"]:
            L[r["sid_a"], r["sid_b"]] = L[r["sid_b"], r["sid_a"]] = 1
    return L


LINKS = {s: adjacency(s) for s in SCOPES}
LINKS["none"] = np.zeros((n, n))

# embeddings, load or build
texts = df.text.tolist()
text_key = hashlib.md5("\n".join(texts).encode("utf-8")).hexdigest()[:10]


def embed(name):
    f = OUT / f"emb_{name.split('/')[-1]}_{text_key}.npy"
    if f.exists():
        return np.load(f)
    E = SentenceTransformer(name).encode(texts, normalize_embeddings=True, show_progress_bar=False)
    np.save(f, E)
    return E


COS = {}
for name in MODELS:
    E = embed(name)
    D = np.clip(1 - E @ E.T, 0, None)
    np.fill_diagonal(D, 0)
    COS[name] = D

# subsamples, shared by all configs
rng = np.random.default_rng(SEED)
subs = [np.sort(rng.choice(n, int(FRAC * n), replace=False)) for _ in range(N_SUB)]


def evaluate(D, method):
    cd = squareform(D, checks=False)
    Z = linkage(cd, method)
    full = {k: fcluster(Z, k, "maxclust") for k in KS}
    coph = cophenet(Z, cd)[0]
    ari = {k: [] for k in KS}
    co = {k: np.zeros((n, n)) for k in KS}
    both = np.zeros((n, n))
    for idx in subs:
        Zs = linkage(squareform(D[np.ix_(idx, idx)], checks=False), method)
        both[np.ix_(idx, idx)] += 1
        for k in KS:
            ls = fcluster(Zs, k, "maxclust")
            ari[k].append(adjusted_rand_score(full[k][idx], ls))  # full tree restricted to the subsample
            co[k][np.ix_(idx, idx)] += ls[:, None] == ls[None, :]
    return full, coph, ari, co, both


def describe(lab, C):
    cl = []
    for c in np.unique(lab):
        m = np.where(lab == c)[0]
        stab = float(C[np.ix_(m, m)][np.triu_indices(len(m), 1)].mean()) if len(m) > 1 else None
        cl.append(dict(cluster=int(c), size=int(len(m)), stability=stab,
                       docs=sorted(set(doc_a[m])), sids=[int(x) for x in m]))
    return cl


# grid search
configs = []
for model in MODELS:
    for method in METHODS:
        for w in WEIGHTS:
            for scope in (["none"] if w == 0 else SCOPES):
                configs.append((model, method, w, scope))

res, store = [], {}
for ci, (model, method, w, scope) in enumerate(configs):
    D = COS[model] * (1 - w * LINKS[scope])
    full, coph, ari, co, both = evaluate(D, method)
    for k in KS:
        lab = full[k]
        cl = describe(lab, co[k] / np.maximum(both, 1))
        sizes = np.array([c["size"] for c in cl])
        cross = [c for c in cl if len(c["docs"]) > 1]
        stabs = [c["stability"] for c in cl if c["stability"] is not None]
        res.append(dict(model=model.split("/")[-1], method=method, w=w, scope=scope, k=k,
                        mean_ari=float(np.mean(ari[k])), sd_ari=float(np.std(ari[k])), cophenetic=float(coph),
                        n_clusters=len(cl), singleton_frac=float(sizes[sizes == 1].sum() / n),
                        largest_frac=float(sizes.max() / n), n_cross=len(cross),
                        cross_frac=float(sum(c["size"] for c in cross) / n),
                        mean_cluster_stability=float(np.mean(stabs)) if stabs else None))
        store[len(res) - 1] = (lab, cl)
    print(f"config {ci + 1}/{len(configs)} {model.split('/')[-1]} {method} w={w} scope={scope}")

grid = pd.DataFrame(res)
grid.to_csv(OUT / "grid_results.csv", index=False)

# rank by stability
ok = grid[(grid.singleton_frac <= MAX_SINGLE_FRAC) & (grid.largest_frac <= MAX_LARGEST_FRAC)]
top = ok.sort_values(["mean_ari", "cophenetic"], ascending=False).head(N_TOP)
print(top[["model", "method", "w", "scope", "k", "mean_ari", "sd_ari", "n_clusters", "n_cross", "cross_frac"]].round(3).to_string())

# store top results
tag = lambda r: f"{r.model}|{r.method}|w{r.w}|{r.scope}|k{r.k}"
assign = df[["sid", "doc", "marker", "text"]].copy()
top_json = []
for rank, (ridx, r) in enumerate(top.iterrows(), 1):
    lab, cl = store[ridx]
    assign[f"top{rank}"] = lab
    top_json.append(dict(rank=rank, config=tag(r), stats={c: (float(r[c]) if c in ("mean_ari", "sd_ari", "cophenetic", "singleton_frac", "largest_frac", "cross_frac") else r[c]) for c in ("mean_ari", "sd_ari", "cophenetic", "n_clusters", "singleton_frac", "largest_frac", "n_cross", "cross_frac")}, clusters=cl))
assign.to_csv(OUT / "top_assignments.csv", index=False)
json.dump(top_json, open(OUT / "top_results.json", "w"), indent=1, default=lambda o: o.item() if hasattr(o, "item") else str(o))

# report
L = ["# Hierarchical clustering of sentences, stability report", "",
     f"{n} sentences ({', '.join(f'{d} {c}' for d, c in df.doc.value_counts().items())}). Clustering ignores the framework label.",
     f"Stability is the mean adjusted Rand index between the full clustering and clustering of {N_SUB} random {int(FRAC * 100)}% subsamples, at the same number of clusters.",
     f"Results with more than {MAX_SINGLE_FRAC:.0%} of sentences in singletons or a cluster above {MAX_LARGEST_FRAC:.0%} of sentences are excluded.", "",
     "| rank | model | linkage | w | scope | k | mean ARI | sd | clusters | cross-framework clusters | sentences in them |",
     "|---|---|---|---|---|---|---|---|---|---|---|"]
for rank, (ridx, r) in enumerate(top.iterrows(), 1):
    L.append(f"| {rank} | {r.model} | {r.method} | {r.w} | {r.scope} | {r.k} | {r.mean_ari:.3f} | {r.sd_ari:.3f} | {r.n_clusters} | {r.n_cross} | {r.cross_frac:.0%} |")
for rank, (ridx, r) in enumerate(top.head(N_DETAIL).iterrows(), 1):
    lab, cl = store[ridx]
    L += ["", f"## Result {rank}: {tag(r)}"]
    for c in sorted(cl, key=lambda c: -c["size"]):
        st = "n/a" if c["stability"] is None else f"{c['stability']:.2f}"
        L += ["", f"### Cluster {c['cluster']} (n={c['size']}, pair stability {st}, {'+'.join(c['docs'])})"]
        for s in c["sids"]:
            L.append(f"- [{df.doc[s]} {df.marker[s]}] {df.text[s]}")
(OUT / "report.md").write_text("\n".join(L), encoding="utf-8")
print("wrote", OUT)
