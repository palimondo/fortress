<!-- Climb batch 42, rung U: the dispatch edge-case suite's families written into their homes, three homes renamed, three new refusal programs, no fix; each case's run on walk and on both compiled libraries, the keys read as step 7's judge reads them, and the one defect measured (restriction 2 on operator parameters). -->
# Rung U: the dispatch edge-case suite's families

- problem: the design counts 42 of its 100 cases that no gated test holds, among them this rung's fifteen (`explorations/reviews/dispatch-edge-suite-2026-12-17.md:234`)
- spec: the No Duplicates and Meet Rules (`Specification/advanced/overloading.tex:259`, `:548`), the shadowing rules (`Specification/basic/overloading.tex:58-75`), the restrictions on operator parameters (`Specification/basic/trait-parameters.tex:245-283`), reach and scope (`Specification/basic/declarations.tex:426-533`), local functions (`Specification/basic/functions.tex:602-603`)
- precedent: the design's refusal family `explorations/reviews/dispatch-edge-suite-2026-12-17/probes/DeNoDuplicatesFamily.fss:1` and its key (the design's section 2); the alternation key's form `ProjectFortress/tests/GenericMethodObjectWiderBoundNoMeetWalk.test:1`
- deviation: B1's two functions are named `v` and `u`, not `v` and `w`, since the home already declares `w` of two parameters (`ProjectFortress/tests/GenericBesidePlainTwoBounds.fss:12`)
- deviation: K11's method is `k`, not `m`, beside K2's top-level `m` in the same file (`ProjectFortress/tests/DottedMethodScopeInheritance.fss:62`)
- deviation: F5's and F7's functions are `arrowOrAny`, `twoArrows`, `hAny` and `kInt`, since the home's `run` declares locals `f` and `k` (`ProjectFortress/compiler_tests/OverloadedFnValue.fss:27`, `:33`)
- deviation: the operator family's key names walk's refusal of O2, not of the pair declared first, since its three cases share one name, `OTIMES`, and walk refuses O2 whatever their order (`ProjectFortress/tests/OprParamOverloadRefused.test:2`)
- historical: `ProjectFortress/tests/XXXtupleTypeParam3.fss:12` (now `NoDuplicatesShapesRefused.fss`), `ProjectFortress/tests/InheritedMethod.fss:12` (now `DottedMethodScopeInheritance.fss`)

Two launches did not work this rung: the worktree did not exist at the start, and the branch's first commit is this launch's.

## 1. What changed and why

The curator's word of 2026-12-17 on a designed suite: families of cases, each family in one file beside the tests of its kind, each case once, an existing test its home, a poorly named home renamed. This rung is the design's rung S as fork X17 narrows it, with the suite's L1. It writes only cases that every path already answers as the specification says, or refusals that walk already makes, so no test fails first (the curator's word of 2026-12-16; the brief). Nothing in `ProjectFortress/src/`, the libraries or the specification changes.

