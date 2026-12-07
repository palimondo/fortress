<!-- The orientation workflow's judgement for the consolidation of 2026-12-06: install or hold for the whole text and for each section, by the three tests of the judge's brief; the report lines each verdict rests on; the size before and after, and the size exception; what the install must carry with the text; points for the next update. -->
<!-- History. The run's working files, which this judgement cites by bare name, were moved into `evidence/` beside it after the install landed (`42a862782`, `c1b5926e0`, 2026-12-07); the install's tasks, reports and cold read are there too. -->

# Judgement, consolidation of 2026-12-06

Judged: `orientation.md` in this folder as the fix round left it (`writer-2.log`). Old: `.claude/skills/fortress-repo/references/revival-changes.md`, unchanged at `aa41be33d`. "O:L" is a line of `orientation.md`. The standard: `explorations/reviews/revival-record-synthesis.md`, "Acceptance and maintenance".

The three tests, from the brief: no preservation failure is left; no quiz case fails because of the text; the second cold read finds nothing that would send a worker wrong.

- `preserve.md` checked the first draft. I checked its 18 failures against the final text. Each one is fixed, at the lines given below.
- `quiz-grade-2.md:9-13`: 18 right, 2 right without a path qualification (cases 5 and 6), 0 wrong. "No passage of O misled the reader." Both partial cases need `compiler.md`'s list of the prelude's gaps, which is move M17.
- `cold-read-2.md` was read on the final text. Its items A to N are judged below, each in the section that it concerns.
- Lint: `skills-lint.py` on a copy of the text at the part's path gives no hit. The writer could not run it.

## Verdict

**The whole text: install.** All seven sections pass the three tests. No section is held, so `queue.md` holds no item. The install must carry the moves and the M17 additions below in the same commit.

| Section | Verdict | Old | New |
|---|---|---|---|
| Opening (no heading) | install | 1,987 | 1,984 |
| Dispatch and overloading | install | 4,134 | 1,963 |
| Traits and objects | install | 8,513 | 2,834 |
| Static parameters, `where` clauses and sizes | install | 3,584 | 694 |
| Numbers | install | 12,299 | 7,286 |
| Reductions and comprehensions | install | 2,661 | 1,103 |
| Implementation limits | install | 1,006 | 522 |
| **Whole** | **install** | **34,184** | **16,386** |

The counts are Unicode characters.

## Per section

### Opening

- **Preservation.** Failure 5 (`preserve.md:38`), "walk's load check also refuses valid programs", is fixed at O:7. Failure 6 (`:44`), the F-N legend and the F-255 citation, is fixed at O:9 and O:64. Failure 7 (`:50`), a row that holds an undecided case, is fixed at O:9, with R-1064 marked "Not settled" at O:72.
- **Quiz.** Cases 1, 2 and 20 are right. Cases 5 and 6 are partial because of M17's gaps, not because of O:11's pointer (`quiz-grade-2.md:13, 33, 43`).
- **Cold read 2.** No item sends a worker wrong:
  - **B** (`cold-read-2.md:84`): does a difference that walk's missing static types makes count as a defect? This reads two ways, but no wrong action follows from it.
    - Under O:7, a new case with no rule goes to exploring, and the record settles it. P-59 accepts walk's choice of coercion at run time as its limit, and P-12 sets when walk gains the checker.
    - A worker who edits walk loads `interpreter.md`. Its line 22 says that walk cannot choose a coercion statically, and that the `XXXCoercionStatic*` tests record this.
    - The core says that walk has no static types and can run an ill-typed program.
    - So the worst outcome is a redundant ledger row. This is a point for the next update.
  - **D** (`:102`): O:3's rule for a sentence without a P-N is the old L5's rule.
  - **E** (`:108`): O:5 states P-26 as P-26's own headline does: "The team's later decision wins over its earlier one". "The revised text" is the revised `Specification/` of P-97.
  - **F** (`:114`): exploring starts with a search of the record (`exploring.md`, "The procedure", step 1).
  - **G** (`:119`): O:7 names `tests-writing.md`, "How a defect is recorded".

### Dispatch and overloading

- **Preservation.** Failure 8 (`preserve.md:57`), the false contrast with Java and the "only" in the heading, is fixed at O:15. Failure 9 (`:64`), P-149 cited for the rule on where `self` stands, is fixed at O:17. The R-918 line that the first draft dropped (`quiz-grade-1.md:33`) is back at O:28.
- **Quiz.** Cases 3 and 12 are right (`quiz-grade-2.md:49, 56`).
- **Cold read 2.** Only items in N (`:155`): the relation of `Shape` and `Round`, and the terms "nest" and "meet". Neither changes an action.

### Traits and objects

- **Preservation.** Failure 12 (`preserve.md:84`), `U[\X\]`, is fixed at O:39. Failure 13 (`:90`), `≢` and the type error, is fixed at O:52.
- **Quiz.** Cases 10, 11 and 13 are right (`quiz-grade-2.md:54-57`).
- **Cold read 2.** No item sends a worker wrong:
  - **C** (`:97`): O:32 opens "Silent defect", so its P-43 citation cannot make walk's run a decision. P-43 says that "the compiled checker keeps the multiple instantiation exclusion rule". O:70's P-160 is P-160's own words: "so that a program may declare its own number type below `Number`".
  - **M** (`:151`): this is the old L48's wording.
  - **N**: the `override` sentence (O:34) is right. Walk loads the library for every program, so walk's refusal stops every program.

### Static parameters, `where` clauses and sizes

