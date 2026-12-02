<!-- The dry run of rewrite-row-citations.py: the prose citations of gap-ledger rows it rewrites into R-N, by form and by top-level directory, and what it leaves. -->

# The rewrite of row citations: counts

Tree: `/home/user/fortress-rowcite`. Rows known: 1173 (the ledger's). Files rewritten: 3275. Citations rewritten: 90211.

## By form

| form | citations |
|---|---|
| `row N` | 64455 |
| `Row N` | 12034 |
| `rows N and M` | 5342 |
| `rows N, M, K` | 4864 |
| `siblings: N, M` | 1580 |
| `rows N to M` | 893 |
| `row~N` | 358 |
| `rows N-M` | 306 |
| `row-N` | 263 |
| `rows (N, M)` | 73 |
| `rows N/M` | 43 |

## By top-level directory

| directory | citations | rows written |
|---|---|---|
| `explorations` | 89442 | 115159 |
| `.claude` | 660 | 872 |
| `docs` | 54 | 74 |
| `ProjectFortress` | 49 | 49 |
| `research` | 6 | 6 |

## Left as they stand

| why | citations |
|---|---|
| in a history file | 13722 |
| in a string literal or code outside the comments of Fortress | 137 |
| in a string literal or code outside the comments of other | 1073 |
| in a transcript | 387 |
| in the rewrite's own record or code | 2521 |
| in the specification | 440 |
| a range | 134 |
| inside a code span | 781 |
| not a row of the ledger | 71 |
| the colon form, which also counts | 92 |
| the row would pass the template's notes limit | 15 |
| the row would pass the template's row limit | 10 |

Rewrites where "row" may not mean a gap-ledger row (aid.tsv): 230.
