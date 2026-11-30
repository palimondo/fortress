# What a worker has for writing Fortress the team's way

The session had listed rows 17 and 18 of the comparison as worth the curator's time, on the strength of file 5 alone: that there is no index of the original team's code by construct, and no index of the library's declarations. The curator asked whether that was sure. A Sonnet worker checked both statements against the skills, the tools and the tree. Its answer, as written:

1. Statement A: partly true. Rules exist; no index by construct exists.
Rules (SKILL.md, "Designing a change" list): "Before you design a change to the library, study how the library already does the same kind of thing, and follow its way". library.md, "Designing a change": "If a rule of the language or the checker refuses the way that you want, find how the library writes that kind of thing, and do the same."
Tools: facts-extract.sh --help lists "code:PATH#FROM  the declaration that starts on the one line of PATH that holds FROM" (works on .fss/.fsi), "index:WORDS  the INDEX.md lines that hold every one of WORDS", "doc:PATH#HEADING" and "ledger-find:WORDS". These fetch a declaration you already know the name of, or search notes.
Files: explorations/coordinator/INDEX.md ("one line for each note under `explorations/`"). tests-running.md names the 52 demos (F-283), and SpecData/examples holds 130 extracted examples, but as test suites only.
Missing: no construct-to-examples index, glossary or exemplar list. I found no such file by name.
2. Statement B: mostly true. The code: query reads a declaration from Library/*.fsi by name; spec-html and orientation are directories whose files I did not read. No tool builds or searches an index of library declarations; the tools directory has none by name. Nothing the Sun team left, such as a table of contents, turned up.
3. Not to copy, library.md "How loops and reductions call the library" area: "Library/incomplete/ is not on the source path... Before you cite a declaration as the library's way, check that a running program can reach it." Library.md also says "Nothing that the suites or the model program run imports Library/GeneratorLibrary.fss". Specification.md, "When the text and an implementation disagree", says a curator decision settles which side is wrong. I found no rule saying to avoid the original demos or tests as style.
4. Record: no ledger row for non-idiomatic Fortress or library misuse (ledger-find: "idiomatic", "library misuse" and "non-idiomatic" all return NOT FOUND). Nearest hits: F-157 "An array is a trait with get and put... this is the language's own idiom for a view"; the ledger rows matching "idiom" (17, 407, 879) concern checker bugs, not worker style. explorations/reviews/c4-fortress-way-2026-11-15.md compares C4 with the team's demos, but is a review, not a ledger entry.

## Are the language notes backed by tests? (row 16)

The same worker was asked to check a third statement from file 5: that the notes on how Fortress differs from what a model expects cite decisions and ledger rows, not a test for each point, and that nothing keeps each point true the way a test would. Its answer, as written:

Addendum (same read-only rules).

1. Counts. SKILL.md "Fortress as a language" has 8 points, none citing a P entry, ledger row or test. Only one points on, to a part: "`references/revival-changes.md`, "Numbers"", and "`references/tests-writing.md` gives the form of a program". revival-changes.md has 32 bold rules, 21 with "(P-N)" in the bold lead. Its own text counts 30 lines citing P or F entries and 30 lines citing ledger rows. About 40 points sampled in all: roughly 21 cite a P entry, about 9 a ledger row, and about 10 cite nothing, including all 8 SKILL.md points. By grep, none names a test file or a specification path (0 hits for `.tex` or `tests/`).

2. Five checked. F-47 and F-157 name no test or reproducer. F-114 and F-283 are test-suite facts, so they name a suite. Ledger reproducer column: rows 805 and 405 say "none"; rows 806, 436 and 551 name a test, e.g. `ProjectFortress/tests/XXXEmptyGroupSumRungF.fss`. So three of five ledger rows name a test, and none of the two F entries do. Caveat: SKILL.md "The record" says "Each fact names its test", which F-47 and F-157 do not show.

3. Upkeep. coordinator SKILL.md: "Have the skill writer add, change or remove a rule of this skill... only after a cold read of the change (`references/skill-rewrite.md`, "The method")". skill-rewrite.md: "After each landing, the orientation workflow updates `fortress-repo`'s `references/revival-changes.md` (`references/batch.md`, "The landing", step 4)". It also says "check that the skill caught the meaning, by a cold read or a test", and tools/skills-lint.py lints the skills. Nothing re-runs the points against the tree.

4. Rules. SKILL.md "Rules for every task": "Reproduce a behaviour before you explain it: run a command that shows it, unless your brief cites the command's output." That binds explanation, not writing a note. revival-changes.md, opening: "Where the rules decide the case, assert their answer in an `XXX` test. Where they do not, assert today's behaviour in a plain test".

5. Verdict: partly true. The chain is a ledger row's reproducer column or `records.md` "close N --test NAME" to a test file. Only ledger-row points have it, and revival-changes.md prose does not link the two.
