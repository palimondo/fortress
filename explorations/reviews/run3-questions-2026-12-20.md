<!-- Climb batch 42c's three questions "for his review", settled by research under the curator's rule of 10:0x UTC on 2026-12-20, for the coordinator's Fable read: (a) rung D3's reading of the rule for an `opr`-parameter method, at each instance that fixes the operator and by the letter elsewhere, stands as landed and replaces review-queue item 698's default (R-1502); (b) the library's `Map` is repaired, its two-argument `member` removed and its callers respelled through `Maybe.getDefault`, and walk then reads dotted methods of two lengths at every object and instance, a change from the landed default (R-1577, R-1578); (c) a dotted and a functional method of one name in one body is refused on both paths, as the specification's letter has said since 1.0, with the team's `XXX9c` pinned list gaining two lines, a change from the landed default (R-1516). Written 2026-12-20 by an Opus worker from `main` at `369be63bc0`, whose code is run 3's landing `8d7128af67`; read from the tree, its git history and the record, with probes run in a scratch worktree seeded from `/home/user/fortress-base42d` and, for the old code, `tools/old-fortress.sh` over `/home/user/fortress-base42c`; no file of the original tree edited. -->

# Climb batch 42c's three questions, settled by research

## Summary

- **(a) Rung D3's reach of the rule for an `opr`-parameter method (review-queue item 698; R-1502). The landed default stands: D3's reading.** An operator method named by an `opr` parameter is checked at each instance of its type that its unit makes, at the operator that the instance passes; over the type's parameters at every operator of the unit only where no instance fixes the operator. Item 698's default, the letter, is replaced by it.
  - Strongest source: the specification's own note on the rule, "This restriction will be relaxed." (`Specification/basic/overloading.tex:98`), written after the 1.0 release and kept by the team's 2012 restart (`Documentation/Specification/Prose/Language/overloading.tick:111`). The text marks its own letter as unfinished, and P-26 lets the implementers' later word outweigh unfinished text.
  - The landed reading is the letter wherever the unit cannot see every instance that can pass an operator. An api has no instances, so an exported type is held to the letter at every operator that its api declares. The probe `OprA` shows it (section 5). The reading departs from the letter only where every instance is in view. There the letter refuses programs whose every overload set is valid, such as the team's `other_compiler_tests/OprPa3.fss` (David Chase, 2012).
  - Work left: walk's half (draft row A) and the text in the revision form. Three defects met on the way go to the checker's line and walk's line (drafts B to D).
- **(b) Rung W3 and the library's `Map` (R-1577, R-1578). A change from the landed default: repair `Map`, then land the wider reading.** `Map`'s two-argument `member(x: Key, v: Val)` is removed from its api. Each of its 26 call sites is respelled `m.member(k).getDefault(v)`, through the library's own `Maybe.getDefault`. Walk then reads two dotted methods of different lengths at every object and instance, W3's first form `b21c822cc6`.
  - Strongest source: the Subtype and Return Type Rules read over every instance of a generic declaration (`Specification/advanced/overloading.tex`, "Declarations with Static Parameters"), and P-26: "The one library follows it too, in place of the team's earlier code, such as the interpreter's library."
  - The pair is not only invalid on paper. At the instance `Map[\Any, ZZ32\]` that the library itself makes (`Library/QuickCheck.fss:1069`), walk runs the two-argument `member` for a one-argument call whose argument is a pair. It answers `7`, a `ZZ32`, where the call's declaration answers a `Maybe[\ZZ32\]` (probe `MapPairKey`, section 5). The compiled checker refuses `Map`'s api on the landed tree, so under the landed default no compiled program can import `Map` once the compiled path reads the one library.
- **(c) Rung G2's one-body pair (R-1516; the team's `XXX9c`). A change from the landed default: the specification's letter.** A trait, object or object expression that declares a dotted and a functional method of one name in its own body is refused on both paths. So is a field that declares an accessor beside a functional method of its name. G2's check reverts to its wider form, the condition of `3f7d8ea903`. The team's `compiler_tests/XXX9c.test` gains the two refusals at `Compiled9.c.fss:77:8` and counts 38 errors. Its program is unchanged.
  - Strongest source: "a trait or object declaration or object expression must not have a functional method declaration and a dotted method declaration with the same name, either directly or by inheritance". The sentence is in the 1.0 release of March 2008 (§15.1, p. 94), in the Working Draft (`Specification-1.0-frozen/basic/overloading.tex:72-75`), in the revised text (`Specification/advanced/overloading.tex:51-54`) and in the 2012 restart (`overloading.tick:85-88`).
  - `XXX9c` is Sukyoung Ryu's name-binding test of 2009 (`4f1804614d`, "[disambiguator] Fixed ExprDisambiguator and added more tests"). Its table records which declarations collide as "already declared" in a namespace. The team's later texts restate the rule after it. Neither of the team's implementations ever checked the rule. Nothing in either library meets it.

## 1. How this was settled

The brief gave the order of weight: the specification and its Working Draft; the 2012 restart; the type papers; the team's code and git history; and the curator's decisions in POSITIONS. A team test is not by itself the team's word: its history is dug.

I read the following:
- the three rungs' files: `explorations/compile-ladder/rung-checker-operator-parameter-refusals/REPORT.md` and `SKEPTIC.md`; `explorations/compile-ladder/rung-walk-load-check-second/REPORT.md`, `SKEPTIC.md` and `JUDGE.md`; `explorations/compile-ladder/rung-checker-names-dotted-functional/REPORT.md` and `SKEPTIC.md`;
- the batch record `explorations/compile-ladder/climb-batch-42c/RECORD.md` and the post-batch review `explorations/reviews/batch-42c-review.md`, "For the curator";
- `PLAN.md:459-461` and review-queue item 698 (`explorations/coordinator/review-queue.md:192-197`);
- D3's section of `explorations/coordinator/CLIMB-BATCH-42.md` (`:1991-2030`) and fork X29 (`:1186`);
- the sources check `explorations/reviews/operator-diamond-local-function-2026-12-18.md`;
- R-1502, R-1516, R-1517 (history), R-1519, R-1520, R-1577, R-1578, R-407 and R-1096; F-573, F-576 and F-580; P-7, P-8, P-26, P-37, P-79, P-96, P-97, P-160, P-180, P-188, P-189 and P-198;
- the coordinator skill's three principles (`.claude/skills/coordinator/SKILL.md:101-103`): the team's later word, the library as the team wrote it, and the peers where the team's words conflict.

The clone is not shallow. The conversion cut parent links, so each team attribution below comes from one of three sources: `git log a874948ac --full-history -S'<text>'`; a walk of `--full-history` commits that marks where a file is ADDED against its first parent; or the commit's own stat. The 1.0 release was read from `git show fca14203bf:Specification/fortress.1.0.pdf`, through `pdftotext -layout`.

