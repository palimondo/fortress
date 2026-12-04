<!-- Where the three project skills mention gap-ledger rows, 861 mentions of 277 rows on 2026-12-02, split into the parts that workers read and the maintainers' sources files, with each worker passage judged as a workaround, a description of the defect, a test hold or a pointer to the row, and the answer to whether this is the same symptom as the workaround passages. -->

# The skills' mentions of ledger rows, 2026-12-02

Brief: `explorations/coordinator/overnight-2026-12-02/evidence/briefs/05-skills-row-mentions.md`. Tree: `main` at `51095d839`, before tonight's rewrite of row citations. The full list, one line per mention with its judgement, is `evidence/skills-mentions.tsv` beside this file.

## The counts

Measured, by a script over every file under `.claude/skills/`, with the regular expression `\b[Rr]ows?\s+N(sep N)*`, where `sep` is a comma, `and`, `or`, a dash or `to`. The tree held no citation in the `R-N` form when it ran (`grep -rnoE '\bR-[0-9]+' .claude/skills | wc -l` gives 0). Each status is from `python3 explorations/coordinator/tools/ledger.py heads`, run at the same time.

- **Mentions.** There are 660 phrases of the form "row N" or "rows N". The 657 of 2026-11-30 counted the same phrases. Together they name 872 numbers, because a list names several. 11 of the numbers are rows of a review's table, not ledger rows: `fortress-repo/references/sources.md:37`, `:69`, `:129` and `:172` (the cold read of 2026-10-08, `explorations/reviews/skills-cold-read-architecture.md`, its table rows 10 to 23) and `:800` (`disposition.md`'s R-32). That leaves **861 ledger mentions**. Seven of them are the middle numbers of three ranges, all in `sources.md` (`:702`, `:812`, `:1319`).
- **By skill.** `fortress-repo` has 859 mentions of 276 rows. `coordinator` has 2, both at `references/sources.md:399` (R-818, R-733). `cloud-container` has none.
- **By part.**

| Part | Mentions | Passages (lines) | Unique rows | Open | Closed |
|---|---|---|---|---|---|
| Parts that workers read | 158 | 126 | 140 | 126 (108 `NEGATIVE-VERIFIED`, 13 `CONTESTED`, 5 `NEGATIVE-BOUNDED`) | 14 (all `FIXED`) |
| `references/sources.md` (maintainers) | 703 | 292 | 277 | 140 (118 NV, 15 C, 6 NB, 1 `POSITIVE-VERIFIED`) | 137 (134 `FIXED`, 3 `DUPLICATE`) |
| All | 861 | 418 | 277 | 140 | 137 |

  The workers' mentions are all in six files of `fortress-repo`: `compiler.md` 72, `revival-changes.md` 44, `interpreter.md` 36, `library.md` 4, `gate.md` 1, `tests-writing.md` 1. `SKILL.md` and the other parts have none. Every row that a worker part cites is also cited in `sources.md`.
- **Against the open rows.** The ledger has 1,173 rows, and 650 of them are open: 463 `NEGATIVE-VERIFIED`, 117 `POSITIVE-VERIFIED`, 41 `CONTESTED`, 29 `NEGATIVE-BOUNDED`. Of the 533 open rows that are not `POSITIVE-VERIFIED`, the worker parts cite 126, or 24 %.
- **Worker passages by kind** (judged; a passage is one line, a paragraph or a bullet; it takes the strongest kind among its mentions, in the order of the list):

