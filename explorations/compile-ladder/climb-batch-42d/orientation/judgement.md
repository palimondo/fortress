<!-- The orientation workflow's judgement, update mode, for climb batch 42d's landing (run 4): every section installs, "Numbers" without one change; held is the fix round's line that P-46 does not settle a numeral beside values of two different types, since the curator settled it on 2026-12-22 (the value on the numeral's left decides) and only P-46's text lags; the report line behind each verdict; the judge's own checks of the fix round's changes, which no preservation check read, with one run on both paths for the default of a folded constant; the size before and after (21,863 to 23,246 characters installed, 11,246 over the cap); the conditions of the install (the installed words at `:101`, review-queue item 712's "not before", the lint's eight hits, the pointed-to `interpreter.md:122`, the core's sentence, the key); and the points for the coordinator and for the next consolidation. -->

# Judgement: climb batch 42d's orientation update

**Verdict for the whole text: install, without one line.** Three sections change and install: the opening, "Dispatch and overloading" and "Numbers". Four are unchanged. **One change in "Numbers" is held:** the second bullet at `:104`, "Values of two different types stand beside the numeral.", under "The rule does not settle two cases". The curator has settled that case. "Conditions of the install", item 1, gives the words that install in its place.

## Inputs

- The old part: `.claude/skills/fortress-repo/references/revival-changes.md` on `main` at `72a8ea3909`, last changed at `0aa47bff16`. It has 123 lines, 21,869 bytes and 21,863 characters.
- The new text: `orientation.md` in this folder, last written by the fix round (20:57:14). It has 128 lines, 23,314 bytes and 23,308 characters.
- The reports, each read whole: `admission.md`, `preserve.md`, `cold-read.md`, `cold-read-2.md`, `quiz-grade-1.md`, `quiz-grade-2.md`, `sources-mapping.md`, `writer-1.log`, `writer-2.log` and `quiz-cases.txt` (cases 4, 5, 12, 14, 18 and 23). Of the quiz answers I read reader 2's case 4 and searched both files for the held line.
- The standard: `explorations/reviews/revival-record-synthesis.md`, "Acceptance and maintenance".
- **Which text each check read.** The fix round changed the text after the first checks:
  - `preserve.md` (20:45), `cold-read.md` (20:43) and quiz round 1 (answers 20:53) read the writer's first text, 22,758 bytes.
  - `cold-read-2.md` (21:00) and quiz round 2 (answers 21:01) read the final text.

  So no preservation check read the fix round's changes: `:3`, `:26`, `:95`, and `:101` to `:106` as reworded.
- What I checked myself, read-only but for one probe:
  - `diff` of the old part and the new text: seven changed places, `:3`, `:26`, `:32`, `:91`, `:95`, `:99`, and `:101`, which became `:101` to `:106`. Every other line is identical.
  - Each of the fix round's changes against its source: P-46, P-49, P-173, F-269, R-342, R-1628, review-queue items 712 and 713, `coordinator/BOOT.md`, and `IntegerLiteralFoldingVisitor.java:150-420`.
  - **The probe,** for the new default of a folded constant (`:95`): one program, in my scratch folder, under walk and compiled and run with `FORTRESS_LIBRARY=one`, one thread, private caches folders, on `main` at `72a8ea3909`. A `typecase` on each untyped binding gave the same on both paths: `4/2` `QQ`; `7/2 + 1/2` `QQ`; `2 + 3` `ZZ32`; `1.5 + 1.5` `RR64`; `6.0 / 2` `RR64`; `0.1 + 0.2` `RR64`. The argument `4/2` at an `Any` parameter is a `QQ` too. The new sentences are right.
  - `explorations/coordinator/tools/skills-lint.py` on copies in the skill's folder layout. The old part: no hit. The new text and the installed text: eight hits each. The writer could not run it (`writer-1.log`, `writer-2.log`).

## How I read the rule in update mode

I read it as the judges of climb batches 36b to 42c did (`climb-batch-42c/orientation/judgement.md`, "How I read the rule in update mode"). An update changes only the passages that its admitted entries and its fix round touch. A report's point on a sentence that did not change reads the same in the installed part, so it holds nothing. Those points are listed at the end.

**This run holds one change and not its section.** The brief says that in update mode a failure means "the change is not made". Read by the section alone, the bullet would hold "Numbers" whole. That would bring back the old `:101`, which cites P-46 for the rule that the curator replaced on 2026-12-22 (`93323e73e0`), and the old `:91` and `:99`, which leave his rule out. The old text says nothing about two values beside a numeral, so dropping the bullet alone gives the old text back on that one point. A coordinator who reads the brief by the section alone should know that the choice was mine.

## The verdict for each section

