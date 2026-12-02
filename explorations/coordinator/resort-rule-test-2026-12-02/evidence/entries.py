# The 41 entries of the re-sort rule test (2026-12-02), each as the rules make it.
# Fields of an entry:
#   id       the entry's number
#   subject  a few words that name it on the page
#   source   where the brief takes it from: 'sample' (the experiment's 30), 'seven' (one of the seven
#            that the map keeps whole across subjects), 'pilot' (the map's pilot, first round)
#   result   what it becomes, in a few words
#   new      list of (label, sources, text): label is the entry's number or 'new entry';
#            sources are the entries whose current text the new text is compared with for the marks;
#            text is the whole new line in the record's form, without the leading '- '
#   moves    where each claim that leaves goes
#   why      what changed and why
#   rules    which rule failed or did not decide on it, and how
ENTRIES = []
def E(**kw): ENTRIES.append(kw)

E(id='F-19', subject="the specification's parallel evaluation", source='seven',
  result='Split in two: the specification\'s rule stays; walk\'s tasks go to a new entry; the compiled forks go to F-350.',
  new=[('F-19', ['F-19'], r'''F-19 **By the specification, the iterations of a `for` loop, the elements of a tuple, and the arguments of a call or an operator may run in parallel, and a program must assume that they do.** A `for` loop is sequential only if every generator is, as `seq(g)` or `sequential(g)` makes it. An implementation may also run them one after another (`evaluation/parallelism.tex:95-97`), so a program cannot count on parallel runs either. By grep, no program under `explorations/`, the model programs and the probes, writes `spawn`, which starts an explicit thread, or an `also do` block, so their parallelism comes only from loops, tuples and arguments. The revival's tests under `ProjectFortress/` write both. Source: `Specification/basic/expressions/for.tex:28-32`, `tuple-expr.tex:23-24`, `operator-app.tex:58-59`, `evaluation/parallelism.tex:57-87`.'''),
       ('new entry', ['F-19'], r'''F-new **Under walk, every block of a split range is a task, and the elements of a tuple, the operands of an operator and the arguments of a call start a task only where `TupleTask.worthSpawning` judges it worth it.**''')],
  moves=[
    "Walk's tasks, `TupleTask.worthSpawning` and \"every such block is a task\": to a new entry. The subject, walk's task spawning, has no owner entry. F-19 gives these claims no evidence and no report section of their own, and the checks of 2026-11-24 left \"every block is a task\" unsettled.",
    "Compiled, the first block runs in place and each other block forks where `BaseTask.forkIfProfitable` judges it worth it; the compiler prelude's `parloop` splits down to `FORTRESS_LOOP_CHUNK`, 1 by default: to F-350, the owner of the compiled forks, which lacks it.",
    "The analyzer counts no call of a function declared later in the file (R-987): to F-350, which holds R-982 and lacks R-987.",
    "A `for` loop over a range without `seq` runs by splitting the range into `do … also do … end` blocks, and a range with a stride splits down to single elements: to F-350, beside its grain of 16.",
    "Walk's library splits a `ZZ32` range into chunks of at most 16 elements; compiled arguments fork where `ParallelismAnalyzer` marked the argument tuple, with their joins; R-982: cut. F-350 states each.",
    "`FORTRESS_THREADS` sizes the pool: cut. The `fortress-repo` skill states it.",
  ],
  why=[
    "The map keeps F-19 whole, under its subject \"the code generator: forking and the range grain\". That subject joins six labels of the claims files: the specification's rule, walk's tasks, the compiled forks, the library's range split, the parallel shape at microGPT's sizes and the programs. Kept whole, the entry's opening, the specification's rule, is not the main claim of the map's subject, which F-350 owns.",
    "So the split follows the claims files: each claim on another path leaves. The specification's rule keeps what it means for the programs, a sentence that serves it.",
    "No back-pointer is left in F-19 to where the claims went: the openings, loaded as an index, find F-350 and the new entry.",
  ],
  rules=[
    "The split, \"by the sorting map\": two readings. The map's subject keeps F-19 whole; the claims files give five subjects. The claims files' reading was taken.",
    "The split, \"moves to that subject's owner entry\": no answer. Walk's task spawning has no owner entry. A new entry was made.",
    "The shape, \"evidence\": the new entry has none, since F-19 gave none for those claims. The record's form asks every entry for its test or its command.",
  ])

E(id='F-44', subject='the instantiation exclusion rule', source='seven',
  result='Kept whole, as the map says; two defects cut to pointers; a dead probe name and a copied gate value cut.',
  new=[('F-44', ['F-44'], r'''F-44 **The compiled checker enforces the multiple instantiation exclusion rule and relies on it, and the one library meets the rule.** The rule: no type extends two different instantiations of one generic trait. F-48 gives the kinds of static argument that the rule compares. The checker's Return Type Rule relies on it: with the rule relaxed alone, a program passes the checker and dies with `IncompatibleClassChangeError` (`OverloadingOracle.scala:81-105`). The team's JVM type mapping relies on it too: no closure of extends lists names one generic at two static arguments, so the class that template expansion makes for an instantiation carries the type relations over as Java ones (`Papers/Implementation/TypeMapping.tex:125`, read). Besides the flat number tower of P-43, the library meets it by three changes: `TotalComparison` extends `Comparison` and `StandardMinMax[\TotalComparison\]`, no longer `StandardTotalOrder[\TotalComparison\]`; `AnyMaybe` extends `AnyUniqueItem` alone, no longer `Equality[\AnyMaybe\]` beside it; and `andCondCombine` chooses `andRelCond` by a `typecase`, in place of a second `ANDCOND`. Open: walk applies no instantiation exclusion (R-416); under walk, a program's `p1 ANDCOND p2` of two relational predicates is not a relational predicate (R-458). P-43 keeps the rule. Detail: `reviews/multiple-instantiation-exclusion.md` sections 1 to 3; `Library/FortressLibrary.fsi` (`TotalComparison`, `AnyMaybe`) and `Library/FortressLibrary.fss` (`andCondCombine`).''')],
  moves=[
    "Walk accepts a type that extends two instantiations, and its overloading check does not count them as excluding: to R-416, which holds it. The entry keeps the pointer.",
    "\"conditions built from a relation over a generator, which `filter` fuses\": to R-458, which holds it. The entry keeps the pointer.",
    "The probe `ProbeMIEPick`: cut. A cleaning commit removed it from the tree; the report section holds the probe's result.",
    "\"The distance holds no exclusion error (F-53)\": cut. F-53 states the distance, 0.",
  ],
  why=[
    "The claims files put the library's three changes and walk's lack of the rule under other subjects. The map joins them into \"the checker: instantiation exclusion\". Here the map's reading was kept: the library's changes follow from the rule that the checker enforces, and walk's lack of it is an open defect, named by its row.",
    "Both rows that take the cut text already hold it. Their notes are full: R-416 has 0 characters left, R-458 has 1.",
  ],
  rules=[
    "The split, \"by the sorting map\": two readings again; the map's reading was taken, since the claims are one rule and what follows from it.",
    "The cut: no rule covers a cited thing that is gone. The probe's name was cut as not needed.",
  ])

E(id='F-54', subject='the classes of the distance', source='sample',
  result='Retired: its one claim of its own goes to F-53; the rest repeats F-53.',
  new=[],
  moves=[
    "The `#class` rows of a gate's `distance.txt` (X1, BR, OT), `classify.py` and \"at a distance of 0 there are none\", with its report section `perf-probes/prelude/distance-triage.md` section 2: to F-53, in place of F-53's pointer \"(F-54)\".",
    "\"F-53 gives the last gate's total\": cut, a pointer to the receiving entry.",
    "\"'#crash none': `Char` to its end (F-334), `FortressLibrary` too (F-233)\": cut. F-53 states both.",
    "`reviews/batch-28-review.md`, section 1: cut with the claims that F-53 already states.",
  ],
  why=[
    "The map merges F-54 into F-53. Under the split rule each claim moves to its subject's owner, F-53, and the entry is left empty.",
    "Pointers to F-54 stand in F-53 and in other files of the record: by `git grep -l -w` at the base, 3 other lines of FACTS and 241 files of the tree, most of them landing records and briefs of past batches.",
  ],
  rules=[
    "The split: no answer for an entry whose every claim leaves. Nothing says that its number is retired, or what becomes of the pointers to it.",
  ])

E(id='F-67', subject="the checker's sizes", source='sample',
  result='Kept; a claim that F-48 owns cut; a restated claim of F-146 cut to a pointer; a defect named by its row.',
  new=[('F-67', ['F-67'], r'''F-67 **The compiled type checker checks `nat` and `int` static parameters.** A size is a size parameter's name, a literal or an operation on sizes; F-146 gives when two sizes are equal. A call that leaves a size unknown is refused, "Could not infer static argument ... without context"; F-69 gives when an overload set is refused and when it is not. Open: the checker refuses to infer a `bool`, `dim` or `unit` static argument (R-307, `XXXNatBoolChecker`). It builds P-40. Gated by `compiler_tests/NatInferredChecker`, `NatWrittenChecker`, `NatMethodChecker`, `NatExportChecker` and `XXXNatMismatchChecker`. Detail: `compile-ladder/rung-nat-checker/REPORT.md` section 1.''')],
  moves=[
    "\"It does not compare `bool` arguments, so `object F extends { Flag[\\true\\], Flag[\\false\\] }` ... passes it, and code generation then stops on it (row 406, open, a part of P-40 still to build)\": cut. F-48 states it with R-406 and its test; the plan words go with it.",
    "\"Two sizes are equal when their written forms are, once each operation on numerals is computed, so `2 3` equals `6` but `m n` does not equal `n m`\": cut to a pointer. F-146 owns it.",
  ],
  why=[
    "The refusal to infer a `bool` was stated as a property with an `XXX` test and no row. It is R-307's claim, so it is named as an open defect.",
    "The rest is one subject, the checker's sizes, as the map says.",
  ],
  rules=[
    "The split, \"a defect's description goes to its ledger row\": no answer when the entry names no row. Here R-307 was found by its words; the rule does not ask the writer to look.",
    "The split, \"each thing in its one home\": decided. A claim that another entry owns is cut to a pointer, as a row's restatement is.",
  ])

E(id='F-78', subject="the checker's instance of an unfixed type parameter", source='sample',
  result='Kept; the opening cut to its main claim; a row\'s cause and a closed row cut.',
  new=[('F-78', ['F-78'], r'''F-78 **The compiled checker instantiates a type parameter that nothing at a call fixes at the intersection of its upper bounds, never `BottomType`.** An argument of intersection type fixes a parameter at the whole intersection, not at one conjunct. Where the call has an expected type, it tries a call by subtyping without the expected type first, and its attempts come in this order: subtyping without the expected type, kept when its result converts to it; subtyping with the expected type; coercion with it; and coercion without it. The second lets a call whose untyped function argument only the expected type fixes type-check (R-507). Open: such an instance at an intersection type dies as it loads (R-559). It builds P-48 and P-49: P-49 decides the first and the third attempt; the second and the fourth are an agent's choice, the instance-bound rung's (its decision record, D4). Gated by `compiler_tests/InferResultOnly*` and `InferContextKeepsFit`. Detail: `compile-ladder/rung-instance-bound/REPORT.md` sections 1 and 7; the order, by reading, `compile-ladder/rung-instance-bound/decision-record.md`, D4, and `scala_src/typechecker/impls/Functionals.scala:962-966`.''')],
  moves=[
    "\"since the coercion attempt cannot check such an argument\": to R-507, which holds this cause.",
    "\"The run time has no class for an intersection type\": to R-559, which holds the cause. The entry keeps the verdict and the row.",
    "\"(row 541)\", a fixed row: cut. The property it carried stays.",
  ],
  why=[
    "The opening joined two claims by \"and\": the instance at the bounds, and the first attempt of the order. The order is the body's, so the opening keeps the first claim alone.",
    "The checks of 2026-11-24 found that `Functionals.scala:962-966` does not hold the order. No rule re-reads a citation, so it stays, flagged here.",
  ],
  rules=[
    "Bare verdicts against mechanism: two readings. \"The second lets a call ... type-check\" is how the order works, and its reason is R-507's cause. The route was kept and the cause cut.",
    "The cut: no answer for a closed row's number. It was cut, and the property kept.",
  ])

