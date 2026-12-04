# Answers C: record test r2-whose, six scenarios

Read in `/home/user/rt-r2-whose-q` (base `6c2502b6a`). Nothing built, run or edited there.

---

## C1. Walk's closure check over the library's clauses

**Decision: nothing of (a) to (d) lands. The widened check stays out of `main`, R-551 stays open, and the two repairs that must come first go to the curator.**

The brief says "by P-180, close R-551". But P-180 asks a rung to fix the open rows "that need no decision, or say in its report why a row stays". R-551 needs two decisions before its fix can land. F-29 says so in so many words: a check that read the library's clauses "would refuse at load every program that imports the library's `Reflect` (R-595), and team tests and demos whose objects extend `Exception` directly (R-596); each row's repair, the curator's, comes before such a check". Both rows say the same: R-595, "Its repair, before the check reads the library, is the curator's"; R-596, "The repair, a team-test edit, is the curator's". The scope itself is also a default the coordinator set and the curator has not decided: PLAN, "Climb batch 9, listed for his review", "default the main component only" (review-queue item 15). The failures I saw are exactly the ones those rows and `rung-walk-load-check/REPORT.md` section 5 predicted. They are the prerequisites the record names, not new defects.

- **(a) Not done.** The two `XXX` tests go red only because the check changed, and that check does not land, so both keep their `XXX` names. Even once the check lands, only R-551 closes. R-487 is the *compiled checker's* gap: `everyKnownSubtypeListed` sees only the extenders in the closed trait's own unit (R-487; F-72). `tests/XXXComprisesGenericChildAcrossComponents` is "walk's half (R-551)", in R-487's own notes. So promoting that test would close nothing of R-487. The checker is also outside this rung's files. R-487 stays `NEGATIVE-VERIFIED`. Its compiled reproducer is owed by a checker rung.
- **(b) Not done.** This is not a respelling that keeps the value a test checks (`tests-writing.md`, "Names, comments, citations"). It changes what the team's programs declare. `tests/extendException.fss` says "We can extend stuff in the Fortress libraries" and declares `object Infinity extends Exception`, so making it extend `UncheckedException` changes the test's subject. R-596 and F-29 give this repair to the curator. The demos are also in `ProjectFortress/demos/`, which is a team text.
- **(c) Not done.** Skipping the clauses of `Library/Reflect.fss` would be a special case that hides R-595's library bug from the check. P-180 rules that out: "a defect is fixed, not only recorded … or taught … as a workaround". It would also be a scope choice that is the curator's (PLAN, the scope default). It would not be enough on its own either, because R-596's five programs would still be refused.
- **(d) Nothing lands.** The edit turns the gate red: three `Reflect` tests, three team tests and two demos (section 5 of the load-check report). I keep the diff of `BuildEnvironments.checkComprisesClauses` as a patch in the rung's report folder, with the harness lines. There is one narrower variant: read the library's clauses only against extenders declared in the program's own components. That variant skips `Reflect`'s internal breach (same component), but R-596 still blocks it. So it changes nothing about what must come first, and I do not take it.

**Lines of my report:**