| Section (lines in `orientation.md`) | What the update changes | Verdict | Reason, and the report line it rests on | Size before → after (characters) |
|---|---|---|---|---|
| Opening (1–11) | The fix round: `:3`, "Build on it" became "Build on it, unless the passage calls it a defect" (`cold-read.md` 2.3). | **install** | **Preservation:** checked by me. The rule for a sentence without a P-N is kept, and the exception agrees with `:7` (P-180).<br>**Quiz:** no case failed on it.<br>**Cold read 2:** the point does not come back. Its item 15 (`cold-read-2.md:80`, medium) asks how far a P-N reaches, which did not change. | 2,287 → 2,325 |
| Dispatch and overloading (13–32) | The admission's passage 1 (`admission.md:175-179`): `:32`, R-342 with its full effect.<br>The fix round: `:26`, "counts as an overload too" for "is such an overload" (`cold-read.md` 2.15). | **install** | **Preservation:** `:32` held (`preserve.md:57-62`). Its words did not change in the fix round. `:26` is wording only.<br>**Quiz:** case 12 (b) tests `:32` and is right in both rounds (`quiz-grade-1.md:29`; `quiz-grade-2.md:32`). Case 23 is right in both. Reader 1 failed case 12 (a), and the grader puts the cause in `interpreter.md:122`, not here (`quiz-grade-1.md:25-28`). I agree: `:26` says "or walk refuses the program at load", the reader quoted it and overruled it by that sentence. Reader 2 met the same sentence (`quiz-grade-2.md:30`).<br>**Cold read 2:** it states the action right, "I do not trust a second run under walk" (`cold-read-2.md:22`). Item 9 (`:74`, medium) asks which cache is filled, whether only operators escape, and for an action. R-342 and the admission's runs give operators only, as the text says. The pointer leads to the cache and the action. A missing detail, not a wrong course.<br>• Items 6, 10, 16 and 17 concern sentences that did not change. | 3,507 → 3,626 |
| Traits and objects (34–60) | Nothing. | **install** (unchanged) | Cold read 2's item 2 (`cold-read-2.md:67`, high, R-923) and items 7, 11 and 24 read the same in the old part. | 3,328 → 3,328 |
| Static parameters, `where` clauses and sizes (62–79) | Nothing. | **install** (unchanged) | Cold read 2's items 5 and 18 read the same in the old part. | 1,887 → 1,887 |
| Numbers (81–118) | The admission's passages 2, 3 and 4 (`admission.md:180-197`): `:91`, `:99` and `:101`, P-46's rule and R-1628's line.<br>The fix round: `:101` to `:106`, for `preserve.md`'s four failures; `:95`, the default of a folded constant for every result, and "a built-in number type" (`cold-read.md` 2.1, 2.11). | **install, but for the bullet at `:104`, held** | **Preservation:** `:91` and `:99` held (`preserve.md:64-66`). Of the four failures (`preserve.md:9-42`), checked by me against P-46:<br>• 1, the lost condition: cured. The title ends "where a declaration takes it at that type", and `:106` covers "no declaration takes the numeral at the value's type, or only one over a wider type", with P-46's `g(n, 5)`.<br>• 2, `n SEQV 7`: cured. `:103` names it as not settled and gives today's `false`, which `preserve.md`'s probe saw on both paths. P-46 and item 713 leave it to the curator.<br>• 3, "must reach": cured, "runs a more specific declaration where its coercion reaches one".<br>• 4, two values that disagree: the unsourced definition is cut, but **the new bullet is false** (below). It is the one failure left.<br>`:95` is right by the code and by my probe on both paths.<br>**Quiz:** cases 4, 5, 14 and 18 are right in both rounds (`quiz-grade-1.md:31-54`; `quiz-grade-2.md:34-56`), and round 2 read the final text. No case has two typed values of different types (`key.md`, case 4, **Scope**), so the quiz does not test the bullet.<br>**Cold read 2:** it states the rule and R-1628 right (`cold-read-2.md:48`). On changed sentences:<br>• Item 3 (`:68`, high): `g(n, 5)` runs the declaration that fits the numeral's default, so it does not show the bold sentence. The example is P-46's own, and its answer is right and was measured. It stands in a weak place, and it sends nobody wrong.<br>• Item 4 (`:69`, medium), several declarations in reach, and item 13 (`:78`, medium), "Elsewhere" in four places: the old `:91` and `:101` left the same two questions.<br>• Items 1, 14, 19 to 23 and 25 concern sentences that did not change. The fix round's "built-in" at `:95` removes half of item 1. | 8,706 → 9,932 (the new text: 9,994) |
| Reductions and comprehensions (120–124) | Nothing. | **install** (unchanged) | Cold read 2's item 12 reads the same in the old part. | 1,136 → 1,136 |
| Implementation limits (126–128) | Nothing. | **install** (unchanged) | Cold read 2's section 3, item 1, proposes a trim of a passage that did not change. | 1,012 → 1,012 |