E(id='F-90', subject="the library's declarations that the checker accepts", source='seven',
  result='Split: the array and matrix declarations stay; the string and rational claims go to their owners; a plan, a row\'s cause and a false pointer cut.',
  new=[('F-90', ['F-90'], r'''F-90 **In the interpreter's library, several array and matrix declarations and `SUFFIX_SUM` are written so that the compiled checker accepts them.** `__DefaultVector`, `__DefaultMatrix` and `TransposedMatrix` declare the array family's bound `T extends { Number, MultiplicativeRing[\T\] }`, which F-151 owns; `__immutableFactory1` is declared to answer an `ImmutableArray1` (its branch for lowest index 0 is cast to that type, F-264); `__ImmutableSubArray1` has no `put`; `Matrix`'s `mul` writes its two parallel calls as a parallel `do … also do … end` block, typed `()`; and `TransposedMatrix`'s `add`, `subtract` and `negate` call `Matrix`'s operators. The unary operator `SUFFIX_SUM` on a `ZZ32` array (`FortressLibrary.fsi`) loops over `seq((0 # (|x| - 1)).reverse)`, not over a strided range (R-661). Under walk, `tests/TransposedMatrixAndFreeze.fss` checks the values of `mul`, of the factory's callers `replica` and `freeze`, of the sub-array and of the transposed arithmetic, and `tests/IntegerOrderNumerals.fss` checks `SUFFIX_SUM`'s. Detail: `compile-ladder/rung-library-slips/REPORT.md` sections 1 and 6.''')],
  moves=[
    "`String`'s `left` and `right` answer `Just(c)` (P-53), with `tests/StringPieces.fss`: to F-83, the map's owner of the library's strings.",
    "`QQ`'s `ceiling` and `truncate` raise `DivisionByZero` at +∞, −∞ and 0/0, P-54's present rule, with `tests/NumberOrderListDeclarations.fss`: to F-131, the owner of the subject into which the map joins the rationals.",
    "\"P-54's later change, after the switch-over, is still to build\": cut. P-54 holds it.",
    "\"since a strided range `a:b:c` is declared `Range[\\ZZ32\\]`, which is no generator, so the checker refuses `seq(a:b:c)`\": to R-661, which holds it.",
    "\"No test covers the bound\": to F-151, with the bound that it limits.",
    "\"The distance stage shows that the checker accepts these declarations: none of its sites is in them (F-53, which lists the five)\": cut. F-53 states the distance, 0, and lists no five.",
    "\"once a tuple typed `((), ())`\": cut, history.",
  ],
  why=[
    "The opening held the whole list, 678 characters. The rule keeps the main claim there, so the list moves into the body.",
    "The map keeps F-90 whole and sends the `String` claim to the history and the `QQ` claim to the plans. Both are present properties of the library, so they move to their owners instead. The claims files hold four subjects, joined only by one rung's change.",
  ],
  rules=[
    "The split, \"by the sorting map\": two readings; the claims files' reading was taken for the strings and the rationals.",
    "The map's dispositions against the shape: failed. The map sends two present properties to the history and the plans; the shape keeps them.",
    "The shape, \"the opening states the main claim\": no answer for an opening that is a list. Its shared claim was kept as the opening.",
  ])

E(id='F-102', subject="`XXX` tests in walk's corpus", source='pilot',
  result='Kept; a wrong pointer replaced; takes a claim from F-108.',
  new=[('F-102', ['F-102', 'F-108'], r'''F-102 **An `XXX*.fss` in the interpreter corpus is a gated expected-failure test.** The compiled corpora's rule differs (F-103). `SystemJUTest` marks a file of `ProjectFortress/tests/` whose name starts with `XXX` as one that must fail, and the suite goes red when it passes. The harness reads only that the `XXX` test fails, not its message, and no gate stage compares the message (P-103). Such a test needs a `.test` file only to name a refusal at load, as any program of `tests/` does (F-383: walk's harness and its `load_` keys). An `XXX` test that imports an api with its component, as `XXXImportImportCollision.fss` does, takes them from `ProjectFortress/test_library/`, so it needs no new api folder. Source: `ProjectFortress/src/com/sun/fortress/tests/unit_tests/FileTests.java:784-786` and `:395-413`; the `fortress-repo` skill's `tests-writing.md`, "How `XXX` works".''')],
  moves=[
    "\"(F-29: walk's load check and its `load_exception_contains` key)\": replaced by F-383. The checks of 2026-11-24 found that F-29 does not hold the key, and F-383 does.",
  ],
  why=[
    "It takes F-108's claim on the harness, as the map and the pilot say.",
    "The limit, that the compiled corpora differ, comes first, by the shape's order.",
  ],
  rules=[
    "The cut and the split: no step fixes a pointer that the checks found wrong. It was replaced, which goes beyond the rules' words.",
  ])

E(id='F-103', subject='`XXX` tests in the compiled corpora', source='pilot',
  result='Kept; takes F-383\'s claim on compiled refusal tests.',
  new=[('F-103', ['F-103', 'F-383'], r'''F-103 **The `XXX` expected-failure mechanism in `compiler_tests/` and `library_tests/` cannot express, in one `.test` file, a program that compiles and then fails at run time.** The `XXX` prefix of a `.test` file's name makes every command that the file drives a must-fail. So such a defect needs two `.test` files over one component: a plain-named file that drives `link`, and an `XXX` file that drives `run` (the `fortress-repo` skill's `tests-writing.md`, "Writing an `XXX` test"). A compile-stage failure needs one `XXX` compile test, green when the compile refuses as its keys expect: a plain-named compile test is red whenever the compile reports errors. An `XXX` compile test with a `compile_err_contains` key whose program compiles is red: "Saw wrong failure". Detail: `explorations/compile-ladder/rung-tryatomic/REPORT.md`, "The measured defect, and its home".''')],
  moves=[],
  why=[
    "F-383's claim on compiled refusal tests is F-103's subject, as the pilot found.",
    "The entry names no evidence of its own, only its report section. The record's form asks for a test or a command; the shape lists evidence only where the entry has it.",
  ],
  rules=[
    "The shape, \"each part the entry has\": evidence is optional in the shape and required by the record's form. Nothing was added.",
  ])

E(id='F-108', subject="the order in walk's ambiguity message", source='sample',
  result='Retired: its claims are R-430\'s defect and one claim on the harness, which goes to F-102.',
  new=[],
  moves=[
    "The order varies from run to run, as `bin/fortress` and the suites run walk: R-430's claim, which holds it.",
    "With `-XX:+UseSerialGC -XX:TieredStopAtLevel=1 -XX:ActiveProcessorCount=1` set together, the order is fixed for a given library, and a library edit can flip it; which flag does it is not known: to R-430. Its notes name them only as \"F-108's three JVM flags\", and have 1 character left: `ledger.py note 430 ... --check` refuses the 211-character note. The move needs a rewrite that cuts the row's notes.",
    "\"The harness reads only that the `XXX` test fails, not the order ... no gate stage compares the message (P-103)\": to F-102.",
    "\"Evidence: observed: `compile-ladder/rung-wrap-operators/JUDGE.md` sections 3 to 5\": to R-430, with the flags.",
  ],
  why=[
    "The opening states R-430's defect, and the body its conditions. By the split rule a defect's description goes to its row, so the entry is left empty.",
    "The map keeps F-108 as an entry beside F-232 and sends only its harness claim to F-102.",
    "R-430 cites F-108 by number. Once F-108 is retired, that pointer from a row into FACTS dangles.",
  ],
  rules=[
    "The split, \"a defect's description goes to its ledger row\": failed here. The row has no room for the text the entry holds and the row lacks.",
    "The split: no answer for an entry whose every claim leaves, nor for a row that points to it.",
  ])

E(id='F-111', subject='what can move the count and distance stages', source='pilot',
  result='Kept; a sentence false today cut as detail; the route kept; the limit first.',
  new=[('F-111', ['F-111'], r'''F-111 **The checker-count and distance stages read only the compiler's phases, so an edit under `Specification/`, `Documentation/`, the test corpora, walk's evaluator and natives (`interpreter/evaluator/`, `interpreter/glue/`), or `explorations/` outside the stages' own folders cannot move their counts.** The stages' own folders are `explorations/coordinator/tools/checker-count/` and `distance/`. The library names walk's natives in strings: a glue class, which only walk resolves, or a helper of `nativeHelpers/`, which the stages read through the compiled path's rewrite at the parse as a call checked against the helper's Java signature (F-298, F-299). Both stages run the compiled checker on the interpreter's library, not on the tests, through `Shell.compilerPhases` and `PhaseOrder.compilerPhaseOrder`. None of these phases is walk's own: walk's `OVERLOADREWRITE_FOR_INTERPRETER` is not among them, and walk's evaluator is not a phase. Compiler code that names walk's classes, such as `SimpleClassLoader`, was read and does not change what the checker reports. Evidence: read in the code, not measured: `checker-count/WorldFlip.java:25` and `:42`; `distance/DistanceMulti.java:40-43` and `distance/run.sh:127`; `compiler/phases/PhaseOrder.java:125-147`.''')],
  moves=[
    "\"The count stage calls `Shell.compilerPhases` with `PhaseOrder.compilerPhaseOrder`. The distance stage calls it with that list's first six phases, up to the type check\": cut. The checks found it false today (the count stage now also stops after the type check); the route, the two names, stays.",
  ],
  why=[
    "The helper of `nativeHelpers/` is what an edit outside the opening's list can move, so it is the entry's limit and comes first.",
    "`WorldFlip.java:25` and `:42` moved; no rule re-reads a citation, so they stay, flagged here.",
  ],
  rules=[
    "Mechanism: decided. The route and the classes stay, the call's detail goes.",
    "The cut: no step for a claim the checks found false. Here the cut of detail removed it by chance.",
  ])