| Kind | Passages | Mentions | What it does |
|---|---|---|---|
| Workaround | 51 | 56 | Tells the worker how to write, run or test around an open row's defect: 41 rewrite valid code ("dodge"), 7 change how to run or test ("process"), 5 forbid the construct ("avoid"), and 3 ask for what the rules require anyway ("conform"). |
| Description | 56 | 77 | States the defect as present behaviour and cites the row, with no remedy and no instruction to open the row. 6 of the mentions cite a `CONTESTED` row, and 2 cite R-307, which is the wrong row now (below). |
| Test hold | 7 | 7 | "Assert no value for it in a test" or "Assert neither path's answer in a test": 6 cite a `CONTESTED` row, and 1 cites R-1037, which is `NEGATIVE-VERIFIED`. |
| Sends to the row | 3 | 4 | Tells the worker to read, cite or copy the row: `gate.md:40` (R-1004, "Cite the row in your report"), `compiler.md:102` (R-408, R-559, "read ledger R-408 and R-559"), `compiler.md:84` (R-867's reproducer, "copy its form"). |
| Closed rows only | 9 | 14 in 13 passages | Below, "The closed rows". |

- **The maintainers' mentions, judged apart.** All 703 are sources: each sends a maintainer to the row, to re-check a sentence of the skill. They teach a worker nothing, since workers do not load the file (`fortress-repo` `SKILL.md`, the last line of "The parts"). Of these, 344 name an open row, 18 of them on a line that records a workaround's source. 359 name a closed row: on 156 the line records a cut or a fix, on 177 it records no cut or fix, and on 26 the row is still cited by a worker passage. The split between closed lines is a word match ("cut", "fixed", "closed" and similar), not a reading.

## The answer: is it the same symptom in a different form?

Yes, for the parts that workers read. These mentions are the ledger restated as teaching. They are not citations that send a worker to the ledger. For `sources.md`, no: those mentions are provenance for maintainers. But they show how the restating came about.

The evidence:

1. **Almost no passage sends a worker to a row.** Of 126 passages, 3 do. The other 123 state the defect itself, so a worker learns the defect from the skill and never opens the row. P-180 asks the skill to drop the passages that teach a worker to live with a defect. The workaround passages do that directly: 51 passages on open rows, 41 of which have the worker rewrite valid code, as `compiler.md:162` (R-1080) does: "Bind it first, as `p: Any = (k, k)`, and pass `p`."
2. **The descriptions are the same symptom in a weaker form.** They make up 56 passages, and each workaround passage also describes its defect before it gives the remedy. They teach the defect as the language's behaviour, which is P-180's "taught in a skill" without the imperative. They grow with each defect, as P-180's "Why" says: 126 open rows restated, 24 % of the open defect rows. They also go false when the row is fixed (point 4).
3. **The skill imported the workarounds from the rows.** `sources.md` records the landings' skill updates, which brought the rows' remedies into the parts: "the open R-958, R-960, R-962, R-966, R-967, R-968 and R-387, with their workarounds from the rows" (`sources.md:1207`); "the numeral's compiled departures ... with their workarounds from the rows" (`:1209`); "R-1055's workaround and R-1056's example from the rows" (`:1414`); "R-1083's example and workaround" (`:1477`). Since `403a0e60c` (2026-11-23 11:52) a new trap goes to the coordinator, not into the skill. But no passage has been dropped. No reference part of `fortress-repo` except `committing.md` has changed since `1959157fb` (2026-11-24 08:58), and that commit came before P-180's rewrite of 14:00 the same day, which names the drop (`facts-extract.sh 'history:P-180'`). By `git blame`, three of the 51 workaround passages were last changed after P-180's first form (`compiler.md:134`, `:144`; `revival-changes.md:64`).
4. **The restated defects go false when the row is fixed.** 13 passages cite 14 `FIXED` rows. 11 of those passages still teach the fixed defect, or its workaround, as present (below). Rows R-1019, R-1135 and R-1024 were fixed on 2026-11-30 by climb batch 37b. They are on no landing's held list, because batch 37b ran no record-landing.

Not every description is the symptom. 6 workaround passages and 3 descriptions are prelude limits that the switch-over removes with the prelude (P-37): `compiler.md:133`, `:134`, `:140`, `:144`, `:161`, `:165`; `revival-changes.md:64` (R-908), `:110`, `:114`. The 7 test holds keep a test from pinning a behaviour that the curator has not settled, and so do not live with a defect. And the review of 2026-11-30 (`orientation-growth-2026-11-30.md`, section 2) found that five of `revival-changes.md`'s descriptions or workarounds teach behaviour that the team built on purpose (R-746, R-1064, R-923, R-908, R-405). Its question 2 waits on whether those rows are defects at all.

## The passages that teach a workaround

Each passage on an open row, with its row and what a fix of the row would remove. "Dodge" rewrites valid code, "avoid" forbids the construct, "process" changes how to run or test, and "conform" asks for what the rules require anyway.

`revival-changes.md`:

- `:41`, R-1070 (dodge): "In that arm, bind `self` at the returned type, as `do r: X = self; r end`."
- `:43`, R-1094 (dodge): "Declare the object's method at `T`'s return type ..." and the pair of getters.
- `:64`, R-923 (dodge, partly the rule of P-171): "or compare the parts". A fix, `=` on every tuple, removes the `(s, 1, 2, 3)` sentence and the remedy for tuples. The review of 2026-11-30 marks R-923 as the team's design.
- `:74`, R-705 (dodge): "Under walk, write `mk[\ZZ64\]()`."
- `:103`, R-1083 (dodge): "Declare the function at the parameter's arrow type."
- `:124`, R-1008 (dodge): "Write the argument there in a program for both paths."; R-1007 (dodge): "Write both arguments of `BIG MIN_MAX` ...".

`interpreter.md`:

- `:16`, R-1021 (avoid): "do not rely on this in a program for both paths".
- `:19`, R-1018 (dodge): "Write the static argument, as `appT(half[\3\], v)`."
- `:20`, R-1020 (dodge): "Declare it at the top level."
- `:27`, R-1016 (dodge): "bind the numeral first, as `z = 0`, then write `a = z`."
- `:30`, R-387 (dodge): "Write the value at the declared type."
- `:35`, R-1025 (dodge): "Bind the literal to an immutable name of the array type, and assign the name."
- `:74`, R-893 (conform): "Make each type that extends `T[\A\]` an `A`."
- `:78`, R-1044 (conform): "Write the return type."
- `:103`, R-342 (process): "To see such a refusal, run with an empty cache".
- `:105`, R-841 (process): the compiled export check as the step that catches what walk does not.
- `:125`, R-877 (dodge): "Give a program's own type another name."
- `:136`, R-864 (process): "Test such a binding with a program that makes an instance."
- `:137`, R-928 (dodge): "Extend `WriteStream` ... instead."
- `:139`, R-846 (dodge): the binding over `FlatString`, with an overload over `String` that passes `s.asFlatString`.

`tests-writing.md`:

- `:32`, R-807 (dodge): "make `P` extend `Equality[\P\]`, or write `assert(x = y, msg)`."

`compiler.md`:

- `:45`, R-1086 (dodge): "Give the varargs declaration its own name."
- `:49`, R-1098 (avoid; the row is `CONTESTED`): "Write none of these in a one-library run test."
- `:116`, R-882 (process): "Test a binding with `compile`", and the caveat about `parse` and `api` in a suite.
- `:133`, R-965 (dodge; prelude): "Put a string first, as `("" || c) || s`."
- `:134`, R-1059 (dodge; prelude): "Write `NOT (r = 0)`."; R-528 (dodge): "Bind `c` at `RR64` first".
- `:136`, R-1054 (dodge): "Give the two methods two names".
- `:137`, R-1055 (dodge): "Add a second value parameter beside the pair".
- `:138`, R-1056 (avoid): "Write no such call in a compiled program."
- `:139`, R-890 (avoid): "write no compiled program that relies on `finally` ...". R-891 in the same passage is a description.
- `:140`, R-982 (process; prelude): "use it in a test of parallelism".
- `:141`, R-322 and R-526 (dodge): "Bind its value in a statement of its own."
- `:143`, R-957 (dodge): "bind it once, at a top-level variable whose type names no type parameter."
- `:144`, R-442 (dodge; prelude): "Write `i.asRR64`".
- `:148`, R-963 (dodge): "Bind the selector to a variable first"; R-1081 (conform; the row is `CONTESTED`): "Delete such a clause".
- `:149`, R-340 (dodge): "Bind the numeral to a typed variable first".
- `:154`, R-1012 (dodge): "Write the static argument there"; R-1009 (dodge): "Pass a function of one declaration that calls the name."
- `:155`, R-1011 (dodge): "Read `b` before you read `a`."
- `:156`, R-964 (dodge): "Give each binder a type."
- `:157`, R-1067 (dodge): "Call the method on the selector".
- `:158`, R-1072 (dodge): "Call it on the selector, as `x.name()`."
- `:159`, R-1071 (dodge): "Bind `self` at the listed type first".
- `:160`, R-559 (avoid): "Write none in a compiled program."
- `:161`, R-1089 (dodge; prelude): "Compare strings without an assumption."
- `:162`, R-1080 (dodge): "Bind it first, as `p: Any = (k, k)`".
- `:163`, R-1084 (dodge): "Declare the function at the parameter's arrow type."
- `:164`, R-1085 (dodge): "Pass the elements as arguments."
- `:173`, R-1097 (process): "Check such a pair against the rule yourself."
- `:174`, R-1093 (dodge): "Write `F extends Gen` in place of `F extends H`."
- `:180`, R-1015 (process): "Write the static argument to read the body's error."
- `:181`, R-813 (dodge): "Leave the name out of the whole import, as `import A.{...} except { pick }`."

## The closed rows

Each worker passage that cites a closed row, and what it still tells a worker. The fix commits are all in `HEAD` (`git merge-base --is-ancestor`). Each row's status and commit are from its row (`facts-extract.sh 'ledger:N'`). I ran no program to check the sentences again.

| Passage | Row, fix | What it still tells a worker | Already held? |
|---|---|---|---|
| `interpreter.md:18` | R-1019, `7ae58b5ef` (2026-11-30) | Walk keeps the generic value in an immutable top-level variable of arrow type. That was the first of the bullet's three places, and it is now false. R-1036 holds the other two. | No |
| `interpreter.md:29` | R-1135, `7ae58b5ef` | Walk loads and runs a numeral type written as a bound or as a `typecase` arm. False now. | No |
| `interpreter.md:34` | R-1024, `6fdfb985d` (2026-11-30) | The workaround for a fixed defect: "Bind the literal to an immutable name, and initialize the `var` from it." | No |
| `library.md:45` | R-842, `bdee2a4c6` (2026-11-30) | A getter does not meet an api's field, so declare a field too. | Batch 37's list (rewrite per F-412) |
| `compiler.md:50`, `:51` | R-1101, R-1102, `4939f0f14` (2026-11-29) | "Write none of these in a one-library run test." | Batch 36b's list |
| `compiler.md:84` | R-889, `e0b8983db` (2026-11-30) | The code generator crashes on a tuple that holds `Any`. | Batch 37's list (to R-1158) |
| `compiler.md:102` | R-417 | What the revival changed in the class loader. History, still true. | n/a |
| `compiler.md:145` | R-1074, R-1075, `bdee2a4c6` | "Declare the types". | Batch 37's list (goes whole) |
| `compiler.md:150` | R-1043, `bdee2a4c6` | "Write `atomic do ... end`." | Batch 37's list (goes whole) |
| `compiler.md:153` | R-1103, `4939f0f14` | "Test which exception was raised by the type of the `catch` clause". | Batch 36b's list |
| `compiler.md:168` | R-839, `bdee2a4c6` | "Give each value parameter the api's name". | Batch 37's list (goes) |
| `revival-changes.md:41` | R-1052, `1f6c166b0` (2026-11-17) | No test covers a generic object's such body, so write a compiled test first. The row's notes keep this case "by reading, not run" (F-385), and no open row holds it. | Listed by the review of 2026-11-30, section 3 |

The held lists are cited from `landing-skill-update-2026-11-30.md`, section 5 (climb batch 36b: `compiler.md:50`, `:51`, `:153`; climb batch 37: `compiler.md:84`, `:145`, `:150`, `:168`, `library.md:45`).

## Other findings

- **R-307, miscited.** As the brief says: `revival-changes.md:85`, `compiler.md:184`, `sources.md:988` and `:995` cite R-307 for the leaked opened size. That defect is R-1173 since the split of 2026-11-30, and R-307's head now reads "the compiled checker refuses by name to infer a `bool`, `dim` or `unit` static parameter". The script finds no fifth such passage. The review of 2026-11-30 also found `revival-changes.md:85`'s "Such a call runs only under walk, also after the switch-over" false since `35886fe96` (F-129).
- **R-1037: the passage and the row disagree.** `compiler.md:175` says the specification "does not settle which is right. Assert neither path's answer in a test (ledger R-1037)". The row is `NEGATIVE-VERIFIED`, a checker defect, not `CONTESTED`. Either the passage or the row's status is wrong.
- **14 open rows are cited only in `sources.md`.** Their worker passage was cut while the row stays open: R-144, R-174 (`POSITIVE-VERIFIED`), R-404, R-406, R-499, R-537, R-594, R-641, R-693, R-701, R-712, R-987, R-1032, R-1136. This is consistent with cutting passages without fixing rows. I did not judge why each was cut.

## Decisions

- **What counts as a mention.** Each number in a list of rows counts once, and so does each middle number of a range, following the common rules: a range hides its middle numbers. The alternative was to count phrases (660), the measure of 2026-11-30. Both figures are given.
- **One line is one passage.** In these files a line is a paragraph or a bullet. Each mention is judged on its own row. A passage takes the strongest kind among its mentions, in the order workaround, closed only, test hold, sends to the row, description.
- **Two more kinds, where neither of the brief's fits.** A *description* states the defect without a remedy and without sending the worker to the row. A *test hold* tells the worker not to assert a value. The brief allowed for such kinds ("say what else a passage can be").
- **Prelude limits stay workarounds.** They are counted as workarounds and marked, not set apart, because P-180 does not exempt them. The switch-over removes them in any case.
- **The `sources.md` closed lines are split by a word match, not read one by one.** The brief asks for those mentions to be counted and judged apart. They teach a worker nothing, so a closer reading would change no answer.

## Questions for the curator

1. **Does P-180's drop reach the passages that only describe a defect?**
   - The sources: P-180 (2026-11-23, rewritten 2026-11-24 14:00) drops "each passage that taught a worker to live with one". The 56 description passages teach no remedy, but they state 77 mentions' defects as the language's behaviour.
   - Way (i): drop only the 51 workaround passages and keep the descriptions.
   - Way (ii): cut each description to its rule and a pointer, as "walk departs: R-N", so that the worker opens the row.
   - Way (iii): drop the descriptions as well, so that the parts state rules only and the ledger's queries hold the defects.
   - Way (i) keeps the most of today's text. Today's skill keeps all 107 passages.
2. **Where does the rule for unsettled behaviour live?**
   - The sources: 7 passages tell the worker to assert nothing for one row each (`interpreter.md:26`, `:28`, `:83`; `compiler.md:146`, `:147`, `:172`, `:175`).
   - Way (i): keep them row by row.
   - Way (ii): one sentence in `tests-writing.md`, "assert no answer that a `CONTESTED` row questions", and drop the seven.
   - Way (i) keeps today's behaviour.
3. **Do the rows' workarounds stay in the ledger?**
   - The sources: the landings copied "their workarounds from the rows" into the skill (`sources.md:1207`, `:1209`, `:1414`, `:1477`). Since `403a0e60c` (2026-11-23) a new trap goes to the coordinator. The rows' notes still hold remedies.
   - Way (i): the rows keep their workarounds, and the skill does not copy them.
   - Way (ii): the row template keeps a reproducer and no workaround, so nothing is left to copy.
   - Way (i) keeps today's ledger.