**Probes.** The scratch worktree `/home/user/fortress-rq3probe` is detached at `8d7128af67`, seeded by `explorations/coordinator/tools/seed-worktree.sh /home/user/fortress-base42d /home/user/fortress-rq3probe - 8d7128af67` ('seeded from /home/user/fortress-base42d (8d7128af67) in 6 s'). Each run used the skill's setup: JDK 25, `FORTRESS_THREADS=1`, the prelude unless `FORTRESS_LIBRARY=one` is named. Walk ran with the seeded (filled) cache unless "empty cache" is named. The empty cache was `FORTRESS_CACHES` set to a new folder. The old code is `old-fortress.sh /home/user/fortress-base42c <private caches>` (the base before run 3, `47ec9dd496`). Nothing was built, and nothing was written in either base. The programs and their outputs are in section 5. I did not commit the scratch worktree.

## 2. Question (a): the reach of the rule for an `opr`-parameter method (item 698, R-1502)

### 2.1 The question and its ways

The rule: "An operator method declaration whose name is one of the operator parameters of its enclosing trait or object may be overloaded with other operator declarations in the same component; the operator parameter may be instantiated with any operator in the same component. Therefore, such an operator method declaration must satisfy the overloading rules ... with every operator declaration in the same component" (`Specification/basic/trait-parameters.tex:278-284`; again at `Specification/basic/overloading.tex:89-96`, followed by `\note{This restriction will be relaxed.}` at `:98`).

- **(a) The letter, item 698's default.** The method is read over its type's static parameters at every operator declaration of the component, whatever the instances pass.
- **(b) D3's reading, landed** (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala:795-852`, `checkOprParameterMethods`). The method is read at each instance that its unit makes, at the operator that the instance passes, with the instance's static arguments in place. It is read over the type's parameters at every operator of the unit only in two cases: where the unit makes no instance, or where an instance passes an `opr` parameter of a declaration around it. In both readings the method's own type's operators are left out, since the two restrictions on instances judge those (`providedBy`, `:779-783`).
- **(b′) A check at instances only.** A type with no instance in view is never checked. No text and no implementation takes this way. It is listed because it is what (b) would be without its fallback.

D3's section of the batch plan wrote (b) as its step 3, "as the specification's paragraph reads" (`CLIMB-BATCH-42.md:2000`). Fork X29 (`:1186`) also lands the narrower reading where a widened refusal meets a team test. Item 698's default (a) came from the sources check of 18 December (`operator-diamond-local-function-2026-12-18.md`, "An adjacent point the sources leave open"). So two defaults of the record met at D3. The post-batch review notes that the amendment did not say which wins (`batch-42c-review.md:25`).

### 2.2 What each way does in the tree

From the probes of section 5 and D3's own runs (`rung-checker-operator-parameter-refusals/REPORT.md`, sections 11 and 15; `SKEPTIC.md`, "Programs"):