| commit | step | what |
|---|---|---|
| `113a550ff0` | 1 | the three renames, each a `git mv` and its `component` line; a new `.test` for the first, keyed on walk's refusal of the team's pair `g` |
| `289591df95` | 2 | No Duplicates over shapes and bounds: V6, A1 (the team's `g`), A6, B2; the team's A13 lines removed |
| `e98e474cc3` | 3 | Meet Rule refusals: M3 beside the file's M2; the key widened to the checker's count |
| `8f45bbe099` | 4 | bounds of two types: B1 |
| `5b5bbbf70a` | 5 | dotted methods' scope and inheritance: K2, K10's first form, K11 |
| `7109d28e4f` | 6 | function values: F5, F7 |
| `a2b6d810cd` | 7 | operator parameters: O1, O2, O3 on `OTIMES`, a new program |
| `5bc8e5aaec` | 8 | shadowing: K3's first pair, a new program |
| `a03cf7699a` | 9 | L1, a new program |
| `a959a3f1a6` | | the specification's sections cited exactly in four of the comment lines |

### The renames, and the team's lines

- `tests/XXXtupleTypeParam3.fss` (the team's) to `tests/NoDuplicatesShapesRefused.fss`, with a new `.test`. No live file names the old name (a `git grep` of the tree outside past reports).
- `tests/TwoTraitsNoMeetWalk.fss` and `.test` to `tests/MeetRuleOverlapRefused.fss` and `.test`. No live file names the old name.
- `tests/InheritedMethod.fss` (the team's) to `tests/DottedMethodScopeInheritance.fss`. Step 7's list names the old name (`explorations/compile-ladder/gate/suite-compiled.tsv:136`, `tests/InheritedMethod.fss one`) and is not edited: the step drops the gone name and tries the new one (section 2, "Step 7's driver").

The team's lines of `XXXtupleTypeParam3.fss`, before and after (the team's header, `export Executable`, the pair `g` and its two calls are kept as written):

| line (before) | before | after |
|---|---|---|
| 12 | `component XXXtupleTypeParam3` | `component NoDuplicatesShapesRefused` |
| 15-17 | `trait A[\T\]` / `   f(x:T):ZZ32` / `end` | removed: the design's A13, which K1 writes into its guard with assertions |
| 19-21 | `object B extends A[\ (ZZ32, ZZ32) \]` / `   f(a:ZZ32, b:ZZ32) = a+b` / `end` | removed: A13 |
| 29-33 | `h(a:ZZ32, b:ZZ32) = "h untupled"` / `h(t:(ZZ32, ZZ32, ZZ32)) = do` / `  (a, b, c) = t` / `  "h tupled"` / `end` | removed: A13 |
| 36 | `   println B.f(3, 4)` | removed: A13 |
| 39-40 | `   println h(10, 3)` / `   println h((10, 3, 7))` | removed: A13 |

None of the removed lines ever ran: walk refused the program at load at the pair `g`. The rung's new lines: one comment line, `trait A end`, `trait B end`, and the pairs `v`, `u` and `w`.

The team's lines of `InheritedMethod.fss`: line 12, `component InheritedMethod`, became `component DottedMethodScopeInheritance`. Every other line of the team's stays as it was; the rung adds one comment line after `export Executable`, the declarations of K2, K10 and K11 after `object s2`, and their assertions after the team's calls in `run`.

### The families as written, by the design's case number

| family and home | form | cases | key |
|---|---|---|---|
| No Duplicates over shapes and bounds, `tests/NoDuplicatesShapesRefused.fss` | RF | V6 `v(xs: ZZ32...)` beside `v(p: (ZZ32, ZZ32))` (first); A1, the team's `g(a, b)` beside `g(t: (ZZ32, ZZ32))`; A6 `u()` beside `u(x: ())`; B2 `w[\T extends {A, B}\](x: T)` beside `w[\U extends {B, A}\](x: U)` | `load_exception_matches=(?s).*(Overloading of v.*fails because of ambiguity in overlapping rest\|NoDuplicatesShapesRefused\\.fss has 4 errors\\.).*` |
| Meet Rule refusals, `tests/MeetRuleOverlapRefused.fss` | RF | M3 `f(g: ZZ32 -> ZZ32)` beside `f(g: String -> ZZ32)` (first); M2, the file's `m2(x: A)` beside `m2(x: B)` | `load_exception_matches=(?s).*(first parameters g:.*are unrelated \\(neither subtype, excludes, nor equal\\)\|MeetRuleOverlapRefused\\.fss has 2 errors\\.).*` |
| bounds of two types, `tests/GenericBesidePlainTwoBounds.fss` | W7 | B1: `v[\T extends {Aa, Bb}\](x: T)` beside `v(x: Aa)`, and `u` with the plain declaration first and the bound `{Bb, Aa}`; each at `Both`, `OnlyA` and `ab: Aa = Both` | none |
| dotted methods' scope and inheritance, `tests/DottedMethodScopeInheritance.fss` | W7 | K2: `Om.inner()` runs `Tm.m(x: String)`, `m(n)` the top-level `m(x: ZZ32)`; K10's first form: `Ob.below()`, in an object that extends `Tm`, runs `Tm.m`; K11: `tk.k(n)`, `tk.k("s")`, `tk.k(x)` for `x: Any = n`, `pk.k(n)` run `Ok.k`, `Tk.k`, `Ok.k`, `Tk.k`. K10's second form is the team's `o.g()` | none |
| function values, `compiler_tests/OverloadedFnValue.fss` | W7 | F5: `arrowOrAny(g: ZZ32 -> ZZ32)` beside `arrowOrAny(x: Any)` at `ha: Any = hAny`, `ka: Any = kInt`, and a `ZZ32`; F7: `twoArrows(g: ZZ32 -> ZZ32)` beside `twoArrows(g: Any -> ZZ32)` at `hAny`, `kInt`, `hz: ZZ32 -> ZZ32 = hAny` and two function expressions | its `.test`, unchanged: `link`, `run`, `run_out_contains=PASS` |
| operator parameters, `tests/OprParamOverloadRefused.fss` (new) | RF | O1 `opr OP(self, y: ZZ32): ZZ32` of `trait Baz[\opr OP\]`, `object Bar extends Baz[\OTIMES\]`, beside a top-level `opr OTIMES(a: Any, b: ZZ32): String`; O2 `object O extends Q[\OTIMES, OTIMES\]` for `trait Q[\opr OPA, opr OPB\]` with an infix method for each; O3 `object R[\opr ODOT\](v: ZZ32)` with `opr ODOT` and `opr OTIMES`, its instance `r = R[\OTIMES\](3)` a top-level initialiser | `load_exception_matches=(?s).*Overloading of OTIMES\\(self:Q.*fails because their parameter lists have the same types.*` |
| shadowing, `tests/DottedMethodShadowsRefused.fss` (new) | R | K3's first pair: `trait T` with `m(x: String)` and `inner(n: ZZ32) = m(n)` beside a top-level `m(x: ZZ32)`; `shadowed: String = O.inner(3)` a top-level initialiser | `load_exception_matches=(?s).*Unification error.*m param 1 \\(x:String\\) got arg.*` |
| L1, `tests/LocalFunctionNamedLikeTopLevelRefused.fss` (new) | R | a top-level `f(x: Any)`; in `run`, a local `f(x: ZZ32)`, `f(a)`, `f("s")` | `load_exception_contains=Local function f is already declared.` |

The keys are as the `.test` files hold them, in `java.util.Properties` form, where `\\` reads as one backslash. L1's second form, a local `f(x: ZZ32)` beside a top-level `f(x: ZZ32)`, is the same refusal and has no program (the brief).

## 2. The runs

Every run below was on the base's code, `cc98657cc4`: the rung changes no code, so each commit of the branch is that code state. The machine: 4 CPUs, Intel Xeon at 2.10 GHz, OpenJDK 25, the seeded build of `/home/user/fortress-base42`. No run is a timing.

### Each test through the harness under walk

The last run, after the last commit, every walk test the rung renamed, changed or wrote, from an empty cache:

    COLD_CACHE=1 explorations/compile-ladder/rung-inference-walk/harness-one.sh $PWD/tmp/.../hall \
        ProjectFortress/tests/{NoDuplicatesShapesRefused,MeetRuleOverlapRefused,OprParamOverloadRefused,DottedMethodShadowsRefused,LocalFunctionNamedLikeTopLevelRefused}.{fss,test} \
        ProjectFortress/tests/DottedMethodScopeInheritance.fss ProjectFortress/tests/GenericBesidePlainTwoBounds.fss

    # harness-one 2026-12-18T16:12:50Z; tree a959a3f1a6; nproc=4; load 1.14 2.85 4.29; ...
    . interpret .../tests/NoDuplicatesShapesRefused 
     OK Saw expected refusal at load
    . interpret .../tests/GenericBesidePlainTwoBounds 
    PASS
    OK (7 tests)

Each step's file also passed the harness at its own commit (`OK (1 test)` for each of steps 2 to 9, `OK (3 tests)` for step 1's three renamed files).

`compiler_tests/OverloadedFnValue` through the compiled harness, with its two link siblings:

    ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh fnvalue ProjectFortress/compiler_tests \
        OverloadedFnValue.test OverloadedFnValueCapturedLink.test OverloadedFnValueReturnedLink.test

    . link ProjectFortress/compiler_tests/OverloadedFnValue  OK (time = 6325ms)
    . run ProjectFortress/compiler_tests/OverloadedFnValue (750ms) PASS
    OK (4 tests)

And under walk by a direct run, `bin/fortress OverloadedFnValue.fss` from a folder holding the file alone: `PASS`, exit 0.

### Each case on the three paths

Each program was run, from a folder holding it alone, as `bin/fortress P.fss`, then `bin/fortress compile P.fss` and `bin/fortress run P`, then the same two with `FORTRESS_LIBRARY=one`, each under `timeout -k 5 120`. Walk ran with the worktree's filled caches.

| program | walk | prelude | one library |
|---|---|---|---|
| `NoDuplicatesShapesRefused` | refused at `v`: 'Overloading of v(p:(FortressLibrary.ZZ32, FortressLibrary.ZZ32)) ... fails because of ambiguity in overlapping rest (...) parameters' | 'There are multiple declarations of v with the same parameter type: (ZZ32, ZZ32)', the same for `g`, 'of u ... : ()', 'of w ... : T'; 'File NoDuplicatesShapesRefused.fss has 4 errors.' | the same |
| `MeetRuleOverlapRefused` | refused at `f`: 'first parameters g:[String->ZZ32] and g:[ZZ32->ZZ32] are unrelated (neither subtype, excludes, nor equal) and no excluding pair is present' | 'Invalid overloading of f in component MeetRuleOverlapRefused', 'Invalid overloading of m2 ...'; 'has 2 errors.' | the same |
| `GenericBesidePlainTwoBounds` | `PASS` | `PASS` | `PASS` |
| `DottedMethodScopeInheritance` | the team's five lines, no failure | the same | the same |
| `OverloadedFnValue` | `PASS` | `PASS` | `PASS` |
| `OprParamOverloadRefused` | refused at O2: 'Overloading of OTIMES(self:Q[\OTIMES,OTIMES\],o:FortressLibrary.ZZ32) ... fails because their parameter lists have the same types' | 'ClassCastException: class com.sun.fortress.nodes.NamedOp cannot be cast to class com.sun.fortress.nodes.Id' (R-1366), compile exit 1 | the same |
| `DottedMethodShadowsRefused` | refused at the initialiser: 'Unification error: Closure/Constructor for m param 1 (x:String) got arg 3: ZZ32 of type ZZ32' | compiles; prints `top-level m(x: ZZ32)` (R-1511) | the same |
| `LocalFunctionNamedLikeTopLevelRefused` | 'Local function f is already declared.', exit 255 | the same; 'has 1 error.' | the same |

The W7 assertions bite on both kinds of path: a copy of `DottedMethodScopeInheritance.fss` with `tk.k(x)`'s label set to `Tk.k(x: Any)` printed, under walk and compiled on the one library, 'FAIL: J13/0:Ok.k(x: ZZ32) =/= J12/0:Tk.k(x: Any); Ok's own k runs at a ZZ32 held at Any', exit 1.

### The operator cases alone

The family holds walk to O2 only (section 3), so each case also ran alone, with the commands above. The programs, all on `OTIMES`:

    component OprO1                                component OprO2
    export Executable                              export Executable
    trait Baz[\opr OP\]                            trait Q[\opr OPA, opr OPB\]
      opr OP(self, y: ZZ32): ZZ32 = y                opr OPA(self, o: ZZ32): String = "OPA"
    end                                              opr OPB(self, o: ZZ32): String = "OPB"
    object Bar extends Baz[\OTIMES\] end           end
    opr OTIMES(a: Any, b: ZZ32): String = "..."    object O extends Q[\OTIMES, OTIMES\] end
    run(): () = do                                 run(): () = do
      n: ZZ32 = 3                                    n: ZZ32 = 3
      println(Bar OTIMES n)                          println(O OTIMES n)
      println("END")                                 println("END")
    end                                            end
    end                                            end

    component OprO3
    export Executable
    object R[\opr ODOT\](v: ZZ32)
      opr ODOT(self, o: R[\ODOT\]): ZZ32 = 1
      opr OTIMES(self, o: R[\ODOT\]): ZZ32 = 2
    end
    r = R[\OTIMES\](3)
    run(): () = do
      println(r OTIMES r)
      println("END")
    end
    end

| program | walk | prelude | one library |
|---|---|---|---|
| `OprO1` | 'Overloading of OTIMES(a:Any,b:FortressLibrary.ZZ32) ... and Baz[\opr OP\](uninstantiated)[\opr OP\].OP(self:Baz[\OP\],y:FortressLibrary.ZZ32) ... fails the Return Type Rule: the second is more specific' | compiles ('Orphaned functional method, trait Bar, fmethod Bar.OTIMES(self:Baz[\OTIMES\], y:ZZ32):ZZ32'); prints `3`, `END` | the same |
| `OprO2` | 'Overloading of OTIMES(self:Q[\OTIMES,OTIMES\],o:FortressLibrary.ZZ32) ... fails because their parameter lists have the same types' | 'Likely bug in static analysis, apparently malformed overload set not rejected for OprO2..Q[\OPA,OPB\].OPA(...)'; 'File OprO2.fss has 1 error.' | the same |
| `OprO3` | 'Overloading of OTIMES(self:R[\OTIMES\],o:R[\OTIMES\]) ... fails because their parameter lists have the same types' | 'Likely bug in static analysis, apparently malformed overload set not rejected for OprO3..R[\ODOT\].OTIMES(self:R[\ODOT\], o:R[\ODOT\]):ZZ32'; 'File OprO3.fss has 1 error.' | the same |

`OprO3` with a top-level `opr OTIMES(a: Any, b: ZZ32): String` beside `R` crashes the prelude's checker, 'ClassCastException: ... NamedOp cannot be cast to ... Id', compile exit 1: the family's crash is R-1366's, an `opr`-generic object's functional method compared with a top-level operator of its name. The design's probe of A6, `DeUnitParamDuplicate.fss`, under walk at this code: 'Overloading of f(x:()) ... and f() ... fails because their parameter lists have the same types'.

### The keys read against both libraries' compile output

Each key was read against each library's compile output with step 7's judge (`explorations/coordinator/tools/suite-compiled/judge.py`, `unmet`), as the design's section 9 gives the command; `None` is a met key:

    python3 -I -c "import sys; sys.path.insert(0,'explorations/coordinator/tools/suite-compiled'); import judge; \
        k={a:b for a,b in judge.props('ProjectFortress/tests/X.test').items() if a.startswith('load_')}; \
        print(judge.unmet(k, open('<compile output>').read()))"

| key of | walk's output | prelude | one library |
|---|---|---|---|
| `NoDuplicatesShapesRefused.test` | met | met; unmet where the count is made to read 3 | met; the same |
| `MeetRuleOverlapRefused.test` | met | met; unmet where the count is made to read 1 | met; the same |
| `OprParamOverloadRefused.test` | met | unmet: the compile crashes (R-1366) | unmet: the same |
| `DottedMethodShadowsRefused.test` | met | unmet: the program compiles (R-1511) | unmet: the same |
| `LocalFunctionNamedLikeTopLevelRefused.test` | met | met | met |

The two unmet rows are what the brief foresaw: step 7 counts these two files, and the checker's rung adds its count or words to their keys.

### Step 7's driver on the two listed programs

    explorations/coordinator/tools/suite-compiled/run.sh <a list of the two> - tmp/.../suite tmp/.../suite-out

with the list `tests/DottedMethodScopeInheritance.fss one` (the list's `InheritedMethod.fss` line) and `tests/GenericBesidePlainTwoBounds.fss prelude`, on `a03cf7699a` (16:06:26Z), whose two listed programs are those of the head:

    LISTED	2	PASS 2	FAIL 0	LEAVES 0	GONE 0
    CANDIDATES	0	JOINS 0
    EXIT=0

At the gate, with the base for `<base>`, the step maps no rename of this rung: the step's `git diff --name-status -M` pairs a deleted and an added file at git's 50 % of likeness, and the whole branch leaves `InheritedMethod.fss` and `DottedMethodScopeInheritance.fss` 44 % alike (`git diff --name-status -M30% cc98657cc4 HEAD -- ProjectFortress/tests` prints `R044` for them, `R041` for `XXXtupleTypeParam3.fss` and `NoDuplicatesShapesRefused.fss`). So `InheritedMethod.fss` prints `GONE`, which leaves the list and is not red, and `DottedMethodScopeInheritance.fss` is a candidate tried under both libraries, where it passes on each (section 2, "Each case on the three paths"), so it joins under the one library, its listed library. The step also tries the five refusal programs that the rung added or renamed under both libraries: by the keys above, `NoDuplicatesShapesRefused.fss`, `MeetRuleOverlapRefused.fss` and `LocalFunctionNamedLikeTopLevelRefused.fss` join under the one library, and `OprParamOverloadRefused.fss` and `DottedMethodShadowsRefused.fss` are counted. `GenericBesidePlainTwoBounds.fss` stays listed under the prelude and passes there.

## 3. What the runs showed beyond the cases

**Walk stops at its first refusal, and which is first.** Across names, walk refuses the first declared name whose set breaks a rule: `NoDuplicatesShapesRefused.fss` with `v` first is refused at `v`; a copy with `w` declared first is refused at `w`, 'Overloading of w ... fails because their parameter lists have the same types'. Within one name's set, the order of declaration does not decide: the operator family's three cases, all on `OTIMES`, are refused at O2 in each of four orders of the cases (O1 O2 O3, O3 O1 O2, O2 O1 O3, O3 O2), and in three runs more of the first order at four threads. So a refusal family's pairs hold walk to the first declared name's pair only where the pairs have names of their own.

**V6's walk words.** Walk refuses a varargs declaration beside one of a pair parameter by the team's check for a pair with a varargs parameter, 'fails because of ambiguity in overlapping rest (...) parameters', in the family and in the design's own probe `DeVarargsBesideLoneTuple.fss`. The design's section 6 gives "refused, same types"; the answer, a refusal, is the same.

**O3 on `OTIMES`.** With `OTIMES` for the review's `+`, restriction 2's case alone passes the checker on both libraries and stops the code generator, as restriction 1's does (R-1512): the defect NEW-U-1, below. On `+`, or beside a top-level operator of the name, R-1366's crash comes first, which the design's table gives for O3.

## 4. Where the cases belong, and the precedent search

Every home is the design's (its section 5, "The homes, and what goes into each"), narrowed by fork X17: A13 to A15 are K1's, N6 is W2's, B4 is rung C's, and K4, A9, V7 and K9 are W1's. The forms are the design's (its section 2): W7 programs that assert each call's declaration by its label, R and RF refusal programs whose keys walk's harness and step 7's judge both read. Precedents followed: the design's `DeNoDuplicatesFamily.fss` and its key for form RF; `tests/GenericMethodObjectWiderBoundNoMeetWalk.test` for a `load_exception_matches` key of `(?s).*...*` form; the skill's rule that a refusal reached only when a call runs goes in a top-level initialiser (`tests-writing.md`, "Where a test goes"), for K3 and O3. The first pair of each RF family is the one walk reaches by the least common route: V6 by the team's varargs check, which no other walk test reaches for a varargs declaration beside a tuple (the design: V1's walk refusal has no walk test), and which W1 edits in this run; M3 by arrow types, where M2's pair has twin files (the design's section 5).

W1's pushed branch (`origin/wip/rung-walk-load-check-overloads` at `e21c252f43`), read and not run: its Java diff changes none of the words that these keys name (a grep of its diff of `*.java` for 'ambiguity in overlapping rest', 'same types', 'are unrelated', 'Unification error', 'Return Type Rule'), and its expansion comparison runs only where both declarations have varargs, which V6's pair has not. The gate's walk suite on the merged tree is the check.

## 5. What the specification settles

Each case's answer is the design's, from its source (the design's section 4), and the rung changes no line of the specification. No run shows a sentence of the specification false: every path that answers otherwise than a case's source holds an open row (R-1366, R-1502, R-1511, R-1512) or the new NEW-U-1. L1 is settled as a static error by `Specification/basic/declarations.tex:426-431`, `:533` and `:582-596` and `Specification/basic/functions.tex:602-603` (`explorations/reviews/operator-diamond-local-function-2026-12-18.md`, "L1"), and both paths give the team's message. No row closes, so no `~<row>` grep of the specification applies.

F-473, the compiled overloaded function value: no sentence of it is made false. F5 and F7 pass a function of one declaration (`hAny`, `kInt`) at an overloaded function's arrow-typed parameters; F-473 speaks of an overloaded function as the value.

## 6. Points to report

1. Each rename and its test file, and each line of the team's files that changed: section 1, "The renames, and the team's lines".
2. Each family's cases by number, with each refusal program's key: section 1, "The families as written".
3. Each test through the harness under walk, each key against both libraries' compile output: section 2.
4. Step 7's run: section 2, "Step 7's driver on the two listed programs": both listed programs pass on their libraries; at the gate `InheritedMethod.fss` is `GONE` and its new name joins, git not pairing the two (44 % alike); the new programs join or are counted as the keys' table gives.
5. The drift check's places: none. The rung adds no decision site of the five kinds (a value's representation or boxing, a mangled name or naming-table entry, a dispatch arm or the declaration a call runs, a rewrite of the class loader, the code a `builtinPrimitive` binding is compiled to): it edits test programs and their keys only (`git diff --name-only cc98657cc4` lists only files under `ProjectFortress/tests/`, `ProjectFortress/compiler_tests/` and this folder).
6. A case whose answer on a path differs from the design's tables (reserved): O3's compiled failure on `OTIMES` is the code generator's 'Likely bug in static analysis', where the design's table gives the checker's 'ClassCastException: NamedOp' on `+` (section 3); the case's answer, refused by walk and not by the checker, is the design's, so O3 stays in its family (decision 4). V6's walk words differ from the design's section 6 shorthand, its answer not.
7. A refusal key that one library's compile output does not meet (reserved): `OprParamOverloadRefused.test` and `DottedMethodShadowsRefused.test` on both libraries, as the brief foresaw.
8. A listed program that fails compiled after the edit (reserved): none; both pass.
9. The files renamed, edited or added, for `STAGE_BLIND`: renamed `ProjectFortress/tests/XXXtupleTypeParam3.fss` to `NoDuplicatesShapesRefused.fss`, `ProjectFortress/tests/TwoTraitsNoMeetWalk.fss` and `.test` to `MeetRuleOverlapRefused.fss` and `.test`, `ProjectFortress/tests/InheritedMethod.fss` to `DottedMethodScopeInheritance.fss`; added `ProjectFortress/tests/NoDuplicatesShapesRefused.test`, `ProjectFortress/tests/OprParamOverloadRefused.fss` and `.test`, `ProjectFortress/tests/DottedMethodShadowsRefused.fss` and `.test`, `ProjectFortress/tests/LocalFunctionNamedLikeTopLevelRefused.fss` and `.test`; edited `ProjectFortress/tests/GenericBesidePlainTwoBounds.fss`, `ProjectFortress/compiler_tests/OverloadedFnValue.fss`; and this folder's `REPORT.md` and `record.md`.

## 7. The stages

None ran. Every path the rung changes is under `ProjectFortress/tests/`, `ProjectFortress/compiler_tests/` (a `ProjectFortress/*_tests/` folder) or `explorations/`, so neither the count stage nor the distance stage can move. No whole suite ran: the change is of test files only (the brief's "No ant testSystem"), and the demos are not reached.

## 8. Decisions

1. **V6 first in the No Duplicates family.** Chosen: walk reaches V6 by the team's varargs check, the least common route, which W1 edits in this run. Not taken: the team's `g` first, its file's order; the design probe's order `g`, `u`, `v`, `w`. Evidence: section 3; the design's section 5 (V1's walk refusal has no walk test).
2. **M3 first in the Meet Rule family, its key pinned to the arrow pair** ('first parameters g:'). Not taken: the file's old key 'are unrelated (neither subtype, excludes, nor equal)' alone, which either pair meets, so M3 would go unseen if walk stopped refusing it. Evidence: section 2.
3. **The operator family all on `OTIMES`, its key naming O2.** The brief names `OTIMES` for all three; walk then refuses O2 whatever the order (section 3), so the "least common route" rule cannot choose. Not taken: each case on an operator of its own that no library declares (`OTIMES`, `OMINUS`, `OSLASH` are undeclared by a `git grep` of `Library/` and `LibraryBuiltin/`), which would let declaration order pick O1, against the brief's words; a key naming the shared words only.
4. **O3 kept in its family.** Its compiled failure differs from the design's table only in form (section 3); walk's refusal, which the key holds, is the design's answer, and the home's runs stay green. Not taken: O3 left out as a reserved case, which would leave restriction 2 with no gated walk test.
5. **B1 on `v` and `u`, with the file's traits `Aa` and `Bb`.** Not taken: the design's `w`, which would join the file's `w(x, y)` in one overload set.
6. **K11 on a method `k`, K2's and K10's on `m`, each type named for its case (`Tm`, `Om`, `Ob`; `Tk`, `Ok`, `Pk`).** Not taken: the probes' `T`, `O`, `m` for all three, which would clash with the team's `O` and put K11's trait in K2's name's scope.
7. **F5's and F7's names.** Not taken: the probes' `f`, `h`, `k`, which the home's `run` declares as locals.
8. **One comment line each.** The team's `InheritedMethod.fss` had none and gains one that says what the family checks; the revival's `GenericBesidePlainTwoBounds.fss`, `MeetRuleOverlapRefused.fss` and `OverloadedFnValue.fss` have theirs widened to the cases added. Not taken: a comment line per case, which the skill's one-line rule rules out.
9. **Step 1's `.test` keyed on walk's refusal of `g` alone**, so that the rename commit is green on its own, widened at step 2. Not taken: the family's key in the rename commit, before the family's pairs were in.
10. **NEW-U-1 a new row**, restriction 2's case, beside R-1512, restriction 1's. Not taken: R-1512 widened to both restrictions, which would give one row two rules of the specification; no row, which would leave a measured defect unrecorded. R-1512's sentence 'Restriction 2 is not reachable while R-1366 crashes the checker' is false on `OTIMES`, so its whole new line is given.
11. **Step 7's driver with `-` for its base**, as the brief gives it, and the new programs' keys read from direct compiles. Not taken: a second driver run with the base, which tries the five new or renamed refusal programs as the gate will, a repeat of the direct compiles' judgement.
12. **The last harness run from an empty cache**, as the gate's suite runs. Not taken: the filled cache that each step's run used, under which walk skips its checks against the library's declarations (R-342), which none of the cases needs.

## 9. Defects, and the home of each

- NEW-U-1, the compiled checker accepts an operator parameter given the name of another operator method of its type (restriction 2), and the code generator stops: home 3, a ledger row, deferred to the checker's rung (the design's C3), its probe the program of section 2, "The operator cases alone", committed as `probes/OprO3.fss` beside this report (the skeptic's). No gated test holds the case on either path, by fork X18's rule that a case a defect breaks waits for the rung that fixes it: walk refuses it at load, but `tests/OprParamOverloadRefused.fss` is keyed on walk's refusal of O2, at which walk stops first, so it holds O2 alone under walk.
- The compiled halves of K3 (R-1511), O1 (R-1502), O2 (R-1512) and the family's crash (R-1366): open rows, which keep their probes; the new programs' keys hold K3's and O2's walk halves, and no key holds O1's or O3's, since walk stops at O2 first. K3's case inside an object is R-1336, R-1511's sibling (`record.md`). The family's crash is R-1366's shape at an `opr`-generic object's functional method beside a top-level operator, a note for R-1366.
- No defect is known here only from reading.

## 10. Sentences made false

Of the specification: none. Of the record: R-1512's notes, 'Restriction 2 is not reachable while R-1366 crashes the checker' (`explorations/fortress-gap-ledger.md:791`), false where the actual operator is one that no other declaration of the program names; its new line is in `record.md`. Of the design: its section 6 row for V6, "refused, same types" under walk (`explorations/reviews/dispatch-edge-suite-2026-12-17.md:324`), and its O3 row, "P O 'ClassCastException: NamedOp'" (`:216`), which holds on `+` and not on `OTIMES`. Of the skill: `interpreter.md`, "What walk checks", lists two messages of the team's check for "a pair with a varargs parameter" and lacks the third, 'fails because of ambiguity in overlapping rest (...) parameters' (`.claude/skills/fortress-repo/references/interpreter.md:72-73`).