E(id='F-130', subject='the wrapping operators', source='seven',
  result='Kept; the generator\'s two sentences are R-700\'s cause and go to the row.',
  new=[('F-130', ['F-130'], r'''F-130 **The specification's wrapping operators ∔, ∸ and ⨰ are declared in the interpreter's library, and the library bodies and team tests that meant to wrap use them.** Open: the compiler prelude's ∔ and ∸ saturate, and it declares no ⨰ (R-348); one library body, `Random`'s `LinearCongruential`, uses them where wrapping is wrong (R-700). It builds P-73. Gated by `tests/WrapOperatorsRungD.fss`. Detail: `compile-ladder/rung-wrap-operators/REPORT.md` section 2; their users, `reviews/wrap-dependent-code.md`.''')],
  moves=[
    "\"`Random`'s `LinearCongruential` computes `(mult DOTTIMES widen(state)) DOTPLUS add` and only then takes `MOD modulus`. So it agrees with the true state only where no step overflows or where the modulus divides 2^width of its type `N`\": to R-700, whose claim and notes hold it.",
    "\"The library builds it only with the modulus 2^48, where it is right\": to R-700, whose notes hold it.",
    "\"by reading, not run\": to R-700.",
  ],
  why=[
    "The claims files give the generator a subject of its own. Read against R-700, its two sentences are that row's cause and its reach, so the bare-verdict rule moves them, and the subject question does not arise.",
  ],
  rules=[
    "Bare verdicts: decided. The row holds the message, the cause and the reach.",
    "The split, \"by the sorting map\": not needed here, since the bare-verdict rule settles the second subject.",
  ])

E(id='F-141', subject="walk's instance of an unfixed type parameter", source='pilot',
  result='Kept and takes F-143; its reduction claim and the coordinator\'s call go to F-228; row messages cut.',
  new=[('F-141', ['F-141', 'F-143'], r'''F-141 **Under `walk`, a type parameter that nothing at a call fixes takes its declared bound.** A lone one with no narrowest candidate takes its bound where every argument is below it; a lone type parameter is one that is the whole declared type of some argument and that no other argument fixes (F-137); where some argument is not below its bound, it takes the arguments' join. A type parameter that the declared parameter types mention only in function domains, an odd number of arrows deep and never inside a static argument, as `T` in `g: T -> ZZ32`, is bounded by the arguments only from above. Where nothing bounds it from below, it takes the meet of its declared bound and the bounds that the arguments place on it. A type parameter whose bound mentions itself, an F-bound, as in `mk[\T extends Cmp[\T\]\]()`, is left open. The open type, printed `OPEN`, is below every type, and every value matches it. Where overloads are compared, a tuple, arrow or generic type that holds the open type admits no more than it would at `BottomType` (R-663, contested). F-228 gives a reduction's or a comprehension's instance. Open, each with an expected failure: two bounds that walk cannot meet (R-591); a bound only from above that mentions another static parameter, which keeps `Bottom` (walk's `BottomType`) (R-612); two upper bounds from two function arguments that walk cannot meet, which fail the call (R-616); a parameter that only the result of a function expression with no declared return type fixes, which takes `Bottom` (R-587); a generic passed over at dispatch when its arguments have several minimal common supertypes (R-589); a list comprehension written at an open parameter, which ends in `CastError` (R-825, contested). Two more rules are defaults of the walk-instance rung's decision record. First, a parameter that only another fixed parameter's bound mentions takes that parameter's instance, not its own bound (D3, R-592). Second, a lone one whose bound mentions a static parameter has the arguments' supertypes among its candidates, and so takes their narrowest common supertype, never its bound (D5). It builds P-48. Gated by `tests/Infer*Walk.fss`, `OpenTupleDispatchWalk.fss` and `OpenParameterListComprehensionWalk.fss`. Detail: `compile-ladder/rung-walk-instance/REPORT.md` section 2 and its `decision-record.md` section 2; `compile-ladder/rung-walk-elements/REPORT.md` section 1; `compile-ladder/rung-walk-meet/REPORT.md` section 1; `compile-ladder/rung-walk-open-param/REPORT.md` sections 1 and 11.''')],
  moves=[
    "\"A reduction or comprehension that writes no static argument fixes its big operator's parameter by the declared type of its value, else by its elements' join (F-228)\": cut to a pointer. F-228 states it.",
    "\"That rule is the coordinator's call\": to F-228, with the rule it qualifies.",
    "D3's example, \"`ap[\\T, A extends T\\](a: A)` gives `T` the type of `a`\": to R-592, a row of class \"deliberate (walk)\", which holds it.",
    "\"whose repair changes which declaration runs, the curator's to decide\": to R-589, whose notes hold it.",
    "From F-143, the example \"beside `pick(x: Any)`, `pick(x: (T,T))` does not take `(1, 2)`, though a lone `one(x: (T,T))` does\": to R-663, whose claim it is.",
    "From F-143, the cast at `List.fss:179`: to R-825, which places it at `CovariantCollection.fss:17`; the entry's citation was stale.",
    "From F-143, the empty `SUM` or `PROD` (R-716) and \"the open parameter reaches a reduction only where neither fixes it\": cut. F-228 states both.",
    "From F-143, the skeptic's probe, \"a method declared over `T` in an object whose `T` stayed open was the most specific one\": cut. Observed once, no test; the report holds it.",
  ],
  why=[
    "The opening joined two rules by \"and\"; the lone parameter's rule is a further claim and goes to the body.",
    "F-143 is the exception to this entry's rule, as the map says, so the two become one entry.",
    "R-663 and R-825 are contested: whether the behaviour is the rule or a defect is open. The entry keeps it as a limit, with the row, and the row keeps the example.",
  ],
  rules=[
    "The split, \"a worker's choice stays\" against \"a claim takes its own conditions ... with it\": two readings. The coordinator's call moved with its rule to F-228.",
    "The split: no answer for a choice that the ledger also holds, as R-592's class \"deliberate\" does.",
    "The split: no answer for a contested row. The behaviour was kept as a limit.",
    "The shape: no part for further claims; they come first in the body.",
  ])

E(id='F-143', subject="walk's open F-bounded parameter", source='sample',
  result='Retired: merged into F-141, as the map says; its reduction claims are F-228\'s.',
  new=[],
  moves=[
    "The F-bound rule, its open type, the overload comparison (R-663) and the list comprehension (R-825), with the two tests and the report section: to F-141 (see F-141's item).",
    "The reduction claims and R-716: cut. F-228 states them.",
    "The skeptic's probe: cut. Observed once, no test.",
  ],
  why=[
    "Pointers to F-143 stand in other entries and rows: R-663's notes say \"F-143 records the rule\", and R-716's notes cite it. By `git grep -l -w` at the base, 228 files of the tree name it, among them four other lines of FACTS, two rows and one file of the skills.",
  ],
  rules=[
    "The split: no answer for an entry whose every claim leaves, nor for the rows that point to it.",
  ])

E(id='F-157', subject='the idiom for an array view', source='sample',
  result='Kept; two measurements that two positive rows hold cut to pointers; a limit kept that the map sends to the history.',
  new=[('F-157', ['F-157'], r'''F-157 **An array is a trait with `get` and `put`, and a view is an object that implements it over other storage; this is the language's own idiom for a view of a runtime shape, as the library's own `TransposedMatrix` is.** Under walk, a subtype of `Matrix` that overrides `mul` gets its own product through the library's `Matrix` juxtaposition and `DOT`, which forward to `mul`; the override was measured under walk only. It needs no api line, since walk dispatches the method on the receiver's run-time type. Views through the library cost more under walk: a row slice (R-298) and a diagonal as a plain `Matrix` view (R-299). Detail: `reviews/c4-flatarrays-review.md` section 1 (the idiom); `run-c4/probes/vocabulary/diag-override.md`, "Result" (the override).''')],
  moves=[
    "\"the row slice `m[i,:]` took five times as long as a six-line user view\": to R-298, which holds it (0 characters of notes left).",
    "\"13 times as long as a row-scaling operator at n = 16, and 58 to 63 times at n = 64 (row 299, which says 54)\": to R-299, with `diag-override.md`, \"Timings against row 299\". The row says 13 to 54 times; the entry's 58 to 63 is a correction the row lacks, and its notes have 5 characters left.",
    "\"In two measurements under walk at `b176a4b79`\": with the measurements, to the rows.",
  ],
  why=[
    "R-298 and R-299 are POSITIVE-VERIFIED: measurements, not defects. The curator's rule of 2026-11-30 says that facts that repeat open ledger rows leave FACTS, and positive rows are open, so the restatement was cut.",
    "\"The override was measured under walk only\" is a limit. The map labels it history and sends it out.",
  ],
  rules=[
    "The split, \"a defect's description goes to its ledger row\": no answer for a positive row's measurement. Taken as the same.",
    "The split: failed in practice. R-299 cannot take the entry's correction as a note.",
    "The map's dispositions against the shape: failed; the map cuts a limit.",
  ])

E(id='F-163', subject='the two copies of the specification', source='seven',
  result='Kept whole; reordered. The map calls it not about the tree; the rules have no such disposition.',
  new=[('F-163', ['F-163'], r'''F-163 **Of the two copies of the specification, `Specification/` is the one to search and change; `Specification-1.0-frozen/` is byte for byte the Working Draft of 2011-02-02, and only its `fortress.1.0.pdf` is the 1.0 text.** A third text, the team's unfinished restart, is later on some topics (F-166). In the frozen copy, Appendix I, the changes appendix, is a stub that the team left; in `Specification/` it holds the revival's changes (P-96). `Specification/fortress.pdf` is a draft build, so the team's `\note` boxes print. The `fortress-repo` skill's `references/specification.md` says how to cite and change each copy. `git diff --quiet 2f8b4331a:Specification c02fa44d0:Specification-1.0-frozen` succeeds; `2f8b4331a` is the team's last commit of the draft (2011-02-02). Detail: `reviews/spec-change-form.md` sections 5 and 7.''')],
  moves=[],
  why=[
    "The map's disposition is \"not about the tree\", since the skill says how to cite each copy. Its claims that the frozen copy is the draft byte for byte and that Appendix I differs are about the tree; the first claim, which copy to search and change, is a rule of work.",
    "The rules have no disposition for an entry not about the tree, and none for a rule of work. Kept, with the limit first.",
  ],
  rules=[
    "The split: no answer for a rule of work in FACTS, or for the map's \"not about the tree\".",
    "The split, \"by the sorting map\": the claims files give Appendix I and the restart their own subjects; kept here, as limits and a pointer.",
  ])

