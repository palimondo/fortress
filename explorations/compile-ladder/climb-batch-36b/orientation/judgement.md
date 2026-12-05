<!-- The orientation workflow's judgement, update mode, for climb batch 36b: the whole text and each of its seven sections judged install (no section held), with the report line behind each verdict, the size before and after (34,447 to 34,501 characters, still about three times the budget), the conditions of the install, and the cold reads' points on sentences this update did not change, for the next consolidation. -->

# Judgement: climb batch 36b's orientation update

**Verdict for the whole text: install.** No section is held. The installed part becomes `orientation.md` of this folder.

## Inputs

- The old part: `.claude/skills/fortress-repo/references/revival-changes.md`, unchanged from the base `6895901c3` to `HEAD` (`6c7e64563`) and in the working tree (`git diff --quiet`).
- The new text: `orientation.md` in this folder.
- The reports: `admission.md`, `preserve.md`, `cold-read.md`, `cold-read-2.md`, `quiz-grade-1.md`, `quiz-grade-2.md`, `sources-mapping.md`, `writer-1.log` and `writer-2.log`, each read whole.
- The standard: `explorations/reviews/revival-record-synthesis.md`, "Acceptance and maintenance".
- The checks that I ran myself, each read-only:
  - `diff` of the old part and the new text: they differ at nine lines only, `:68`, `:89`, `:91`, `:93`, `:97`, `:99`, `:107`, `:112` and `:116`.
  - `git grep -nw asFloat -- Library ProjectFortress/LibraryBuiltin` prints nothing, and `orientation.md` holds no `asFloat`.
  - The prelude's conversion into `RR64`: `asRR64(): RR64` is declared as a method, not a getter, at `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi:268`, in `ZZ32` (`:210`), and at `:327`, in `NN32` (`:273`). `Library/CompilerLibrary.fs*` and `Library/CompilerAlgebra.fs*`, the prelude's other two files (`compiler.md:32`), name no `asRR64`.
  - The one library's getters: `getter asRR64(): RR64` at `Library/FortressLibrary.fsi:323`, `:414` (abstract), `:528`, `:592`, `:664` and `:734`, and at `ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:65` and `:131`.
  - `ProjectFortress/tests/expTest.fss:22` and `:24` assert `(1/256).asRR64`. `ProjectFortress/demos/BiCGSTAB.fss:177` reads `ss = t.asRR64 / 1000000000.0`.
  - No closed row of the landing (R-1101, R-1102, R-1103, R-1110, R-1111, R-1121) and none of its new rows (R-1149 to R-1152) is cited in `orientation.md` (`grep`).
  - `explorations/coordinator/tools/skills-lint.py` on copies of the old part and the new text, each placed at `skills/fortress-repo/references/revival-changes.md` in a scratch folder so that it is linted as the skill's part: no hit for either, exit 0. The writer could not run it (`writer-2.log:1`).

## How I read the rule in update mode

An update changes only the passages that its admitted entries touch. A section is held when the change fails one of the three conditions: a preservation failure is left, a quiz case fails because of the text, or the second cold read finds something in it that would send a worker wrong. A cold-read point on a sentence that the update did not change reads the same in the installed part. Holding the section would keep that sentence and lose the correction. So such a point does not hold the section. It is listed below ("Points on unchanged sentences"), for the coordinator and the next consolidation, and it does not enter `queue.md`.

## The verdict for each section

| Section (lines in `orientation.md`) | What the update changes | Verdict | Reason, and the report line it rests on | Size before → after (characters) |
|---|---|---|---|---|
| Opening (1–7) | Nothing. | **install** (no change) | No report finds a failure caused by this update. Cold read 2's items 1 and 3 and its section 3, item 1, are on sentences that the update did not change (`cold-read-2.md:89`, `:93`, `:138`); they are listed below. | 1,981 → 1,981 |
| Dispatch and overloading (9–24) | Nothing. | **install** (no change) | Cold read 2's item 16 (`cold-read-2.md:119`, low) is on an unchanged sentence. | 4,134 → 4,134 |
| Traits and objects (26–64) | Nothing. | **install** (no change) | Cold read 2's items 7, 9, 10, 11, 14, 17 and 20 are on unchanged sentences (`cold-read-2.md:101`, `:105`–`:109`, `:115`, `:121`, `:134`). | 9,133 → 9,133 |
| Static parameters, `where` clauses and sizes (66–85) | `:68`: "Walk still gives `Bottom`" loses "still". | **install** | The cut answers `cold-read.md:136` and changes no meaning (`sources-mapping.md`, "Fix round"). No preservation check covers it, since no admitted entry touches it, and none is needed: it removes one adverb. Cold read 2's items 4 (`:74`) and 5 (`:68`) are on sentences that the cut does not touch (`cold-read-2.md:95`, `:97`). No quiz case of this run reads this section. | 3,590 → 3,584 |
| Numbers (87–116) | Changes A to D (`admission.md:34`–`:41`), and the fix round's prelude sentence at `:112` and its four wording changes at `:89`, `:91`, `:99` and `:107` (`writer-2.log:6`–`:10`). | **install** | **Preservation:** `preserve.md` found two failures from one root (`preserve.md:21`, `:61`, `:124`). The fix round adds at `:112` the sentence that `preserve.md:57` proposes, without its pointer to `compiler.md`, whose `:144` still prescribes the refused `i.asRR64` (`writer-2.log:6`). The sentence says that the prelude "has no such getter", which is the condition that `preserve.md:82` sets for failure 2. I checked the sentence against the prelude's declarations (above). The preservation check was not run again after the fix round; the reader evidence below shows both failures closed.<br>**Quiz:** 9 of 9 right in both rounds, none wrong, none counted against the orientation (`quiz-grade-1.md:7`–`:10`, `quiz-grade-2.md:7`–`:10`). Round 1 read the text before the fix round (its answers hold no `asRR64()`), and its one false side claim came from `compiler.md:144` (`quiz-grade-1.md:12`). Round 2 read the final text and wrote the prelude's line as `done.asRR64() / total.asRR64()` (`quiz-grade-2.md:12`–`:17`). Case 40, which tests change D and its limit, is right in both rounds, and its graders say that the rule misled no one (`quiz-grade-1.md:100`, `quiz-grade-2.md:116`).<br>**Cold read 2:** it states the changed rules as the sources do: `x.asRR64 = y` (`cold-read-2.md:70`), `asRR64` for a `ZZ64` (`:72`), and the prelude's `asRR64()` on `ZZ32` and `NN32` only (`:73`). Its points on this section are on unchanged sentences: items 3 (`:110`, `:114`), 6 (`:91`), 8 (`:116`, the cause of the compiled `7 / 2` error), 13 and 15 (`cold-read-2.md:93`, `:99`, `:103`, `:113`, `:117`). Item 13 names `:112` and `:116` among eight lines that mix "compiler's library" and "compiler's prelude", and `:116`'s "the one library", which the old `:116` held too; its confidence is low. | 12,251 → 12,311 |
| Reductions and comprehensions (118–130) | Nothing. | **install** (no change) | Cold read 2's items 2, 12 and 18 are on unchanged sentences (`cold-read-2.md:91`, `:111`, `:123`). | 2,631 → 2,631 |
| Implementation limits (132–136) | Nothing. | **install** (no change) | No point of either cold read finds a failure caused by this update. | 719 → 719 |