| program | what it holds | (a) the letter | (b) landed: checker at `8d7128af67` | walk at `8d7128af67` |
|---|---|---|---|---|
| `OprPa3` (team, 2012) | `Compareish[\T, opr <=, opr >\] comprises T`; `object Foo extends Compareish[\Foo, BELOWEQ, ABOVE\]`; top-level `ABOVE(x: String, y: String)` | refused, 'Invalid overloading of ABOVE in component OprPa3' (D3's scratch build of the letter) | accepted, `typecheck` rc 0 | stack overflow in `FType.excludesOther` (R-407, its `comprises T`) |
| `P2Call` | `Bar extends Baz[\ODOT\]`; top-level `OTIMES(a: Any, b: ZZ32): String`; `x OTIMES 3` | refused at `OTIMES` (D3's P2, section 11) | accepted, rc 0 | prints `t`, filled and empty cache |
| `P2NoInstCall` | `Baz` with no instance, the same `OTIMES` and call | refused | refused, 'For OTIMES, the return type of (Baz[\OTIMES\], ZZ32)->ZZ32 ... should be a subtype of ... (Any, ZZ32)->String' | filled cache: prints `t`; empty cache: refused against the library's juxtaposition (R-1520) |
| `OprAOnly` | `Bar extends Baz[\ODOT\]`, `Qux extends Baz[\OTIMES\]`, the same `OTIMES` | refused | refused at `OTIMES` | refused at the call, 'fails the Return Type Rule' |
| `OprA` / `OprB` | api `OprA` exports `Baz` and `OTIMES(a: Any, b: ZZ32): String`; its component makes `Bar extends Baz[\ODOT\]`; `OprB` imports it and makes `Qux extends Baz[\OTIMES\]` | refused | refused at the api, `OprA.fsi:3:3`, 'For OTIMES, ...', for `OprA.fss` and for `OprB.fss` | `OprB` stops, 'Failed to find overload member OP' (draft D) |
| `O1` (`OprOwnOperator.fss`) | `Bar extends Baz[\BOXTIMES\]` beside `BOXTIMES(a: Any, b: ZZ32): String` | refused | refused (`tests/OprParamOverloadRefused`) | refused (the dispatch suite's run, `dispatch-edge-suite-2026-12-17.md:214`) |

So (a) and (b) differ in the tree on one kind of program: a type whose every instance is in view and fixes its operator, beside another operator of the unit that no instance passes (`OprPa3`, `P2Call`). The probe `OprA` shows that an exported type gets no exemption. Its api is a unit with no instance, so D3's fallback reads the method there at every operator that the api declares, which is the letter for every operator another component can see. An instance made elsewhere at that component's own operator is outside both readings, since the letter names "the same component". That instance is judged where it is made, by "The set of all declarations that are declared or imported ... by a component must satisfy the overloading rules" (`Specification/basic/components/source-code.tex:257-259`). F-573 records that the checker does not read imports there.

Walk follows neither reading. It loads `P2Call`, which the letter refuses, and loads `P2NoInstCall` with a filled cache, which both readings refuse. With an empty cache it refuses `P2NoInstCall` for the wrong reason (R-1520). Item 698's sentence "which walk makes today" is not borne out by these runs. Walk does refuse O1, at the instance's own operator, which both readings refuse.

### 2.3 The team's word, by weight

1. **The specification.** The 1.0 release (31 March 2008) has the rule word for word: §12.4, p. 68, and §15.1, p. 94. The Working Draft has it too (`Specification-1.0-frozen/basic/trait-parameters.tex`, "Operator Parameters"; `basic/overloading.tex:89-98`), and so does the revised text (above). The worked example checks `IdentityOp`'s `⊙` "with IDENTITY and with +", two top-level operators of the component (`trait-parameters.tex:285-296`). No instance of `IdentityOp` is shown in that component: the example's `MyIdentity` is marked "BROKEN" (`Specification/basic/examples/StatParam.Opr.MyIdentity.tex`). So the example fits both readings, since (b) reads a type with no instance in view at every operator. The note "This restriction will be relaxed." is later than 1.0 and earlier than 6 November 2009, when the specification's sources entered the repository (the sources check, "The 1.0 specification"). The text thus marks its own letter as a restriction to be relaxed. The relaxation can only narrow what is refused. The specification's own library breaks the letter: `PartialOrderBasedOnLE` declares `opr CMP(self, other: T)` beside `opr =(self, other: T)` in one trait (`Specification/advanced-lib/algebraic-constraints.tex:361-366`). Both readings, as D3 built them, accept it, because the method's own type's operators are left to restriction 2 (`providedBy`; read in the code, the example being commented-out text that no run compiles).
2. **The 2012 restart** keeps the rule and the note (`Documentation/Specification/Prose/Language/overloading.tick:100-111`). Guy Steele converted the chapter to `.tick` on 2012-05-09 (`e86881099b`), so the restart carries the text forward rather than reworking it. The intent to relax stood in the team's last text.
3. **The type papers** have no operator parameters: OOPSLA 2011, Welterweight 2012, Naden 2012 and POPL 2019 (the sources check, "The papers"; `grep -ril 'operator param\|\bopr\b' Papers/Types` finds none).
4. **The team's code and history.**
   - The team's compiled checker never applied the rule. Its `OverloadingChecker.scala` at `a874948ac` has no case for operator parameters (the sources check, "The team's code and tests"), and it crashed on an `opr` parameter (R-1366).
   - David Chase worked on `opr` parameters in the compiled path from December 2011 to February 2012: `0e03784ad3`, 2011-12-20, "Making steps towards opr parameters", which adds `other_compiler_tests/OprPa1.fss`; `49e0373b83` and `8af8941d91`, January 2012. He added `OprPa3.fss` on 2012-02-06 (`a8a05179cd`, "A test I've been tinkering with"). Its first line says "need generic overloading for this to work I guess...". That is, he expected the program to run once the checker could compare generic declarations, and the landed reading does run it. No `.test` names it and no suite runs it. It is a tinkering test, not a stated rule, and it weighs as the implementer's expectation. It is unchanged since (`git diff a874948ac HEAD -- ProjectFortress/other_compiler_tests/OprPa3.fss` prints nothing).
   - The team's `compiler_tests/OpParam3` and `OpParam4` (their `.test` files carry a 2009 copyright) accept an `opr`-parameter method beside the library's operators (the sources check). They bear on the library's reach, which R-1520 holds, not on instances.
5. **POSITIONS.**
   - P-26: the team's later word wins, and "the implementers' later word also outweighs unfinished text". The text calls its own rule a restriction to be relaxed.
   - P-198: the checker's rules are designed against every case the team's sources specify. Reading (b) fits each case the sources give: the worked example, the specification's library, `OprPa3`, O1 and the restrictions.
   - P-180: the paths must agree, so walk's half is owed.
   - No entry rules out (b). None decides (a): item 698's default was the sources check's, not the curator's.

The principles point one way. The text's own note says to relax the letter, and the implementer's late test expects the relaxed reading. The landed reading relaxes the letter only where the unit sees every instance, so it keeps the letter's modular guarantee at every api.

### 2.4 Recommendation (the default): (b), D3's reading, as landed

The landed default stands, and item 698's default becomes (b). No code of the checker changes. The work it leaves:

1. **Walk's half (P-180).** Walk must hold the method to the rule as the checker does: at each instance at its operator, and over the type's parameters at every operator of the unit where no instance fixes it. Today walk loads `P2NoInstCall` (draft row A). R-1520 (walk's reach to the library's operators) and R-1519 (walk's call of an inherited renamed method) stay their own rows. This belongs on walk's line, with R-1573.
2. **The text, in the revision form (P-96).** A revision box at `trait-parameters.tex:278-284` and at `overloading.tex:89-98` states the reading as built. The team's sentence stays as the original, and the box says that the team's note "This restriction will be relaxed" is the reading's ground. Appendix I gets its entry.
3. **On the checker's line, met on the way:**
   - the crash at an instance of an imported `opr`-parameterised trait, a regression of D3's `providedBy` (draft row B; the base before D3 exits 0);
   - the refusal 'Operator not found' of a valid importer that declares an operator of its own, on both bases (draft row C);
   - the instance made in another component, judged there against the operators declared or imported there (`source-code.tex:257-259`). F-573 says "Not read: imports", and R-1569 keys such a method by its parameter's name. These hold under (a) too, so they do not bear on the choice.

## 3. Question (b): rung W3, dotted methods of two lengths, and the library's `Map` (R-1577, R-1578)

### 3.1 The question and its ways

The library's trait `Map[\Key,Val\]` declares two dotted methods (`Library/Map.fsi:32`, `:35`; `Library/Map.fss:63`, `:70`):
- `member(x: Key): Maybe[\Val\]`;
- `member(x: Key, v: Val): Val`.

A call's argument is one value, a tuple where it has several (`Specification/basic/overloading.tex:137`, "a functional has a single parameter, which may be a tuple"). So at an instance whose `Key` holds a pair, a two-argument call fits both declarations. The second is then more specific, and `Val` is not below `Maybe[\Val\]`, so the Return Type Rule fails. Read over every instance (`Specification/advanced/overloading.tex`, "Declarations with Static Parameters"), the pair is refused.

- **(a) Repair the library, then land the wider reading.** `Map`'s api is made one declaration or renamed. Walk reads two lengths at every object and instance, W3's first form `b21c822cc6`, which closes R-1577's walk half.
- **(b) The narrower reading, landed** (`3de4d1a663`). Walk reads two lengths only over a generic object's own methods (`OverloadedFunction.refuseOverInstances`, `OverloadedFunction.java:1454-1466`), and `Map` stays as the team wrote it.
- **(c) Keep the api and read a generic trait's methods only at the instances made.** No text supports it. The revised specification, walk's R-1545 repair (F-576) and P-152 all read a generic declaration over every instance. And the library itself makes a bad instance (3.2).
- **(d) Bound `Key` so that it holds no tuple, as `Key extends Object`.** This changes no caller's call. But it refuses the team's 2012 BirdCount demos, which key maps by pairs (`ProjectFortress/demos/BirdCount2a.fss:102`, `Map[\(ZZ32,String), List[\MergedEvent\]\]`), and QuickCheck's `Map[\Any,ZZ32\]`, so P-79 rules it out.

### 3.2 What each way does in the tree

- The compiled checker refuses `Map`'s api on the landed tree (`FORTRESS_LIBRARY=one bin/fortress typecheck` on a copy of `Map.fss`, section 5): 'Invalid overloading of member in trait Map: (Map.Map[\Key,Val\], Key)->Maybe[\Val\] @ .../Library/Map.fsi:32:5-34:46 and (Map.Map[\Key,Val\], Key, Val)->Val @ .../Library/Map.fsi:35:5-36:53', 'File Map.fss has 1 error.' Under (b), the compiled path cannot check `Map`, and walk loads it. That is a difference between the paths, which P-180 counts a defect.
- The library makes the bad instance itself: `freqmap: Map[\Any,ZZ32\]` and `freqmap.member(collected, 0)` (`Library/QuickCheck.fss:1069`, `:1082`). At such an instance the pair misbehaves under walk today. In probe `MapPairKey`, `m: Map[\Any, ZZ32\]` holds `"a"` and `p: Any = ("b", 7)`. Then `m.member(p)` prints `member(p) = 7`. That is a `ZZ32`, the two-argument `member` run with `v = 7`, where the call's one-argument declaration answers a `Maybe[\ZZ32\]`. The same map answers `Just(1)` for `"a"`.
- W3's wider reading at `b21c822cc6` failed `ant testSystem` on exactly three programs, each at `Map`: the team's `tests/QuickCheckTest.fss`, `tests/ReflectiveQuickCheckTest.fss` and `tests/CovariantCollectionArmsWalk.fss` (`rung-walk-load-check-second/REPORT.md`, section 8). The library probe, which imports every api but four, loaded after each step (`REPORT.md`, section 5). So in the walk suites nothing but `Map` meets the wider reading.
- `IntMap` and `PrefixMap` declare the same pair (`Library/IntMap.fsi:34-35`; `Library/PrefixMap.fsi:51-52`), and both are valid. `IntMap`'s key is `ZZ64`, and `PrefixMap`'s `F extends List[\E\]` (`PrefixMap.fsi:34`). Neither holds a tuple.

The callers of `Map`'s two-argument `member`, by `grep -rn` over the library, the tests and the demos:

| where | sites |
|---|---|
| `Library/Relation.fss:34`, `:171`, `:176`, `:183` | 4 |
| `Library/QuickCheck.fss:1082` | 1 |
| `ProjectFortress/tests/MapTest.fss:63`, `tests/WordCountSmall.fss:25` (team tests) | 2 |
| `ProjectFortress/demos/wordcount.fss:24`, `wordcount2.fss:23` and 17 BirdCount demos (`BirdCount1m`, `1n`, `1o`, `1p`, `1q`, `1r`, `1s`, `1t`, `1u`, `1v`, `1w`, `1y`, `1z`, `2a`, `2b`, `2c`, `2d`) | 19 |

None is in the compiler tests, the specification's examples or microGPT's three programs.

### 3.3 The team's word, by weight

1. **The specification.** The rules are read over every instance: the Subtype Rule (`advanced/overloading.tex:184-208`) and the three rules for declarations with static parameters (`:531-575`). A one-parameter declaration takes a call's argument tuple (`basic/overloading.tex:137`). The library chapter lists both `member`s (`Specification/library/apis/Map.tex:27`, `:36`). That chapter is generated from the api, so it documents the library rather than adding a rule.
2. **The 2012 restart** restates the overloading chapter and says nothing of `Map`.
3. **The type papers** state the rules over a declaration's instances, Return Type Rule included (`Papers/Types/journal/justificationOfRTR.tex`; POPL 2019's [Return-Test]). None names `Map`.
4. **The team's code and history.**
   - The one-argument `member` came with the map in 2007 (`637707f18e`, 2007-05-07, sr155864, "Added a parameterized map implementation", `ProjectFortress/test_library/Map.fsi`).
   - Jan-Willem Maessen added the two-argument one on 2008-03-10 (`7cc6c29810`, "Fixes to exception behavior of Set and Map ..."). The library moved to `Library/` on 2008-03-24 (`1d2680d4d4`).
   - That is interpreter-library code of 2007 and 2008, written before the type group's rules for generic declarations and their checker (2009 to 2012). Walk never checked the pair. The team's 2012 BirdCount demos use it, on walk.
   - The library's own idiom for "the value, or this default" is `getDefault`, on `Condition` and `Maybe` (`Library/FortressLibrary.fsi:1119`; `Just`'s at `:1188`; bodies at `Library/FortressLibrary.fss:1888`, `:1997`, `:2028`). The library uses it in just this way: `...generate[\Maybe[\String\]\](...).getDefault("")` (`FortressLibrary.fss:4967`).
5. **POSITIONS.**
   - P-26: "The one library follows it too, in place of the team's earlier code, such as the interpreter's library."
   - P-37: the compiled path reads the interpreter's library, so `Map` must pass the checker.
   - P-180: walk loading what the checker refuses is a defect.
   - P-79: the batch that changes the library rewrites the demos that the change breaks.
   - P-188 and P-189 are the precedent for renaming a library name everywhere.
   - None rules out (a). P-79 rules out (d). P-180 counts (b) as a lasting defect.

The coordinator's principles split here. The library as the team wrote it has the pair, and the team's later word refuses it. The peers settle the form of the repair: each names the lookup with a default apart from the lookup, as Java's `get` and `getOrDefault`, Scala's `get` and `getOrElse`, and Haskell's `lookup` and `findWithDefault`. The library's own spelling of that idea is `getDefault`.

### 3.4 Recommendation (the default): (a), repair `Map` and land the wider reading. A change from the landed default

1. **The library first, test first.** Write a walk test of the shape of `MapPairKey`, asserting that `m.member(p)` answers `Nothing` for a pair key absent from a `Map[\Any, ZZ32\]`. It fails today: walk answers `7`. Then:
   - remove `member(x: Key, v: Val): Val` from `Library/Map.fsi:33-35` and `Library/Map.fss:68-74`;
   - respell the 26 sites above `m.member(k).getDefault(v)`;
   - check that `FORTRESS_LIBRARY=one fortress typecheck` accepts `Map.fss`.

   The two team tests' respelled lines are points to report. `MapTest.fss:63` keeps its meaning: an absent key gives 77. `IntMap` and `PrefixMap` keep their valid pairs. The library chapter's listing follows the api. R-1578 closes.
2. **Then walk's wider reading,** W3's first form at `b21c822cc6`: two dotted methods of different lengths read at every object and instance, with its three `testSystem` programs green once `Map` is repaired. That closes R-1577's walk half. Its checker half is already on PLAN's checker line (W3.worker.3, "settled by `advanced/overloading.tex`, 'Subtype Rule'").
3. The way not taken: rename the two-argument `member` (in `Map` alone, or in all three maps alike). That keeps the shorthand, but it adds a name that no team source gives. Removing it adds none and uses the library's own `getDefault`. Which form the repair takes is the one point here that the curator may prefer to word.

## 4. Question (c): rung G2, a dotted and a functional method of one name in one body (R-1516; `XXX9c`)

### 4.1 The question and its ways

The landed check (`ProjectFortress/src/com/sun/fortress/scala_src/disambiguator/ExprDisambiguator.scala:1096-1134`, `checkDottedBesideFunctional`) refuses a type that has a functional and a dotted method of one name only where one of them is inherited (`55114c94f4`).

- **(a) The letter.** Also refuse the pair that one body declares, and a field that declares an accessor beside a functional method of its name. This is G2's first condition, `37f2bfac35` to `3f7d8ea903`. The diff to the landed code is the five lines of `git diff 3f7d8ea903 55114c94f4 -- ProjectFortress/src`.
- **(b) The narrower reading, landed.** A one-body pair loads on both paths, in its type and in a type that inherits it from that type alone.
- **(a′) The letter, placed after name binding.** The one-body half goes in the compiled overloading check and walk's load check, so that `XXX9c`'s compile, which stops at name binding's errors, would not show it. This makes two places decide one rule, where G2 put the rule in one phase that both paths run (fork X19). It would not make `XXX9c`'s table right about the language; it would only hide the refusal from it. Not taken.

### 4.2 What each way does in the tree

- **Under (a):**
  - `XXX9c` turns red, 'Saw wrong failure. compile'. Its diff is two added lines, 'ObjFunctional has a functional method and a dotted method named m, ...' and '... named x, ...' at `Compiled9.c.fss:77:8`, and 'File Compiled9.c.fss has 38 errors.' for 36 (`rung-checker-names-dotted-functional/REPORT.md`, section 6; `ant testQuick` at `3f7d8ea903`, 'Tests run: 1688, Failures: 1').
  - The checker count stage on the wider form equals the base's (`37f2bfac35`; REPORT, section 7, the timing table and "The `base` and `change` tables are equal").
  - Walk refused the one-body pair and the field case on run 3's base `47ec9dd496` (R-1516's notes, "Walk refused it on the base"). That refusal came from W1's copy, which run 1 landed. Run 2's gate was green with it, every walk suite and `testSpecData` (P-124) among its steps. The team demos also reached their end under it, on W3's branch, which kept walk's copy: 'demos: 52 run, 52 reached their end' (`rung-walk-load-check-second/REPORT.md`, section 10). So no declaration of either library, no specification example and no demo meets the letter.
  - The probes `explorations/reviews/dispatch-edge-suite-2026-12-17/probes/RvDottedAndFunctionalOneBody.fss` and `explorations/compile-ladder/rung-walk-load-check-overloads/probes/FieldBesideFunctionalMethod.fss` are refused.
- **Under (b):** the one-body pair loads on both paths. `O.m("s")` and `m(O, a)` each run (R-1516). The specification's sentence stands unbuilt.

### 4.3 The team's word, by weight

1. **The specification.** "Also, note that a trait or object declaration or object expression must not have a functional method declaration and a dotted method declaration with the same name, either directly or by inheritance. Therefore, top-level functions can overload with other top-level functions and functional methods, dotted methods with other dotted methods, and functional methods with other functional methods and top-level functions." It appears in four places:
   - the 1.0 release of 31 March 2008, §15.1, p. 94;
   - the Working Draft (`Specification-1.0-frozen/basic/overloading.tex:72-75`);
   - the revised text (`Specification/basic/overloading.tex:72-75`, `Specification/advanced/overloading.tex:51-54`);
   - the restart (`overloading.tick:85-88`).

   "Directly" names the one-body case. The names chapter agrees: declarations of one name "may be overloaded only if ... they are all dotted method declarations [or] they are all top-level function declarations and functional method declarations" (`Specification/basic/declarations.tex:582-596`). The getter rule of the same family, "Getter names may not overlap ordinary method names" (`Specification/basic/traits.tex:555`), is checked within one body by the team's own name binding.
2. **The 2012 restart** keeps the sentence (above). Steele carried the chapter into `.tick` on 2012-05-09.
3. **The type papers.** The OOPSLA 2011 dispatch paper says that functional methods "are inherited like conventional 'dotted methods' but overloaded like top-level functions" (`Papers/Dispatch/body.tick:110-111`). It also says that a call inside a type "that has or inherits a definition or declaration of a dotted method with the same name" invokes that dotted method (`:1244-1248`). It states no rule for one body. POPL 2019 has no functional methods (`research/extracts/ParkPOPL2019-extract.md:60-64`).
4. **The team's code and history.**
   - `Compiled9.c.fss` and `XXX9c.test` were added together by Sukyoung Ryu on 2009-09-14 (`4f1804614d`, "[disambiguator] Fixed ExprDisambiguator and added more tests. The big test is Compiled9.c.fss including a table of named entities."). The only later change is a copyright update (`2f8b4331ad`, 2011-02-02, chf).
   - The table (`Compiled9.c.fss:14-24`) is about name collisions. Its Ys follow namespaces: a trait beside a top-level variable is Y, because types and values are apart. Its Ns are the "already declared" errors that the `.test` pins: a functional method beside a top-level variable, 'Top-level variable o is already declared' at `:79:3`. Its one N inside a body, a field beside a dotted method of its name, is name binding's getter rule ('Getter/setter declarations should not be overloaded with method declarations.', the team's `ExprDisambiguator.scala:944` at `a874948ac`).
   - The test is thus a name-binding test of 2009. The team's later texts of February 2011 and May 2012 restate the overloading rule after it.
   - The team's two implementations never checked the rule. The message is absent at `a874948ac` (`git grep 'functional method and a dotted' a874948ac -- ProjectFortress/src` prints nothing). The team's overloading checker checks a name's dotted and functional methods as two separate sets (`OverloadingChecker.scala:314-320` at `a874948ac`), and its header lists what it does not check yet (`:61-69`). Walk loaded the pair until the revival's rung W1 (R-1517's history: at `d90e35fd11` walk printed both).
   - Absence of a check is not a decision (P-26: code counts as a decision where the team built it alike for all its types or stated its rule). The rule is stated in the text, four times.
5. **POSITIONS.**
   - P-26: the later word is the Working Draft's and the restart's restatement.
   - P-180: the paths agree under either reading, and a departure from the specification is a defect.
   - P-198: the checker's rules follow every case the sources specify.
   - P-124: no specification example meets the rule (walk's refusal ran with `testSpecData` green).
   - No entry rules out (a). Fork X29's "changes no team test" is the batch record's default for a rung, not a decision of the curator's, and this question is the one it left for him.

### 4.4 Recommendation (the default): (a), the letter. A change from the landed default

1. **The check.** `checkDottedBesideFunctional` refuses a one-body pair and a field with an accessor beside a functional method of its name: the condition of `3f7d8ea903` (`git diff 3f7d8ea903 55114c94f4 -- ProjectFortress/src`, reversed), with its comment. The "one supertrait provides both" clause stays, so that a type below a refused trait is not refused again.
2. **The tests.** Test first, in the family's home (`tests/DottedAndFunctionalOneNameRefused`), with the one-body and field probes above as its cases. `compiler_tests/XXX9c.test` gains the two lines at `Compiled9.c.fss:77:8` and 'has 38 errors.'. Its program, with Sukyoung Ryu's table, is unchanged. The respelled pinned list is a point to report: a changed line of a team test.
3. R-1516 closes. The specification needs no revision, and the `fortress-repo` skill's sentence at `SKILL.md:132` stays true without the appended exception that the batch record proposed (`climb-batch-42c/RECORD.md:391`). The suites that a change of name binding asks: `ant testQuick`, `testOneLibrary` and `testSystem`. The wider form ran only `testQuick` and the count stage (G2's REPORT, section 7). Walk's base ran it under every walk suite.

## 5. The probes and their runs

Each run is in `/home/user/fortress-rq3probe/tmp/rq3/` with the setup of section 1. `new` is `8d7128af67`'s code; `old` is `old-fortress.sh /home/user/fortress-base42c ...`, `47ec9dd496`.

`P2Call.fss` (D3's P2 with a call of `OTIMES`):

    component P2Call
    export Executable
    trait Baz[\opr OP\]
      opr OP(self, y: ZZ32): ZZ32 = y
    end
    object Bar extends Baz[\ODOT\] end
    opr OTIMES(a: Any, b: ZZ32): String = "t"
    run(): () = do
      x: ZZ32 = 5
      println(x OTIMES 3)
    end
    end

`P2NoInstCall.fss` is the same without `object Bar`. `P2NoInst.fss` is that without the call, printing `loaded`.

    bin/fortress typecheck P2Call.fss          rc=0
    bin/fortress typecheck P2NoInstCall.fss    rc=255
      .../P2NoInstCall.fss:4:3-33:
      .../P2NoInstCall.fss:6:1-41:
          For OTIMES,
      the return type of (Baz[\OTIMES\], ZZ32)->ZZ32 @ .../P2NoInstCall.fss:4:3-33 should be a subtype of the
          return type of (Any, ZZ32)->String @ .../P2NoInstCall.fss:6:1-41
      File P2NoInstCall.fss has 1 error.
    bin/fortress typecheck P2NoInst.fss        rc=255, the same error
    bin/fortress P2Call.fss                    t        (filled cache; empty cache: t)
    bin/fortress P2NoInstCall.fss              t        (filled cache)
    FORTRESS_CACHES=<new folder> bin/fortress P2NoInstCall.fss
      Overloading of juxtaposition[\T extends FortressLibrary.Number MultiplicativeRing[\T\],nat n\](me:Vector[\T,n\],other:T):Vector[\T,n\] .../Library/FortressLibrary.fss:3042:1-3043:71 and Baz[\opr OP\](uninstantiated)[\opr OP\].OP(self:Baz[\OP\],y:FortressLibrary.ZZ32):FortressLibrary.ZZ32 .../P2NoInstCall.fss:4:3-33 fails the Meet Rule: ...
    bin/fortress P2NoInst.fss                  loaded   (filled cache)

`OprPa3.fss`, a copy of `ProjectFortress/other_compiler_tests/OprPa3.fss`:

    bin/fortress typecheck OprPa3.fss          rc=0
    bin/fortress OprPa3.fss                    rc=1, Exception in thread "main" java.lang.StackOverflowError
                                               (1,019 frames of FType.excludesOther / SymbolicType.excludesOtherInner: R-407)

`xc/OprAOnly.fss`:

    component OprAOnly
    export Executable
    trait Baz[\opr OP\]
      opr OP(self, y: ZZ32): ZZ32 = y
    end
    object Bar extends Baz[\ODOT\] end
    object Qux extends Baz[\OTIMES\] end
    opr OTIMES(a: Any, b: ZZ32): String = "t"
    run(): () = do
      q: Any = Qux
      println(q OTIMES 3)
    end
    end

    bin/fortress typecheck OprAOnly.fss        rc=255, 'For OTIMES, the return type of (Baz[\OTIMES\], ZZ32)->ZZ32 ... should be a subtype of the return type of (Any, ZZ32)->String', 1 error
    bin/fortress OprAOnly.fss                  rc=1, '... fails the Return Type Rule: the second is more specific, ...', context the call at :11:13-17

`xc/OprA.fsi`, `xc/OprA.fss`, `xc/OprB.fss`:

    api OprA
    trait Baz[\opr OP\]
      opr OP(self, y: ZZ32): ZZ32
    end
    opr OTIMES(a: Any, b: ZZ32): String
    end

    component OprA
    export OprA
    trait Baz[\opr OP\]
      opr OP(self, y: ZZ32): ZZ32 = y
    end
    object Bar extends Baz[\ODOT\] end
    opr OTIMES(a: Any, b: ZZ32): String = "t"
    end

    component OprB
    import OprA.{...}
    export Executable
    object Qux extends Baz[\OTIMES\] end
    run(): () = do
      q: Any = Qux
      println(q OTIMES 3)
    end
    end

    bin/fortress typecheck OprA.fss            rc=255
      .../OprA.fsi:3:3-4:1:
      .../OprA.fsi:5:1-6:1:
          For OTIMES,
      the return type of (OprA.Baz[\OTIMES\], ZZ32)->ZZ32 @ .../OprA.fsi:3:3-4:1 should be a subtype of the
          return type of (Any, ZZ32)->String @ .../OprA.fsi:5:1-6:1
      File OprA.fss has 1 error.
    bin/fortress typecheck OprB.fss            rc=255, the same error at OprA.fsi, 'File OprB.fss has 1 error.'
    bin/fortress OprB.fss                      rc=1, '** bug! Failed to find overload member OP for _RewriteFnOverloadDecl at .../OprB.fss:7.13'

`xc2/OprA2.fsi` and `xc2/OprA2.fss` are `OprA` without `OTIMES` and without `Bar`. The importers:

    component OprB3                            component OprB5
    import OprA2.{...}                         import OprA2.{...}
    export Executable                          export Executable
    object Qux extends Baz[\OCIRC\] end        object Qux extends Baz[\OTIMES\] end
    run(): () = println("declared")            opr OTIMES(a: ZZ32, b: ZZ32): String = "t"
    end                                        run(): () = do
                                                 x: ZZ32 = 2
    component OprB6                              println(x OTIMES 3)
    import OprA2.{...}                         end
    export Executable                          end
    run(): () = println("imported")
    end

    bin/fortress typecheck OprA2.fss           new rc=0
    bin/fortress typecheck OprB3.fss           new rc=1
      Exception in thread "main" edu.rice.cs.plt.tuple.OptionUnwrapException
        at edu.rice.cs.plt.tuple.Null.unwrap(Null.java:58)
        at com.sun.fortress.scala_src.useful.STypesUtil$.gatherMethods(STypesUtil.scala:1877)
        at com.sun.fortress.scala_src.useful.STypesUtil$.allMethods(STypesUtil.scala:1868)
        at com.sun.fortress.scala_src.typechecker.OverloadingChecker.providedBy(OverloadingChecker.scala:781)
    old typecheck OprB3.fss                    rc=0
    new and old typecheck OprB5.fss            rc=255, '.../OprA2.fsi:3:7-8: Operator not found: ...OprA2.fsi:3:3-4:1', 'File OprB5.fss has 1 error.'
    bin/fortress OprB6.fss                     new rc=1, '** bug! Failed to find overload member OP for _RewriteFnOverloadDecl at .../OprB6.fss:4.13'
    bin/fortress OprB3.fss                     new and old rc=1, the same message at .../OprB3.fss:5.13
    bin/fortress OprB5.fss                     new rc=1, the same message at .../OprB5.fss:8.13

`MapPairKey.fss`:

    component MapPairKey
    import Map.{...}
    export Executable
    run(): () = do
      m0: Map[\Any, ZZ32\] = {[\Any, ZZ32\]}
      m: Map[\Any, ZZ32\] = m0.update("a", 1)
      p: Any = ("b", 7)
      r = m.member(p)
      println("member(p) = " r)
      q: Any = "a"
      println("member(q) = " m.member(q))
    end
    end

    bin/fortress MapPairKey.fss                rc=0
      member(p) = 7
      member(q) = Just(1)

`Map.fss`, a copy of `Library/Map.fss` in `tmp/rq3/mapcopy/`:

    FORTRESS_LIBRARY=one bin/fortress typecheck Map.fss     rc=255
      .../Library/Map.fsi:32:5-34:46:
      .../Library/Map.fsi:35:5-36:53:
          Invalid overloading of member in trait Map:
           (Map.Map[\Key,Val\], Key)->Maybe[\Val\] @ .../Library/Map.fsi:32:5-34:46
       and (Map.Map[\Key,Val\], Key, Val)->Val @ .../Library/Map.fsi:35:5-36:53
      File Map.fss has 1 error.

## 6. For the record

### Defects

Four draft rows. Each was checked with `python3 explorations/coordinator/tools/ledger.py check --rows FILE`, which reports only the number rule. A and D go in section 4, "Operators and overloading under walk"; B and C in section 5, "Overloading on the compiled path: checker and dispatch".

A (walk's half of question (a)'s default):

| ? | under walk, an `opr`-parameter method of a type that its component instantiates nowhere is not held to the overloading rules with its component's operators: `opr OP(self, y: ZZ32): ZZ32` in `trait Baz[\opr OP\]` beside `opr OTIMES(a: Any, b: ZZ32): String` loads and runs | NEGATIVE-VERIFIED | implementation gap (walk) | `basic/trait-parameters.tex`, "Operator Parameters" | none | the run-3 questions research | siblings: 1502, 1520, 342. The checker refuses it at `OTIMES`, 'For OTIMES, the return type of (Baz[\OTIMES\], ZZ32)->ZZ32 ... should be a subtype of the return type of (Any, ZZ32)->String', by R-1502's landed reading: over the type's parameters at every operator of the unit where no instance fixes the operator. At 8d7128af67 walk with a filled cache prints `t`; with an empty cache it refuses the program against the library's juxtaposition (R-1520), not `OTIMES`. Program `P2NoInstCall`: `explorations/reviews/run3-questions-2026-12-20.md`, section 5. |

B (a regression of rung D3):

| ? | the compiled checker crashes, `OptionUnwrapException` in `STypesUtil.gatherMethods`, on a component that instantiates a trait with an `opr` parameter that an imported api declares: `object Qux extends Baz[\OCIRC\]` for the api's `trait Baz[\opr OP\]` with `opr OP(self, y: ZZ32): ZZ32` | NEGATIVE-VERIFIED | implementation gap (checker) | `basic/trait-parameters.tex`, "Operator Parameters" | none | the run-3 questions research | siblings: 1569, 1571. `fortress typecheck OprB3.fss` at 8d7128af67: 'edu.rice.cs.plt.tuple.OptionUnwrapException', at `STypesUtil.gatherMethods` (`scala_src/useful/STypesUtil.scala:1877`) from `allMethods` (`:1868`) and `OverloadingChecker.providedBy` (`scala_src/typechecker/OverloadingChecker.scala:781`), which climb batch 42c's rung D3 added; the base before it, 47ec9dd496, exits 0. Programs `OprA2.fsi`, `OprA2.fss`, `OprB3.fss`: `explorations/reviews/run3-questions-2026-12-20.md`, section 5. |

C (on both bases):

| ? | the compiled checker refuses a component that imports an api declaring a trait with an `opr`-parameter method and declares a top-level operator of its own, 'Operator not found', at the api's method: `opr OTIMES(a: ZZ32, b: ZZ32): String` beside `object Qux extends Baz[\OTIMES\]` | NEGATIVE-VERIFIED | implementation gap (checker) | `basic/trait-parameters.tex`, "Operator Parameters" | none | the run-3 questions research | siblings: 1569. `fortress typecheck OprB5.fss`, at 8d7128af67 and at 47ec9dd496 alike: 'OprA2.fsi:3:7-8: Operator not found: ...OprA2.fsi:3:3-4:1', 'File OprB5.fss has 1 error.' The program is valid: `ZZ32` excludes `Baz[\OTIMES\]`. Without its own operator the importer gets no such error but the checker's crash on an imported `opr` trait (draft B of the same report). Programs `OprA2.fsi`, `OprA2.fss`, `OprB5.fss`: `explorations/reviews/run3-questions-2026-12-20.md`, section 5. |

D (on both bases):

| ? | under walk, a component that imports an api declaring a trait with an `opr`-parameter method stops at its first call, also with no instance of the trait: `println("imported")` stops, '** bug! Failed to find overload member OP for _RewriteFnOverloadDecl' | NEGATIVE-VERIFIED | implementation gap (walk) | `basic/trait-parameters.tex`, "Operator Parameters" | none | the run-3 questions research | siblings: 1519, 1157. `bin/fortress OprB6.fss` at 8d7128af67, the api `OprA2.fsi` declaring `trait Baz[\opr OP\]` with `opr OP(self, y: ZZ32): ZZ32`: the message above at `OprB6.fss:4:13-30`; the base 47ec9dd496 stops the same way on `OprB3.fss`. The same trait declared in the program's own component runs. Programs `OprA2.fsi`, `OprA2.fss`, `OprB6.fss`: `explorations/reviews/run3-questions-2026-12-20.md`, section 5. |

For R-1578, a note that does not fit its notes cell: 'ledger.py note 1578 ... --check' reports -124 characters left. The row needs a `rewrite` that cuts its notes to hold it. The note: at 8d7128af67 walk runs the two-argument `member` for a one-argument call. For `m: Map[\Any, ZZ32\]` holding `"a"` and `p: Any = ("b", 7)`, `m.member(p)` answers `7`, a `ZZ32`, where the call's declaration answers a `Maybe[\ZZ32\]` (program `MapPairKey`, section 5).

Item 698's "Landed" line says walk checks the letter within a component. That is false by `P2Call`, which walk runs and the letter refuses (section 2.2). The record-landing can correct it with the item's new default.

### Decisions

- Each recommendation above is a default under the curator's rule. (a) is the landed default. (b) and (c) are changes, each reversible: a library rung with its callers for (b), and five lines of name binding with one team test's pinned list for (c).
- For (b), the repair's form: `Map`'s two-argument `member` removed and its callers respelled through `getDefault`. The way not taken is a rename (section 3.4).
- For (c), the refusal stays in name binding, the one place that decides the rule for both paths. The way not taken is (a′) of section 4.1.

### For FACTS

- **The compiled checker reads an exported `opr`-parameterised type's method at its api, at every operator that the api declares, since an api makes no instance.** It does so even where the component makes an instance that fixes another operator. Compiled path, the prelude. Limits: the component's own operators that the api does not declare are read only at the component's instances. An instance made in another component is not read against that component's operators (F-573's "Not read: imports"). The choice it guards: a reader of F-573 may take the landed reading to exempt exported types from the letter, and it does not. Evidence: `typecheck OprA.fss`, section 5, at `8d7128af67`. It belongs beside F-573.
- **Under walk, an `opr`-parameter method is held to its component's operators only at instances that pass them, at the call.** A type with no instance is not checked against them with a filled cache. Evidence: `P2Call`, `P2NoInstCall` and `OprAOnly`, section 5. Defect: draft A.
- **Walk, at `Map[\Any, ZZ32\]`, runs `Map`'s two-argument `member` for a one-argument call whose argument is a pair.** Evidence: `MapPairKey`, section 5. Defect: R-1578.
- **Authorship, from the history.** `other_compiler_tests/OprPa3.fss`: David Chase, 2012-02-06, `a8a05179cd`, "A test I've been tinkering with". `compiler_tests/Compiled9.c.fss` and `XXX9c.test`: Sukyoung Ryu, 2009-09-14, `4f1804614d`. `Map`'s one-argument `member`: sr155864, 2007-05-07, `637707f18e`. Its two-argument `member`: Jan-Willem Maessen, 2008-03-10, `7cc6c29810`. Both rules of questions (a) and (c) are word for word in the 1.0 release of 2008.

### Points to report

- **(b)'s change respells two team tests:** `tests/MapTest.fss:63` and `tests/WordCountSmall.fss:25`. It also respells 19 team demos, by P-79.
- **(c)'s change respells the team test `compiler_tests/XXX9c.test`:** two lines added, the count 36 to 38.

### Commands worked out

- **Dating a team file across the conversion's cut parents.** Walk `git log a874948ac --full-history --format='%h %ad %an|%s' --date=iso -- PATH | sort -k2`. For each commit, test `git cat-file -e $h:PATH` against `$h^`, and print those where the file is added or changed against its first parent. This found `OprPa3`'s addition, which a plain `git log --follow` misses.
- **Running the old checker on a probe without a worktree:** `bash explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base42c <private caches> typecheck P.fss`.

### Owed

- The Fable read of this report, by the curator's rule.
- The coordinator's line to the curator for each item.
- The record-landing's entries: item 698's default, R-1516 and R-1578, the drafts A to D, and PLAN's three lines (`PLAN.md:459-461`).

## Sources

- The specification:
  - `Specification/basic/trait-parameters.tex:245-296`; `Specification/basic/overloading.tex:72-98`, `:130-138`, `:222-242`; `Specification/advanced/overloading.tex:34-55`, `:184-208`, `:531-575`;
  - `Specification/basic/declarations.tex:476-533`, `:582-596`; `Specification/basic/traits.tex:555`; `Specification/basic/components/source-code.tex:257-259`;
  - `Specification/advanced-lib/algebraic-constraints.tex:361-366`; `Specification/library/apis/Map.tex:27-36`; `Specification/basic/examples/StatParam.Opr.IdentityOp.tex`, `StatParam.Opr.MyIdentity.tex`.
- The Working Draft: `Specification-1.0-frozen/basic/overloading.tex:72-98`; `Specification-1.0-frozen/basic/trait-parameters.tex:156-240`.
- The 1.0 release: `git show fca14203bf:Specification/fortress.1.0.pdf`, §12.4 (p. 68) and §15.1 (p. 94).
- The 2012 restart: `Documentation/Specification/Prose/Language/overloading.tick:68-111`.
- The papers: `Papers/Dispatch/body.tick:105-116`, `:1194-1248`; `research/extracts/ParkPOPL2019-extract.md:60-64`.
- The team's code:
  - `ProjectFortress/other_compiler_tests/OprPa3.fss`; `ProjectFortress/compiler_tests/Compiled9.c.fss:14-24`, `:77-88`; `ProjectFortress/compiler_tests/XXX9c.test`;
  - `Library/Map.fsi:32-35`; `Library/Map.fss:63-75`; `Library/QuickCheck.fss:1069`, `:1082`; `Library/IntMap.fsi:34-35`; `Library/PrefixMap.fsi:34`, `:51-52`;
  - `Library/FortressLibrary.fsi:1119`, `:1188`; `Library/FortressLibrary.fss:4967`; `ProjectFortress/demos/BirdCount2a.fss:76-77`, `:102`;
  - at `a874948ac`: `OverloadingChecker.scala:61-69`, `:314-320`, and `ExprDisambiguator.scala:944`;
  - the commits `0e03784ad3`, `a8a05179cd`, `4f1804614d`, `2f8b4331ad`, `637707f18e`, `7cc6c29810`, `1d2680d4d4`, `e86881099b`.
- The landed tree: `OverloadingChecker.scala:700-852` (D3); `ExprDisambiguator.scala:1084-1134` (G2); `OverloadedFunction.java:1454-1466` (W3); the commits `3f7d8ea903`, `55114c94f4`, `b21c822cc6` and `3de4d1a663`.
- The record:
  - the rungs' files and the batch record and review named in section 1;
  - `explorations/reviews/operator-diamond-local-function-2026-12-18.md`;
  - `review-queue.md:192-197`; `PLAN.md:459-461`; `CLIMB-BATCH-42.md:1186`, `:1991-2030`;
  - R-407, R-1096, R-1502, R-1516, R-1517, R-1519, R-1520, R-1569, R-1577 and R-1578; F-573, F-576 and F-580;
  - P-26, P-37, P-79, P-96, P-180, P-188, P-189 and P-198.