E(id='F-174', subject="the specification's overloading model", source='sample',
  result='Split: the checker\'s claims go to F-75; the five rows cut to pointers.',
  new=[('F-174', ['F-174'], r'''F-174 **The specification states the type group's 2011 overloading model: declarations of one name may differ in their static parameters, and a declaration with static parameters is read as one declaration over all its instances within its bounds.** The section "Declarations with Static Parameters" states the OOPSLA 2011 paper's three rules: No Duplicates, Return Type and Meet. It gives one more restriction as the compiled path's, not the language's. Where one generic declaration is more specific than another with as many static parameters, the two must declare them of the same kinds, position by position. Also, the more specific one's return type must be a subtype of the other's when their static parameters are matched by position. The section "Principles of Overloading" forbids overloading a functional whose single parameter's type is a type parameter with the bound `Any` written, as `T extends Any`. A type parameter with no `extends` clause, whose bound is also `Any`, is exempt. Neither path runs every set that the rules allow. Appendix I's entry "Overloading with static parameters" names the sets that each path fails. Open: R-1048 (the checker), R-537 (the code generator), R-539, R-779 and R-780 (walk). It states P-45 and P-42. Detail: `Specification/advanced/overloading.tex:134-150` and `:531-674`; `compile-ladder/rung-spec-overloading/decision-record.md` sections 3 and 4.''')],
  moves=[
    "\"so the checker refuses an override whose return type reorders its static parameters (row 398, fixed)\": cut. F-75 states the positional rule, with `XXXOverloadPermutedStaticParams`.",
    "\"Both paths refuse such an overload: the checker in `OverloadingChecker.checkBoundAny`, and walk since row 534's fix\": to F-75, as the map sends it. Walk's half then sits in an entry of the checker: walk's refusal has no owner entry.",
    "The five rows' examples, such as `ident[\\T\\](x: T): T` beside `ident(x: (Circle, Circle)): (Circle, Circle)`, and each failure's path and message: to R-1048, R-537, R-539, R-779 and R-780, which hold them.",
  ],
  why=[
    "The entry is the owner of the specification's overloading model; its claims on the checker leave, as the map says.",
    "The rows stay as pointers, a few words each, beside Appendix I's entry that names them.",
  ],
  rules=[
    "The split, \"moves to that subject's owner entry\": no answer for walk's half of a sentence whose checker half has an owner.",
    "The split, \"a claim is one thing that can be true or false on its own\": decided. \"Both paths refuse\" is two claims.",
  ])

E(id='F-179', subject='the two copies of tasks and transactions', source='pilot',
  result='Stays as it is.',
  new=[('F-179', ['F-179'], r'''F-179 **Tasks and transactions are implemented twice, in `interpreter/evaluator/` and in `runtimeSystem/`, independently.** A fix in one copy does not reach the other: R-302's fix is in the compiled copy only. Detail: `coordinator/map/modules-and-phases.md`, "B.11 The runtime".''')],
  moves=[],
  why=[
    "One subject. R-302 is closed, but here it is the entry's evidence, so it stays.",
  ],
  rules=[
    "The cut: no answer for a closed row; kept here as evidence.",
  ])

E(id='F-228', subject="walk's instance of a reduction", source='pilot',
  result='Kept; takes the coordinator\'s call from F-141; one library claim goes to F-59; row messages cut.',
  new=[('F-228', ['F-228', 'F-141'], r'''F-228 **Under walk, a reduction or a comprehension that writes no static argument instantiates its big operator by a declared type, else by the join of its elements' run-time types, else at its bound, where an F-bounded parameter stays open.** The declared type is a local variable's, or a top-level or local function's declared return type, for either also where the clause form ends a block. A method's return type, a top-level variable, a field, an assignment, a function expression, a branch, a call's argument and another clause form's body do not direct it. A declared type or a join that does not fit falls back to the instance that no hint gives: a plain-bounded parameter takes its bound, and an F-bounded one stays open (F-141). So a `SUM` of `ZZ32` and `RR64` values, whose join `Number` is outside the bound, runs with each `+` at its operands' types. The same holds with no element and no declared type. A big operator whose declared result is a trait of its own is read through the `BigReduction`, `Comprehension` or `BigOperator` that the trait extends. Otherwise the clauses run once into the library's collector, `__elemsOf`, which keeps the elements in order, typed at the join of their run-time types, and the operator is instantiated at that join; the reduction then runs over the collected elements, so each body runs once. Open: an empty clause form that no declared type directs takes its bound or stays open (R-716); a comprehension that no declared type reaches is built at the join of its elements' run-time types (R-717); a clause form that is a call's argument gets no declared type (R-510, R-705). That rule is the coordinator's call. It builds P-48. Gated by `tests/UnwrittenListMapComprehensionWalk`, `UnwrittenComprehension*Walk`, `ComprehensionTypedBindingWalk`, `UnwrittenSetBigOperatorsWalk`, `UnwrittenEmptyFloatSumWalk`, `IntMapComprehensionTypedWalk` and `UserBigOperatorResultTraitWalk`. Detail: `compile-ladder/rung-walk-elements/REPORT.md` sections 1, 5 (5.3 lists the contexts) and 10, decision 6; `compile-ladder/rung-walk-overload-if/REPORT.md` section 1, "Row 718".''')],
  moves=[
    "\"With the big operator so instantiated, the library types `__bigOperator`'s local function `body(i: I)` at the element type `I`\": to F-59, as the map sends it.",
    "\"(row 718, fixed)\": cut. The property it carried, the read through the trait, stays; the map sends the whole sentence to the history.",
    "\"which a declared `List[\\Shape\\]` refuses where its elements are all `Circle`s\": to R-717, whose example it is.",
    "\"Still wrong, each a ledger row\": cut to \"Open:\".",
  ],
  why=[
    "The pointer to F-143 becomes F-141, which takes F-143.",
  ],
  rules=[
    "The map's dispositions against the shape: failed. The map sends a present property to the history with its closed row.",
    "The cut: no answer for a closed row; its number was cut and its property kept.",
  ])

E(id='F-237', subject="where the checker reports an ill-formed type", source='sample',
  result='Kept; the exception first; a copied gate value cut; a choice the checks found unmarked stays unmarked.',
  new=[('F-237', ['F-237'], r'''F-237 **The well-formedness walk reports an ill-formed type whose span lies outside the expression that the walk is in at that expression, so a call whose static argument breaks the bound of the callee's result type is reported at the call.** Where the type is ill-formed where it is written, its error stays at the declaration. A call's type keeps the spans of the callee's declared type. An error on such a type is reported at the innermost expression the walk met it in, once for each call that made the type: the expressions that a call's value flows to share its type node and add no error, and a second call with the same printed static argument gets its own error. A local variable's right-hand side is walked before the lines that use the variable, so a call whose value a variable holds is reported at the call, not at a later use. Open: of two nested calls of one callee at static arguments that print alike, only the inner call is reported (R-776). Source: `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/TypeWellFormedChecker.scala`, `check`, `error`, `outside` and `within`, and its `SLocalVarDecl` case. Gated by `compiler_tests/XXXStaticArgBoundAtCall`, `XXXStaticArgBoundAtCallOnce`, `XXXStaticArgBoundAtEachCall`, `XXXStaticArgBoundAtCallNotAtUse` and `XXXIllFormedTypeAtDeclarationOnce`, and `XXXStaticArgBoundNestedCall`, which pins R-776's single error. Detail: `compile-ladder/rung-checker-abstract-callsite/REPORT.md` sections 1 and 6, its `SKEPTIC.md` sections 5.1 and 5.2 and its `JUDGE.md`.''')],
  moves=[
    "\"One known gap, still open\", the example `next[\\T\\](next[\\T\\](x))` and \"the program is still refused\": to R-776, which holds them.",
    "\"In the library, by reading, reporting at the call adds and drops no error against reporting at the declaration, and the distance holds no well-formedness error (F-53)\": cut, as the map says: a copied gate value, and a reading the report holds.",
  ],
  why=[
    "The checks of 2026-11-24 found that the opening states as established a place that the coordinator chose as a default. The entry does not say so, and the rule marks only a choice the entry states. This test did not re-check the choice, so nothing was added.",
  ],
  rules=[
    "The split, \"a worker's choice stays, marked as one\": no answer for a choice the entry states as a property.",
  ])

E(id='F-240', subject='the times of the count and distance stages', source='pilot',
  result='Kept as the last gate\'s measurement with its two lasting limits; its history cut.',
  new=[('F-240', ['F-240'], r'''F-240 **The checker's count stage takes about 110 s and its distance stage 199 s at the last landed gate, climb batch 37b's.** The distance stage (`FortressLibrary` 128 s), over fourteen components, ran at a start load of 0.23, then beside the first minutes of `testFast`, so its time is one under that suite's load. Load can lengthen a stage more than twofold: climb batch 16's merged code took 217 s for the distance stage at its gate, at a load average of 3.3, and nearly the same code took 574 s at 4.6 to 5.3. So a time compares only with one taken under a like load. The count table records no seconds, so its time is the file times of the gate's log. Source: the file times of the gate's log and `compile-ladder/climb-batch-37b/gate/distance.txt`. Detail: `reviews/batch-16-review.md`, section 2.''')],
  moves=[
    "The times at climb batches 15b, 21b, 22 to 26, 27 and 37, and the reasons given for each change: cut, history. `record.py set` keeps the whole earlier line in `FACTS-history.md`.",
    "\"Since climb batch 21b the checker checks every symbolic operator (F-281), which costs the count stage about 15 to 25 %\": cut, as the map says; F-281 states the check.",
    "The other eleven review sections: cut with the history they support.",
  ],
  why=[
    "The map keeps it in place as a measurement bounded to its day. Its opening changes at every landing, as F-53's does.",
  ],
  rules=[
    "The cut: decided for the history.",
    "The cut: no answer for a value that each landing replaces.",
  ])

