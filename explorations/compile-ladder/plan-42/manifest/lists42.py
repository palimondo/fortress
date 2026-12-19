# The briefing and checks lists of climb batch 42's rungs (CLIMB-BATCH-42.md, section 1, "The manifest, rung by rung"),
# for the batch workflow (explorations/coordinator/climb-batch-workflow.md, "The manifest and the scatter"), made from
# plan-41/manifest/lists41.py: each list holds what the rung's section cites, the decisions, the ledger rows, the facts
# that name them, the probes' sections and the code they rest on, and no process position or harness fact, which the
# brief's role text and the fortress-repo skill carry. POSITIONS and FACTS entries are keyed by their numbers. Each
# briefing entry is its facts-extract.sh key, one line on why it is there, and CHECK where the record marks it (check):
# the checks list, read by the skeptic, a repair round and a judge, is those keys in order. No key holds a backslash, a
# backtick, a dollar sign or a double quote, which the script refuses, and no key names a path under .claude/skills/,
# which tools/workflow-scenarios.js refuses in every brief; facts-extract matches a heading without its backticks.
# Changed from lists41.py for this record: the record holds runs (its section 2, "The runs"): RUNS gives run 1, climb
# batch 42, the rungs H, A, C, Z, F, D, L, T, E, U and W1 in that order; run 2, climb batch 42b, K1, Q, G, S, B, W2, M1
# and M2; run 3, climb batch 42c, I. Every briefing ends with REC "The drift check, for every skeptic" and REC "Forks the
# batch takes", both checks. PENDING holds the keys that name a section that a finish-up writes before the launch, "The
# patch, finished" of rungs A and F (the record's section 6, "Before the launch", step 3): the check reports them apart,
# and the launch waits until each matches one place. The keys of runs 2 and 3 are checked again on the landed tree of
# the run before, at the record's amendment.
# The keys are each rung's briefing bullets in section 1, in their order, each as the record writes it, its backticks
# dropped and REC, SPEC and SRC spelled out as section 1's opening paragraph gives them, each with the record's reason,
# its backticks dropped and its first letter capitalized but where it opens with a code name; a check is marked on its
# entry.
# Changed before run 1's launch, after the finish-ups and the composition check (the record's section 9, "Before the
# launch: the composition check on the finished patches"): the frames probe's key REPORT.md#Commands matched two places
# once the finish-up wrote its own "Commands", so F holds it as two keys of one row each, #Commands@OneLibraryComponents
# and #Commands@jars, and K1 as #Commands@jars; Z holds the binary-word link probe's DR-1, for the guard that it takes.
# Changed at run 2's amendment (the record's section 9, "Run 2's amendment"): run 2 holds nine rungs, Z2 added after W2
# (the post-batch review's decision sites 1 and 2; the record's fork X27); W2 gains R-1550's row, the dotted
# applicability's section, walk's preferredDeclaration and the load check's reading of a receiver; K1's reasons for F-354
# and F-521 read as those entries stand after run 1's landing.
# KEY_FIXES: a key of the record that this file holds in another form, each with the reason; check42.js reads the
# record's key through it. None in this record.
# lists(ids) gives the lists of the rungs ids; LISTS and REASONS are lists(IDS).
#   python3 -B lists42.py [--run N]   checks every key of run N (1 by default) with facts-extract.sh --check (each must
# match exactly one place, but the PENDING keys, reported apart) and every reason's form, in $FORTRESS_HOME (this
# checkout by default); it is run again on the tree each run is cut from.
import os, sys
SRC = 'ProjectFortress/src/com/sun/fortress/'
REC = "doc:explorations/coordinator/CLIMB-BATCH-42.md#"
SPEC = "doc:Specification/"
_ROOT = os.environ.get('FORTRESS_HOME', os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../..')))
CHECK = True
FORKS_SECTION = REC + 'Forks the batch takes'
DRIFT_SECTION = REC + 'The drift check, for every skeptic'
PENDING = ('doc:explorations/compile-ladder/plan-42/probes/type-aliases/REPORT.md#The patch, finished',
           'doc:explorations/perf-probes/frames-probe/REPORT.md#The patch, finished')

H_BRIEFING = [
  ('ledger:1490', "The hash's unchecked hit, the gap that closes.", CHECK),
  ('ledger:1496', "The sum's unchecked hit, the gap that closes.", CHECK),
  ("doc:explorations/reviews/jvm-name-collisions-2026-12-17/loader-runtime-verified.md#Finding 1 (site 1): a generic method's instance cache is keyed by a 64-bit hash of its static arguments' text. Confirmed.", 'The probe, its control, the hash and the sites.', CHECK),
  ("doc:explorations/reviews/jvm-name-collisions-2026-12-17/loader-runtime-verified.md#Finding 2 (site 2): a dispatch method's generic arm keeps its instances by a sum of serial numbers. Confirmed.", 'The probe, its control and the reach.'),
  ('code:' + SRC + 'runtimeSystem/RTHelpers.java#    public static Object loadClosureClass(BAlongTree t, String stem, RTTI[] params) {', "The sum's cache.", CHECK),
  ('code:' + SRC + 'compiler/codegen/CodeGen.java#    public void generateGenericMethodClosureFinder(String method_name, final String table_name, String template_class_name, final String class_file, boolean savedInATrait) {', 'The finder that the code generator writes, whose hit is unchecked.'),
  (DRIFT_SECTION, 'The decision sites that your skeptic names, and where to look in your rung.', CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

A_BRIEFING = [
  ('ledger:18', 'The gap that closes: an alias stops both paths at the index builder.', CHECK),
  ('P-197', 'Aliases as the Working Draft defines them, and the double-struck aliases.', CHECK),
  ('P-181', 'Two overloads that differ only by an alias are one declaration twice.'),
  (SPEC + 'basic/types-vals-vars.tex#Type Aliases', 'What an alias is, may take and may not be.', CHECK),
  (SPEC + 'basic/components/source-code.tex#Export Statements', "An api's alias satisfied only by the same declaration.", CHECK),
  ('doc:explorations/compile-ladder/plan-42/probes/type-aliases/REPORT.md#The answer', "The probe's answer, and where the change goes."),
  ('doc:explorations/compile-ladder/plan-42/probes/type-aliases/REPORT.md#The patch, finished', 'The finished patch: what it holds, ran and leaves to the rung.', CHECK),
  (DRIFT_SECTION, 'The decision sites that your skeptic names, and where to look in your rung.', CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

C_BRIEFING = [
  ('ledger:1113', 'The read through two bounds that the order of the list decides, which closes, both halves.', CHECK),
  ('ledger:1073', 'The getters inherited from sibling traits that the Meet Rule skips, which closes.', CHECK),
  ('ledger:1534', 'The setters so inherited, DR-1, which closes.', CHECK),
  ('ledger:1524', "The object's own setter taken over an inherited one that applies, which closes.", CHECK),
  ('ledger:1071', 'The shared lookup on self in a comprises trait, which the patch leaves and which gains a note.'),
  ('P-181', 'An order of declarations never decides a call: it is refused, or a rule decides it.', CHECK),
  (SPEC + 'basic/expressions/field-access.tex#Dotted Field Accesses', 'A field access is a call of a getter, a dotted method.', CHECK),
  ("doc:explorations/compile-ladder/plan-42/probes/getter-method-checking/PROTOTYPE.md#The finish: the rung's tests, the open cases, the whole tracks", 'The patch as finished: its tests, the runs on it, and what it leaves to the rung.', CHECK),
  ('doc:explorations/compile-ladder/plan-42/probes/getter-method-checking/PROTOTYPE.md#The consolidated shape: one place, the copies deleted', 'The one path, the copies deleted, and the lines added and removed.'),
  ('doc:explorations/compile-ladder/plan-42/probes/getter-method-checking/PROTOTYPE.md#New refusals in the one library', "The holds and isEmpty declarations at the library's meets."),
  ('doc:explorations/compile-ladder/plan-42/probes/getter-method-checking/REPORT.md#Ledger rows', 'Which row each difference is, and the note owed to R-1071.'),
  (DRIFT_SECTION, 'The decision sites that your skeptic names, and where to look in your rung.', CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

Z_BRIEFING = [
  ('ledger:675', 'The loader that makes a nat size below 0, which closes.', CHECK),
  ('ledger:1521', 'The ASCII <= and >= of a where clause that do not parse, which closes.', CHECK),
  ('ledger:1522', 'Walk stopping at load on a size condition of a trait or object, which closes.', CHECK),
  ('ledger:1523', "Walk forming a member's types where its condition fails, which closes.", CHECK),
  ('P-55', 'Sizes equal by their written form, which Step 1 keeps.'),
  ('F-547', "What the where clause's size conditions check today, which the patch widens.", CHECK),
  (SPEC + 'basic/trait-parameters.tex#Where Clauses', 'The clause that the patch decides, and where your text goes.', CHECK),
  ('doc:explorations/reviews/size-conditions-design-2026-12-18.md#3.1 Step 1: compute each condition where its sizes are numerals', 'The design of Step 1, its parts (a) to (g).', CHECK),
  ('doc:explorations/compile-ladder/plan-43/probes/size-conditions/REPORT.md#What was built', 'The patch, part by part, and its sites.', CHECK),
  ('doc:explorations/compile-ladder/plan-43/probes/size-conditions/REPORT.md#The gated tests', 'The tests, seen red on the base and green on the patch.'),
  ('doc:explorations/compile-ladder/plan-43/probes/size-conditions/REPORT.md#Not built', "What the patch leaves: the specification's text among it.", CHECK),
  ('doc:explorations/compile-ladder/plan-43/probes/binary-word-link/REPORT.md#Defects, as draft rows@DR-1', 'The walk crash at load that the patch brings in, and the guard that fixes it.', CHECK),
  (DRIFT_SECTION, 'The decision sites that your skeptic names, and where to look in your rung.', CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

F_BRIEFING = [
  ('ledger:1477', 'The frames that record Object at a join, which closes.', CHECK),
  ('ledger:1531', "The numeral places' final fields written outside their initializer, which closes with the raise.", CHECK),
  ('P-199', 'Every class at version 69, once the frames fix has removed the fall-backs.', CHECK),
  ('P-200', 'One registry that loads no class answers every common-supertype question.', CHECK),
  ('P-176', 'One value per numeral place, which way (ii) keeps.'),
  ('F-536', "The frames fix's measure: no fall-back, 8 classes changed."),
  ('F-537', "The registry's measure, and its costs and limits.", CHECK),
  ('F-539', 'Every class loads at 69 once the numeral places change.'),
  ('doc:explorations/perf-probes/frames-probe/REPORT.md#The patch, finished', 'The finished patch: what it holds, ran and leaves to the rung.', CHECK),
  ('doc:explorations/perf-probes/frames-probe/raise-69/REPORT.md#7. Round 3: way (ii)', 'Way (ii), its change and its runs at 69.', CHECK),
  ('doc:explorations/perf-probes/frames-probe/REPORT.md#Commands@OneLibraryComponents', 'The cold compile of the one library into a private caches folder.'),
  ('doc:explorations/perf-probes/frames-probe/REPORT.md#Commands@jars', "The comparison of two trees' jars."),
  (DRIFT_SECTION, 'The decision sites that your skeptic names, and where to look in your rung.', CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

D_BRIEFING = [
  ('ledger:1497', 'The gap that closes.', CHECK),
  ("doc:explorations/reviews/jvm-name-collisions-2026-12-17/loader-runtime-verified.md#Finding 3 (site 3): stamping an instance at a tuple writes a duplicate method. Confirmed, narrowed: the first fault is the checker's, which accepts an invalid set; the loader's missing check is the second.", 'The forms, the refusals today, and why the checker refuses.', CHECK),
  (SPEC + 'advanced/overloading.tex#Declarations with Static Parameters', 'A declaration read over every instance.', CHECK),
  ('code:' + SRC + 'scala_src/typechecker/OverloadingChecker.scala#    private def validOverloadingInner(first: (ArrowType,Option[Int],Option[JavaFunctional]),', 'The rules that read two domains.'),
  ('P-148', "The checker's speed, timed before and after.", CHECK),
  (DRIFT_SECTION, 'The decision sites that your skeptic names, and where to look in your rung.', CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

L_BRIEFING = [
  ('ledger:1500', 'The gap that closes.', CHECK),
  ('code:' + SRC + 'nodes_util/NodeUtil.java#    public static boolean isLiftedCoercion(Decl d) {', 'The test by the prefix.', CHECK),
  ('code:' + SRC + 'compiler/NamingCzar.java#    public static String makeLiftedCoercionName(Id traitName) {', 'The lifted name, made from the prefix.'),
  (SPEC + 'basic/lexical-structure.tex#Reserved Words', 'coerce_Celsius is no reserved word.', CHECK),
  ('F-347', "The fold's method of a numeral coercion, named by the prefix, which your change renames."),
  (DRIFT_SECTION, 'The decision sites that your skeptic names, and where to look in your rung.', CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

T_BRIEFING = [
  ('ledger:1499', 'The gap that closes.', CHECK),
  ('F-354', 'The task classes numbered within the component since R-1488, which stays.'),
  ('code:' + SRC + 'compiler/NamingCzar.java#    public static String gensymTaskName(String packageAndClassName, int[] count) {', 'The name you change.', CHECK),
  (SPEC + 'basic/lexical-structure.tex#Reserved Words', 'Task0 is no reserved word.', CHECK),
  (DRIFT_SECTION, 'The decision sites that your skeptic names, and where to look in your rung.', CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

E_BRIEFING = [
  ('ledger:1493', 'The gap that closes.', CHECK),
  ('P-26', "The team's later word wins; both Executable apis keep run's name.", CHECK),
  ('code:Library/Executable.fsi#  run(): ()', "The one library's Executable, the same line as the prelude's beside it."),
  ('code:' + SRC + 'runtimeSystem/MainWrapper.java#    public static void main(String[] args) {', "The run time's entry, whose lookup you change.", CHECK),
  ('code:' + SRC + 'compiler/codegen/CodeGen.java#    private void generateMainMethod() {', 'The springboard that the code generator writes.'),
  (DRIFT_SECTION, 'The decision sites that your skeptic names, and where to look in your rung.', CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

U_BRIEFING = [
  ('doc:explorations/reviews/dispatch-edge-suite-2026-12-17.md#2. How to read the cases', 'The forms W7, R and RF, and the keys that judge one refusal program on both paths.', CHECK),
  ('doc:explorations/reviews/dispatch-edge-suite-2026-12-17.md#The homes, and what goes into each', 'The homes and their families.', CHECK),
  ('doc:explorations/reviews/dispatch-edge-suite-2026-12-17.md#The renames, and every file that names each', 'The renames and every file that names each.', CHECK),
  ('doc:explorations/reviews/dispatch-edge-suite-2026-12-17.md#New files', 'The two refusal programs that are yours.'),
  ('doc:explorations/reviews/dispatch-edge-suite-2026-12-17.md#The rule for when a case goes in', "A case goes in only where its home's runs stay green.", CHECK),
  ('doc:explorations/reviews/dispatch-edge-suite-2026-12-17.md#O. Operator parameters', 'The operator family, on an operator that no library declares.'),
  ('P-181', 'The order of declarations never decides a call.'),
  (DRIFT_SECTION, 'The decision sites that your skeptic names, and where to look in your rung.', CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

W1_BRIEFING = [
  ('ledger:444', "An object's own dotted method beside an inherited one, the gap that closes.", CHECK),
  ('ledger:1515', 'The Return Type Rule at a tuple instance, the gap that closes.', CHECK),
  ('ledger:1518', "Two varargs declarations whose expansions meet, walk's half, the gap that closes.", CHECK),
  ('ledger:1517', "A dotted and a functional method of one name, walk's half, the gap that closes.", CHECK),
  ('ledger:1525', "A subtrait's dotted varargs method refused beside an inherited plain one, which closes.", CHECK),
  ('doc:explorations/reviews/dispatch-edge-suite-2026-12-17.md#K. Kinds of method and their scope', 'The cases K4 and K9, their forms and answers.'),
  ('code:' + SRC + 'interpreter/evaluator/values/OverloadedFunction.java#    public synchronized boolean finishInitializingSecondPart() {', "Walk's load check.", CHECK),
  ('code:' + SRC + 'interpreter/evaluator/values/Constructor.java#                new OverloadedMethod(ent.getKey(), s, getWithin());', "An object's overloaded methods, compared without the receiver."),
  (DRIFT_SECTION, 'The decision sites that your skeptic names, and where to look in your rung.', CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

K1_BRIEFING = [
  ('P-192', "One table of representations, triggered by representation, never by a name; the flatten is the table's function.", CHECK),
  ('P-191', 'Decisions A and B as one mechanism, which the consolidation rungs prepare.'),
  ('F-378', "Today's tuple spreading, the behaviour that the rung keeps.", CHECK),
  ('F-354', "Two cold compiles by one build give the same class files, RangeInternals' four classes too, so the oracle compares every class; no run has yet compared two builds, so yours is the first.", CHECK),
  ('F-521', 'Every class at version 69, its frames from the registry and no fall-back, so a Fail over line or a VerifyError on either side is a finding.'),
  ('doc:explorations/representation-design/00-rungs.md#How each rung is verified', 'The byte oracle and the suites as the proof, no test first.', CHECK),
  ("doc:explorations/reviews/compiler-architecture-review-2026-12-14.md#1.2 A method's descriptor, and today's flatten (tuple spreading): 6 implementations, ~107 choosing call sites", 'The six places and the call lines.', CHECK),
  ('doc:explorations/reviews/compiler-architecture-review-2026-12-14.md#3.1 The definition', "The oracle's steps, the comparator and the ladder for a difference.", CHECK),
  ('doc:explorations/reviews/compiler-architecture-review-2026-12-14.md#4.1 Needed: they block or de-risk named representation rungs', "K1's content, roles and placement."),
  ('doc:explorations/representation-design/01-table-and-codegen.md#4.1 Entries, and the flatten function', 'The flatten that the new function becomes.'),
  ('doc:explorations/representation-design/01-table-and-codegen.md#2.5 Where the table lives, and who reads it', "The run-time core's rule, no class of the checker."),
  ('doc:explorations/perf-probes/frames-probe/REPORT.md#Commands@jars', "A comparison of two trees' jars replaces the trees' paths first.", CHECK),
  ('code:' + SRC + 'compiler/NamingCzar.java#    public static String jvmMethodDesc(com.sun.fortress.nodes.Type type,', 'The clone that folds into jvmTypeDesc.'),
  ('code:' + SRC + 'runtimeSystem/InstantiationMap.java#    public String getFieldDesc(String s, boolean flattening_tuples) {', "The loader's flag, one of the six places."),
  (REC + 'The rulings on tests written first, and the principles held for his review', 'No test first for a consolidation, a rename or a move, and the principles held for his review.', CHECK),
  ("doc:explorations/reviews/dispatch-edge-suite-2026-12-17.md#A. The argument's shape", "The guard's cases A13, A14 and A15, their outlines, answers and probes."),
  (DRIFT_SECTION, 'The decision sites that your skeptic names, and where to look in your rung.', CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

Q_BRIEFING = [
  ('ledger:1491', 'The overloaded function value whose instance the order of declarations picks, which closes.', CHECK),
  ('P-181', 'An order of declarations never decides a call: it is refused, or a rule decides it.', CHECK),
  ('P-148', "The checker's speed, timed before and after.", CHECK),
  ('doc:explorations/reviews/jvm-name-collisions-2026-12-17/SETTLED.md#Short answer', "Why the read is a static error by the team's rules and P-181.", CHECK),
  (DRIFT_SECTION, 'The decision sites that your skeptic names, and where to look in your rung.', CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

G_BRIEFING = [
  ('ledger:1494', 'The gap that closes.', CHECK),
  (SPEC + 'basic/traits.tex#Method Declarations', 'Getter names may not overlap ordinary method names.', CHECK),
  ('code:' + SRC + 'scala_src/disambiguator/ExprDisambiguator.scala#  private def partitionDecls(decls: List[Decl], paramFields: Set[Id]) = {', 'The refusal in one body.', CHECK),
  ('P-148', "The checker's speed, timed before and after.", CHECK),
  (DRIFT_SECTION, 'The decision sites that your skeptic names, and where to look in your rung.', CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

S_BRIEFING = [
  ('P-189', 'The meet named SQCAP, SYMMETRIC_PARTIAL renamed everywhere, and ComparisonTest1 then running as written.', CHECK),
  ('P-188', "The flip's rename, the precedent, landed by climb batch 41's rung P."),
  ('ledger:1473', 'The row that closes, with its expected failure.', CHECK),
  ('code:Library/FortressLibrary.fsi#    opr SYMMETRIC_PARTIAL(self, other:Comparison): Comparison', 'The first of the names, in the api.', CHECK),
  ('code:Library/FortressLibrary.fss#    opr SYMMETRIC_PARTIAL(self, other:Comparison): Comparison = Unordered', 'The first of the bodies.'),
  ('code:ProjectFortress/library_tests/ComparisonTest1.fss#component ComparisonTest1', "The team's test that then runs on the one library.", CHECK),
  ("code:ProjectFortress/tests/XXXComparisonSqcapWalk.fss#(* SQCAP combines two comparisons by the product order, the team's later name for SYMMETRIC_PARTIAL, as the compiler's prelude states its rule. *)", 'The expected failure that you promote.', CHECK),
  ('P-37', "The prelude's text stays; the rename does not touch it."),
  (DRIFT_SECTION, 'The decision sites that your skeptic names, and where to look in your rung.', CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

B_BRIEFING = [
  ('P-73', "The saturating operators into the one library over the existing helpers, with R-348's test lines respelled to them.", CHECK),
  ('P-38', "The prelude's text is not repaired, except a piece that moves into the one library; the swapped spellings are such a piece, fixed in the prelude, their test lines respelled once.", CHECK),
  ('P-58', 'Every native binding a builtinPrimitive call naming a static helper.', CHECK),
  ('ledger:797', 'The gap that closes.', CHECK),
  ('ledger:348', "The prelude's reversed spellings, which you fix in the prelude, its eleven programs' lines respelled; the gap that closes with them.", CHECK),
  ('code:ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss#    opr BOXPLUS(self, other:ZZ32): ZZ32 = jIntWrappingAdd(self,other)', 'A swapped declaration of the prelude, its BOX spelling over a wrapping helper.'),
  ("doc:explorations/perf-probes/switchover-inventory/probe-x/REPORT.md#(a) The prelude's spellings: 67 programs", "Its class a1, R-348's programs and their operators."),
  ('F-130', "The wrapping operators, the library's precedent.", CHECK),
  (SPEC + 'basic/operators/opr-overview.tex#Addition and Subtraction Operators', 'Saturating addition and subtraction on fixed-size integers.', CHECK),
  (SPEC + 'basic/operators/opr-overview.tex#Multiplication, Division, Modulo, and Remainder Operators', 'Saturating multiplication, BOXDOT or BOXTIMES.', CHECK),
  ('code:Library/FortressLibrary.fsi#    abstract opr DOTPLUS(self,b:I):I', "The wrapping operators' abstract declarations on Integral."),
  ('code:Library/FortressLibrary.fss#    opr DOTPLUS(self,b:ZZ32):ZZ32 =', 'A wrapping binding, the form of yours.', CHECK),
  ('code:ProjectFortress/LibraryBuiltin/FortressBuiltin.fss#    opr DOTPLUS(self,b:NN32):NN32 =', "NN32's binding, in the builtin component."),
  ('code:' + SRC + 'nativeHelpers/simpleIntArith.java#    public static int intSaturatingAdd(int a, int b) {', 'The saturating helpers.', CHECK),
  (DRIFT_SECTION, 'The decision sites that your skeptic names, and where to look in your rung.', CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

W2_BRIEFING = [
  ('ledger:1309', 'A plain declaration over a varargs expansion, the gap that closes.', CHECK),
  ('ledger:1508', 'Numerals through a pair parameter, the gap that closes.', CHECK),
  ('ledger:1550', "A dotted call's choice that reads no receiver, the gap that closes.", CHECK),
  ('P-46', "A numeral's own coercion reaches a more specific declaration.", CHECK),
  ('doc:explorations/reviews/dispatch-edge-suite-2026-12-17.md#N. Coercion and numerals', 'The cases N1 and N6.'),
  ('doc:explorations/reviews/dispatch-edge-suite-2026-12-17.md#V. Varargs', 'V3, and the cases that later rungs add to the promoted home.'),
  ('code:' + SRC + 'interpreter/evaluator/values/OverloadedFunction.java#    private SingleFcn bestMatchForNumerals(List<FValue> args, List<Overload> someOverloads, boolean[] ownCoercion) {', "Walk's choice for numerals.", CHECK),
  (SPEC + 'basic/overloading.tex#Applicability to Dotted Method Calls', "A dotted call's applicability, its receiver read with its arguments.", CHECK),
  ('code:' + SRC + 'interpreter/evaluator/values/OverloadedFunction.java#    private boolean preferredDeclaration(SingleFcn f, SingleFcn inf, SingleFcn g, SingleFcn ing) {', "Walk's choice between two declarations, which reads no receiver.", CHECK),
  ('code:' + SRC + 'interpreter/evaluator/values/Constructor.java#                    check.addOverload(m.selfParameterIndex < 0 ? new Overload.MethodOverload(m) : new Overload(m));', "The load check's reading of a dotted method with its receiver, the precedent."),
  (DRIFT_SECTION, 'The decision sites that your skeptic names, and where to look in your rung.', CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

Z2_BRIEFING = [
  ('doc:explorations/reviews/batch-42-review.md#7. Decision sites that the rungs added where code elsewhere already decides', 'The two sites, the places that decide each, and the move.', CHECK),
  ('F-140', 'A size outside its kind refused on both paths and by the class loader, the range that you keep.', CHECK),
  ('F-547', "The size conditions as run 1 built them, the loader's functions among them."),
  ('code:' + SRC + 'runtimeSystem/Naming.java#    public static String refusedInstance(String stem, XlationData xl, List<String> sargs) {', "The loader's fit, its words and its walk over a condition.", CHECK),
  ('code:' + SRC + 'runtimeSystem/Naming.java#    public static String foldSize(String spelled, Map<String, String> sizes) {', 'The other walk over the same postfix spelling.', CHECK),
  ('code:' + SRC + 'scala_src/typechecker/TypeWellFormedChecker.scala#  private def sizeOutOfRange(sarg: StaticArg, kinds: List[StaticParamKind]): Option[String] = {', "The checker's fit and its words, which every path takes.", CHECK),
  ('code:' + SRC + 'interpreter/evaluator/EvalType.java#    public static void bindGenericParameters(List<StaticParam> params,', "Walk's fit where it binds a size, with its own words."),
  (REC + 'The rulings on tests written first, and the principles held for his review', 'No test first for a consolidation, which deletes every copy that it replaces.', CHECK),
  (DRIFT_SECTION, 'The decision sites that your skeptic names, and where to look in your rung.', CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

M1_BRIEFING = [
  ('P-37', 'One library becomes the library that the compiler checks, the prelude deleted, its tests kept.', CHECK),
  ('F-522', "The prelude's tracks under the one library, the cascade and the classes.", CHECK),
  ('F-496', 'The sample before it, 38 of 40 passing as written.'),
  ('ledger:1299', 'The cascade: a test that reads the prelude fails every later link of its JVM.', CHECK),
  ('doc:explorations/perf-probes/switchover-inventory/probe-x/REPORT.md#1.4 The classes', 'How a failing program was classed, and the tsv files.', CHECK),
  ('doc:explorations/perf-probes/switchover-inventory/probe-x/REPORT.md#3. The move, sized', "The move's parts and sizes."),
  ('doc:explorations/perf-probes/switchover-inventory/probe-x/REPORT.md#Rules for the skills', "Running the tests under the one library, and the cascade's rule.", CHECK),
  (REC + "The move's rule, for M1 and M2", 'What moves, where, and how it is proved.', CHECK),
  (DRIFT_SECTION, 'The decision sites that your skeptic names, and where to look in your rung.', CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

M2_BRIEFING = [
  ('P-37', 'One library becomes the library that the compiler checks, the prelude deleted, its tests kept.', CHECK),
  ('F-522', "The prelude's tracks and step 7's 110 under the one library.", CHECK),
  ('ledger:1299', 'The cascade: a test that reads the prelude fails every later link of its JVM.'),
  ('ledger:343', "ExportVarRungX's gap, an exported variable beside the library's shared.", CHECK),
  ('ledger:1000', "RR64FunctionsRungF's gap, round of an RR64.", CHECK),
  ('ledger:661', "XXXStridedRangeRungT's gap, a strided range with no generator.", CHECK),
  ('ledger:701', "XXXVarargsContractUse's gap, a function with a contract.", CHECK),
  ('ledger:1277', "FixedWidthOverflowRungB's gap in step 7."),
  ('ledger:747', "emptyLoop's gap in step 7."),
  ('ledger:1482', "GenericMethodOverloadSetWalk's gap in step 7."),
  ("doc:explorations/perf-probes/switchover-inventory/probe-x/REPORT.md#1.3 Step 7's 110", "The list's 110 prelude-only programs under the one library, 107 passing.", CHECK),
  ('doc:explorations/perf-probes/switchover-inventory/probe-x/REPORT.md#(e) Real gaps of the one library: 4 programs in the tracks, 3 in step 7', 'The seven gaps and their failures.', CHECK),
  ("doc:explorations/perf-probes/switchover-inventory/probe-x/REPORT.md#(a) The prelude's spellings: 67 programs", 'The tests that do not move as written, and why.'),
  ('doc:explorations/perf-probes/switchover-inventory/probe-x/REPORT.md#Rules for the skills', 'Running the tests under the one library.'),
  (REC + "The move's rule, for M1 and M2", 'What moves, where, and how it is proved.', CHECK),
  (DRIFT_SECTION, 'The decision sites that your skeptic names, and where to look in your rung.', CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

I_BRIEFING = [
  ('ledger:1526', 'The four types declared nowhere, which closes.', CHECK),
  ('P-196', "The four types built now, and the table's byte and short kinds later.", CHECK),
  ('P-74', 'An exact conversion is implicit.', CHECK),
  ('P-73', 'Overflow raises; the wrapping and saturating forms.'),
  ('doc:explorations/reviews/specified-types-inventory-2026-12-17.md#2.1 ZZ8, ZZ16, NN8, NN16 (P-196 builds them now)', 'The design of the four types and its traps.', CHECK),
  (SPEC + 'basic/types-vals-vars.tex#Types in the Fortress Standard Libraries', "The specification's integer types, the four among them."),
  (DRIFT_SECTION, 'The decision sites that your skeptic names, and where to look in your rung.', CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

KEY_FIXES = {}

RUNS = {'1': ('H', 'A', 'C', 'Z', 'F', 'D', 'L', 'T', 'E', 'U', 'W1'),
        '2': ('K1', 'Q', 'G', 'S', 'B', 'W2', 'Z2', 'M1', 'M2'),
        '3': ('I',)}
OPTIONAL = {'1': (), '2': (), '3': ()}
ORDER = RUNS['1'] + RUNS['2'] + RUNS['3']
_B = {'H': H_BRIEFING, 'A': A_BRIEFING, 'C': C_BRIEFING, 'Z': Z_BRIEFING, 'F': F_BRIEFING, 'D': D_BRIEFING, 'L': L_BRIEFING, 'T': T_BRIEFING, 'E': E_BRIEFING, 'U': U_BRIEFING, 'W1': W1_BRIEFING, 'K1': K1_BRIEFING, 'Q': Q_BRIEFING, 'G': G_BRIEFING, 'S': S_BRIEFING, 'B': B_BRIEFING, 'W2': W2_BRIEFING, 'Z2': Z2_BRIEFING, 'M1': M1_BRIEFING, 'M2': M2_BRIEFING, 'I': I_BRIEFING}
IDS = tuple(r for r in ORDER if _B[r])
assert all([e[0] for e in _B[r]].count(FORKS_SECTION) == 1 for r in IDS), 'each briefing names the forks once'
assert all([e[0] for e in _B[r]].count(DRIFT_SECTION) == 1 for r in IDS), 'each briefing names the drift check once'


def lists(ids=IDS):
    """(LISTS, REASONS) for the rungs ids: LISTS[r] is (briefing keys, checks keys), REASONS[r] the (key, reason) pairs."""
    assert all(r in IDS for r in ids), ids
    out_l, out_r = {}, {}
    for r in ids:
        es = [(e[0], e[1], len(e) > 2 and e[2]) for e in _B[r]]
        out_l[r] = ([k for k, _, _ in es], [k for k, _, c in es if c])
        out_r[r] = [(k, why) for k, why, _ in es]
    return out_l, out_r


LISTS, REASONS = lists(IDS)


def reason_problems(rid, reasons=None):
    out = []
    for k, r in (reasons or REASONS)[rid]:
        if not r or not r.strip():
            out.append((k, 'no reason'))
        elif '\n' in r or '`' in r or any(ord(c) > 127 for c in r):
            out.append((k, 'a reason is one ASCII line with no backtick'))
        elif not r.endswith('.') or len(r) > 240:
            out.append((k, 'a reason ends with a full stop and is at most 240 characters'))
    return out


if __name__ == '__main__':
    import subprocess, re
    root = _ROOT
    argv = sys.argv[1:]
    run = argv[argv.index('--run') + 1] if '--run' in argv else '1'
    assert run in RUNS, ('no such run', run)
    bad, pending = 0, 0
    print('tree', root)
    CHECKED = RUNS[run]
    print('rungs', ', '.join(CHECKED), '(run %s)' % run)

    def check(keys):
        r = subprocess.run(['bash', 'explorations/coordinator/tools/facts-extract.sh', '--check'] + list(keys), capture_output=True, text=True, cwd=root)
        return r, [int(x) for x in re.findall(r'\[([0-9]+) bytes\]', r.stdout)]
    for rid in CHECKED:
        b, c = LISTS[rid]
        rp = reason_problems(rid, REASONS)
        print(rid, 'reasons', len(REASONS[rid]), 'for', len(b), 'briefing keys |', 'problems', len(rp))
        for k, why in rp: print('   PROBLEM', why, ':', k[:200])
        if rp: bad += 1
        for name, keys in (('briefing', b), ('checks', c)):
            if len(set(keys)) != len(keys):
                print('   PROBLEM duplicate key in', rid, name); bad += 1
            badk = [k for k in keys if not k.strip() or k.startswith('-') or re.search(r'["`$\\\n]', k) or any(ord(ch) > 127 for ch in k) or '.claude/skills/' in k]
            if badk:
                print('   PROBLEM keys the script refuses', rid, name, badk); bad += 1
            if name == 'checks':
                stray = [k for k in keys if k not in b]
                if stray:
                    print('   PROBLEM checks keys not in the briefing', rid, stray); bad += 1
            live = [k for k in keys if k not in PENDING]
            held = [k for k in keys if k in PENDING]
            r, _ = check(live)
            lines = r.stdout.strip().splitlines()
            probs = [l for l in lines if 'not one' in l or 'NOT FOUND' in l or 'no match' in l.lower() or 'no line of' in l or 'no such file' in l]
            total = [l for l in lines if l.startswith('Total')]
            print(rid, name, 'keys', len(live), 'exit', r.returncode, '|', total[0] if total else r.stderr.strip()[:200])
            for l in probs: print('   PROBLEM', l[:300])
            if r.returncode or probs:
                bad += 1
                if os.environ.get('VERBOSE'): print(r.stdout)
            for k in held:
                r2, sizes = check([k])
                ok = r2.returncode == 0 and len(sizes) == 1
                print('   PENDING', 'found' if ok else 'not yet written', ':', k)
                if not ok and name == 'briefing': pending += 1
        fk = [k for k in b if k == FORKS_SECTION]
        r, sizes = check(fk)
        total = [l for l in r.stdout.strip().splitlines() if l.startswith('Total')]
        print(rid, 'forks', ', '.join(k.split('#')[-1] for k in fk), '(whole) |', ' + '.join(map(str, sizes)), '=', sum(sizes), 'bytes |', total[0] if total else r.stderr.strip()[:200])
        if r.returncode or len(sizes) != len(fk) or len(fk) != 1:
            print('   PROBLEM the forks key is not held once, or matches no one place'); bad += 1
    print('bad lists', bad, '| pending keys not yet written', pending)
    sys.exit(1 if bad else 0)