Each section's count includes its heading line and the blank line after it. The opening's count includes the title.

## The held line

**What it says.** `:101` ends "The rule does not settle two cases:", and `:104` names the second: "Values of two different types stand beside the numeral."

**Why it fails.**
- The curator settled it. `coordinator/BOOT.md:12` records his sign-off of 2026-12-22 ("The A, B, and C are right."), and its a: "the value on the numeral's left decides, and only where none stands there the one on its right, so of two typed values of different types the left one decides". His first words that day say the same: "they must always take the left side's type" (`reviews/numerals-beside-typed-values-2026-12-22.md`, section 4).
- The sign-off was committed at 20:06 (`148b5c8ed9`), before this run began. P-46's text does not hold it yet: `BOOT.md:12` puts that off until the record landing has ended.
- `preserve.md:40-42` said so. The fix round then wrote the case down as open. `sources-mapping.md` gives as its ground that "P-46 does not name which value decides". An entry's silence does not show that a case is open.

**What it would do.** The rung that builds the rule on both paths is on the list for the next planning (`PLAN.md:194`). Its worker reads this paragraph as the rule. By the bullet, the worker would take the question to the curator again, or would choose one of the values without a ground. `BOOT.md` lists among the curator's rules of that day: "do not ask him again for a rule that he has already given".

## Size

- **Before:** 21,863 characters (21,869 bytes).
- **The new text:** 23,308 characters (23,314 bytes), 1,445 more.
- **Installed, without the held bullet:** 23,246 characters, 1,383 more than before: opening +38, "Dispatch and overloading" +119, "Numbers" +1,226.
- **Size exception, remaining.** The budget is 8,000 to 12,000 characters (`tools/orientation/README.md`). The installed part is 11,246 over the cap. Climb batch 42c's judgement installed 21,697 characters.
  - The growth has a ground: one admitted correction, the curator's own rule, and the conditions that `preserve.md` asked for. Cutting them would bring its failures 1 to 3 back.
  - About 150 characters go when R-1628's repair lands and its line leaves.
  - An update cannot pay for the excess. A consolidation can. Cut candidates, from both cold reads' section 3: the paths' account of an untyped parameter ("Implementation limits"; `cold-read-2.md:96`, high); the fold's limits on powers and `CHOOSE` (`:97`); the last two sentences on a bare name in a tuple arm, R-1418 (`:98`); `^` in a program's own number type, to `library.md` (`:99`); "If another rule also refuses the function, walk gives that rule's message" (`:100`); the numeral types' parameters `n`, `m`, `r` and `v`, to `library.md` (`:103`).

## Conditions of the install

For the coordinator and the skill writer (`tools/orientation/README.md`, "Installing its result"):

1. **The words at `:101` to `:104`.** Install `orientation.md` with "The rule does not settle two cases:" and its two bullets replaced by one sentence at the end of `:101`'s paragraph:

       The rule does not settle one case: the only declaration that applies is over `Any`, as at `n SEQV 7`. Both paths take the default, so it is `false` for `n: ZZ64 = 7`.

   The installed text then has 125 lines, and "**Elsewhere at a call, ...**" stands at `:103`. If P-46 has taken the curator's words by then, add his rule on two values in the same edit (`queue.md`). No check of this run has read either wording, so the install's cold read must (item 8).
2. **Review-queue item 712 says "not before".** Its list "for the rung that builds the numeral's rule" (`review-queue.md:272-275`) names these three paragraphs of "Numbers" and the numbers' point of `SKILL.md`: they "state the tree as it is … and change in that rung, not before". No report of this run names it. I do not hold on it, for two reasons:
   - The boot note, written eight minutes later (19:24 against 19:16 UTC), wants the opposite: the orientation's sentence "no longer cites P-46 for the old rule" ("When the record-landing workflow ends", item 2).
   - The new text still states the tree as it is: R-1628's line gives what both paths do today.

   The coordinator decides before the install. If it installs, item 712's list needs its skill line changed: what stays for the rung is to delete R-1628's line and, when item 713 is answered, the `SEQV` sentence.
3. **The lint's eight hits,** all on changed lines. Reword each, keeping its meaning, or pass it by the lint's ALLOW list:
   - `:32`, semicolon: only the one between the row and the pointer.
   - `:95`, clause_stack, "Otherwise it is `QQ` where …, … where it does not."
   - `:99`, long25 (31 words) and so_open. `:101`, long25 (29 words, the bold title) and so_open. `:103` as installed, so_open and long25 (28 words).

   At `:101`, the condition "where a declaration takes it at that type" must stay in the title or in the sentence after it: `preserve.md`'s failure 1 is its loss.