## Size

- Before: 34,447 characters. After: 34,501 characters (+54). The file is ASCII, so bytes and characters are equal (`wc -c`, `wc -m`).
- By section: Static parameters −6, Numbers +60, the others unchanged.
- **Size exception, remaining.** The budget is 8K to 12K characters (`tools/orientation/README.md`). The part was about 2.9 times the budget before this update, and it stays so. An update rewrites only the passages that its entries touch, so it cannot reach the budget. Its +60 in "Numbers" comes mostly from the prelude sentence at `:112`, which keeps the scope distinction that `preserve.md` failure 1 found lost. The standard says to expose such a conflict, not to compress the meaning away, so I accept the growth. The budget needs a consolidation run. Its candidates for cuts are in `cold-read.md`, section 3, and `cold-read-2.md`, section 3.

## Conditions of the install

For the coordinator and the skill writer (`tools/orientation/README.md`, "Installing its result"):

1. Install `orientation.md` as `references/revival-changes.md`. Only "Numbers" and "Static parameters, `where` clauses and sizes" differ from the installed part.
2. In the same skill update, make the admission's items outside the orientation (`admission.md:145`–`:155`), item 2 first. `compiler.md:144` still reads "Write `i.asRR64` for a `ZZ32` value `i`. The prelude has no `asFloat`, and no `isInfinite`." It now contradicts the new sentence at `:112`, and round 1's false side claim came from it (`quiz-grade-1.md:12`). `library.md:23` still reads "by `asFloat`" (item 1). Do not install rung F's revival-change sentence "A numeral has no getter of its own" (item 5): it is the misreading that change D corrects.
3. Add `sources-mapping.md`, its changes A to D and its "Fix round", to `references/sources.md`, and mark the seven superseded lines that it names.
4. Then the cold read of the installed part (`coordinator/references/skill-rewrite.md`).

Outside the skill, the quiz author's keys for cases 5, 23, 26, 31 and 32 and the new case 40 are already in the working tree, uncommitted (`git status`: `regression/key.md` and `regression/questions.md` modified). The graders used them.

## Points on unchanged sentences, for the next consolidation

These are not failures of this update. Each reads the same in the installed part. None is held, and none enters `queue.md`. The coordinator routes them.

- Cold read 2, medium or higher, each echoed by cold read 1 where noted:
  - Item 2 (medium-high): the bold sentence at `:122` states the paths' split as the rule of the tree, so a worker cannot tell what an `XXX` test asserts (R-1008).
  - Item 1 (medium): "R-N" is never named as a ledger row's id (also `cold-read.md` 2.15).
  - Item 3 (medium): row-citing prelude limits at `:64`, `:110` and `:114` do not open "Until the switch-over", so `:7` gives two handlings.
  - Item 4 (medium): `:74`, "Only the checker gives a call written as an argument the enclosing call's context (P-51)", beside R-705.
  - Item 5 (medium): `OPEN` at `:68`, "Every value passes `OPEN` itself" against "admits only what it admits at `Bottom`".
  - Item 6 (medium; `cold-read.md` 2.4, medium-high): the tuple arm at `:91`, read as a binder that takes any element and yet refused as unreachable when compiled.
  - Item 7 (medium; `cold-read.md` 2.1, medium-high): `Index` at `:48` for a program that must run under walk and compile against the prelude today.
- Item 8 (medium-low; `cold-read.md` 2.3, medium): the cause given for "a compiled `7 / 2` is a static error" at `:116`. It needs a probe (`writer-2.log`, "What I did not fix").
- The round 2 grader's note on the fold rule at `:101` (`quiz-grade-2.md:19`–`:24`): the rule does not say that a result with a radix-point operand stays a decimal numeral, `RR64` by default, so the reader took `10.0^(-9)` for a `QQ`. The grader read this from the code and did not run it. It changed no decision.
- The other items of both cold reads' sections 2 and 3 are of low or low-medium confidence; `writer-2.log`, "What I did not fix", lists them.
