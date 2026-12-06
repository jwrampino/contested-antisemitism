# Stable dendrogram search, report

83 sentences, 48 configs, 100 subsamples of 80%. Score is the mean rank of coph, bk_mean and clade_mean, lower is better.

## Top configs
| tag | coph | bk_mean | clade_mean | clade_mean5 | clade_frac80 | sanity_lca | sanity_excess | score |
|---|---|---|---|---|---|---|---|---|
| all-MiniLM-L6-v2|strip=False|ctx=list|average | 0.922 | 0.841 | 0.732 | 0.488 | 0.519 | 0.711 | 56.143 | 7.000 |
| all-mpnet-base-v2|strip=False|ctx=none|single | 0.965 | 0.844 | 0.676 | 0.568 | 0.383 | 0.547 | 42.571 | 7.333 |
| all-mpnet-base-v2|strip=True|ctx=list|average | 0.890 | 0.850 | 0.743 | 0.471 | 0.568 | 0.427 | 32.571 | 7.667 |
| all-mpnet-base-v2|strip=False|ctx=none|average | 0.961 | 0.823 | 0.688 | 0.503 | 0.358 | 0.652 | 51.286 | 9.667 |
| all-mpnet-base-v2|strip=True|ctx=item|average | 0.866 | 0.840 | 0.710 | 0.459 | 0.444 | 0.422 | 32.143 | 11.333 |
| all-MiniLM-L6-v2|strip=True|ctx=item|average | 0.888 | 0.829 | 0.723 | 0.416 | 0.543 | 0.322 | 23.857 | 11.333 |
| all-MiniLM-L6-v2|strip=True|ctx=item|single | 0.895 | 0.857 | 0.647 | 0.342 | 0.506 | 0.329 | 24.429 | 11.667 |
| all-MiniLM-L6-v2|strip=False|ctx=none|single | 0.990 | 0.894 | 0.615 | 0.491 | 0.358 | 0.410 | 31.143 | 12.667 |
| all-MiniLM-L6-v2|strip=False|ctx=item|average | 0.907 | 0.829 | 0.670 | 0.347 | 0.481 | 0.330 | 24.571 | 13.000 |
| all-mpnet-base-v2|strip=True|ctx=none|single | 0.970 | 0.857 | 0.619 | 0.468 | 0.407 | 0.432 | 33.000 | 13.333 |

## Best single tree and consensus trees
| tree | tag | coph | bk_mean | clade_mean | clade_mean5 | clade_frac80 | sanity_lca | sanity_excess |
|---|---|---|---|---|---|---|---|---|
| best single | all-MiniLM-L6-v2|strip=False|ctx=list|average | 0.922 | 0.841 | 0.732 | 0.488 | 0.519 | 0.711 | 56.143 |
| consensus all |  | 0.846 | 0.778 | 0.556 | 0.325 | 0.321 | 0.451 | 34.571 |
| consensus top10 |  | 0.937 | 0.807 | 0.541 | 0.315 | 0.333 | 0.522 | 40.429 |

## Mean by strip
| strip | coph | bk_mean | clade_mean | clade_mean5 | clade_frac80 | sanity_lca | sanity_excess |
|---|---|---|---|---|---|---|---|
| False | 0.840 | 0.789 | 0.643 | 0.356 | 0.441 | 0.603 | 47.173 |
| True | 0.772 | 0.781 | 0.643 | 0.316 | 0.465 | 0.472 | 36.327 |

## Mean by context
| context | coph | bk_mean | clade_mean | clade_mean5 | clade_frac80 | sanity_lca | sanity_excess |
|---|---|---|---|---|---|---|---|
| item | 0.816 | 0.788 | 0.645 | 0.320 | 0.468 | 0.490 | 37.795 |
| list | 0.766 | 0.784 | 0.666 | 0.337 | 0.510 | 0.657 | 51.652 |
| none | 0.835 | 0.783 | 0.618 | 0.350 | 0.380 | 0.466 | 35.804 |

## Mean by method
| method | coph | bk_mean | clade_mean | clade_mean5 | clade_frac80 | sanity_lca | sanity_excess |
|---|---|---|---|---|---|---|---|
| average | 0.882 | 0.818 | 0.680 | 0.397 | 0.459 | 0.514 | 39.798 |
| complete | 0.704 | 0.726 | 0.628 | 0.278 | 0.453 | 0.579 | 45.238 |
| single | 0.916 | 0.847 | 0.629 | 0.385 | 0.449 | 0.518 | 40.119 |
| ward | 0.721 | 0.748 | 0.634 | 0.283 | 0.451 | 0.539 | 41.845 |

## Mean by model
| model | coph | bk_mean | clade_mean | clade_mean5 | clade_frac80 | sanity_lca | sanity_excess |
|---|---|---|---|---|---|---|---|
| all-MiniLM-L6-v2 | 0.813 | 0.777 | 0.644 | 0.320 | 0.470 | 0.450 | 34.494 |
| all-mpnet-base-v2 | 0.799 | 0.793 | 0.642 | 0.352 | 0.435 | 0.625 | 49.006 |

## Sanity groups, size of the smallest clade containing the whole group

| group | members | best_single | all | top10 |
|---|---|---|---|---|
| double standards | 3 | 68 | 83 | 81 |
| holocaust denial | 3 | 73 | 19 | 61 |
| collective responsibility | 3 | 83 | 17 | 3 |
| dual loyalty | 3 | 19 | 18 | 74 |
| self-determination | 4 | 68 | 68 | 58 |
| classic symbols | 2 | 34 | 43 | 11 |
| world conspiracy | 2 | 68 | 14 | 15 |