- **Preservation.** Failure 6's F-255 citation is fixed at O:64.
- **Quiz.** No case fails here.
- **Cold read 2.** No item sends a worker wrong:
  - **A** (`:77`), the core's `Bottom` pointer (`SKILL.md:133`): core edit C1 replaces it with the rows R-591, R-612 and R-587. No other part points to this section. After M10 and M11, the heading's words "and sizes" name no rule here. A worker who looks for sizes finds none here, and finds them in `compiler.md`. This is a point for the next update.
  - **J** (`:135`): the terms are the specification's. O:80's `where` is the second form of O:59.

### Numbers

- **Preservation.** These failures are fixed:

  | Failure (`preserve.md`) | What was missing or wrong | Fixed at |
  |---|---|---|
  | 1 (`:11`) | a folded constant reaches a program's own type only through a coercion from its default type | O:84 |
  | 2 (`:18`) | a numeral coercion's static argument is a `ZZ` where nothing fixes a type | O:80 |
  | 3 (`:25`) | the narrowest default for a type parameter that numerals alone fix | O:78 |
  | 4 (`:32`) | the operators that the fold covers, and the exponent limit 4096 | O:82 |
  | 10 (`:71`) | `m` is a count of digits, with the example `3.125` | O:74 |
  | 11 (`:78`) | convert each `ZZ64` operand | O:100 |
  | 14 (`:96`) | both paths' messages | O:70 |
  | 15 (`:102`) | the refused plain arm | O:72 |
  | 16 (`:108`) | generic code over `Number` | O:96 |

- **Quiz.** The round-1 wrong cases 14 and 16 are now right, each by its new passage (`quiz-grade-2.md:15-19`). Cases 4, 15 and 18 are right. Cases 5 and 6 are partial because of M17 (below).
- **Cold read 2.** No item sends a worker wrong:
  - **H** (`:124`): what type does `0.1 + 0.2` default to? P-173 answers: "as an `RR64` with a radix point". O:82 reads two ways on this, as the old L101 did, word for word. A worker who reads the constant as a `QQ` gets, at worst, a line that the checker refuses. This is a point for the next update.
  - **B**'s other half, O:86: see the opening.

### Reductions and comprehensions

- **Preservation.** Failure 17 (`preserve.md:114`), `BIG MAX` over a generator, is fixed at O:106. Failure 18 (`:120`), R-1008's scope, is fixed at O:104.
- **Quiz.** Cases 7, 8 and 9 are right.
- **Cold read 2.** No item sends a worker wrong:
  - **I** (`:130`): the R-1008 line names its four reductions, as the old L122 did.
  - **K** (`:142`): this is the old L130's wording.
  - **L** (`:146`): "Silent" fits. The two paths sum in different types, and no message says so. The overflow is one example of the result.

### Implementation limits

- **Preservation.** No failure.
- **Quiz.** Case 17 is right.
- **Cold read 2.** No item.

## Size

- **Before:** 34,184 characters.
- **After:** 16,386 characters, 113 lines. A worker reads the file whole in one Read call.
- **Size exception:** 4,386 characters over the budget's cap of 12,000. The budget is 8,000 to 12,000 characters, with a target of about 11,000.
- **What holds the size up:** the Numbers section, at 7,286 characters against the plan's 4,700, and the four lists that must stay complete. Two other parts are additions of the fix round: the opening's paragraph on R-N and F-N, and the paragraph on folded constants.
- **Why compression failed:** the first draft, at 14,328 characters, lost the conditions behind 18 preservation failures and two wrong quiz cases. Each addition of the fix round answers one of them.
- **Trims available:** the trims that the second cold read names (`cold-read-2.md:166-170`) total about 600 characters, so they do not reach the cap.
- **The conflict:** 12,000 characters cannot hold these rules with their conditions. By the standard, the exception stands, and the text is not compressed into shorthand.

## What the install carries with the text

1. **The moves and core edits, in the same commit.** The moves are M1 to M13 and M15 to M17, and the core edits are C1 to C4 (`disposition.md:60-94`). The text depends on them:
   - O:11 points to M17's list;
   - the core's line `SKILL.md:133` needs C1;
   - quiz case 16's form is M13.
2. **M17 takes two more points.** Without them, quiz cases 5 and 6 stay partial (`quiz-grade-2.md:33, 43, 72`). I checked both points:
   - The prelude declares `DIV` in each integer type (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi:131, 175, 238, 294, 354`), so `DIV` holds on both paths today.
   - R-348: the prelude's `BOX` spellings wrap, its `DOT` spellings saturate, and it declares no `DOTTIMES`.
3. **M9 keeps D1 open** (`disposition.md:104`). It must not say both "three forms" and "a trait's or object's own constraint is checked where its type is used".
4. **The bookkeeping that the README asks for.** Add `sources-mapping.md` to `references/sources.md`. Update the core's line for this part in "The parts" together with the skill's description. Then make the cold read of the installed part.
5. **The regression quiz's edits.** `tools/orientation/regression/key.md` and `questions.md` are uncommitted edits on `aa41be33d`, and both gradings rest on them. They land with the install. Otherwise the next update's quiz has no key that matches.

## Points for the next update

None of these holds a section.

- **B:** O:7 should say that a path's limit that a decision accepts (P-59, P-12) is no defect to fix. O:86's sentence on walk's choice of coercion should cite P-59 itself, as the old L103 did.
- **H:** O:82 should say that a folded constant with a radix point defaults to `RR64` (P-173).
- **A:** the heading's "and sizes" names no rule here. `compiler.md:136` points to "Numbers" for sizes, which the old part did not hold there either.
- **The flags for the record:** F1 (F-255 has no row), F2 (R-416's claim, which `preserve.md:140` also flags) and F3 (no row for the code generator's own `where` clause) go to the ledger pass. D1 stays open (`disposition.md:96-104`).