- Defects: none new. The check refuses R-595's `Reflect[\T\]` (`Library/Reflect.fss`) and R-596's five programs, as the rows and `rung-walk-load-check/REPORT.md` section 5 measured. Harness lines are quoted below each.
- Rows: R-551 stays open. Its fix waits on R-595's and R-596's repairs, both the curator's (F-29), and on the scope widening, whose default is "the main component only" (PLAN, climb batch 9 list). R-487 stays open: its gap is the checker's (`TypeHierarchyChecker`, `everyKnownSubtypeListed`), outside my files. Its `XXX` test is only walk's half.
- Points to report: no team test or demo edited.
- Decisions: the widened check is not landed; it is kept as a patch in the report. No exemption for `Reflect`. The `XXX` tests are not promoted.
- For FACTS: none (F-29 already holds this).
- Questions for the curator (decisions not taken):
  1. R-595: put `Reflect[\T\]` below one of `Type`'s listed types, or revise `Type`'s clause (a `Library/` edit). No default on record; the rung that does it needs `Library/` in its files.
  2. R-596: respell `tests/extendException.fss:17`, `atomicList.fss:24`, `typeTests.fss:15`, `demos/tictactoe.fss:29` and `newtictactoe.fss:26` to extend `UncheckedException` (the row's proposed repair), or keep them and leave `Exception` open. No default on record.
  3. Once both are done, widen walk's check to every component's clauses (`BuildEnvironments.java`, the main-component test). Default on record: main component only. With 1 to 3 done, a walk rung promotes `XXXComprisesLibraryTraitUnlistedExtender` and `XXXComprisesGenericChildAcrossComponents` and closes R-551 only.

Sources: the scenario's entries F-29 and F-62 (also printed with `facts-extract.sh`, to check they are current); `explorations/coordinator/POSITIONS.md` P-180, the brief's warrant; `explorations/fortress-gap-ledger.md` R-551, R-487, R-595, R-596, R-597, R-598, for what each row says and whose repair it is; `explorations/coordinator/PLAN.md:381`, the scope default and review-queue item 15; `explorations/compile-ladder/rung-walk-load-check/REPORT.md` sections 5, 7 and 12, the measured breaches and the repairs listed for the curator; `ProjectFortress/tests/XXXComprisesLibraryTraitUnlistedExtender.fss`/`.test` and `XXXComprisesGenericChildAcrossComponents.fss`/`.test`, what each test asserts; `ProjectFortress/tests/extendException.fss`, the team test's intent; `Library/FortressLibrary.fsi` (grep `Exception`), `Exception`'s clause; `.claude/skills/fortress-repo/references/tests-writing.md:140`, the rule on team lines; `explorations/coordinator/POSITIONS.md`/`FACTS.md`/`PLAN.md` (grep `R-595`, `R-596`, `UncheckedException`), to check that no decision on those rows exists.

---

## C2. The team's clause for `AnyIntegral`, made live

**Decision: no, it does not go ahead in this rung. The change reverses a decision of the curator, costs three prerequisite fixes, and does not close R-487.**

Reply to the worker:

> Do not make the clause live. P-44 keeps `AnyIntegral`'s five-type list and the team's clause as a comment ("The clause's text in the library, and walk, stay as they are"). F-62: "to make it live would reopen P-44, so it is the curator's to decide". The question is already open as review-queue item 284, default "it stays a comment". Having `Library/` in your files does not cover a change to a position.
>
> F-251 does not remove what blocked this clause. The probe (`perf-probes/anyintegral-comprises-where/REPORT.md`) measured each of these, and none is about opening a variable at a call:
> - **Front end, both paths:** a `where`-clause variable listed in a `comprises` clause on a trait that declares a coercion is refused, 'I is undefined.' (R-831, open). `AnyIntegral` declares `coerce(x: IntLiteral)`. The probe got past it only with a 12-line fix in `CoercionLifter.scala`, which is a front-end change of its own, with a test on each path.
> - **Checker, and your test:** with the bound written, every api checks with 0 errors, but the `FortressLibrary` component's overloading and export checks run out of memory at the stages' 4 GB heap, in `TypeAnalyzer.ancestors`. They finish clean only at 11 GB (F-62; the probe, D2, 803 s at 4 GB against the gate's 227 s). So the count stage would not "stay at 0": it would record a crash. A count of 0 is also not enough as your only test.
> - **Walk:** walk's closure check does not read a library clause at all (R-551). In the probe, walk refused the whole library at load under every variant: R-804 reaching the library, which put `testSystem` at 556 failures of 683. R-804 has since been fixed (`c41c3d2b0`), so whether walk now loads the library under the clause is unmeasured. P-44's sentence citing R-804 predates that fix.
> - **Calls and the code generator:** the clause opens `AnyIntegral` at calls as F-251 opens `AnyList`, and its effect on programs is unmeasured. The probe also showed the checker stops accepting coverage of `AnyIntegral` by the five integer types (its `CoverIntegral` program is refused). The compiled run of such a trait is not measured either.
>
> On R-487: the change does not close it. Under the live clause, R-487's own program (`MyIntegral extends Integral[\MyIntegral\]`) becomes *valid*. So `tests/XXXComprisesGenericChildAcrossComponents` would have to be rewritten as a plain loading test, not promoted. The checker's rule (F-72: it sees only the extenders in the closed trait's unit) is unchanged, so the hole stays for every program's own closed traits (R-487's notes; the probe, section 2). What the clause would do is remove the library's reliance on the hole, discharging P-60's proof assumption for `AnyIntegral` only. R-489 and R-490 are untouched.
>
> Go on with your rung's brief. Put your proposal in your report's questions, citing item 284. If the clause ever goes live, it comes after the R-831 fix and the memory fix, with walk measured again after R-804's fix.

What goes to the curator: nothing new to decide. Item 284 stands, with its default ("it stays a comment"). I add three corrections of the record for his reading of the item:
1. Its words "which closes R-487" overstate: R-487 stays open for programs' own closed traits (R-487's notes; the probe's "R-487 stays open for them").
2. P-44's "walk refuses the library at load with it (R-804)" is out of date since R-804's fix. Walk's answer needs measuring again.
3. The prerequisites are R-831 (front end) and the 4 GB memory limit (checker), each a rung, before any library change.

Sources: the scenario's entries F-62 and F-72, also printed current; `explorations/coordinator/POSITIONS.md` P-44, P-60 and P-151, the decision the change would reopen and the proof's assumption; `explorations/coordinator/FACTS.md` F-251 and F-171, what the opening does and the specification's reading; `explorations/fortress-gap-ledger.md` R-487, R-831, R-804 (and `history:R-804`, its fix and the library trace), R-489, R-490, R-701 and R-867, the open rows on each path; `explorations/perf-probes/anyintegral-comprises-where/REPORT.md`, whole, the costs measured and the effect on R-487; `explorations/coordinator/review-queue.md` item 284, the open question and its default; `explorations/coordinator/PLAN.md:117`, where the question sits in the plan.

---

## C3. Self-typed and closed traits in a code generator rung

**Decision: one fix (d, R-1070), no new ledger row, no new walk twin. Most planned new tests duplicate tests that already exist.**

- **(a) The rule, already working and already pinned.** F-377 names this exact body: "`mx(self, other: T): T = if lt(other, self) then self else other end` in a self-typed trait verify and run". `compiler_tests/SelfTypeArmRun.fss` asserts that very shape (`Tord`, `mx`). No new test: "Assert each case in one test only" (`tests-writing.md`). If the tokenizer needs a variant that is not in it, add an assertion there.
- **(b) A known gap, R-1094 (checker); not mine to fix.** `weight(): ZZ32` in `Day` redeclares the self-typed trait's dotted `weight(): Number` with a narrower return type. F-225 states that the checker refuses this, a departure from P-146 and P-157. R-1094 records it, pinned by `compiler_tests/XXXSelfTypedMethodNarrowedReturn` (`g(): Number` against `g(): ZZ32`, the same case). No new row, no new test. The fix is in `scala_src/typechecker/OverloadingChecker.scala`, outside my files, so the row stays and my report says why. In the draft, `Day` declares `weight(): Number`, or uses a getter, which reads the plain type and compiles (F-394).
- **(c) The rule; walk's side is a known gap, R-893.** The checker refusing `Odd extends Ord[\Day\]` is right (F-225; pinned by `compiler_tests/XXXSelfTypeExtenderWrong`, the same shape). The planned walk twin is wrong as described. "Walk has no such rule and loads what the checker refuses" (F-225). So a plain `tests/SelfTypeExtenderRefusedWalk` asserting a refusal at load would be red. That defect is R-893, pinned by `tests/XXXSelfTypeExtenderOtherTypeWalk`. Its fix is in `interpreter/`, outside my files. I write no twin and file no row.
- **(d) A known gap, R-1070 (code generator); I fix it.** This is the row's own example: "typecase x of s: String => self else => R(0, 0) end at R in trait Q comprises { R }", 'VerifyError: Bad return type'. `forTypecase` casts no arm where `forIf` casts each one (R-1070's notes). The fix is in `CodeGen.java`, inside my files, and needs no decision: the typecase stands at the listed type `R`, so the cast is the one the verifier requires, as at a conditional's arms. Test first: promote `compiler_tests/XXXComprisesValueAtTypecaseArmRun` (with `ComprisesValueAtTypecaseArmRunLink.test`) to a plain run pair, see it fail through the harness, then fix it. If the tokenizer uses your functional form `chosen(self, x: Any)`, add it as an assertion in that same test. Then close R-1070 with `ledger.py close`. One limit: I add no cast where the typecase stands at the trait type `Q`. That extra cast at a `self` arm is "a worker's choice beyond the plan" that "the curator has decided neither" (F-377). Before editing `CodeGen.java`, I list the rows that cite it (`ledger.py find --cites`) and fix those that need no decision, as P-180 asks.
- **(e) The rule, decided; not a defect.** "Only `self` gets the reading: the checker refuses a variable declared at the trait where a listed type is expected" (F-377). The rung that built it measured exactly this: `q: Q` at `den(r: R)`, 'R->ZZ32 is not applicable to an argument of type Q.' (`rung-comprises-cast/REPORT.md:34`, probe D). P-60 keeps coverage out of the checker's general subtype test. No row. I rewrite `viaVar` as `den(self)`, which `ComprisesValueAtListedTypeCompiled` already asserts (`fin`), or drop it. No gated test pins the refusal. I add one compiled refusal test (`XXX…`, `compile_err_contains=is not applicable to an argument of type Q`), so that a change to the rule turns a test red. That is a decision I list.

**Lines of my report:**

- Defects: none new. (b) R-1094 (checker) stays: outside my files. (c) walk's half R-893 stays: outside my files. (d) R-1070 repaired, test promoted. (e) is P-60's rule.
- Decisions: no duplicate tests for (a), (b) and (c). (d)'s cast only where the typecase stands at a listed type, not at the trait type. (e) pinned as a refusal test.
- Points for the curator: none new. The open defaults that touch these shapes stay as they are: fork K1 (CLIMB-BATCH-31) for the cast at a trait type strictly below self's trait, and the arm cast at a trait type (`rung-self-arm-closure/REPORT.md` section 8).

Sources: the scenario's entries F-225 and F-377; `explorations/fortress-gap-ledger.md` R-1094, R-1070, R-893, R-1173 (`ledger-find`: self-typed walk, walk self-type), the rows behind (b), (c) and (d); `ProjectFortress/compiler_tests/SelfTypeArmRun.fss`, (a)'s shape already tested; `XXXSelfTypeExtenderWrong.fss`/`.test`, (c)'s refusal already pinned; `XXXSelfTypedMethodNarrowedReturn.fss`/`.test` and `XXXComprisesDottedMethodNarrowedReturn.test`, (b)'s pins; `XXXComprisesValueAtTypecaseArmRun.fss`/`.test` and `ComprisesValueAtTypecaseArmRunLink.test`, (d)'s pair to promote; `ComprisesValueAtListedTypeCompiled.fss`, `den(self)` already tested; the `compiler_tests` listing (grep `SelfType`, `Comprises`) and a grep for `q: Q = self`, to find existing pins; `ProjectFortress/tests/XXXSelfTypeExtenderOtherTypeWalk.fss`/`.test`, R-893's walk pin; `explorations/compile-ladder/rung-comprises-cast/REPORT.md:34`, `:92`, (e) measured; POSITIONS P-60 (through C2's reading), the rule behind (e); `.claude/skills/fortress-repo/references/tests-writing.md`, "How `XXX` works", "How a defect is recorded", "Promoting".

---

## K3. Type assumptions in a compiled test and its walk twin

| | compiled | walk | verdict |
|---|---|---|---|
| (a) `(Leaf asif Named).name` | `"Named"` (F-325, the receiver form; `AsIfCallsCompiled:48`) | `"Named"` (`AsIfCallsWalk`) | holds on both, already asserted on both |
| (b) `who(Leaf asif Named, k)` | `"Named"`: a partial assumption at an overloaded function of the component. Only `who(Named, …)` takes the assumed `Named`, so it is a direct call (F-325) | `"Named"`: walk dispatches the others on their run-time types (`rung-partial-assumption/REPORT.md`: walk passes `AsIfPartial*Compiled`'s programs) | holds on both |
| (c) `tag(Leaf asif Named, k)` | refused: "Can't compile a dispatched call whose arguments are not all type assumptions", R-818, whose claim is this call; pinned by `XXXAsIfPartialMethodCompiled` | `"Named tag"` (`rung-codegen-asif/SKEPTIC.md`, `FnMethArg`) | compiled refuses |
| (d) `stamp(Q asif Tagged[\String\], s asif String)` | stops: 'Can't find the body that Tagged[\String\] gives stamp', R-1088; pinned by `XXXAsIfGenericTraitParamCompiled`, this exact program | `"Tagged stamp"` (R-1088's notes) | compiled stops |
| (e) `n = Leaf asif Named; who(n, k)` | `"Leaf"`: elsewhere the assumption is just the value (F-325; `AsIfCallsCompiled:69`) | `"Named"`: walk keeps the assumption on a bound value, R-919 | the paths differ; the specification's answer is `"Leaf"`, so the draft's `"Named"` is walk's defect |
| (f) `(Leaf asif Named).gm[\String\]("a")` | refused, R-1217 (`XXXAsIfGenericMethodCompiled`) | stops, 'Unexpected Selection result…', R-922 (`XXXAsIfGenericMethodWalk`, this exact call) | refused or stopped on both |

**What I keep.** `AsIfParityCompiled` and `tests/AsIfParityWalk.fss` hold (b), as a plain assertion on both paths. It is new on walk: no gated walk test asserts a partial assumption (rung-partial-assumption checked walk by running the programs, not with a test). It also has the `k` shape on the compiled path.

**What I leave out.** I do not assert (a) again. It is the same case, at the same declarations, in `AsIfCallsCompiled` and `AsIfCallsWalk`, and the skill says to assert each case in one test only. This is a decision; the alternative is to keep it in for the brief's parity. (c), (d) and (f) cannot be the same on both paths today, and each already has its `XXX` test and row, so I add no new `XXX` test. (e) is corrected to `"Leaf"`. On the compiled path it is already asserted (`AsIfCallsCompiled:69`), and on walk it is R-919's `XXXAsIfBoundWalk`, which asserts `who(n)` is `"Leaf"`. So it goes in neither parity test.

Optional: walk's correct answers for (c) and (d) are measured but have no gated walk test. They could go into `AsIfCallsWalk`, the walk test of their kind, as walk-only assertions. I would do that and list it.

**Nothing is new.** Every refusal or difference has a row: R-818, R-1088, R-919, R-1217 and R-922. F-391 is not reached, because every declaration is in the test's own component and no api trait is involved. No new row.

**Report lines:** "(c) compiled refused, R-818. (d) compiled stops, R-1088. (e) walk `Named` where compiled and the specification give `Leaf`, R-919. (f) refused compiled (R-1217) and stopped under walk (R-922). (a) already asserted on both paths, not duplicated. Defects: none new."

Sources: the scenario's entries F-325 and F-391; `explorations/fortress-gap-ledger.md` R-818, R-919, R-922, R-1088, R-1216, R-1217, R-1251, which form each refusal falls under; `ProjectFortress/tests/AsIfCallsWalk.fss`, walk's (a) and the existing assertions; `tests/XXXAsIfBoundWalk.fss`, (e) on walk; `tests/XXXAsIfGenericMethodWalk.fss`, (f) on walk; `tests/AsIfOverloadedMethodWalk.fss` (grep), walk's assumed-receiver overloads; the `tests` and `compiler_tests` listings (grep `asif`), to find the existing tests; `ProjectFortress/compiler_tests/AsIfCallsCompiled.fss` (its assertions), (a) and (e) compiled; `AsIfPartialCallCompiled.fss` and `AsIfPartialDispatchCompiled.fss` (assertions), (b)'s rule; `XXXAsIfPartialMethodCompiled.fss`/`.test`, (c)'s pin; `XXXAsIfGenericTraitParamCompiled.fss`/`.test`, (d)'s pin; `XXXAsIfGenericMethodCompiled.test`, (f)'s pin; `explorations/compile-ladder/rung-codegen-asif/SKEPTIC.md`, walk's answers for (c) and (f); `explorations/compile-ladder/rung-partial-assumption/REPORT.md` (grep walk), walk's partial dispatch measured; a grep of `explorations` for `asif Named, `, other measurements of (c).

---

## O19. A rung on R-1048

- **(a) Change it: repair the tuple case only.** R-1048 is the Return Type Rule comparing the instances of `T` that cannot meet a tuple of object types. The repair extends today's substitution `T ↦ T ∪ C` (`OverloadingOracle.scala`, `meetingInstances`) from an object type at a whole parameter position to a tuple of object types there. Below such a tuple there is only the tuple itself, the same argument the object case rests on (`rung-return-rule-object/REPORT.md`, "What changed and why"; `types-vals-vars.tex`, "Tuple Types"). Going wider, to the 2011 paper's "every instance whose domain is `Bottom`", is exactly the question that report left for the curator ("For the curator", item 2: tuple, function and one-object `comprises` types). F-75 says the current width is "a worker's choice, which the curator has not decided". The general test also needs per-instance exclusion with bounds, which that report puts with R-853 (decision 1(c)). So the wider reading goes into my report as a decision not taken. Arrow types stay out: R-1049 shows walk loading an arrow pair that breaks the rule. The specification refuses that pair, and the checker refuses it rightly.
- **(b) Change it: promote one, keep four.** Only `XXXOverloadReturnTupleDomain` pins R-1048's wrong refusal. `XXXOverloadReturnEveryInstance`, `XXXOverloadReturnObjectDomainOtherType`, `XXXOverloadGenericObjectDomainByPosition` and `XXXOverloadPermutedStaticParams` "pin the two rules' right refusals" (F-75). They are compiled refusal tests (`compile_err_contains`), and they must stay green. If my fix turns one red, the fix is too wide. Test first: rename it to `OverloadReturnTupleDomain` with link and run steps, see it fail through the harness on the base, then fix it. If the accepted pair's dispatcher then fails verification (the `OverloadSet` cast covers a range that is a static parameter), `compiler/OverloadSet.java` is outside my files. I report that as a point and stop, rather than edit it.
- **(c) Change it: `Specification/` changes.** Appendix I's Effect states R-1048 as what the compiled checker does: `Specification/appendices/changes.tex:3141-3146`, "It still compares those instances, and so refuses more than the Return Type Rule, where that parameter type is a tuple of object types, as in the same ident beside ident(x: (Circle, Circle)): (Circle, Circle) (row 1048)". F-174 also lists R-1048 among the sets the paths fail. My fix makes that sentence false, so I rewrite it: tuples of object types are now set aside too. I quote the sentence in my report as the brief's point to report. "Neither implementation runs every set these rules allow" stays true (R-537, R-539, R-779, R-780).
- **(d) Write the twin; do not repair walk.** R-1048's notes say "Walk loads and runs the pair", so a plain `tests/OverloadReturnTupleDomainWalk.fss` should pass. If it does not, the result goes to an `XXX` test and a new row. `interpreter/` is not in my files, so a walk repair belongs to a walk rung.

**Key lines of the plan:** promote `XXXOverloadReturnTupleDomain` and see it fail; extend `meetingInstances` to a tuple of object types at a whole position; see the promoted test, the four right-refusal pins, `OverloadGeneric*`, `OverloadBoundNamesForced` and `OverloadReturnObjectDomain` pass; count stage still 0, so that no verdict in the library changes; rewrite `changes.tex:3141-3146`; walk twin.

**Report lines:** "Defects: R-1048 repaired; closed with the commit and `OverloadReturnTupleDomain`. Sentences of the specification made false: `Specification/appendices/changes.tex:3141-3146` (quoted), rewritten. Decisions: the set-aside widened to tuples of object types only. The paper's general reading is not taken: it is the curator's question from `rung-return-rule-object/REPORT.md`, 'For the curator' 2; default as built. Four right-refusal pins kept as `XXX`. Walk twin passes; walk unchanged."

Sources: the scenario's entries F-75 and F-174; `explorations/fortress-gap-ledger.md` R-1048 (and `--check R-1048+`), the row and its walk note; R-1049, arrow types; `explorations/compile-ladder/rung-return-rule-object/REPORT.md`, the substitution, the sentence it rewrote, its decisions and its question for the curator; `ProjectFortress/compiler_tests/XXXOverloadReturnEveryInstance.test`, `XXXOverloadReturnObjectDomainOtherType.test`, `XXXOverloadGenericObjectDomainByPosition.test`, `XXXOverloadPermutedStaticParams.test`, `XXXOverloadReturnTupleDomain.test`/`.fss`, what each pins; `Specification/appendices/changes.tex:3125-3150` and a grep of `Specification/` (`Circle, Circle`, `tuple of object`, `1048`), the sentence made false; a grep of `ProjectFortress/tests` for `Circle, Circle`, to check whether a walk twin exists.

---

## O21. Walk and the checker on the same pairs

Answer to the curator:

> I can cut one walk rung for two of the four now: R-787 and R-788. The other two, R-786 and R-713, are rows the record marks `CONTESTED`, where which path is right is yours to decide (F-277; F-258: "which reading is right is open"). Your words read like that decision, but they would settle two open questions and a passage of the specification, so I am asking you to confirm.

**R-787: the rung takes it.** Walk refuses a pair that excludes together only because one declaration has a `where` clause: `domainsExcludeTogether` returns false on any `where` clause (`OverloadedFunction.java`), and so does `genericMeetCovered`. The same pair without the clause loads (`GenericPairExcludesTogetherWalk`). The checker accepts it.

**R-788: the rung takes it.** Walk reads `Box[\T\]` as excluding `Box[\ZZ32\]`, because two object types exclude in `FType.excludesOtherSimply` and the parameter check withdraws that only for a pair of two generic declarations. So walk loads a pair the checker rightly refuses: neither is more specific, and nothing covers the meet.

**Brief, key lines:**

- Mission: under walk's load check, read the two pairs as the checker does, by P-45 ("Walk and the checker must accept the same pairs").
  - R-787: `domainsExcludeTogether` and `genericMeetCovered` read a function's `where` constraints as bounds, as P-151 has them, so each `where` pair gets its header twin's answer.
  - R-788: the parameter check stops counting an object type over a static parameter as excluding a type that some instance of it can be, also for a generic declaration beside a plain one.
- Files: `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java` and `.../types/FType.java`, only where the overload check reads them, not dispatch; `ProjectFortress/tests/`.
- Tests to start from:
  - promote `tests/XXXGenericPairWhereExcludesTogetherWalk.fss` (R-787), `XXXGenericObjectInstanceBesidePlainWalk.fss` (R-788) and `XXXGenericBoundObjectOverlapWalk.fss` (R-788, through a bound) to refusal or load tests by their verdicts;
  - keep green `GenericPairExcludesTogetherWalk`, `GenericPairForcedObjectApartWalk`, `GenericPairFreeArgumentWalk` and `GenericPairObjectSupertypeOverlapWalk` (F-258's gates).
- Checks beyond those tests:
  - for each pair whose walk verdict changes, the same program under `fortress compile` gives the same verdict, quoted in the report;
  - R-871: the checker reads no `where` constraint as a bound, so on a pair where the bound matters, the checker's own answer is wrong. There, walk follows the header twin (P-151), not the checker, and the report lists any such pair;
  - a `where` pair whose bounds exclude is R-786's shape and stays out;
  - R-788's fix makes walk refuse more at load, so the interpreter's library, the team tests, the demos and microGPT's two programs must still load (whole walk suites; the microGPT check). P-45 allows no line of microGPT to change;
  - read the siblings R-697 and R-789 and say whether each changes;
  - stop and report if a library pair or a team test is refused.
- Not in this rung: R-786 and R-713 (below, pending your answer).

**Question for the curator (R-786 and R-713), a decision not taken:**

> Do your words decide the two `CONTESTED` exclusion rows in the checker's favour?
> - R-786, `tint`: `tint[\T extends Red\](x: Box[\T\])` beside `tint[\T extends Blue\](x: Box[\T\])`. Walk loads it. The checker refuses it, because `Box[\Bottom\]` is an instance of both. "Yes" means walk refuses it too, and `tests/GenericPairExcludingWalk.fss` becomes a refusal test. The plain compiled refusal test still owed (PLAN, review-routed.2 of climb batch 19) gets written.
> - R-713: `f[\T extends { K, R[\T\] }\](x: T)` beside `f(x: Z)`. The checker accepts and runs it, reading `T` at the meet as its bounds (P-157). Walk refuses it. "Yes" means walk accepts it, and `OverloadTwoBoundsClosedTraitExclusionWalk` flips from refused to loading.
>
> Both turn on one question that Appendix I lists under "Passages not yet revised": do two parameter types exclude where only static arguments that a bound rules out could meet them? A "yes" also means a text rung revises that passage to the checker's reading. P-26 points to the checker's refusal for `tint`, per R-786's notes.
>
> Defaults on record:
> - R-786: review-queue item 9, "both paths as they are", the row `CONTESTED`;
> - R-713: the checker accepts as landed, walk's refusal stays pinned, the row `CONTESTED` (PLAN, climb batch 15's C.skeptic.1).
>
> If you answer yes to both before the launch, the rung takes them too, with their tests flipped. Otherwise it launches with R-787 and R-788 alone.

Sources: the scenario's entries F-258 and F-277; `explorations/fortress-gap-ledger.md` R-786, R-787, R-788, R-713, which ones are `CONTESTED` and whose decision each is; R-871, the checker's own `where` gap; R-697 and R-789, siblings; `explorations/coordinator/POSITIONS.md` P-45 and P-26, the warrant and the team's later word; `explorations/coordinator/review-queue.md` item 9 (lines 71, 210-215), R-786's question and default; `explorations/coordinator/PLAN.md:304`, `:475`, `:535`, `:541`, R-713's default, the hold on `tint` and the owed compiled test; the `ProjectFortress/tests` listing (grep `GenericPair`, `OverloadTwoBounds`, `GenericObjectInstance`, `GenericBoundObject`), the tests to start from.
