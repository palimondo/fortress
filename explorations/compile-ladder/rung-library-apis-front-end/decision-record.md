# Decision record: the overview's ASCII shorthands of three operators (R-1120)

<!-- The full reasoning of the revision of three entries of the overview's table of ASCII shorthands, Specification/preliminaries/overview.tex, section "Rendering"; Appendix I entry "The ASCII shorthands of three operators, in the overview" (\seclabel{revival-overview-shorthands}). -->

## 1. The passage changed

Original: the Working Draft of February 2011, `Specification-1.0-frozen/preliminaries/overview.tex:529` and `:544-549`; the base's text, `Specification/preliminaries/overview.tex:385` and `:400-405`, is the same:

```latex
Here are some other common ASCII shorthands:
...
         \txt{SUBSET} & \emph{becomes} & $\subset$ &
         \txt{NOTSUBSET} & \emph{becomes} & $\not\subset$ \\
         \txt{SUBSETEQ} & \emph{becomes} & $\subseteq$ &
         \txt{NOTSUBSETEQ} & \emph{becomes} & $\not\subseteq$ \\
         \txt{EQUIV} & \emph{becomes} & $\equiv$ &
         \txt{NOTEQUIV} & \emph{becomes} & $\not\equiv$ \\
```

New text: `Specification/preliminaries/overview.tex:401`, `:403`, `:405`, the three names replaced and nothing else of the table changed:

```latex
         \txt{NSUBSET} & \emph{becomes} & $\not\subset$ \\
         \txt{NSUBSETEQ} & \emph{becomes} & $\not\subseteq$ \\
         \txt{NEQV} & \emph{becomes} & $\not\equiv$ \\
```

and, after the table, at `:422-427`, the callout:

```latex
\revision{revival-overview-shorthands}{The table named the shorthands of
$\not\subset$, $\not\subseteq$ and $\not\equiv$ \txt{NOTSUBSET},
\txt{NOTSUBSETEQ} and \txt{NOTEQUIV}, names that \appref{operators}, where
\appref{ascii-unicode} places the short names of operators, does not give.
It now gives that appendix's names, \txt{NSUBSET}, \txt{NSUBSETEQ} and
\txt{NEQV}; \secref{revival-overview-shorthands} gives the reason.}
```

## 2. The reason

The specification's own cross-references make the operators appendix the place of an operator's ASCII short names:

- The overview's table is a summary, "Here are some other common ASCII shorthands:" (`overview.tex:385`), and it defers: "A comprehensive description of ASCII conversion is provided in \appref{ascii-unicode}." (`overview.tex:429-430` after the edit).
- That appendix: "Fortress explicitly provides short ASCII names for many characters, especially ones that programmers might most commonly want. Some characters have more than one short name. For operators, these names are given in \appref{operators}, including the following common ones:" (`Specification/appendices/ascii-to-unicode.tex:218-224`). Its table lists none of the three. A word that is no short name is compared with the Unicode names (`ascii-to-unicode.tex:321-323`); `NOTEQUIV`, `NOTSUBSET` and `NOTSUBSETEQ` are no Unicode name (U+2262 is NOT IDENTICAL TO, U+2284 NOT A SUBSET OF, U+2288 NEITHER A SUBSET OF NOR EQUAL TO).
- The operators appendix, each of whose lines gives "any ASCII shorthand or short names for the character" (`Specification/appendices/operators.tex:32-36`), gives `NEQV` for U+2262 (`:452`), `NSUBSET` for U+2284 (`:643`) and `NSUBSETEQ` for U+2288 (`:645`). Where a character has two names it lists both, as `EQV` and `EQUIV` for U+2261 (`:418`).
- The library chapter names the operator so: "For \EXP{\not\equiv} \see{operator-NEQV}." (`Specification/basic-lib/booleans.tex:263`).

The team's later word (POSITIONS.md, P-26, the revival's decision of 23 September 2026) points the same way:

- The team's restart of 2012: "many non-ASCII operators, including most of the common ones, have \emph{shorthands} specified in \appref{operators}" (`Documentation/Specification/Prose/Language/lexical-structure.tick:585-589`).
- The team's operator data, from which the parser's `Operators.java` is generated, gives "not identical to, neqv", "not a subset of, nsubset" and "neither a subset of nor equal to, nsubseteq" beside "identical to, eqv, equiv" (`ProjectFortress/src/com/sun/fortress/parser_util/precedence_resolver/operators.txt:210`, `:352`, `:354`, `:180`).
- The team's typesetter's table of 2009 names U+2262 "NEQV" and "NEQUIV", U+2284 "NSUBSET" and U+2288 "NSUBSETEQ" (`Fortify/fortify.el:4371`, `:4499`, `:4501`).

The overview's three names are in no later text and in no operator table of the team. Climb batch 35b's owed checks reached the same verdict (`explorations/coordinator/process-engineering/owed-checks-35b-2026-12-05.md`, section 3), and the batch's fork L1 builds it (`explorations/coordinator/CLIMB-BATCH-38.md`, "Forks the batch takes").

## 3. What the implementations do

Both paths share the parser, which reads the appendix's names. A program that declares `opr ⊄(a: ZZ32, b: ZZ32): Boolean = a < b` and `opr ⊈(a: ZZ32, b: ZZ32): Boolean = a <= b` and prints `t NEQV f`, `t NEQV t`, `1 NSUBSET 2`, `2 NSUBSET 2`, `2 NSUBSETEQ 2` and `3 NSUBSETEQ 2` for `t: Boolean = true`, `f: Boolean = false`, prints under walk, at the rung's tree:

```
NEQV true false
NSUBSET true false
NSUBSETEQ true false
```

and `FORTRESS_LIBRARY=one bin/fortress typecheck` accepts it (exit 0). `NOTEQUIV` between two booleans is refused on both paths, 'Operator NOTEQUIV is not defined.' (`ProjectFortress/tests/NotEquivShorthandWalk.fss`, with its `.test`; R-1120).

One departure stands, held by R-1262 and left by the rung's brief: the parser reads the character literals `'NOTEQUIV'`, `'NOTSUBSET'` and `'NOTSUBSETEQ'` as the three characters (`ProjectFortress/src/com/sun/fortress/parser/Literal.rats:440-442`); a program comparing each with its character prints `true` three times under walk, as `'NEQV'`, `'NSUBSET'` and `'NSUBSETEQ'` do. The overview's `XOR` entry, `⊕` where the appendices make `XOR` the Unicode name of U+22BB, is R-1261's, and stands.

## 4. The way back

A return to the overview's names would need the operators appendix to list them as second short names of the three characters, as it lists `EQUIV` beside `EQV`, and the parser's operator data (`operators.txt`) to read them. The same under route C: the names of operators are independent of route A.