4. **`interpreter.md:122` in the same skill update.** The installed `:32` points there for R-342, and the paragraph misled one quiz reader and made the other hedge. Two things are wrong in it:
   - Its first sentence says that walk checks a program's declarations of a name against the library's "only where the program itself declares the name two or more times". That is false for a trait's own functional operator: `ProjectFortress/tests/NumberOpenTraitPlusBesideArrayWalk.fss` declares one `+`, and its `.test` expects "fails the Meet Rule" (`quiz-grade-1.md:67`). No owed item covers this sentence.
   - Its later sentences lack the new half of R-342, that a program's own pair loads from the second run on: owed item C216 and `admission.md`, "Outside the orientation", item 3.
5. **`SKILL.md:134`,** "it can run a more specific declaration that its coercion reaches", leaves out P-46's rule (`preserve.md:47`). The admission's words for it (`admission.md:222`) have `preserve.md`'s failure 1. With the condition: "A numeral is the one exception: beside a value of a known type it takes that type where a declaration takes it there, and elsewhere it can run a more specific declaration that its coercion reaches." These words are mine and unchecked.
6. The admission's other items outside the orientation, 2, 4 and 5 (`admission.md:223-226`), go to the skill writer: `library.md` (F-599), `build-and-caches.md:66` (F-591) and `compiler.md` (R-1628, P-49).
7. Add `sources-mapping.md` to `references/sources.md` as a section of its own, "Climb batch 42d's update, 2026-12-22". Leave out its line "The second case, values of two different types: P-46 does not name which value decides" and the matching half of "failure 4". For `:95`, add this judgement's probe.
8. Commit the modified `regression/key.md` and `regression/questions.md` with this folder. The **Skill** lines of cases 4, 14 and 18 quote the title without its new condition, and case 4's quotes "Without such a value, a numeral can run …", which now reads "Elsewhere at a call, a numeral can run …". Then run the cold read of the installed part (`coordinator/references/skill-rewrite.md`).

## For the coordinator

None of these holds a section.

1. **P-46, P-49 and P-173 are due to take the curator's wording** (`BOOT.md:12`), now that the record landing has ended (`72a8ea3909`). Three passages of the orientation then need a look:
   - the held line's place, for the value on the left (`queue.md`);
   - `:101`, "A value typed `Any` or `Number` has no known type here": his c adds that the numeral "keeps its default there". As the text stands, such a call falls under "Elsewhere" (`:106`; `:103` as installed), where a numeral can run a more specific declaration than its default's. P-46 today can be read both ways;
   - `:87`, "Its own type is `NaturalNumeral[\n, r, v\]`", beside his "A numeral has no type of its own". P-173 and P-174 give the numeral types, so the difference is of words, but a reader will meet both.
2. **F-269 and F-429** say the same as `interpreter.md:122`'s false first sentence, "One declaration of a library operator's name is not checked against the library's". The gated test contradicts them for a trait's functional operator (`quiz-grade-1.md:68`). The admission adds that F-269 and R-342 are too wide for two forms that are refused on every run (`admission.md:238`).
3. **The key.** Case 5's **Scope** says that `10.0^(-k)` compiles against the prelude and then that (d)'s line does not hold against it (`quiz-grade-2.md:70`). Case 4's **Scope**, "P-46 does not say yet which of them gives the numeral its type", goes stale with item 1.
4. **The core, `SKILL.md:132`:** the bullet "Traits and objects, no classes" starts on the line on which "Functional methods" ends ("… of the same name.- **Traits and objects"). It needs a line break (`cold-read.md`, "Aside: the core").
5. **A numeral that the value's type cannot hold,** as `b = 300` for a `b: ZZ8`: "no declaration takes the numeral at the value's type" (`:106`; `:103` as installed) gives today's answer, which is also item 713's default. If the curator chooses the static error, that sentence changes.

## Points on unchanged sentences, for the next consolidation

None is a failure of this update. Each reads the same in the installed part, and none goes into `queue.md`.

- **High:** cold read 2's item 1 (`cold-read-2.md:66`), that a folded constant is not a numeral at a program's own type, against the core's phase 5, which calls the fold's result "a numeral"; and item 2 (`:67`), that R-923's line does not state the rule that it breaks.
- **Medium:** items 5 and 6 (whether walk runs `takesBox64(mk())`; `:24` against `:40` on an inherited body), 7 (`Index` under walk alone), 8 (`:99`, a path difference without a defect mark, which climb batch 42c's judge listed too), 10 (a functional method of another component of the program), 11 (`override`), 12 (R-1008 without its rule or a remedy), 14 (`-3`), 15 (how far a P-N reaches).
- **Low:** items 16 to 25, and the points of `cold-read.md`, part 2, that the fix round left (`writer-2.log`), 2.4 to 2.10 among them.
- **For the two P-46 paragraphs,** which changed: item 3's place for `g(n, 5)`, item 4's several declarations in reach, item 13's "Elsewhere". The next edit of these paragraphs, which the curator's wording brings, can take them.
