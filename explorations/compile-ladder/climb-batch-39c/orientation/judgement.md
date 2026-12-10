<!-- The orientation workflow's judgement, update mode, for climb batch 39c: the whole text installs with one section held ("Traits and objects", whose fix-round sentence on `comprises` narrows P-60 against the library's own `AnyIntegral`); the six other sections install, the two admitted changes among them (F-318's rule with R-1385's line, installed together with owed item C118; F-339's fold limit); the report line behind each verdict, the size before and after (18,385 to 18,942 characters installed, still over the budget), the conditions of the install, and the reports' points on sentences this update did not change. -->

# Judgement: climb batch 39c's orientation update

**Verdict for the whole text: install, with one section held.** Six sections install. "Traits and objects" is held: it keeps the skill's text, and its change goes to `queue.md`. Both admitted changes install: F-318's rule with R-1385's line ("Dispatch and overloading", `:19`) and F-339's fold limit ("Numbers", `:94`). "Dispatch and overloading" installs in one skill update with owed item C118, the rewrite of `interpreter.md:89`.

## Inputs

- The old part: `.claude/skills/fortress-repo/references/revival-changes.md` at `01910ba149`, unchanged at `HEAD` (`8ea78b8dc7`). It has 122 lines and 18,391 bytes.
- The new text: `orientation.md` in this folder, as the fix round left it (`writer-2.log`). It has 124 lines and 18,989 bytes.
- The reports, each read whole: `admission.md`, `preserve.md`, `cold-read.md`, `cold-read-2.md`, `quiz-grade-1.md`, `quiz-grade-2.md`, `sources-mapping.md`, `writer-1.log`, `writer-2.log` and `quiz-cases.txt` (case 23 only).
- The standard: `explorations/reviews/revival-record-synthesis.md`, "Acceptance and maintenance".
- The key: `explorations/coordinator/tools/orientation/regression/key.md`, cases 11, 21 and 23, as the working tree holds it (modified, not committed: case 23 added).
- The checks that I ran myself, each read-only:
  - `diff` of the old part and the new text. They differ at `:3`, `:5`, `:7`, `:11`, `:15`, `:17`, `:19` (a new paragraph), `:38`, `:40`, `:64`, `:70`, `:77`, `:84`, `:94` and `:122` of the new text, and nowhere else. The admitted changes are `:19` and `:94`. The fix round made the others (`writer-2.log`; `sources-mapping.md`, "The fix round"), and it also reworded `:19`'s R-1385 line.
  - Each fix-round change against its source (the table below):
    - P-26, P-51, P-60, F-318, R-1385, R-1064 and R-894, read with `facts-extract.sh`;
    - the core, `SKILL.md`, "Rules for every task" and "Fortress as a language";
    - `compiler.md`, "The compiler's prelude, until the switch-over" and `:188`;
    - `interpreter.md:71` and `:89`;
    - `Library/FortressLibrary.fsi:468` and `:473`;
    - `OverloadedFunction.java:1083`;
    - `record-landing/owed.md:155` (C118).
  - The status of the rows that the installed text cites. R-1385 is `NEGATIVE-VERIFIED` and R-894 is `FIXED` (my reads). The others are as the admission read them on the same base (`admission.md:19`): `NEGATIVE-VERIFIED`, and R-1064 `CONTESTED`.
  - `explorations/coordinator/tools/skills-lint.py` on copies of the new text and the installed text, each placed at `skills/fortress-repo/references/revival-changes.md` in a scratch folder ("Conditions of the install", item 4).
  - Each section's size before and after, in characters.

## How I read the rule in update mode

I read it as the judges of climb batches 36b, 37, 38c and 39b did. An update changes only two kinds of passage: those that its admitted entries touch, and those that the fix round changes. A section is held when its change fails one of the three conditions:

- a preservation failure is left;
- a quiz case fails because of the text;
- the second cold read finds something in the change that would send a worker wrong.

A cold-read point on a sentence that the update did not change reads the same in the installed part. A hold would keep that sentence and lose the change, so such a point does not hold the section. It is listed below ("Points on unchanged sentences"), and it does not go into `queue.md`.

This run has two points of its own:

- **The checks read different texts.** The preservation check read the writer's first text (`preserve.md:5`, 18,951 bytes), which differed from the old part in two hunks only. The fix round then changed twelve more passages (`writer-2.log`), and no preservation check read them. I checked each of them against its source myself, in the table. The quiz's round 1 also read the first text; round 2 read the final text.
- **Both preservation failures lie outside `orientation.md`.** Failure 1 is in `interpreter.md:89`. Failure 2 concerns homes in `compiler.md` that the admission's table names. A hold keeps the old orientation text, and that cures neither:
  - Failure 1: the old part says nothing of the rule. `interpreter.md:89` is false against the tree whether or not the section installs: R-894 is `FIXED`, and `tests/GenericInsideTraitMethodRefusedWalk` gates walk's refusal.
  - Failure 2: the old `:92` states the false "`^` up to the exponent 4096".

  So I read "no preservation failure is left" as two requirements: none is left in the section's text, and none outside it lacks the step that cures it. Failure 1's step is C118, which this judgement makes a condition of the install. Failure 2's step goes to the coordinator. Neither failure holds its section.

## The verdict for each section

| Section (lines in `orientation.md`) | What the update changes | Verdict | Reason, and the report line it rests on | Size before → after (characters) |
|---|---|---|---|---|
| Opening (1–11) | The fix round:<br>• `:3`, "states a fact of the tree; build on it. To cite such a fact" (`cold-read.md` item 3);<br>• `:5`, "and the revival revises `Specification/` to follow them" (item 4);<br>• `:7`, "If the record does not settle the case, explore it." (item 5);<br>• `:11`, "among them", with "and some conversions and powers" cut (part 3, item 5). | **install** | **Preservation:** I checked it.<br>• `:5` is P-26's own sentence: "The revival revises `Specification/` to follow a later decision" (`POSITIONS.md:24`).<br>• `:7` is the core's test: "If the record does not settle a question that your work meets, switch to exploring" (`SKILL.md`, "Rules for every task").<br>• `:11`'s cut items stay in the list that the sentence points to, `compiler.md`, "The compiler's prelude, until the switch-over": the getters, `big`, `asRR64` and the powers. "Among them" marks the list as partial.<br>**Quiz:** case 23's readers used the opening's unchanged "A program that one path accepts is not proven valid" (`quiz-grade-1.md:55-60`, `quiz-grade-2.md:47-53`).<br>**Cold read 2:** it states the opening's actions right (`cold-read-2.md:9-16`): cite code or a test for an untagged fact, and follow the papers over the Working Draft. Item 3 (`cold-read-2.md:97`, medium) asks what wins where `Specification/` and `Papers/` still disagree. The new clause narrows that gap and does not open it: by P-26 the later decision wins, and the revision follows it. The old text said nothing. No action goes wrong. Items 1 and 2 (`:82`, `:92`) and item 19 (`:167`) concern sentences that the update did not change (below). | 2,185 → 2,205 |
| Dispatch and overloading (13–32) | The admission's change: the new `:19`, with F-318's rule, its citations, an example, the checker's message and R-1385's line (`admission.md:98-118`).<br>The fix round:<br>• R-1385's line made "walk runs such a function unless both the function and the trait have static parameters" (`cold-read.md` item 7);<br>• "instance" made "instantiation" at `:15` and `:17` (item 12). | **install**, with C118 in the same skill update | **Preservation:** the rule, its two citations, the checker's message, the example, and the absence of a remedy are kept (`preserve.md:25-31`).<br>• I checked the fix round's R-1385 line. F-318: walk refuses where a generic top-level function's declared domain lies strictly inside a generic trait's method's, and "a plain top-level function beside a functional method, and a generic one beside a method of a trait without static parameters, still load" (`FACTS.md:270`; R-1385's claim). "Unless both … have static parameters" names the same two loads and the same refusal as the first text.<br>• "Instantiation" is the core's word ("two instantiations of one generic trait").<br>• Failure 1 (`preserve.md:9-14`): `interpreter.md:89` still says that walk loads the generic form and that the specification does not state the check. C118 rewrites it (`owed.md:155`, weight high). The passage is false today, whatever this judgement decides (R-894 `FIXED`). Both quiz readers met the contradiction and followed the orientation (`quiz-grade-1.md:44`, `quiz-grade-2.md:45`). A hold would leave `:89` with no sentence against it. C118 lands with the install ("Conditions", item 2).<br>**Quiz:** case 23 is right in both rounds (`quiz-grade-1.md:13`, `quiz-grade-2.md:13`). Round 2 read the final `:19`, and its exception let the reader separate (a) from (c) (`quiz-grade-2.md:51`).<br>**Cold read 2:** it states the rule and R-1385's scope right (`cold-read-2.md:22`).<br>• Item 13 (`cold-read-2.md:145`, low) asks what to write instead. The admission left the remedy out (`admission.md:118`), and both quiz readers derived it: `Circle`'s own `blend` (`quiz-grade-1.md`, `quiz-grade-2.md`, (a)).<br>• Its note that `basic/components/source-code.tex` lacks the `Specification/` prefix is right ("Conditions", item 3).<br>• Items 8 and 9 (`:123`, `:127`) concern `:17`'s reasoning and `:26`, which the update did not change apart from one word. | 2,318 → 2,859 |
| Traits and objects (34–60) | The fix round only:<br>• `:38`, "To replace an inherited declaration at the same parameter types" (`cold-read.md` item 14);<br>• `:40`, "it need not name a direct subtype that lies below a listed type" (item 15). | **hold** | **Preservation:** I checked `:40` against its source, and it fails.<br>• P-60: "every value of `S` is a value of `U` or of `V`. So another trait may stand between `S` and its listed types" (`POSITIONS.md:60`). A trait that stands between is a direct subtype that lies *above* a listed type.<br>• The library has one. `Integral[\I\]` extends `AnyIntegral` directly (`Library/FortressLibrary.fsi:473`), and it is not in `AnyIntegral comprises { ZZ, ZZ64, ZZ32, NN64, NN32 }` (`:468`). `interpreter.md:71` gives that example and says "the clause need not name each direct subtype", the old `:38`'s words.<br>• The new words grant the permission only to a direct subtype below a listed type, so every other direct subtype reads as one the clause must name.<br>• The writer's source, "every value of the trait is a value of a listed type" (`sources-mapping.md:40`), is P-60's first sentence. Its next sentence contradicts the new words.<br>So a sentence that names a curator's decision misstates it. The fix round made that change, and no preservation check read it.<br>**Cold read 2:** it took the narrowed rule as its action: "A `comprises` clause need not list a subtype that lies below a listed type" (`cold-read-2.md:30`). Cold read 1, on the old words, took the right one: "need not list every direct subtype" (`cold-read.md:62`). A worker who follows the new words reads a closed trait with a generic trait between it and its objects, the library's own number traits among them, as invalid, or files a false defect against the library. The change fails the first and third conditions.<br>`:38` is wording only, and it goes with the section. Cold read 2's item 10 (`cold-read-2.md:131`, medium) reads it beside `:21`'s duplicates. Key case 11 rests on "`override` widens" (`key.md:180`) and was not run on the new words (`quiz-cases.txt`). The hold keeps case 11's passage as it was last run. | 3,320 → 3,320 (the new text's 3,361 is not installed) |
| Static parameters, `where` clauses and sizes (62–78) | The fix round:<br>• `:64`, P-51 stated with `f(g(x))` (`cold-read.md` item 2, high);<br>• `:70`, "constraints `T extends SomeTrait`" (item 19);<br>• `:77`, "instantiation" (item 12). | **install** | **Preservation:** I checked it.<br>• `:64` states P-51 in its own terms: "the checker checks `g(x)` again, once for each declaration of `f`, with that declaration's parameter type at `g(x)`'s position as its expected type" (`POSITIONS.md:51`).<br>• `:70`'s words are those of `compiler.md:188`: "states only constraints `T extends SomeTrait` (P-151)". Climb batch 39b held the same wording only because it went with its section. Its queue item proposed to install it alone (`climb-batch-39b/orientation/queue.md`, "The other way").<br>**Quiz:** case 21 rests on the P-51 sentence (`key.md:325`) and was not run. Its bold words, its example and its claims are unchanged. The new sentence states the rule that the key's (a) gives (`key.md:319`), and adds no path and no workaround.<br>**Cold read 2:** it states the action right (`cold-read-2.md:38`), and none of its items is on the sentence's words. Cold read 1 found the old sentence readable two ways (item 2, high); cold read 2 does not raise that again.<br>• Item 7 (`cold-read-2.md:118`, medium) asks whether walk uses the expected type. That concerns the passage's path, which did not change. Walk's failure is R-705, a refusal, whose line climb batch 39b held out (its `judgement.md`, "Static parameters").<br>• Item 16 (`:158`) concerns `:68`, which did not change. | 1,393 → 1,392 |
| Numbers (80–112) | The admission's change: `:94`, "The fold covers, within size limits, …, `^`, …" (`admission.md:122-133`).<br>The fix round: `:84`, "walk binds an undefined name to any element" (`cold-read.md` item 9). | **install** | **Preservation:**<br>• `:94` is word for word the admission's sentence, and the limits are in F-339 (`preserve.md:33-37`).<br>• `:84`: R-1064's claim says "under walk", and its notes say "Compiled, with an `Any` selector, the checker refuses the arm" (`fortress-gap-ledger.md:543`).<br>• Failure 2 (`preserve.md:16-21`, low): the compiled checker's limit on a folded quotient is in F-339 and R-1374, not in `compiler.md`, and no owed item puts it there. A hold would put back the false "`^` up to the exponent 4096" and cure nothing. The failure goes to the coordinator (below).<br>**Quiz:** no case covers the changed lines.<br>**Cold read 2:** it states the fold's action right (`cold-read-2.md:58`).<br>• Item 15 (`cold-read-2.md:154`, medium): R-1064 is not marked "Silent defect" and sits under "Numbers". The mark and the place did not change. The row is `CONTESTED` (`key.md:18`, `:234`; review-queue item 592). The new words name walk, as cold read 1 asked, and the action "Check that each name in a tuple arm names a type" is right.<br>• Items 4, 5 and 18 (`:102`, `:109`, `:164`) concern sentences that the update did not change. Item 4 is medium-high (below). | 7,329 → 7,323 |
| Reductions and comprehensions (114–118) | Nothing. | **install** (unchanged) | No report finds a change. Cold read 2's items 6 and 17 (`cold-read-2.md:114`, `:161`) concern sentences that the update did not change. | 1,147 → 1,147 |
| Implementation limits (120–124) | The fix round: `:122`, "the single api declaration" (`cold-read.md` item 23). | **install** | Wording only. Cold read 2 has no item on it. Its item 1 cites `:122`'s "Walk runs it", which did not change. | 693 → 696 |

Each section's count includes its heading line and the blank line after it.

## Size

- **Before:** 18,385 characters (18,391 bytes).
- **The new text:** 18,983 characters (18,989 bytes), 598 more.
- **Installed, with "Traits and objects" held:** 18,942 characters (18,948 bytes), 557 more than before.
  - By section: Opening +20, Dispatch and overloading +541, Static parameters −1, Numbers −6, Implementation limits +3. "Traits and objects" and "Reductions and comprehensions" are unchanged.
  - The file is not all ASCII: `≣`, `≡` and `≢` take 6 more bytes than characters.
- **Size exception, remaining.** The budget is 8,000 to 12,000 characters (`tools/orientation/README.md`). The installed part is 18,942 characters, 6,942 over the cap.
  - It has grown at each install: 17,744 (`f391a389c3`, climb batch 38c), 17,816 (`657ea59a34`), 18,279 (`315cf2f857`, climb batch 39b), 18,385 (`01910ba149`), and 18,942 now.
  - Almost all of this update's growth is the admitted paragraph: new content that did not compete through consolidation. The standard says that new content "must not bypass the budget merely because it is new".
  - The paragraph earns its place by the admission's home 3:
    - a worker's failure on record that stood for a month (`admission.md:105`);
    - the same misreading in the skill's own `interpreter.md:89`;
    - case 23 right in both rounds, with the paragraph's rule, message and exception named as the passages that served (`quiz-grade-1.md:55-60`, `quiz-grade-2.md:47-53`).
  - An update rewrites only what its entries touch, so it cannot pay for the paragraph. A consolidation run can.
  - Cut candidates from the readers:
    - `cold-read.md`, part 3: `:86`'s meanings of `n`, `m`, `r` and `v`; `:118`'s lifting to `Maybe`; `:94`'s lists of operators;
    - `cold-read-2.md:182-184`: `:86`'s "Both lie below `Numeral`"; `:94`'s `||`; `:47`'s `Comparable<T>`.

## Conditions of the install

For the coordinator and the skill writer (`tools/orientation/README.md`, "Installing its result"):

1. Install `orientation.md` as `references/revival-changes.md`, keeping `:34-60`, "Traits and objects", as the skill's part has it now (its `:32-58`). The two versions of the section have the same number of lines, so the installed text's line numbers are the new text's. The installed text differs from the old part at `:3`, `:5`, `:7`, `:11`, `:15`, `:17`, `:19`, `:64`, `:70`, `:77`, `:84`, `:94` and `:122`.
2. In the same skill update, make C118 (`owed.md:155`), the rewrite of `interpreter.md:89`, as the admission gives it (`admission.md:168`):
   - Walk refuses a generic top-level function more specific than a generic trait's functional method, with the message 'the top-level function is more specific than the functional method' (`OverloadedFunction.java:1083`).
   - It still loads a plain one, and a generic one beside a trait without static parameters (R-1385).
   - "a check that the specification does not state" goes.

   This is `preserve.md`'s failure 1, and the key names the bullet as case 23's trap (`quiz-grade-1.md:44`).
3. At `:19`, write the second citation in full: `Specification/basic/components/source-code.tex:264-265` (`cold-read-2.md:148`).
4. Run the lint on the installed part. It has eight register hits, all on changed lines:
   - `:3`: semicolon;
   - `:5`: long25, 29 words;
   - `:11`: long25, 33 words, and clause_stack [which, except];
   - `:17`: noun_of, "one instantiation of";
   - `:19`: so_open;
   - `:64`: long25, 27 words;
   - `:70`: clause_stack [which, where].

   The old sentences at `:11`, `:17` and `:70` had the same stack or form. The lint passed them only because they were unchanged lines. Reword each hit, keeping its meaning, or pass it as the lint's ALLOW list allows. Neither writer ran the lint (`writer-1.log`, `writer-2.log`).
5. Add `sources-mapping.md` to `references/sources.md` as a section after "Climb batch 39b's landing" (`sources.md:1940`), with two changes:
   - leave out its two "Traits and objects" lines (`sources-mapping.md:39-40`), whose changes are held;
   - its first section quotes the first text's R-1385 line (`sources-mapping.md:11`), so give the installed words there (`:36`).
6. Make the admission's other items outside the orientation in the same skill update, or name for each the batch that makes it (`admission.md:154-179`):
   - the one-area passages that the landing made false: C109 to C117, C119 and C120;
   - the homes of C121, C122, C124 and C125;
   - the silent rows R-1392 and R-1394, which no entry cites.
7. After that, run the cold read of the installed part (`coordinator/references/skill-rewrite.md`).

Outside the skill, `regression/questions.md` and `key.md` are modified in the working tree and not committed (`git status`). They add case 23, which both gradings used. Commit them with this folder. Case 21's passage, `:64`'s P-51 sentence, changed in its words. Its answers did not change, and the key's next update can say so on its **Updated** line.

## For the coordinator

None of these holds a section.

- **Failure 2 of `preserve.md`** (`:16-21`). The admission's table names two homes in `compiler.md` for F-339's one-area points:
  - "The `fortress` commands", for the fold in `typecheck` and `desugar`;
  - "The checker's gaps", for the folded quotient at a declared float type (R-1374).

  No owed item fills them. Either drop those homes from the table, since F-339 and R-1374 hold the points, or add an owed item for `compiler.md`. The point is small: R-1374 is a refusal.
- **Which differences between the paths are defects.** Both cold reads raise it at high confidence (`cold-read.md` item 1, `cold-read-2.md:82`), and the writer names it the largest open question (`writer-2.log`, "What I did not fix", item 1).
  - `:7` calls every difference between the paths a defect (P-180).
  - `:49`, `:98` and `:122` state static checks that walk lacks as plain differences.
  - `:36`, `:47`, and now `:19`, mark load checks that walk lacks as silent defects.

  A reader cannot tell which "walk accepts, the checker refuses" cases to record. Settling it reads P-180 against P-12, by which walk runs no type check until the switch-over; queue item 232 holds what follows the switch-over. That reading may be consequential, so the coordinator decides whether it goes to the queue. Climb batches 38c and 39b listed parts of it.
- **The core, step 4** (`SKILL.md`, "The phases"): it says that the fold gives "a numeral, a quotient of two numerals or a boolean".
  - Cold read 2's item 4 (`cold-read-2.md:102`, medium-high) reads that against `:94` and `:96`.
  - P-174 decides it: an expression of numerals alone "folds first … and reaches such a type only through its coercion from the folded value's type, … since coercions do not chain" (`POSITIONS.md:109`). The orientation agrees with P-174, and the core's word misleads.
  - With climb batch 39b's point on the same line (P-171 folds a string concatenation too), this is one core edit, for the skill writer.
- **The writer's other decisions not taken** (`writer-2.log`): item 10 (R-1008's workaround, which P-180 keeps out), item 13 ("wherever `self` stands"), and the low items that the writer left. None is in a changed sentence.

## Points on unchanged sentences, for the next consolidation

None of these is a failure of this update. Each reads the same in the installed part. None is held, and none goes into `queue.md`.

- **Cold read 2, high:** item 1, the defects between the paths (above).
- **Cold read 2, medium-high:** item 4, the core's step 4 (above).
- **Cold read 2, medium:**
  - item 2 (`:3`: a P-N sentence that also reports what is built; untagged sentences that are not facts);
  - item 5 (`:96`, whether `-3` folds);
  - item 6 (`:116`, which path R-1008's rule follows);
  - item 7 (`:64`'s path under walk, R-705);
  - item 8 (`:17`, why `b` matters);
  - item 12 (`:49`, `Index` under walk);
  - item 14 (`:58`: two string literals of one text are one object, so a test built from literals hides the `SEQV` trap and R-923);
  - item 15 (`:84`, R-1064's mark and its place).
- **Cold read 2, low to low-medium:** items 9, 11, 16, 17, 18, 19 and 20.
- **Cold read 1:** the items on lines that the update did not change, which the writer left (`writer-2.log`): 1, 6, 8, 10, 11, 13, 16, 17, 18, 20, 21, 22 and 24 to 27.