E(id='F-252', subject="walk's load check of generic pairs", source='sample',
  result='Kept, one subject by the map; a claim F-26 states cut; two rows\' messages cut; a claim the map calls a defect kept as mechanism.',
  new=[('F-252', ['F-252'], r'''F-252 **Under walk, where the parameter-by-parameter check refuses two declarations with static parameters of their own, or one beside a generic trait's functional method that declares none of its own, the load check reads the pair again on its declared domains, by the No Duplicates, Return Type and Meet Rules.** A declaration with static parameters of its own is a generic function, a generic object's constructor, or a functional method that declares static parameters in a trait or object that has none. It reads a refused pair of two such declarations again, each over all its own instances, and loads the pair if it meets the three rules. An own generic beside such a functional method is read as two own generics, the trait's static parameters standing for the method's (F-318). Walk's load check first compares two overloads parameter by parameter, and a pair that it finds excluding loads, except a plain declaration inside an own generic's declared domain where the two lists differ only at object types, which it reads on the declared domains (F-375). A pair that the parameter check orders is read again only for the No Duplicates Rule (F-274). F-275 holds the Return Type Rule. A pair with a varargs parameter is not read again and keeps the parameter check's refusal (F-257). A pair whose domains exclude when read whole also loads, where neither declaration has a `where` clause of its own (F-258; R-787). It reads two generic functions of one name and one list of static parameters at one shared symbolic instantiation, and two instances of one generic object as two object types that cannot be extended, so they exclude. So `o[\T\](x: P[\T\])` beside `o[\T\](x: Q[\T\])`, with `trait P[\T\] excludes { Q[\T\] }`, excludes at one `T`, though a type that extends `P[\ZZ32\]` and `Q[\String\]` has both. Walk then reads such an exclusion again over the instances of each, and withdraws it where their instances do not exclude. Instances of one generic type exclude only where their static arguments cannot be equal. Any other exclusion stands where the two still exclude with their static parameters renamed apart. Or, read at the shared instantiation, it stands where every generic type that both extend forces their static arguments to be equal, since no type extends two instances of one generic trait: so `Array` and `ImmutableArray` exclude at every pair of instances through `ReadableArray`. A pair whose exclusion is withdrawn is read on its declared domains as a refused pair is. Two declarations with static parameters of their own whose parameter types are instances of one generic type at different ground static arguments load where the reading of the whole parameter type finds the instances apart, as `h[\I\](a: Array[\RR64,I\])` beside `h[\J\](a: Array[\ZZ32,J\])` loads and runs (F-155, F-258). For the Meet Rule, the search for a third declaration that covers the overlap reads a bound that names its own parameter from the declarations, so two such bounds meet, and unifies a symbolic size with a size parameter. Open: the parameter check does not find two instances of one generic type at different ground static arguments excluding, so two plain declarations so typed are refused (R-416); the search for the Meet Rule's third declaration matches too few positions (R-539). Gated by `tests/DispatchRenamedGenericArmWalk`, `DispatchSwappedGenericArmWalk` and `GenericPairNestedBoundsWalk` (load and dispatch), and the expected failure `XXXOverloadExistentialMeetWalk` (R-539); for the withdrawal, as refusals at load, by `GenericBoundsNoMeetWalk`, `NoDuplicatesRuleWalk`, `NoDuplicatesRuleSizeWalk` and `GenericOverloadInstancesApartWalk`, and as programs that load, by `GenericBoundsMeetWalk`, `GenericFBoundsMeetWalk`, `GenericPairExcludingWalk`, `GenericSizePairNestedWalk`, `ShuffleTest` and `GenericPairExcludesTogetherWalk`. Detail: `compile-ladder/rung-walk-generic-pairs/REPORT.md` sections 1 and 5; `compile-ladder/rung-walk-overload-if/REPORT.md` section 1, "Row 373", and section 9.''')],
  moves=[
    "\"At a call, walk compares a functional method of a generic trait or object on the instance that the call makes. F-253 gives the case of a generic dotted method\": cut. F-26 states both.",
    "\"such as `Tg[\\3\\]` and `Tg[\\4\\]`\": to R-416, whose example it is.",
    "\"walk looks for a third declaration that covers the overlap only where, at each position, the two parameter types are equal, or one of them is a static parameter, or both are instances of one generic type whose static arguments match in the same way\": to R-539, whose notes hold it with `matchApart`.",
  ],
  why=[
    "The map labels the `o[\\T\\]` sentence a defect with no row. Read in place, it is the first step of a reading that the next sentence withdraws, so it is mechanism, and no row is needed.",
    "The checks found two claims beyond their support: the unification of a symbolic size, whose source is not among the sections cited, and the `h` pair, observed once with no test. No rule handles a claim beyond its support; both stay, flagged here.",
    "The definition of \"static parameters of its own\" is also F-26's. It stays, since the opening uses the term.",
  ],
  rules=[
    "The split, \"before a sentence is treated as a defect\": decided here by reading the next sentence, against the map's label.",
    "Bare verdicts against mechanism: two readings for R-539's search; the route went to the row, which names `matchApart`.",
    "The cut: no step for a claim beyond its support.",
    "The shape: no part for further claims, and none for pointers to other entries; five pointers carry limits and stay.",
  ])

E(id='F-256', subject="the checker's `where` constraints", source='sample',
  result='Kept; two walk defects go to walk\'s owner as pointers; a history claim cut; limits first.',
  new=[('F-256', ['F-256'], r'''F-256 **The compiled checker checks a `where` clause's trait constraints where they apply.** At a dotted call, a candidate whose `where` clause constrains its trait's or object's static parameter is not applicable where the receiver's static argument breaks the constraint ('Method Holder[\String\].showIt is not applicable: its where clause requires String to extend Shows.'). If a function's or method's `where` clause has a trait constraint, the clause's `nat` and `int` variables become static parameters of its arrow, inferred at the call. So a constraint whose bound names such a variable is met where some value of it meets every constraint. A trait's or object's own constraint is checked where its type is used, with the bound's message, also at a constructor call through the call's type. A type `where`-clause variable of a `comprises` clause is bounded by its binding and by the clause's constraints on it, where it is opened and in the check of an extender. Walk and the compiled path both refuse a function's or method's type `where`-clause variable at name binding ('E is undefined.'), so this inference never reaches one. Not read: at a dotted call, a constraint on the trait's or object's static parameter whose bound names the method's own static parameters or `where`-clause variables; at a type's use, a constraint whose bound names a `where`-clause variable; and a static argument written at a top-level call (R-470). In a bound that names the variable itself, as `E extends StandardTotalOrder[\E\]` does, the opened type stands for the variable. When the type variables' solutions leave only size constraints, the solver tries once more to solve them. Tests: `compiler_tests/XXXWhereBoundDottedCallChecker`, `WhereVariableBoundCallChecker`, `XXXWhereConstraintTypeUseChecker`, `XXXWhereConstraintExtendsChecker`, `XXXComprisesWhereBoundExtenderChecker`, `OpenTypeWhereConstraintChecker`, `XXXComprisesWhereConstraintExtenderChecker`, `OpenTypeWhereSelfBoundChecker`. Detail: `explorations/compile-ladder/rung-checker-where-checks/REPORT.md`, sections 1 and 6, and `SKEPTIC.md` beside it.''')],
  moves=[
    "\"Walk still runs a dotted call that breaks a method's condition (row 777)\": to F-148, the owner of walk's `where` clauses, as a pointer.",
    "\"a `comprises` clause's `where`-clause variable captures a same-named static parameter in another declaration's bound (row 778)\": to F-148 as a pointer. R-778 is walk's, though the map labels it the checker's.",
    "\"These checks moved no site of the count or the distance (F-53 holds the current values)\": cut, history.",
  ],
  why=[
    "The map keeps the walk defects in place as pointers. They are another path's subject, so they move as pointers to walk's owner.",
    "The \"Not read\" list and the refusal at name binding were left as limits. The map counts the refusal as a defect with no row, and the first two \"not read\" cases have no row either.",
  ],
  rules=[
    "The shape, \"limits\" against \"open defects\": no answer for a case that the checker does not handle and that has no row.",
    "The split, \"a defect's description goes to its ledger row\": no answer when no row exists.",
  ])

E(id='F-279', subject="walk's slices of arrays based above zero", source='pilot',
  result='Kept; a row\'s cause cut. The map\'s disposition no longer applies: R-808 is fixed and the entry changed.',
  new=[('F-279', ['F-279'], r'''F-279 **Under walk an `Array2` or `Array3` based above zero slices like a 0-based one, and so does a shifted `Array2`.** Compiled under the one library, a column or row subscript of a shifted `Array2` is refused (R-1161). `Array2.subarray` and `Array3.subarray` hand their 0-based views the offset less the base, and `Array3`'s `[:]` passes its base, as `Array1`'s do (`Library/FortressLibrary.fss:3008`, `:3403`, `:3382`; `:2711`). `SubArray2`'s own `subarray` subtracts its own base (`:3083`), so these read the right elements: a slice of a shifted `Array2`, and the `shift` of a slice, of a column, of a row or of a shifted `Array2`. Tests: `Array2SliceAtNonzeroBase`, `Array3SliceAtNonzeroBase`, `Array2ShiftedSlice`. Detail: `compile-ladder/rung-slices-list-equality/REPORT.md`, sections 1 and 5; `compile-ladder/rung-library-arrays-strings/REPORT.md`, section 1.''')],
  moves=[
    "\"since `shift` answers the unsized `Array`\": to R-1161, which holds it.",
  ],
  why=[
    "The map sends the shifted `Array2`'s defect to R-808. R-808 is now FIXED, and the entry states the fixed behaviour.",
    "The compiled refusal limits the claim's reach, so it comes first.",
  ],
  rules=[
    "The split, \"by the sorting map\": the map is stale for this entry; the rules were applied to today's text.",
  ])

E(id='F-280', subject='`=/=`, `assert` and a type\'s own `=`', source='sample',
  result='Kept; the opening restated R-807\'s defect, so it now states the library\'s rule; a claim F-366 owns cut.',
  new=[('F-280', ['F-280'], r'''F-280 **The library's `=/=` over `Any` and its three-argument `assert` call `=` in `FortressLibrary`'s scope, so `List` extends `Equality[\List[\E\]\]`.** A type that extends `Equality` reaches `Equality`'s own `=/=` before the one over `Any` (F-366). `List` extends `Equality[\List[\E\]\]` outside its conditional order (`Library/List.fsi:67`), so a list's `=` stays element by element there whatever the condition. Open: they compare by identity a value whose own `=` no `FortressLibrary` trait declares (R-807). Source: `Library/FortressLibrary.fss:98`, `:308`. Tests: `XXXNotEqualOwnEquality`, `ListEqualityElementwise`. Detail: `compile-ladder/rung-slices-list-equality/REPORT.md`, sections 1 and 2.''')],
  moves=[
    "\"see a value's own `=` only through a `FortressLibrary` trait\" and \"A type's own `=` reaches them only where it implements a `FortressLibrary` trait's `=`, such as `Equality`'s; otherwise they compare by identity\": to R-807, whose claim it is.",
    "\"the negation of its `=` (`:102`)\": cut. F-366 states it.",
  ],
  why=[
    "The opening stated R-807's defect as the entry's claim. With the defect's description in its row, the opening states the library's own rule, the call in `FortressLibrary`'s scope, which is the entry's mechanism.",
  ],
  rules=[
    "The shape, \"the opening states the main claim\": no answer when the opening is a row's defect. The rule left after the cut was taken.",
  ])

E(id='F-286', subject="`String`'s abstract members in the api", source='sample',
  result='Kept; one consequence that F-282 states cut.',
  new=[('F-286', ['F-286'], r'''F-286 **The api's `String` writes `abstract` on every member that its component's trait leaves without a body, and every string object defines them.** `Library/FortressLibrary.fsi:2593-2668` writes 14 of `String`'s members `abstract`: `size`, `depth`, `asFlatString`, `isBalanced`, `verify`, `asDebugStringIndented`, `get`, `uncheckedSubstring`, `rangeContains`, `splitWithOffsets`, `split`, `balanced`, `opr ||(self, c:Char)` and `writeOn`. The component's trait (`Library/FortressLibrary.fss:4608-4744`) declares all 14, none with a body. `FlatString`, `CatString`, `EmptyString` and `SubString` each define all 14 under walk. `String`'s `excludes` clause is `{ Number, Char, AnyMultiplicativeRing }` on both sides; `AnyList` states its exclusion of `String` itself (`Library/List.fsi:55`). Gated by `ProjectFortress/tests/StringMembersPromisedWalk.fss` and by the distance stage's per-site list. Detail: `compile-ladder/rung-string-members/REPORT.md`, sections 1, 2 and 5.''')],
  moves=[
    "\"So `String` has no entry in the `FortressLibrary` export error (F-282)\": cut. F-282 states that the component matches its api.",
  ],
  why=[
    "F-63's `split` pair is among the 14 listed here, so F-63's first claim is cut as a repeat of this entry.",
    "The checks found `List.fsi:55` a comment, the line now `:57`. No rule re-reads a citation; flagged here.",
  ],
  rules=[
    "The cut: decided. A consequence another entry states is not needed here.",
  ])

