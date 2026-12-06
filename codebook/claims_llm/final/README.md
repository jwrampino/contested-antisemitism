# Final claims

File: claims_final.csv

This is the final claim list. It supersedes final_claims_v1_SUPERSEDED.csv (in the folder above), which has all 301 claims before filtering.

230 claims from 64 sentences. By document: {'nexus': 93, 'jda': 77, 'ihra': 60}. By source: {'canonical': 143, 'resolved': 62, 'example': 17, 'rebuilt': 8}.

## Columns

- claim_id: sentence id and claim number, for example 45-3.
- sid: sentence id, as in hier_cluster/sentences.csv.
- doc: ihra, nexus or jda.
- source: how the claim set was fixed.
  - canonical: all three models wrote this claim set in one run.
  - resolved: the models disagreed, claims were chosen by hand in the review window.
  - example: worked example from the prompt, written by hand.
  - rebuilt: sentence 45, rebuilt from the examples in sentences 43 and 44 (8 claims replace 4).
- how_kept: why the claim passed the keep or drop filter (all three agreed, or reviewed by hand).
- sentence: the full source sentence.
- claim: final claim text, with vague referents replaced where it was flagged.
- claim_original: claim text before the referent was replaced. Empty for rebuilt claims.
- changed: true when claim differs from claim_original, and for rebuilt claims.
- referent_check, vague_words, candidate: the vague referent flag from before the substitution. none means no pointing word, vague means a pointing word without an antecedent in the claim, has candidate in claim means the antecedent is in the claim.

## How it was made

1. Claims split by three models in two runs (run_4, run_5).
2. Claim sets all three agreed on were kept (canonical.json). The other sentences were resolved by hand (resolved.json).
3. Sentences 23, 24 and 47 had every claim excluded in review (frivolous_sentences.csv).
4. Keep or drop filter, three agents labeled all 301 claims, the 91 flagged claims were reviewed by hand (labeling/review_decisions.json). 75 claims dropped.
5. Vague referents flagged and replaced from the preceding sentences (labeling/kept_claims_flagged.csv).
6. Sentence 45 rebuilt.

Rerunning the substitution cell writes claims_llm/final_claims_v2.csv. That file is not this one.
