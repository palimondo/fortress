<!-- The orientation workflow's admission, update mode, for climb batch 38c's landing (run 3, rungs D, C and E, and its record landing): which of the landing's 25 FACTS entries and 13 POSITIONS entries change the fortress-repo skill's orientation (two changes: R-1313 joins the silent-defect line on a method's condition, and the R-705 workaround under P-48 goes by P-180), where each other entry belongs, and the skill items outside the orientation that the landing bears on. -->

# Admission: climb batch 38c

**Inputs**

- Base: `main` at `65b0cace4e` (2026-12-08 11:04 UTC).
  - The orientation, `.claude/skills/fortress-repo/references/revival-changes.md`, read whole (122 lines, 17,626 bytes), with the core, `SKILL.md`. It last changed at `c1b5926e02` (2026-12-07), before this landing.
- The entries, each read whole with `explorations/coordinator/tools/facts-extract.sh`: F-27, F-53, F-141, F-235, F-240, F-253, F-255, F-265, F-268, F-274, F-282, F-342, F-363, F-368, F-369, F-381, F-390, F-408, F-433, F-443, F-444, F-445, F-446, F-447, F-448, P-48, P-57, P-71, P-84, P-91, P-98, P-157, P-160, P-162, P-166, P-173, P-180 and P-182.
- What each entry changed: a word diff of each entry between `8345e84b2d` (climb batch 38b's record landing) and `HEAD`, and the commit message of `7b82691436` (this landing's record).
  - The POSITIONS changes are provenance or history cut (P-57, P-71, P-84, P-98, P-157, P-160, P-162, P-166), a reason replaced (P-48), a false sentence cut (P-91, P-182), and two additions of the curator's word: P-173's typed array literal and its narrowest default's condition, and P-180's sentence on errors that a landing's review finds. No decision changed.
- The landing:
  - `climb-batch-38c/RECORD.md`: "Rows opened" (R-1306 to R-1315), "Rows rewritten or noted", "Rows closed", "FACTS entries", "Left for the coordinator" and "Revival changes, for the skill writer";
  - `climb-batch-38c/record-landing/entries-report.md`: "For the skill writer", "The fix round" and "Decisions not taken".
- The rows read for status:
  - every row that the entries cite: 26, 49, 321, 363, 448, 461, 538, 539, 579, 587, 589, 591, 592, 612, 616, 643, 744, 773, 774, 777, 781, 804, 844, 871, 946, 963, 980, 995, 1011, 1016, 1017, 1025, 1085, 1086, 1087, 1114, 1140, 1151, 1159, 1228, 1233, 1245, 1257, 1273, 1277 to 1280, 1283, 1286, 1290, 1292, 1295, 1296, 1300, 1306 to 1308, 1310, 1312 to 1314 and 1330. Closed among them: R-461, R-744, R-804 and R-946 (`FIXED`), none cited by the orientation;
  - the 15 rows that the batch closed (`51295ef063`): 1098, 1105, 1141, 1143, 1163, 1240, 1247, 1248, 1252, 1256, 1259, 1260, 1265, 1266 and 1302, all `FIXED`;
  - the rows that it opened and no entry cites: R-1309, R-1311 and R-1315;
  - the orientation's own rows, R-405, R-416, R-609, R-705, R-774, R-777, R-893, R-918, R-923, R-1008, R-1017 and R-1064: all open (`NEGATIVE-VERIFIED`, R-1064 `CONTESTED`).
- The orientation's citations: `git grep -n -w` for every entry and every row above finds `:7` (P-180), `:24` (P-160), `:62` (P-48), `:74` (F-255), `:75` (R-774, cited by F-255), `:76` (R-777, cited by F-446), `:80` (P-160, P-166), `:84` and `:92` (P-173), and `:98` (R-1017, cited by P-173). No closed row is cited.
- The orientation searched by subject, in the entries' own words: `export`, `api`, `component`, `print`, `println`, `asString`, `cover`, `value`, `bound`, `bounds`, `Object`, `where`, `Meet`, `duplicates`, `superscript`, `postfix`, `array`, `literal`, `tuple`, `Ambiguous`, `static`, `arguments`, `conditional`, `varargs`, `prelude`, `one library`, `Number`, `Vector`, `AdditiveGroup`, `native`, `overflow`, `IntegerOverflow`, `LEXICO`, `TotalComparison`, `MIN`, `MAX`, `unboxed`, `join`, `SEQV`, `Ratio`, `QQ`, `ZZ`, `dispatch`. The hits are under "Passages checked and kept".
- The evidence searched: the regression quiz (`tools/orientation/regression/questions.md` and `key.md`) and the pretraining quiz (`explorations/reviews/fortress-pretraining-quiz.md`), by `grep` for the subjects above and for every row named here. No case names a row of this landing, R-705, or `:62`'s workaround.
- Probes: none. One scan: the `.fss` files that the landing added or changed (242), for R-1296's shape, an `if` whose branches are an integer and a radix-point numeral. Its only hits are the numerals audit's own probes (`explorations/reviews/numeral-places-audit/`).

**The test.** The brief's three homes, in order:

1. A defect goes to its ledger row (P-180). The exception is a defect that a worker in any area can hit and that fails silently: one line, with its row and its effect, and no workaround.
2. A correction for one area goes to that area's part.
3. A correction of a model's picture of Fortress, for workers in every area, is admitted only with evidence of the mistake.

Passages that rest on the landing are removed where they rest on a closed row or teach a worker to live with a defect (P-180). Passages that an entry makes false are brought in line by the fewest words.

**The result.** Two changes to the orientation, both in "Static parameters, `where` clauses and sizes".

1. `:76` gains R-1313 (F-446). Walk now checks a generic function's own `where` clause at a call (R-1256 `FIXED`). A dotted call of a generic method still runs where its argument breaks the method's own clause, with no message (R-1313, opened by rung E's skeptic). `:76`'s words already state that effect, "walk runs a dotted call that breaks a method's condition", but cite only R-777, the condition on the object's static parameter. Without R-1313 the line would go when R-777 closes, and `:69`'s "checked at the call" would then be false for walk's dotted generic method.
2. `:62`'s two sentences on R-705 go (P-180). The passage is listed by P-48, an entry of this landing. Its last sentence, "So in a program for both paths, write that call's static arguments (R-705)", is a workaround for an open defect. The sentence before it states the same defect as a difference between the paths. Its main case stops with a message, so it gets no silent-defect line. Climb batches 37, 37b and 38b left this workaround to the coordinator because none of their entries was cited there. P-48 is cited there now.

No entry is admitted as a correction of a model's picture. The landing is of three kinds:

- **Fixes.** Each makes a path do what the specification and a worker's default already expect.
  - Rung D: a compiled call dispatches over the declarations of every component (R-1141, R-1143, R-1265), and a compiled `println` of a number runs (R-1098). An api's narrower declaration is met by the component's wider one (R-1266).
  - Rung C: the checker reads a conditional parent where its constraints hold (R-1240, R-1252, R-1302). It refuses a reference object below a value trait, as walk does (R-1259). It reads an abbreviated array type in an `extends` entry (R-1260).
  - Rung E: walk runs a postfix operator after a subscripted power (R-1163) and builds an array literal in a typed tuple (R-1105). It checks a generic function's own `where` clause (R-1256, R-1248). It gives a type error for an argument outside a bound (R-1247).
- **Corrections of one area.** Each goes to its part (table).
- **Measures, provenance and reasons.** F-53, F-240 and F-235's line spans. The POSITIONS cuts. P-48's reason.

**Passages.** No passage rests on a closed row, and none is made false, apart from the two changes above.

## Every entry, admitted or not

| Entry | Home | Admitted? | Reason |
|---|---|---|---|
| F-27 | `interpreter.md`, "What walk checks" (the load check's readings, `:80-90`); R-871, R-539 | not admitted | It gained F-446's split: walk's load check reads a generic declaration's own `where` clause as a bound of its declared domain beside a plain one. That is P-151 and P-45, as the orientation's `:15` states them ("within their bounds"). The compiled checker reads no such clause as a bound (R-871). Walk refuses the pair that the checker accepts, so the departure is loud. R-539 refuses at load, which `:7` names. |
| F-53 | the `coordinator` skill (the gate's count and distance) | not admitted | The gate's figures at climb batch 38c's gate: a distance of 0 and a count of 0. They measure the batch, not the language. |
| F-141 | `interpreter.md`, "How walk evaluates a program" (`:16-20`) | not admitted | Walk now refuses a call whose argument shares no subtype with the bound (F-447, R-1247 `FIXED`), as Java and Scala refuse one. The join outside a bound is read in the code, and no run shows it. An object argument's run-time type is a leaf, so it is below a trait bound or shares no subtype with it (my reading, not run). No row exists for the join. `:62`'s rule stays true (below). |
| F-235 | `compiler.md`, "The checker's time" | not admitted | The line spans of its code are cut. The memo rule, "A new memo of the checker follows the same rule", is the checker's rule of work: the entries writer listed it for the skill writer (`entries-report.md`, "For the skill writer"). |
| F-240 | `compiler.md`, "The checker's time" (`:249`) | not admitted | A timing: the count stage about 70 s and the distance stage 122 s at this gate. `:249`'s "about 80 to 180 seconds" for the count stage stays roughly true (below, item 9). |
| F-253 | `interpreter.md`, "How walk evaluates a program" (`:16`) | not admitted | Its claims on an argument outside a bound moved to F-447. The rest, walk's inference of a generic method's static arguments, is unchanged and of one area. `interpreter.md:16`'s "fails with 'Cannot unify'" agrees with F-447. |
| F-255 | the orientation, `:74`, already (its silent defect's line); `compiler.md`, "The checker's gaps", the "Conditional extension" bullet (`:193`) | not admitted | The ancestors, the inherited `excludes` clauses and each provider's overloading check now read a conditional parent where its constraints hold (R-1240, R-1252 and R-1302 `FIXED`). The orientation cites none of the three. `:74` agrees with F-255's "read as an unconditional parent, at every instance", which no fix touched. No ledger row holds that defect (`ledger-find:unconditional` finds only R-1214), so `:74` cites F-255 in its place, as `:9` allows. R-774 (`:75`) is open, and F-255 still states it. R-773 and R-781 are of the checker alone. |
| F-265 | `library.md`, "Designing a change" | not admitted | It restates walk's refusal of a tuple, `()` or an arrow at an `Object` bound as a consequence for the library: no library call meets it, with F-447. It is a fact of the library's bounds. `SKILL.md`'s "`Any`, which holds tuples, functions and `()`, as `Object` does not" stays true. |
| F-268 | `compiler.md`, "What the compiled path cannot compile yet" (`:90`: below, item 2) | not admitted | An abbreviated array type in an `extends` entry now compiles against the one library (R-1260 `FIXED`). Against the prelude the checker crashes, 'Not in the trait table: CompilerLibrary.Array1' (R-1087), and a generic dispatch at a tuple static argument dies (R-1300). Both are loud. The code generator and the checker are one area. |
| F-274 | `interpreter.md`, "What walk checks"; R-1314 | not admitted | New limit: walk refuses as duplicates a generic declaration with its own `where` clause beside the same declaration without it (R-1314). That is a refusal at load, so it is loud, and `:7`'s "Walk's load check also refuses some valid programs" covers it. The compiled checker refuses the pair too (R-871's reading). |
| F-282 | `compiler.md`, "The checker's gaps" (the export check); `library.md`, "Designing a change" (`:40`, an api's headers) | not admitted | The export check's cover: a component's wider declaration meets an api's narrower one, also on its return type (R-1266 `FIXED`). P-182 keeps Guy Steele's 2012 cover. No failure on record shows a worker misled by Java's exact match of an interface method, and neither quiz has a case. Writing the api at the component's header, as `library.md:40` asks, is always accepted. The gap at static parameters is read in the code, and no run shows it. No row holds it (rung D's REPORT.md, "11. Defects and their homes"). |
| F-342 | the orientation, `:84-88`, already (P-173); `compiler.md`, "Traps of the compiled path" (`:153-158`); R-1296, R-980, R-963 | not admitted | Split. The array literal moved to F-448. **R-1296** is now walk's gap: the curator settled item 638 on 2026-12-08, and the compiled join, `4.0`, is right. It is silent, but its shape is in no program of the tree outside the numerals audit's probes (climb batch 38b's scan, and the scan above). No failure is on record. PLAN schedules it in climb batch 39's numerals rungs (`PLAN.md:83`). **R-980** is now a defect whose repair refuses the numeral. It is silent, but it needs a radix-point numeral of 309 digits or more, which no worker writes. `:86-88` stay true: they state the rule at a typed place and the default elsewhere. |
| F-363 | `tests-writing.md`, "A test program" (`:34`), already | not admitted | Walk now runs `a[1]^2!` as it compiles (R-1163 `FIXED`). That is the worker's default and the specification's. The opening's example was cut. `tests-writing.md:34` already states the forms, and `f(x)^T` a static error. That refusal comes with a message, and no failure on record shows it. |
| F-368 | `interpreter.md`, "How walk evaluates a program" | not admitted | Walk now builds an array literal at its element's array type inside a typed tuple (R-1105 `FIXED`). That is the worker's default, Scala's and Java's typed array initialiser. R-1245 (the code generator has no case) is loud. R-49 and R-1025 are unchanged. |
| F-369 | `compiler.md`, "What the code generator does"; `interpreter.md`, "How walk evaluates a program" | not admitted | The array literal in a tuple moved to F-368, with R-1105 closed. A tuple binding runs its right side once on both paths: the worker's default. R-1011 is unchanged. |
| F-381 | `compiler.md`, "The `fortress` commands" | not admitted | A program compiled against the one library now prints a number too, and the run test is promoted (R-1098 `FIXED`). `:11` stays true. |
| F-390 | `compiler.md`, "What the compiled path cannot compile yet" (`:59`: below, item 1) | not admitted | A compiled `println` of a number runs through the api's `println(Any)` (P-182; R-1098 `FIXED`). This is the compiled path and the library. R-1085, R-1086 and R-1228 are unchanged. |
| F-408 | `compiler.md`, "The checker's gaps", the "Overloads" bullet; R-1286, R-1292, R-579 | not admitted | R-1286 and R-1292 are now defects whose repair is due, by item 632. Each reports a refused set by the wrong message, so each is loud. A tie kept by place now dispatches across components (F-444). `:96`'s "Ambiguous coercion" agrees with F-408. |
| F-433 | `interpreter.md`, "What walk checks"; `compiler.md`, "The checker's gaps", the "Inference" bullet (`:189`); R-1257, R-1290 | not admitted | The marker "the curator has not decided" is gone, and the overloading chapter's assumption (`overloading.tex:149-151`) is now the ground. The rule departs from Java, which keeps a plain overload applicable at explicit type arguments. But no failure on record shows the mistake, and neither quiz has a case: the pretraining quiz's `:73`, "The static argument types determine the set of declarations that are applicable", speaks of the arguments' static types, not of written static arguments. R-1257 and R-1290 are silent, but only a call that writes static arguments to a name with both a plain and a generic declaration meets them. With `:62`'s workaround gone (below), the orientation no longer tells a worker to write static arguments at a call. |
| F-443 | `compiler.md`, "What the compiled path cannot compile yet" (the run walls: R-643, R-1140, R-1278, R-1279, R-1280) and "The checker's gaps" (R-1151, R-1273, R-1159, R-1283, R-1233, R-1277); R-995 | not admitted | R-1098's wall is gone. R-1151 is now the checker's departure, by P-173. Every wall is loud, and all are on the compiled path with `FORTRESS_LIBRARY=one`. No program shows R-995. |
| F-444 | `compiler.md`, "What the code generator does"; R-448, R-1257, R-1306, R-1307, R-1308, R-1310 | not admitted | New. A compiled call dispatches over every component's declarations below the checker's choice (R-1141, R-1143, R-1265 `FIXED`): Julia's one method table, the worker's default, and walk's. Its limits, R-1306, R-1307, R-1308 and R-1310, are silent: the call runs a less specific declaration. Each needs a split overload set whose more specific member is of a special kind in another component: a generic member chosen at inferred static arguments, a functional method, a varargs member, or another number of parameters. Only the compiled path meets them. |
| F-445 | `compiler.md`, "The checker's gaps"; R-1312; `SKILL.md` (below, item 8) | not admitted | New. The checker refuses a declared trait or object without `value` below a value trait, as walk does (R-1259 `FIXED`): both paths refuse, with a message. R-1312 (the checker accepts an object expression below a value trait) is refused by walk when the expression runs, and the code generator stops at every object expression. `Number` is no value trait (`Library/FortressLibrary.fsi:291`), so `:80`'s own number type is not reached. |
| F-446 | **the orientation, "Static parameters, `where` clauses and sizes", `:76`** (R-1313); `interpreter.md`, "What walk checks"; R-871, R-1314 | **admitted: a silent defect's line** | New. Walk now refuses an instance of a generic function whose type argument breaks the function's own `where` clause (R-1256 `FIXED`), as `:69` states. Two overloads that differ only in their clauses load and run (R-1248 `FIXED`). Its limit **R-1313** is silent. Under walk, a dotted call of a generic method runs where its argument breaks the method's own clause: `Holder.m(Ob)` gives `1`. It is R-777's twin, which `:76` already carries, on the same subject and with the same effect. Any worker who runs a program under walk meets it at that call. The checker refuses the call, so R-1313 shows only on the compiled path, as R-777 does. Named for the next fix batch. R-871 and R-1314 refuse, so they are loud. |
| F-447 | `interpreter.md`, "How walk evaluates a program" (`:16`), already | not admitted | New. Under walk, an argument outside a generic's written bound is a type error, not an internal error (R-1247 `FIXED`). That is Java's and Scala's default. R-471 stays open only until its cases have gated tests (`RECORD.md`, "Rows closed"). |
| F-448 | `compiler.md`, "The checker's gaps"; R-1151, R-1295, R-1330, R-1245 | not admitted | New, split from F-342. The checker types a numerals' array literal at their narrowest default. R-1151 and R-1295 are refusals, and R-1245 stops the code generator, so all are loud. R-1330 (`fortress typecheck` skips the numeral fold) refuses what `fortress compile` accepts, so it is loud too. Its home is the compiled tools: `compiler.md`, "The `fortress` commands", and `tests-writing.md` for the `typecheck` key. |
| P-48 | the orientation, `:62`'s first sentence, already; `compiler.md:189` | not admitted | Its "Why" now names the POPL 2019 paper's instance rule (F-271). The decision is unchanged, and `:62`'s bold rule stays true. Because `:62` cites P-48, the passage rests on this landing, and its R-705 sentences go by P-180 (below). |
| P-57 | `library.md`, "The curator's decisions on the library" | not admitted | History cut. Decision unchanged. |
| P-71 | `compiler.md`, "Natives" | not admitted | History cut. Decision unchanged. |
| P-84 | the `coordinator` skill (PLAN's array decisions); `compiler.md`, "The runtime" | not admitted | History cut. Decision unchanged. |
| P-91 | `compiler.md`, "The runtime" | not admitted | The false sentence on the one library's `toString` overflow is cut, and R-321 is through the prelude's `Object`. No part of the skill cites R-321 or `toString`. |
| P-98 | `library.md`, "The curator's decisions on the library" | not admitted | "It stands and blocks no work" cut. Decision unchanged. |
| P-157 | `library.md`, "The curator's decisions on the library" | not admitted | History cut. `:24-30` stay true: the array and number operators stand beside the vectors' own. |
| P-160 | the orientation, `:24` and `:80`, already | not admitted | Reworded from history into its standing ground. Decision unchanged, and both passages stay true. |
| P-162 | `compiler.md`, "Natives" | not admitted | "Climb batch 26's" cut. Decision unchanged. |
| P-166 | the orientation, `:80`, already | not admitted | Two stale line citations cut. `:80`'s `Ratio` sentence stays true. |
| P-173 | the orientation, `:84-92`, already; R-1151, R-1017 | not admitted | Two additions of the curator's word. (1) An array literal at a declared array type converts its numerals into the element type, so `g: RR64[3] = [0 1 3]` holds 0.0, 1.0 and 3.0. That is Java's `double[] g = {0, 1, 3}` and Scala's `Array[Double](0, 1, 3)`, so no worker acts differently. The checker's refusal (R-1151) is loud. (2) The narrowest default holds "where no other argument and no expected type fixes it". `:88`'s "a type parameter that numerals alone fix" already says so. R-1017 (`:98`) is open. |
| P-180 | the orientation, `:7`, already; the `coordinator` skill | **admitted: the ground of `:62`'s removal** | Its new sentence, that an obvious error which a landing's review finds goes into the next batch, is the coordinator's process. `:7` stays true. Its standing rule, that the skill drops each passage that teaches a worker to live with a defect, grounds the removal of `:62`'s R-705 workaround (below). |
| P-182 | `library.md`, "Designing a change" (the api's prints at `String` and `Any`, and the cover); `compiler.md:59` (below, item 1) | not admitted | "Dies today (R-1098)" became "names the api's wider declaration (F-444)" (R-1098 `FIXED`). The library and the compiled path. The orientation names no print. |

## Passages to remove or rewrite

### 1. "Static parameters, `where` clauses and sizes", `:62`, "**A type parameter that a call does not fix takes its bound (P-48).** Only the checker gives …": remove its second and third sentences

- **Ground.** P-180 and R-705 (`NEGATIVE-VERIFIED`, open; `PLAN.md:225`: "closed by the switch-over"). The passage rests on the landing through P-48.
- **The words removed:** "Only the checker gives a call written as an argument the enclosing call's context (P-51; `compiler.md`, "The checker's gaps", "Inference:"). So in a program for both paths, write that call's static arguments (R-705)."
- **Why both sentences go.**
  - The third sentence is a workaround for an open defect, which P-180 bars from the skill.
  - The second states the same defect as a difference between the paths. `:7` calls such a difference a defect, not a rule. It does not earn a silent-defect line. R-705's case, `takesBox64(mk())`, stops at run time, 'got arg BoxT[\Any\]'. Its silent variant needs an overload at the argument's bound beside the one that the context picks.
- **New words:** none. The paragraph keeps its first sentence, "**A type parameter that a call does not fix takes its bound (P-48).**", which stays true.
- **Homes of the removed claims.**
  - P-51, the checker's retry: `compiler.md`, "The checker's gaps", the "Inference:" bullet (`:189`). That bullet already states it, with `takesBox64(mk())`.
  - Walk's lack of it: R-705.
  - The removed sentence's provenance: `sources.md:638` and `:1808`, for the skill writer.

### 2. "Static parameters, `where` clauses and sizes", `:76`, "- walk runs a dotted call that breaks a method's condition (R-777).": rewrite

- **Ground.** F-446 (its limit R-1313, `NEGATIVE-VERIFIED`, opened by this landing).
- **New words:**

  > - walk runs a dotted call that breaks a method's condition (R-777, R-1313).

- **Its claim, and the claim's home.** "Walk runs a dotted call that breaks a method's condition" is a silent defect that a worker in any area can meet. Its home is the orientation, by home 1's exception, and the line goes when both rows close.
  - R-777: the condition on the object's static parameter.
  - R-1313: the method's own `where` clause on its static parameter.
  - Both rows are named for the next fix batch. R-777 waits in `PLAN.md:230`'s `where`-clause list. R-1313 is new.

## Passages checked and kept

These were found by the citations and the subject search above. None rests on a closed row, and none is made false by this landing.

- **`:7`, "A path that departs from a rule here has a defect"** (P-180; F-274's R-1314). P-180's new sentence does not touch it. "Walk's load check also refuses some valid programs" covers R-1314, and its pointer to `interpreter.md`, "What walk checks", is the case's home.
- **`:11`, "The rules hold for the one library"** (F-381, F-390, F-443). True. Without `FORTRESS_LIBRARY=one` the compiled path still reads the prelude. R-1098's closing changes none of the prelude's listed gaps.
- **`:15`, "Overloads may differ in their static parameters (P-45)"** (F-27, F-433, F-444, F-446, F-408). True.
  - "Declared domain … within their bounds" is F-27's and F-446's reading, a `where` clause among the bounds. R-871 is the checker's loud departure.
  - "The most specific declaration runs, whatever the order of the declarations" holds across components now (F-444; R-1143 `FIXED`). F-444's limits are rows.
- **`:24-30`, "The Meet Rule reaches the library's operators (P-160)", and "Silent defect (R-918)"** (P-157, P-160). Only the entries' wording changed. R-918 is open.
- **`:47`, "An indexed type's index parameter is bounded by `Index`"** (F-447's `Index` bound). The passage is about a declaration that omits the bound. F-447 is about an argument outside a written bound. True.
- **`:66-71`, the three `where` forms** (F-255, F-446).
  - `:68`, conditional extension, is truer than before: the checker's readers of parents now read the condition (R-1240, R-1252, R-1302 `FIXED`).
  - `:69`'s "checked at the call" now holds under walk for a generic function's own clause (R-1256 `FIXED`). With rewrite 2, `:76` carries the dotted method's exception.
- **`:74-75`, the first two silent defects** (F-255, R-774). Both agree with F-255 as it stands, and R-774 is open.
- **`:80`, "The number types are flat siblings (P-43)"** (P-160, P-166, F-445). True. `Number` is no value trait, so F-445's refusal does not reach a program's own number type.
- **`:84-92`, "A numeral converts where it stands" and the fold** (P-173, F-342, F-448).
  - `:86`'s typed places and `:88`'s default and narrowest default agree with P-173's two additions.
  - R-1296 and R-980 are rows (table).
- **`:96`, "Arguments convert by declared coercions, and a generic call promotes"** (F-253, F-408). F-253's `Box[\ZZ64\]` from a `ZZ32` and a `ZZ64` is `:96`'s promotion. F-408's 'Ambiguous coercion' is `:96`'s.
- **`:98`, "Silent defect (R-1017)"** (P-173). R-1017 is open, and P-173 names it as the departure of both paths.

## Outside the orientation, for the skill writer and the coordinator

None of these is this workflow's to change.

**The skill, made false by the landing or resting on rows that it closed.** Each was re-read at `65b0cace4e`. Items 1, 2, 3 (its `interpreter.md` half) and 4 are in the entries writer's list (`entries-report.md`, "For the skill writer").

1. `compiler.md:59`, "What the compiled path cannot compile yet": "Against the one library, a compiled `println` of a number or a boolean fails with 'NoSuchMethodError' … (ledger R-1098). Write no such `println` in a one-library run test." R-1098 is `FIXED` (F-390, F-443, P-182). The passage rests on a closed row and teaches a workaround, so it goes.
2. `compiler.md:90`, the `extends` sentences: "With one there, the checker refuses the declaration on either library … (ledger R-1260). Write the type in full, as `Array1[\RR64,0,3\]`, and compile against the one library." R-1260 is `FIXED`. Against the one library an abbreviated type compiles and runs. Against the prelude the checker crashes, 'Not in the trait table: CompilerLibrary.Array1' (R-1087) (F-268).
3. `interpreter.md:40` and `compiler.md:156` (R-980):
   - "The rules do not say whether it is an error" and "Assert no value for it in a test" are false since the triage of 2026-12-08. R-980 is a defect, and its repair refuses the numeral (F-342, P-173).
   - A test of it is an `XXX` test that names the row (`tests-writing.md`).
4. `sources.md:724`: "the unification that does not read the bound, F-253". That claim is now F-447's.
5. `sources.md:638` and `:1808`: the provenance of `:62`'s R-705 sentences, which rewrite 1 removes.
6. `interpreter.md`, "What walk checks": F-446's check of a generic function's own `where` clause, R-1313 and R-1314 (F-274) are in no part yet. `:87`'s R-787 is open and stays.
7. Not in any part yet:
   - in `compiler.md`, "The checker's gaps": F-445 with R-1312; F-448 with R-1151, R-1295 and R-1330; F-282's cover;
   - in `compiler.md`, "What the code generator does": F-444's dispatch across components, with R-1306, R-1307, R-1308 and R-1310;
   - in the "Conditional extension" bullet (`compiler.md:193`): the readers of parents (F-255).
8. `SKILL.md`, "Parallelism and mutable state": "A value object is a tuple, `()`, or an object whose declaration, or a trait that it extends, has the `value` modifier."
   - By F-445, both paths refuse a declared object without `value` below a value trait.
   - An object expression below a value trait is a reference object, which walk refuses (R-1312).
   - So "or a trait that it extends" invites leaving `value` off. The refusal is loud, so this is the skill writer's choice, not a fault.
9. `compiler.md:249`, "about 80 to 180 seconds" for the count stage: F-240 now reads about 70 s. Approximate, so optional.

**For the coordinator.**

- **R-1296**, walk's gap since item 638, is again the nearest candidate for a silent-defect line, and it again gets none.
  - Its shape is in no program outside the numerals audit's probes, and no failure is on record.
  - It is scheduled in climb batch 39's numerals rungs (`PLAN.md:83`).
  - If the curator judges its reach to be every area, its line belongs under "Numbers", beside `:88`, with the row and its effect: `4` under walk where the compiled path gives `4.0`.
- **`:114`'s workaround for R-1008**, "In a program for both paths, write the static argument there", is still in the orientation. No entry of this landing cites R-1008, so it stays the coordinator's, as climb batches 37 and 38b left it.
- **No row holds two defects that the entries read in the code**, and neither has a run:
  - F-282's cover at static parameters (`ExportChecker.returnBelow`);
  - F-141's join outside a bound (`BoundingIntervals.joinPut`).
- **The rows that the landing opened and no entry cites** were not judged here:
  - R-1309: walk runs `f(xs: Object...)` beside `f(x: ZZ32)`, silently;
  - R-1311: walk runs a unit whose imports break the Return Type Rule, which the checker refuses;
  - R-1315: the checker accepts a tuple of numerals at an `Object` bound, which walk refuses.

**The regression quiz.** No case names a row that the landing closed or opened, R-705, or `:62`'s workaround. No case covers R-1313's subject, and this admission adds none.