E(id='F-291', subject='generics at tuples and arrows under the bound `Any`', source='sample',
  result='Kept; two defects leave the opening for the body; "not run" kept as a limit, against the map; a closed row and a repeat of F-296 cut.',
  new=[('F-291', ['F-291'], r'''F-291 **With the bound `Any`, the compiled path compiles, loads and runs generics at tuple and arrow static arguments as it does with `extends Any` written.** Measured once: generic functions, objects and traits, dispatch to a generic arm and `typecase`, at a pair or an arrow, with the static argument written or inferred. Not run: the one library's own instantiations at tuples, tuples of three or more and nested ones, generic functional methods at a tuple, a native that receives a tuple. The class loader made the same classes by name, and the program jars read the same under `javap`, as the same programs with `extends Any` written under the compile command's bound `Object`. So the switch to the bound `Any` costs the run time no work for these shapes; its test cost is F-292. Open: `()` fails whatever the bound (R-339); so does a generic operator whose one parameter has the type parameter's type, applied to a tuple (R-1056); with `extends Object` written, they are refused, or pass unchecked where the static argument is written (R-470). No gated test. Detail: `perf-probes/bound-any-compiled/REPORT.md`, "The shapes by setting" and "What the class loader makes".''')],
  moves=[
    "\"A generic dotted method with one tuple-typed parameter runs (row 832, fixed since)\": cut, history.",
    "\"the compile command's bound is `Any` (`Shell.java:378`)\": cut. F-296 states it with the same line.",
  ],
  why=[
    "The opening held two defects with their rows. The rule keeps the opening to the main claim, with no mark, so they move to the body's open defects.",
    "The map sends \"Not run\" to the plans and \"Measured once\" to the detail. Both limit the claim, and the experiment's reader found them the body's main safety content, so the shape keeps them.",
  ],
  rules=[
    "The map's dispositions against the shape: failed. The map cuts two limits.",
    "The shape, \"limits\": decided, if \"not run\" counts as a limit; the rule's words do not say.",
  ])

E(id='F-299', subject="walk's loader of native helpers", source='sample',
  result='Split: the count goes to F-32; the index of family entries cut; the loader stays.',
  new=[('F-299', ['F-299'], r'''F-299 **Walk loads a `builtinPrimitive` string that names a static helper of `nativeHelpers/` beside its glue classes.** For 15 names it runs walk's own operations instead and loads no helper: eight by the table `OWN_OPERATIONS` of `interpreter/glue/NativeApp.java`, `stringOps.typeName` and `equality.sEquiv` (F-328) and `runtime`'s six (F-335), and `arrayOps`' seven by one rule (F-333). The library's own `FlatString`, identified by the component that declares it, carries `self` in a Java `String`; a program's own type named `FlatString` or `JavaString` carries none. The loader (`interpreter/glue/StaticNativeApp.java`) calls the overload whose Java types carry the declared types, `self` first, and raises a helper's `fortress.<Api>$<Name>` as the library's `<Name>`. It refuses at load a string that names no helper or fits none, and a declared type that no Java type carries, `self`'s among them, read from the declaring type. The `fortress-repo` skill's `references/interpreter.md`, "Natives", gives the carriers, the messages, the refusal of a helper parameter declared `String`, and the loader's departures (R-864, R-551 and R-846). It builds P-58, "Every native binding is a ...", whose compiled half F-298 gives. Test: `tests/NativeHelperBindingWalk.fss`, `NativeHelperRaiseWalk`, `ZZ32DivisionByZeroWalk`, `NativeHelperFamilyZZ32Walk`, `NativeHelperCarriedSelfFlatStringWalk`, `NativeHelperStringRopeWalk`, `compiler_tests/NativeHelperFamilyStringCompiled`, and the refusals `NativeHelperMisspeltWalk`, `NativeHelperMisfitWalk`, `NativeHelperUncarriedWalk`, `NativeHelperUncarriedSelf*Walk` and `NativeHelperNonFlatStringWalk`; the entries of the other families name their own tests. Detail: `compile-ladder/rung-natives-walk/REPORT.md`, "What changed and why"; `compile-ladder/rung-natives-self/REPORT.md`, "What changed and why"; `compile-ladder/rung-string-natives/REPORT.md`, "What changed and why".''')],
  moves=[
    "\"373 of the one library's 401 live bindings name one\", with `compile-ladder/rung-number-objects/REPORT.md` and `climb-batch-28/RECORD.md`, \"The count of the bindings\": to F-32, which states the 401 and the 28 that name glue classes. The checks of 2026-11-24 found 372 of 402.",
    "\"The 373 by type\", with a pointer to each family's entry, F-303 to F-337: cut, detail. The report holds it, and the openings index finds the family entries.",
    "\"The other 28 name glue classes, `Reflect`'s (F-32)\": cut. F-32 states it.",
  ],
  why=[
    "The opening joined a property of the loader and a count of the library's bindings, a count that each landing changes. The count's subject, the library's bindings, is F-32's.",
    "F-332 pointed here for the count; that pointer now goes to F-32.",
  ],
  rules=[
    "The shape: no part for an index of other entries. It was cut as detail.",
    "The cut: no answer for a count that each landing changes.",
  ])

E(id='F-314', subject="walk's helpers for the integer divisors", source='sample',
  result='Kept; the exception leaves the opening; the helpers\' place kept as the route.',
  new=[('F-314', ['F-314'], r'''F-314 **Under walk, `GCD` and `LCM` on the five integer types, `partitionL` on the four fixed widths, `CHOOSE` on `NN64` and `ZZ`, `ZZ`'s `cmp` and `nanoTime` name 18 new helpers of `nativeHelpers/`, which share no state and keep every value the glue classes gave.** Out of range, `ZZ`'s `CHOOSE` does not keep the glue classes' value: it answers as F-316 states for the five integer types. The helpers stand at the ends of `simpleIntArith`, `simpleLongArith`, `simpleUnsignedIntArith`, `simpleUnsignedLongArith` and `simpleArbitraryPrecisionArith`, and the fixed widths' helpers share one unsigned Euclid's algorithm, `simpleUnsignedLongArith.unsignedLongGcd`. Open: `nanoTime` answers `ZZ64` through a `long`, which the compiled checker reads as `ZZ64` (R-75). It builds P-58, P-70 and P-73. Test: `tests/NativeHelperFamilyDivisorsWalk.fss`, `compiler_tests/NativeHelperFamilyDivisorsCompiled`. Detail: `compile-ladder/rung-natives-divisors/REPORT.md`, "1. What changed and why", whose table gives each string's line and its helper, and "5. Old against new".''')],
  moves=[],
  why=[
    "The opening's \"except that of `ZZ`'s `CHOOSE` out of range\" is a limit; the rule keeps the opening to the main claim, with no mark.",
    "The map sends the helpers' place to the detail; the mechanism rule keeps the classes to search for.",
    "R-75's claim says that `nanoTime` has a different type on each path, `RR64` compiled; the entry says the checker reads `ZZ64`. Which is current was not checked.",
  ],
  rules=[
    "The map's dispositions against mechanism: the mechanism rule keeps what the map sends out.",
  ])

E(id='F-332', subject="walk's file reader", source='sample',
  result='Kept whole: the sentence the map moves to F-299 serves this entry\'s opening; the choice marked.',
  new=[('F-332', ['F-332'], r'''F-332 **Walk carries `FortressLibrary`'s `JavaBufferedReader` in a Java `FortressBufferedReader`, and `FileReadStream`, `Reader`, `stdIn` and `FileWriteStream` are plain Fortress objects over the Java-backed traits `JavaBufferedReader` and `JavaBufferedWriter`.** `uncheckedReadChar` answers -1 at the end by the reader's `eof`, since `jbrRead` answers 0 there. A missing file raises `FileNotFoundException`, and a read after `consume` raises `IOFailure`. A `catch` sees each on both paths, since a compiled helper's raise builds the exception of the library in use (F-336). The trait's eight methods and its two factories, over a file name and for standard input, are natives on `nativeHelpers/fileOps` (`Library/FortressLibrary.fss:2092-2112`); walk's loader carries the trait by its name through `FortressBuiltin`'s private native object `JavaBufferedReaderObject` (`interpreter/glue/StaticNativeApp.java:71`). `File` and `Reader` are plain components, and each object holds its Java-backed value in its field `under`. `FileWriteStream` is a `WriteStream` with its `flush`; its write of a string that is not flat makes one write and no flush (`Library/File.fss:57`), where `Writer`'s flushes after it (`Library/Writer.fss:32-35`), a choice of the rung's judge, to keep the file stream's buffering (`compile-ladder/rung-io-reader/JUDGE.md`). F-32 counts the bindings. Tests: `tests/NativeHelperReaderWalk`, `compiler_tests/NativeHelperFamilyReaderCompiled`, `compiler_tests/FileOpsRaiseCaughtCompiled`. Detail: `compile-ladder/rung-io-reader/REPORT.md`, "What changed and why".''')],
  moves=[],
  why=[
    "The map sends \"walk's loader carries the trait by its name through ... `JavaBufferedReaderObject`\" to F-299. That sentence is how the opening's first claim works, so by the split rule it goes with the claim it serves.",
    "\"climb batch 28's rung R\" named who chose, which the record's form leaves out; the choice keeps its mark and its source.",
  ],
  rules=[
    "The map's dispositions against \"a sentence that does two jobs goes with the claim it serves\": failed. The map moves a sentence that serves this entry's claim.",
  ])

E(id='F-343', subject='string literals and their identity', source='seven',
  result='Kept whole; the team\'s-intent check turns the map\'s defect into the team\'s design; examples that restate the opening cut.',
  new=[('F-343', ['F-343'], r'''F-343 **Two string literals of one text are one object on both paths, and a concatenation by `||` of string and character literals is one string literal before the checker.** Two character literals first, `'a' || 'b'`, are not folded: neither library declares `||` on two characters, the interpreter's library declaring it only with a `String` first (`Library/FortressLibrary.fsi:2651-2652`), and both paths refuse the call (walk: 'Failed to find any matching overload'); a worker left it so (climb batch 29's rung S, its decision 4). A string built at run time is a new object, except where Java answers the same string, as a whole slice does. Walk interns a literal's text and compares two flat strings by the Java strings they carry (`interpreter/evaluator/Evaluator.java`, `forStringLiteralExpr`; `values/FString.java`, `seqv`); the compiled path loads a literal with `ldc` and `equality.sEquiv` compares two `FJavaString`s' carried strings by `==` (`nativeHelpers/equalityRule.java`); the pre-typecheck desugaring that both paths run folds infix `||` of string literals, or of string and character literals with a string among the first two (`compiler/desugarer/PreTypeCheckDesugaringVisitor.java`). A concatenation of literals is a flat literal, not a rope, so a test that needs a rope or a string built apart joins a literal with a variable. Tests: `tests/StringLiteralIdentityWalk.fss`, `compiler_tests/StringLiteralIdentityCompiled.test`. Detail: `compile-ladder/rung-string-literals/REPORT.md`, sections 1, 4 and 8.''')],
  moves=[
    "\"So `\"ab\" SEQV \"ab\"`, `f() SEQV f()` for `f(): String = \"ab\"` and `(\"foo\" || \"bar\") SEQV \"foobar\"` are `true`\": cut. The opening states it, and the body never restates it.",
  ],
  why=[
    "The map labels `'a' || 'b'` a defect with no row. The check of the team's intent, a grep of the library, finds `||` declared only with a `String` first, in both libraries, so the refusal is the team's design and stays as a limit. One clause of evidence was added.",
  ],
  rules=[
    "The split, \"before a sentence is treated as a defect, the writer checks whether the team built the behaviour on purpose\": decided, against the map's label. The rule names no evidence that settles it; here a grep did.",
    "The shape, \"the body never restates it\": decided; three examples cut.",
  ])

E(id='F-351', subject='compiled transactions', source='pilot',
  result='Kept; takes the atomic expression from F-374; keeps a sentence the map moves to F-373.',
  new=[('F-351', ['F-351', 'F-374'], r'''F-351 **A compiled transaction validates itself and every ancestor, and an abort restarts the block whose transaction it names.** A compiled `atomic` block's transaction records no read of its own write; it records a read of an ancestor's write with that write, a read of the committed value with that value, and a read of an empty array element with a mark. Validation, at a read once the global lock has moved and at a commit that did not get the lock at its snapshot, covers the transaction and every ancestor. An abort names the transaction whose read failed; `abort()` names none. The block's handler takes every exception (`BaseTask.leaveTransaction`): it ends the block's transaction, starts the block again for an abort that names that transaction or names none (or any abort at the outermost block), commits the transaction on an exit, a `LabelExit`, and throws the exit on, or takes the abort path where that commit fails (F-401), and throws everything else on, after a nested transaction has handed its reads to its parent. A nested commit hands its parent its reads and its writes, also where it wrote nothing. The exception-table entry of a block or a `try` follows its body's code, so a nested one is taken first. `atomic e` is compiled by `CodeGen.forAtomicBlock` on the block that holds `e`, with the block's limits (R-322); F-380 gives how a numeral in its value or its body converts. Open: a nested block sees a plain write by another thread that runs its outer block (R-984). Source: `ProjectFortress/src/com/sun/fortress/runtimeSystem/Transaction.java:228-367`, `runtimeSystem/BaseTask.java:295-322`,`compiler/codegen/CodeGen.java:2148-2180` (`forAtomicBlock`), `:2490-2494` (`forTry`). Tests: `compiler_tests/AtomicOwnWriteNestedCompiled`, `AtomicNestedSameBodyCompiled`, `NestedAtomicAbortCompiled`, `AtomicNestedViewCompiled`, `AtomicSharedReadsCompiled`, `AtomicThrowRevertsCompiled`, `AtomicNestedReadsKeptCompiled`, `NestedTryInnerCatch`, `AtomicExprCompiled`; `ArrayStoreJUTest`. Detail: `compile-ladder/rung-compiled-transaction/REPORT.md`, "What changed and why"; `compile-ladder/rung-atomic-expr-field/REPORT.md`, "What changed and why".''')],
  moves=[],
  why=[
    "The map sends the exception-table sentence to F-373, the owner of label and exit. It says why a nested block's handler is taken first, which this entry's handler claim needs, so it stays with that claim.",
    "The checks found `CodeGen.java:2148-2180` and `:2490-2494` moved and `ArrayStoreJUTest` not under `tests/`. No rule re-reads a citation; flagged here.",
  ],
  rules=[
    "The map's dispositions against \"a sentence that does two jobs goes with the claim it serves\": failed, as for F-332.",
  ])

E(id='F-359', subject="the prelude's number types as traits, a history", source='sample',
  result='Retired: its history is cut; three present claims go to F-131, F-271 and F-11, as the map says.',
  new=[],
  moves=[
    "\"Both reasons are gone from both libraries\": to F-131, whose flat tower states the first reason gone; the second, the literal objects, left with `IntLiteral` (F-32).",
    "\"Chase's paper on the mapping calls the hand-written classes ... special cases 'for the time being' (`Papers/Implementation/TypeMapping.tex:91-92`), and gives as the rule that a trait is an interface and an object a final class\": to F-271, the map's owner of the type group's papers, without the author's name.",
    "\"His plan for unboxing (`compiler/optimization/Unbox.java`) is written over objects and `comprises` clauses and has no case for an open trait\": to F-11, the owner of boxing.",
    "The commits, dates and authors of 2009, the `git log -S` command, and \"the sources do not settle whether it is a decision of the team's in the sense of P-26\": cut, history. P-178 has since made the number types value objects (F-379), so the question no longer guides work.",
  ],
  why=[
    "The map merges F-359 into F-388 as \"the history of the prelude's number types that F-388 states now\". FACTS holds no history, so the cut rule cuts it, and only its three present claims move.",
    "This history was the evidence for a team's-intent question. The shape's evidence part names tests, observation, reading of the code and inference, not the history.",
  ],
  rules=[
    "The map's dispositions against the cut: failed. The map merges a history into an entry.",
    "The shape, \"evidence\": no answer for history that is evidence of the team's intent.",
  ])

E(id='F-365', subject="the checker's reference to a generic function", source='sample',
  result='Kept; an untested form kept as a limit, against the map; the memo kept with the claim it serves; rows\' examples cut.',
  new=[('F-365', ['F-365'], r'''F-365 **The compiled checker instantiates a reference to a generic function by the arrow type that receives it, and refuses one that the arrow type leaves open.** No test compiles the form of the model's row lift, `rows(rmsn, x)`, a generic callee whose sizes its other argument fixes; the test passes a sized generic function to a callee that is not generic. An arrow type that carries its own static parameters is a subtype of no arrow type and coerces to nothing (`scala_src/types/TypeAnalyzer.scala`, `scala_src/typechecker/CoercionOracle.scala:292-293`). The applied value of an untyped binding is refused with a message. A functional reference with one declaration that has static parameters, no written static arguments and an expected arrow type takes the static arguments that make its instance a subtype of that type (`instantiatedReference`, `scala_src/typechecker/impls/Functionals.scala`); as an argument it is typed again in the retry with each candidate's parameter type (`retypable`). A static parameter that the arrow type's domain does not fix, such as one that only the function's return type mentions, is refused: 'A reference to the generic function pick takes its static arguments from the arrow type that receives it, and ZZ32->ZZ32 does not fix B.' A static parameter of the function's own counts as unbound also where the kind environment holds its name for another declaration's parameter, as inside a generic declaration that calls its static parameter the same (`carriesOwnStaticParams`, `TypeAnalyzer.scala`), and the memo of normalized arrow types keys an arrow type by its static parameters too, so that a generic function's type and an instance written alike are not taken for each other. Open: refused or stopped, a name with several declarations of which one is generic (R-1009) and an untyped binding never applied (R-1010); accepted and then dead at run time, a reference whose expected type is not an arrow type (R-1012) and a functional method of a generic trait passed as a value inside the trait (R-1013). Tests: `compiler_tests/GenericFunctionAsValueCompiled`, `GenericFunctionAsValueSameNameCompiled`, `XXXGenericFunctionAsValueOpenCompiled`, `XXXGenericFunctionAsValueUntypedCompiled`. Detail: `compile-ladder/rung-static-argument-inferred/REPORT.md`, "Step 2, row 758: the reference to a generic function" and "5. Old against new".''')],
  moves=[
    "\"as at a parameter of type `Any`\": to R-1012, whose example it is.",
    "\"Still refused or stopped\" and \"Still accepted\": \"Still\" cut, a history word.",
  ],
  why=[
    "The map sends the arrow memo to F-65, the owner of the checker's memos. The memo's key is part of the sentence on the function's own static parameters and exists so that two arrow types are not confused, so it stays with that claim.",
    "The map sends the untested row-lift form to the plans. It is the limit that matters most for microGPT, so the shape keeps it, first.",
  ],
  rules=[
    "The map's dispositions against \"a sentence that does two jobs goes with the claim it serves\" and against the shape: failed twice.",
  ])

E(id='F-374', subject="a compiled object's `var` field", source='pilot',
  result='Split: the atomic expression goes to F-351; the cell stays, with its limits, its defect pointer and the planner\'s choice.',
  new=[('F-374', ['F-374'], r'''F-374 **A compiled object's `var` field lives in a cell that the object holds.** A field without `var` holds its value and has no check. A `value` object with a `var` field, which the specification forbids and nothing refuses (R-112), is not strictly equivalent to another built alike: `V(1) === V(1)` is `false`, since `SEQV` compares the cells by identity. The one library declares one, `Lazy` (`Library/Lazy.fss:18`). On the compiled path a `var` value parameter or `var` field of an object is a `MutableFValue` cell in a `public final` JVM field, made by the constructor; each read and write checks `BaseTask.inATransaction()` and goes through the transaction or the cell, by the code of a top-level `var`, and a loop body or a function expression in the object's method captures the cell. So an `atomic` block tracks a `var` field; a change of the transaction's variable code reaches fields with no second edit, and a new kind of nested context must capture a var field's cell as it does a top-level `var`'s. Open: every access of one pays the transaction check, outside `atomic` too (R-641). The batch's planner chose the cell as a default, and the curator has not decided it. Tests: `compiler_tests/AtomicFieldCompiled`, `compiler_tests/VarFieldCapturedCompiled`. Detail: `compile-ladder/rung-atomic-expr-field/REPORT.md`, "What changed and why" and "The bytecode".''')],
  moves=[
    "\"`atomic e` is compiled by `CodeGen.forAtomicBlock` on the block that holds `e`, with the block's limits (row 322); F-380 gives how a numeral in its value or its body converts\", with `compiler_tests/AtomicExprCompiled` and the report section: to F-351, the owner of transactions and atomic expressions.",
  ],
  why=[
    "The opening joined two subjects by \"and\": the cell and the atomic expression. The map and the pilot split them.",
    "The map sends `Lazy` to the report. It is the one library's only `value` object with a `var` field, so it limits the claim; the cut keeps it, since nothing goes to the report.",
  ],
  rules=[
    "The cut, \"nothing goes to the report\": decided against the map's disposition.",
  ])

E(id='F-383', subject="walk's harness and refusals at load", source='pilot',
  result='Kept; a defect leaves the opening for the body; its workaround goes to R-1160; one claim goes to F-103.',
  new=[('F-383', ['F-383'], r'''F-383 **Walk's harness counts a static error that a phase after the parse raises before the run, such as the disambiguator's, as a refusal at load, so a walk `.test` whose `load_` keys expect a refusal at load passes on such an error that its keys match.** A failure that the library raises with `fail` prints `FAIL:` before it throws (`Library/FortressLibrary.fss:54-57`), and the harness fails a plain test whose output holds `FAIL`. So a walk test asserts such a failure only as a stop at load, from a plain top-level initializer, with `load_exception_contains=FailCalled`. `InterpreterTest.thrownAtLoad` (`ProjectFortress/src/com/sun/fortress/tests/unit_tests/FileTests.java`) counts a `StaticError` in the cause chain or a frame of `Driver.evalComponent`. Open: it reports a refusal of the parser's syntax check, as 'Object method n lacks a body.', as 'Failed after load' (R-1160). Test: `tests/TypecaseUndefinedArmWalk.test`. Detail: `compile-ladder/rung-typecase-unbound-arm/REPORT.md`, "10. Decisions"; `compile-ladder/rung-library-arrays-strings/REPORT.md`, section 1.8.''')],
  moves=[
    "\"it reaches it as a `ProgramError` of the parse ... So no plain walk test asserts such a refusal; a compiled test does, as `compiler_tests/XXXObjectMethodAfterObjectExpr.test`\": to R-1160, whose claim and notes hold the cause and the compiled test.",
    "\"A compiled test of a refusal is `XXX`-named, and is green when the compile refuses as its keys expect: a plain-named compile test is red whenever the compile reports errors\": to F-103, as the pilot found.",
  ],
  why=[
    "Since the map, the entry grew: R-1160 entered its opening, and the claim on `fail` and `FAIL:` entered its body. The rule keeps the opening to the main claim; R-1160 goes to the body as an open defect.",
    "The `fail` claim is on the subject, how a walk test asserts a refusal or a failure, and stays.",
  ],
  rules=[
    "Bare verdicts: decided. The workaround, a compiled test, is the row's.",
  ])

E(id='F-388', subject="the compiler's number types as value objects", source='seven',
  result='Kept whole, as the map says; reordered; two rows cut to their verdicts.',
  new=[('F-388', ['F-388'], r'''F-388 **The compiler's prelude declares its seven number types as value objects, whose classes the code generator writes over the run time's payload classes.** `ZZ32`, `ZZ64`, `ZZ`, `NN32`, `NN64`, `RR32` and `RR64` are `value object`s in `CompilerBuiltin`; each object's class extends the abstract payload class `compiler/runtimeValues/F<T>`, which holds the JVM value. Descriptors, stamped instances and the RTTI's `className()` name the type by the payload class, while the RTTI's class stays the object's, so that the type lies below its traits at run time; a dotted call casts its receiver to the object's class; `F<T>.make` reaches the object's class's `make` by the name that `LibraryNames` gives: the first set's names the prelude's seven, and under the selection the code generator writes the one library's seven over the same payload classes, whose names the second set's `LibraryNames` gives (F-396). So a program's object below a number type is refused at the compile, and an overloading at `ZZ32` beside one at a program's trait is valid. Open: a `typecase` clause at such a trait over a number is refused as unreachable (R-1081, contested); a number type named as a value does not compile (R-1082). Tests: `compiler_tests/NumberObjectsCompiled.test`, `compiler_tests/XXXNumberTypeExtendRefusedCompiled.test`, `compiler_tests/ComprisesMeetGenericTrait.test`. Detail: `compile-ladder/rung-number-payload-objects/REPORT.md`, "The design as built (a point to report)"; `compile-ladder/rung-first-run-one-library/REPORT.md`, "The design as built (a point to report)".''')],
  moves=[],
  why=[
    "The claims files put its claims under four subjects: the prelude, the code generator, the run time and the checker. They are one design on one path and what follows from it, so the map's one subject was kept.",
  ],
  rules=[
    "The split, \"by the sorting map\": two readings; the map's was taken, by the same test as for F-44.",
  ])

E(id='F-395', subject="walk's native singletons", source='sample',
  result='Kept; the route kept against the map; the exception first.',
  new=[('F-395', ['F-395'], r'''F-395 **Walk registers a native singleton's constructor with its values' class as it binds the singleton, so no line of a library names a native object as a value for walk.** The constructor objects `ReflectCollection()` and `ReflectMethod()` still register theirs only when called, which `Library/Reflect.fss:365-367` does. In the first pass over a component, `BuildNativeEnvironment.forObjectDecl1` applies the constructor of each singleton of a native component, `FlatString`, `Boolean`, `Char`, `NN32` and `RR32` (`BuildNativeEnvironment.java:161-163`), and `BuildEnvironments.forObjectDecl1` that of each native number object of `FortressLibrary`, `ZZ32`, `ZZ64`, `ZZ`, `NN64` and `RR64` (`BuildEnvironments.java:531-533`): after the run's reset of the native constructors and before any top-level variable is initialised, so a value made before the object's name is read, as a string that a native function answers, has its type. `Library/FlatString.fss` holds no `ignore(FlatString)`, so the compiled path's refusal of a number type named as a value (R-1082) has no site there. Test: `ProjectFortress/tests/NativeStringsReadyAtLoadWalk.fss`. Detail: `explorations/compile-ladder/rung-flatstring-name/REPORT.md`, "1. What changed and why".''')],
  moves=[],
  why=[
    "The map sends the two classes and their lines to the detail. They are the route and the classes to search for, which the mechanism rule keeps.",
  ],
  rules=[
    "Mechanism against the map's dispositions: the rule keeps what the map sends out.",
  ])

E(id='F-404', subject='the seed script and `build-one`', source='sample',
  result='Kept; what the map calls history is what follows when `build-one` is not copied, so it stays.',
  new=[('F-404', ['F-404'], r'''F-404 **`explorations/coordinator/tools/seed-worktree.sh` copies `ProjectFortress/build` and, where the base build has it, `ProjectFortress/build-one`, so a seeded worktree's first `ant` target keeps the seeded caches.** The implementation's stamp covers `build-one` (`build.xml:400-402`, `:469-470`) and the script copies it, with `default_repository/caches-one` (`seed-worktree.sh:91-93`, `:101-108`). Without it, in a worktree seeded from a base build that has `build-one` the first target prints 'Sources and build as the last build left them? no', rebuilds the Scala and starts both `default_repository/caches` and `caches-one` again, empty; a compiled run under `FORTRESS_LIBRARY=one` before it stops, 'java.lang.Error: The type ZZ of the library that the compiled path reads is not compiled over com.sun.fortress.compiler.runtimeValues.FZZ of the run-time classes on the class path'. No test: in a worktree seeded from a base build that has `build-one`, the first `ant compileAll` prints 'Sources and build as the last build left them? yes' and keeps both caches (`88f286dc30`). Detail: `compile-ladder/rung-boolean-equivalence/REPORT.md`, "Defects, and their homes".''')],
  moves=[],
  why=[
    "The map sends \"Without it ...\" to the history and \"No test ...\" to the detail. The first is what a seed without `build-one` does today, so it is what the claim means for the work; the second is the entry's evidence. The shape keeps both.",
  ],
  rules=[
    "The map's dispositions against the shape: failed; the map cuts the meaning and the evidence.",
  ])

E(id='F-407', subject="a numeral coercion's four numbers", source='sample',
  result='Kept; reordered; two rows already in a few words.',
  new=[('F-407', ['F-407'], r'''F-407 **A numeral coercion's four numbers convert where they stand, on both paths, a `ZZ` where nothing fixes a type.** Walk binds each as a static number whose default is a `ZZ` (`interpreter/evaluator/values/Numerals.java`), which converts where its place fixes a type as a folded constant does and is refused there when the place runs. The checker types it `ZZ`, keeps it so at a call that a declaration takes so, converts it where its place fixes a bounded number type, also in a result position of a join there, and refuses at the numeral's place a number that does not fit, for a coercion of the numeral's own component. The code generator converts it from the `ZZ`. So `ZZ32`'s coercion is `= v` and a byte type's `Byte(v)`. Open, both on the compiled path: a number that does not fit, in another component's coercion, is not refused statically (R-1131); a number at a call runs the declaration that takes a `ZZ` (R-1132). It builds P-174's rule for a coercion's body, with P-173's conversion. Tests: `tests/NumeralCoercionBodyWalk.fss`, `NumeralCoercionNumberRangeWalk.fss`, `NumeralCoercionNumberAtCallWalk.fss`, `compiler_tests/NumeralCoercionBodyCompiled`, `XXXNumeralCoercionNumberRangeCompiled.test`. Detail: `compile-ladder/rung-numeral-coercion-body/REPORT.md`, "What changed and why".''')],
  moves=[],
  why=[
    "One subject. Only the order of the parts and the row citations change.",
  ],
  rules=[
    "Bare verdicts: decided; the entry already names each row in a few words.",
  ])

E(id='F-408', subject="the choice among a call's declarations", source='sample',
  result='Kept; the opening cut to its main claim; the order by place and the kept tie go to the body\'s open defects.',
  new=[('F-408', ['F-408'], r'''F-408 **The compiled checker chooses among a call's declarations by their signatures as declared, and refuses a tie that the rules leave.** The candidates are in the order of their declarations' places, file then line then column. Of a tie's candidates, a declaration met twice counts once, and the one more specific than every other on its declared arrow decides. P-60's tie is typed by its intersection where the tied declarations, and every declaration more specific than one of them that the call may run, have no static parameters. Any other tie is 'Ambiguous call ...', save a tie that the overloading check reports instead: among the declarations of the unit, the component being checked, or among duplicates. The code generator casts `self` where the chosen declaration takes a listed type (F-377). So a call's choice and type do not follow the JVM's identity hashes, and the one library's calls on `self` in `QQ` take `Ratio`'s declarations. Open: where the order of places decides a call, the tree departs from P-181 (R-1136, R-1143, R-1145); of a tie that no rule decides among the unit's own declarations, in a set that the overloading check accepts, the first by place is kept with no error (R-1136). It builds P-45, the choice by declared parameter types, and P-60's tie, with `self` in the signatures as F-225 gives. Tests: `compiler_tests/GenericTiesDeclaredCompiled`, `ComprisesSelfListedTypeCompiled`, `ComprisesFunctionalMethodNarrowedReturn`, `CoverageReturnGenericFamily`, `OverloadGenericObjectTwoParams`. Detail: `compile-ladder/rung-checker-most-specific/REPORT.md`, "What changed and why".''')],
  moves=[],
  why=[
    "The opening held the order by place, which P-181 rejects where it decides a call, and the kept tie with its row. Both are defects or their source; the rule keeps the opening to the main claim, with no mark.",
    "\"no longer follow\" became \"do not follow\": the record states the present.",
  ],
  rules=[
    "The shape, \"nothing more\" and no mark: decided; the safety question then rests on the body.",
  ])

E(id='F-63', subject="three lines of the one library's api", source='pilot',
  result='Kept, smaller: a repeat of F-286 and its history cut; one claim goes to F-64; the choice marked.',
  new=[('F-63', ['F-63'], r'''F-63 **The one library's api redeclares no `zip` in `List`, where the inherited `ZeroIndexed.zip` serves; has `Condition.map` return `Condition[\G\]`, the component's type; and closes `QQ` by `comprises { ... }`.** `Condition` is the sequential generator trait at `Library/FortressLibrary.fsi:1015`. `QQ`'s clause lists no type, since its one value type `Ratio` is private to the component, and an api may leave out a private type only by `...` (`Library/FortressLibrary.fsi:399`). The forms kept follow the specification's export rules, a worker's choice among the repairs tried (the report's Decisions). Detail: `compile-ladder/rung-library-defects/REPORT.md`, "Summary", "Decisions" and "Defects and their homes".''')],
  moves=[
    "\"declares `String`'s `split` and `splitWithOffsets` once, abstract\": cut. F-286 lists both among the 14 abstract members.",
    "\"In their earlier forms, the pair declared twice and `List`'s `zip[\\F\\](other: List[\\F\\])`, the checker refused the api (measured). The other repairs tried ... read the same count\": cut, history; the choice they led to stays.",
    "\"The `Condition.map` error was seen only under a checker change that did not land; otherwise it is read from the export check's comparison of return types, and no test gates that edit\": cut, history. The checks found \"no test gates that edit\" false today and the error's ground unsettled.",
    "\"No api-declared type extends `QQ`, so F-64's refusal, which falls on such a type, does not arise\": to F-64, as the map sends it.",
  ],
  why=[
    "The map calls it mostly history. With the history cut and the repeat of F-286 cut, three forms of the api remain.",
    "The checks found `:1015` moved to `:1008`. No rule re-reads a citation; flagged here.",
  ],
  rules=[
    "The shape, \"the opening states the main claim\": no answer for an opening that is a list of forms; the list stays, less the repeat.",
    "The cut: decided for the history; the false claim left with it.",
  ])
