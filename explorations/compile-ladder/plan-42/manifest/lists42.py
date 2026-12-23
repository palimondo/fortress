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
# Changed at run 3's amendment (the record's section 9, "Run 3's amendment"): run 3 holds eleven rungs, I, D2, D3, K2,
# K4, W3, Z3, G2, Q2, A2 and P in that order; I's briefing gains the sources check of the inventory's Q-B, P-75, R-575,
# P-38, the rewriter's transfer and CodeGen's NUMBER_CONVERSIONS (the record's fork X26 as corrected, and X30); K1's key
# of NamingCzar.jvmMethodDesc, which K1 deleted, is read through KEY_FIXES at jvmTypeDesc, into which it folded (run 2's
# post-batch review, its list for run 3, item 6; K1.skeptic.5), so that lists42.py --run 2 still checks K1's keys.
# Changed at run 4's amendment (the record's section 9, "Run 4's amendment"): run 4 holds ten rungs, V, I2, N, Z4, D4,
# W4, G3, A3, K3 and J in that order, written from the research of 2026-12-20 and run 3's settled fixes (the record's
# forks X31 to X35); I's reasons for P-74, P-75 and R-575 read as the research of 2026-12-20 left them, P-75
# withdrawn and R-575 closed, so lists42.py --run 3 no longer finds P-75 in POSITIONS, a key that no run reads again.
# Changed at run 4's addendum (the record's section 9, "Run 4's addendum: C6"): C6's briefing, and run 4 at eleven
# rungs, V, I2, N, Z4, K3, C6, D4, W4, G3, A3 and J, K3 before C6 and C6 before D4 by their lowest edited lines.
# KEY_FIXES: a key of the record that this file holds in another form, each with the reason; check42.js reads the
# record's key through it. One since run 3's amendment: K1's key of the deleted NamingCzar.jvmMethodDesc.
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
  ("doc:explorations/reviews/jvm-name-collisions-2026-12-17/evidence/loader-runtime-verified.md#Finding 1 (site 1): a generic method's instance cache is keyed by a 64-bit hash of its static arguments' text. Confirmed.", 'The probe, its control, the hash and the sites.', CHECK),
  ("doc:explorations/reviews/jvm-name-collisions-2026-12-17/evidence/loader-runtime-verified.md#Finding 2 (site 2): a dispatch method's generic arm keeps its instances by a sum of serial numbers. Confirmed.", 'The probe, its control and the reach.'),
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
  ("doc:explorations/reviews/jvm-name-collisions-2026-12-17/evidence/loader-runtime-verified.md#Finding 3 (site 3): stamping an instance at a tuple writes a duplicate method. Confirmed, narrowed: the first fault is the checker's, which accepts an invalid set; the loader's missing check is the second.", 'The forms, the refusals today, and why the checker refuses.', CHECK),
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
  ('code:' + SRC + 'compiler/NamingCzar.java#    public static String jvmTypeDesc(final com.sun.fortress.nodes.Type type,', 'The clone that folds into jvmTypeDesc.'),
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
  ('P-74', "Each wider integer type coerces from each narrower one, and an exact conversion is implicit; the float edges waited, and are run 4's I2 since 2026-12-20.", CHECK),
  ('P-75', 'The rule for NN32 into RR64 that the float edges waited on, withdrawn on 2026-12-20 with items 21 and 281: the four types into RR64 only, R-1565, rung I2.'),
  ('ledger:575', "The row of P-75's conflict, closed on 2026-12-20 as settled; beside it run 3 filed the row of the edges, R-1565."),
  ('doc:explorations/reviews/small-types-float-coercions-2026-12-19.md#The answer', 'Why the eight float edges are not built, and which pairs would tie.', CHECK),
  ('P-73', 'Overflow raises; the wrapping and saturating forms.'),
  ('P-38', 'A piece of the prelude that moves is made correct; a wrong helper that your binding names is fixed in the helper, test first.', CHECK),
  ('doc:explorations/reviews/specified-types-inventory-2026-12-17.md#2.1 ZZ8, ZZ16, NN8, NN16 (P-196 builds them now)', 'The design of the four types and its traps.', CHECK),
  (SPEC + 'basic/types-vals-vars.tex#Types in the Fortress Standard Libraries', "The specification's integer types, the four among them."),
  ('code:' + SRC + 'compiler/BuiltinPrimitiveRewriter.java#    private static String transfer(String declared, Class<?> c, String helper, boolean result) {', "The compiled path's transfer readings, where NN32's and NN64's stand.", CHECK),
  ('code:' + SRC + 'compiler/codegen/CodeGen.java#    private static final Map<String, String[]> NUMBER_CONVERSIONS', "A numeral coercion's conversions by type, one of your two declarations of CodeGen.java."),
  (DRIFT_SECTION, 'The decision sites that your skeptic names, and where to look in your rung.', CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

D2_BRIEFING = [
  ('ledger:1501', 'Two varargs functions whose expansions meet at no argument, accepted, which closes.', CHECK),
  ('ledger:1554', 'The same pair as dotted and functional methods, which closes.', CHECK),
  ('ledger:1504', 'A valid set whose meet only an expansion declares, refused, which closes.', CHECK),
  ('ledger:1543', 'A method over a type parameter beside one of no parameters, which closes.', CHECK),
  ('ledger:1439', 'A parameter of type () read at length one, which closes.', CHECK),
  ('doc:explorations/reviews/dispatch-edge-suite-2026-12-17.md#V. Varargs', 'The cases V7 and V8, their outlines, answers and homes.'),
  ('code:' + SRC + 'scala_src/typechecker/OverloadingChecker.scala#    private def expandedAt(a: ArrowType, d: Int, n: Int): Option[ArrowType] = {', "The check's expansion of a varargs declaration.", CHECK),
  ('code:' + SRC + 'scala_src/typechecker/OverloadingChecker.scala#    private def atOneParameter(first: (ArrowType,Option[Int],Option[JavaFunctional]),', "The check's reading of a lone parameter."),
  ('P-148', "The checker's speed, timed before and after.", CHECK),
  (DRIFT_SECTION, 'The decision sites that your skeptic names, and where to look in your rung.', CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

D3_BRIEFING = [
  ('ledger:1502', "An opr-parameter method not held to the rules beside its component's operators, which closes.", CHECK),
  ('ledger:1512', 'Restriction 1, one operator for two operator parameters, which closes.', CHECK),
  ('ledger:1548', "Restriction 2, an operator parameter given another operator method's name, which closes.", CHECK),
  ('ledger:1366', 'The crash at an opr static parameter, which closes.', CHECK),
  ('doc:explorations/reviews/dispatch-edge-suite-2026-12-17.md#O. Operator parameters', "The cases O1 to O3, their outlines, answers and the family's home.", CHECK),
  ('code:' + SRC + 'scala_src/useful/SNodeUtil.scala#  def alphaRenameTypeSchema(t: Type, env: KindEnv): Type = {', "The first site that reads an opr parameter's name as an Id."),
  ('code:' + SRC + 'scala_src/typechecker/OverloadingChecker.scala#    def checkOverloading(): JavaList[StaticError] = {', "Where the component's declarations are gathered for the check."),
  ('P-198', "A structure that later work rests on, designed so that every case the team's sources specify fits."),
  ('P-148', "The checker's speed, timed before and after.", CHECK),
  (DRIFT_SECTION, 'The decision sites that your skeptic names, and where to look in your rung.', CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

K2_BRIEFING = [
  ('doc:explorations/representation-design/00-rungs.md#The table@K2, the pawn decided once', "The rung table's K2: the function, its sites and its proof.", CHECK),
  ("doc:explorations/reviews/compiler-architecture-review-2026-12-14.md#1.3 A name's mangling: 3 method-name forms, and the pawn at 16 sites", "The pawn's 16 sites and its four sets.", CHECK),
  ('doc:explorations/reviews/batch-42-review.md#7. Decision sites that the rungs added where code elsewhere already decides', "Run 1's sites 3 and 4, the places that decide each, and the move.", CHECK),
  ('F-570', 'The byte oracle across two builds, its rule of work and its limits.', CHECK),
  ('F-378', 'Tuple spreading by one function since K1, the behaviour that your Flatten sites keep.'),
  ('ledger:1556', 'The imported tuple variable that dies at class load, which closes.', CHECK),
  ('doc:explorations/compile-ladder/rung-compiled-flatten-one-function/SKEPTIC.md#The drift check', "K1's skeptic's sites that still decide a lone tuple parameter's spread."),
  ('code:' + SRC + 'compiler/NamingCzar.java#    public static String mangleAwayFromOverload(String mname) {', "The pawn's one mangler, called at each site.", CHECK),
  ('code:' + SRC + 'nodes_util/NodeUtil.java#    public static boolean isLiftedCoercion(Decl d) {', "One reader of the lifted coercion's prefix of seven."),
  ('P-148', "The checker's speed, timed before and after.", CHECK),
  (REC + 'The rulings on tests written first, and the principles held for his review', 'No test first for a consolidation, which deletes every copy that it replaces.', CHECK),
  (DRIFT_SECTION, 'The decision sites that your skeptic names, and where to look in your rung.', CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

K4_BRIEFING = [
  ('doc:explorations/representation-design/00-rungs.md#The table@K4, one cell-access emitter', "The rung table's K4: the emitter and its proof.", CHECK),
  ("doc:explorations/reviews/compiler-architecture-review-2026-12-14.md#1.11 Cells and generated classes' template parameters", 'The three emitters and why they are one decision.'),
  ('F-570', 'The byte oracle across two builds, its rule of work and its limits.', CHECK),
  ('code:' + SRC + 'compiler/codegen/VarCodeGen.java#    public static class MutableStaticBinding extends NeedsType {', 'The cell of a static field, its read and write.', CHECK),
  ('code:' + SRC + 'compiler/codegen/VarCodeGen.java#    public static class LocalMutableVar extends VarCodeGen {', 'The cell of a local, its read and write.'),
  ('code:' + SRC + 'compiler/codegen/VarCodeGen.java#    public static class MutableTaskVarCodeGen extends VarCodeGen {', "The cell of a task's field, its read and write."),
  (REC + 'The rulings on tests written first, and the principles held for his review', 'No test first for a consolidation, which deletes every copy that it replaces.', CHECK),
  (DRIFT_SECTION, 'The decision sites that your skeptic names, and where to look in your rung.', CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

W3_BRIEFING = [
  ('ledger:1545', "A generic object's dotted methods refused over its type parameter, which closes.", CHECK),
  ('ledger:1549', 'A set whose overlap a generic bounded by both covers, wrongly refused, which closes.', CHECK),
  ('ledger:1551', 'The Subtype Rule across two lengths, which closes.', CHECK),
  ('ledger:1552', "A trait's own wider dotted method where no object extends it, which closes.", CHECK),
  ('doc:explorations/reviews/batch-42b-review.md#7. Decision sites that the rungs added where code elsewhere already decides', "W2's two sites, the places that decide each, and the move.", CHECK),
  ('code:' + SRC + 'interpreter/evaluator/values/OverloadedFunction.java#    private static List<FType> atCall(SingleFcn f, SingleFcn inf, int n, boolean receiver) {', "A declaration's domain at a call, the one reading.", CHECK),
  ('code:' + SRC + 'interpreter/evaluator/values/OverloadedFunction.java#    static private DomainReading methodPairValid(Overload o1, Overload o2, Collection<Overload> all) {', "The load check's reading of two dotted methods.", CHECK),
  ('code:' + SRC + 'interpreter/evaluator/values/Coercions.java#    static boolean moreSpecific(List<FType> c, List<FType> d, int n) {', 'The comparison with coercion, which reads a domain by its own idiom.'),
  (SPEC + 'basic/overloading.tex#Applicability to Dotted Method Calls', "A dotted call's applicability, its receiver read with its arguments.", CHECK),
  (DRIFT_SECTION, 'The decision sites that your skeptic names, and where to look in your rung.', CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

Z3_BRIEFING = [
  ('ledger:1539', 'The written call whose size condition the checker does not decide, which closes.', CHECK),
  ('ledger:1563', "The loader's garbled display of a failed condition, which closes.", CHECK),
  ('ledger:1564', "Walk's size operations in a long, which closes.", CHECK),
  ('F-140', "A size's range on both paths and in the loader, decided by Naming.sizeOutOfKind.", CHECK),
  ('F-547', "The size conditions as built, the loader's functions among them.", CHECK),
  ('code:' + SRC + 'runtimeSystem/Naming.java#    public static String sizeOutOfKind(java.math.BigInteger v, String shown, boolean nat, boolean intKind) {', "The one fit, which the value's fit calls.", CHECK),
  ('code:' + SRC + 'scala_src/useful/STypesUtil.scala#  def clearStaticParams(typ: Type, sparams: List[StaticParam]): Type = {', "Where a written call's where clause is dropped.", CHECK),
  ('code:' + SRC + 'scala_src/typechecker/impls/Functionals.scala#  def unmetCondition(arrow: ArrowType, liftedArrow: ArrowType,', "The checker's decision of a call's condition."),
  ('P-148', "The checker's speed, timed before and after.", CHECK),
  (REC + 'The rulings on tests written first, and the principles held for his review', 'No test first for a consolidation, which deletes every copy that it replaces.', CHECK),
  (DRIFT_SECTION, 'The decision sites that your skeptic names, and where to look in your rung.', CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

G2_BRIEFING = [
  ('ledger:1511', "A call that a trait's own dotted method shadows, which closes.", CHECK),
  ('ledger:1516', "A dotted and a functional method of one name, the checker's half, which closes.", CHECK),
  ('ledger:1557', 'A settable field beside an inherited method of another type, which closes.', CHECK),
  ('ledger:1513', "G's fork, item 707, whose default G's collection keeps."),
  ('doc:explorations/reviews/dispatch-edge-suite-2026-12-17.md#K. Kinds of method and their scope', 'The cases K3 and K9, their outlines, answers and homes.', CHECK),
  (SPEC + 'advanced/overloading.tex#Principles of Overloading', 'A dotted and a functional method of one name, refused directly or by inheritance.'),
  ('code:' + SRC + 'scala_src/useful/STypesUtil.scala#  def exprProvidedMembers(ws: Iterable[TraitTypeWhere], env: NameEnv): Set[(String, Int, Boolean)] = {', "G's collection, which counts parameters.", CHECK),
  ('code:' + SRC + 'scala_src/useful/STypesUtil.scala#  def providedAndOverridden(tt: TraitType,', "The checker's exact reading of what a type provides."),
  ('code:' + SRC + 'interpreter/evaluator/values/OverloadedFunction.java#    public static final class FunctionalMethodMeets {', "Walk's copy of the rule, which goes.", CHECK),
  ('P-148', "The checker's speed, timed before and after.", CHECK),
  (DRIFT_SECTION, 'The decision sites that your skeptic names, and where to look in your rung.', CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

Q2_BRIEFING = [
  ('ledger:1535', 'The dotted call through two bounds that the checker accepts, which closes.', CHECK),
  ('doc:explorations/compile-ladder/plan-42/probes/r1535-audit/REPORT.md#6. The rung: what a planner can brief from', 'The goal, the patch, its tests and guards, and its boundaries.', CHECK),
  ('doc:explorations/compile-ladder/plan-42/probes/r1535-audit/REPORT.md#1. The cause', 'Why the call passes: the tie path, not the comparison.', CHECK),
  ('doc:explorations/compile-ladder/plan-42/probes/r1535-audit/REPORT.md#4. The calls whose choice moves', 'The eight call sites that the change moves, and why.'),
  ('doc:explorations/compile-ladder/plan-42/probes/r1535-audit/REPORT.md#Defects', 'The draft rows A and B and the replacement notes for R-1535.', CHECK),
  ('P-60', 'The comprises tie, which stands only where coverage justifies it.'),
  (SPEC + 'basic/overloading.tex#Overloading Resolution', "A dotted declaration's specificity, the sentence that you reword."),
  ('code:' + SRC + 'exceptions/ApplicationError.scala#case class AmbiguousInstanceError(arrow: ArrowType,', "The checker's words for an unfixed instance, which you reword."),
  ('P-148', "The checker's speed, timed before and after.", CHECK),
  (DRIFT_SECTION, 'The decision sites that your skeptic names, and where to look in your rung.', CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

A2_BRIEFING = [
  ('ledger:1536', "The export check's comparison after expansion, which closes.", CHECK),
  ('ledger:1537', 'The where-clause alias that is undefined, which closes.', CHECK),
  ('P-197', 'Aliases as the Working Draft defines them.', CHECK),
  (SPEC + 'basic/types-vals-vars.tex#Type Aliases', 'What an alias is, may take and may not be.', CHECK),
  (SPEC + 'basic/components/source-code.tex#Export Statements', "An api's alias satisfied only by the same declaration, by its text.", CHECK),
  ('code:' + SRC + 'scala_src/typechecker/ExportChecker.scala#  private def equalTypeAliases(inAPI: TypeAlias, inComp: TypeAlias): Boolean =', "The export check's comparison of two aliases.", CHECK),
  ('code:' + SRC + 'scala_src/types/TypeAnalyzer.scala#      def walkTraitTypeInner(t: TraitType, n: Id, a: List[StaticArg]) = {', "The checker's alias arm, which no type should reach."),
  ('P-148', "The checker's speed, timed before and after.", CHECK),
  (DRIFT_SECTION, 'The decision sites that your skeptic names, and where to look in your rung.', CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

P_BRIEFING = [
  ('doc:explorations/reviews/splittable-prng-2026-12-14.md#6. Pedigree or split-at-fork, in 2026', "The draws' shapes, their dependence on the fork structure, and item 660's options.", CHECK),
  ('F-505', 'The pedigree draws on both paths, the same at every run of one program on one path.', CHECK),
  ('F-506', "The grain knob, FORTRESS_LOOP_CHUNK, where the library's splits stop.", CHECK),
  ('F-357', "The weights' reader, not correctly rounded, whose values the test asserts as they stand."),
  ('F-130', 'The wrapping operators, over which SplitMix64 and LXM are written.'),
  ('P-102', "Each value asserted inside the test, and the suite's verdict as the check."),
  (DRIFT_SECTION, 'The decision sites that your skeptic names, and where to look in your rung.', CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

V_BRIEFING = [
  ('ledger:1600', 'The article before a type name that opens with a capital vowel, which closes.', CHECK),
  ('ledger:1559', "The one library's Comparison with no asExprString, where the team's test stops, which closes.", CHECK),
  ('ledger:1561', "The lazy meet missing from the api's Comparison, which closes.", CHECK),
  ('ledger:363', "The prelude's own debug rendering, which stays until the prelude goes."),
  ('doc:explorations/reviews/items-707-708-2026-12-20.md#3.4 Recommendation (the default): (a), respell the four asserts', 'Item 708 settled: the four asserts respelled once and the test run, and why.', CHECK),
  ('doc:explorations/reviews/items-research-fable-read-2026-12-20.md#2.2 Item 708', "The read's addition: the article fixed first, so that one assert is respelled once.", CHECK),
  ('P-91', 'The article form, the debug rendering on both paths.'),
  ('P-189', "The comparisons' meet named SQCAP, and the team's ComparisonTest1 on the one library."),
  ('F-567', "The team's ComparisonTest1 on the one library: linked and unrun, and why."),
  ('code:ProjectFortress/LibraryBuiltin/FortressBuiltin.fss#    getter asDebugString(): String  = do', 'The article, which R-1600 fixes.', CHECK),
  ('doc:explorations/reviews/harvest-items-2026-12-20.md#8.5 Cost', 'The character categories carried: 57 names beside Char and their tests.'),
  ('doc:explorations/reviews/harvest-items-2026-12-20.md#9.3 The specification and the one library', "String's three methods and indexOf's first index, against the one library's today.", CHECK),
  (DRIFT_SECTION, 'The decision sites that your skeptic names, and where to look in your rung.', CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

I2_BRIEFING = [
  ('ledger:1565', "The four types' coercions into RR64, missing, which closes.", CHECK),
  ('P-74', 'Exact conversions implicit; into a float, a coercion into RR64 where it leaves one narrowest type, the four types among them.', CHECK),
  ('P-196', 'The four types built as NN32 is, the table later.'),
  ('P-202', 'Each conversion at every width of the integer family, or at none.'),
  ('P-165', "Each type's = with each type it coerces into, and the norm at each number type.", CHECK),
  ('doc:explorations/reviews/items-21-281-2026-12-20.md#6. The change in full', 'The change line by line: the library, the specification and the tests.', CHECK),
  ('doc:explorations/reviews/items-research-fable-read-2026-12-20.md#3.3 The four small types into RR64 only', 'Why RR64 only, of the ways that keep the promotion.'),
  ('doc:explorations/reviews/harvest-items-2026-12-20.md#3.7 What carrying costs', 'The checked shift carried: its declarations, helpers, text and tests, and the team tests that wait.', CHECK),
  ('doc:explorations/reviews/harvest-items-2026-12-20.md#12. The pieces for batch 42', "The harvest's integer piece and its files."),
  (SPEC + 'basic/conversions-coercions.tex#Principles of Coercion', 'The automatic conversions into RR64, which the four join.', CHECK),
  (SPEC + 'appendices/changes.tex#Integers in floating-point expressions', 'The Appendix I entry whose change and rationale you revise.'),
  (DRIFT_SECTION, 'The decision sites that your skeptic names, and where to look in your rung.', CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

N_BRIEFING = [
  ('P-204', 'A decision made in several places made one before new design lands on it.', CHECK),
  ('F-140', "A size's range decided by Naming.sizeOutOfKind, beside which the table goes."),
  ('F-571', "The four types' ranges as rung I wrote them into each table."),
  ('code:' + SRC + 'scala_src/typechecker/CoercionOracle.scala#  private val integerRanges', "The checker's copy of the integer types' ranges, one of three.", CHECK),
  ('code:' + SRC + 'interpreter/evaluator/values/Numerals.java#    private static final BigInteger ZZ8_MIN', "Walk's copy of the ranges, one of three.", CHECK),
  ('code:' + SRC + 'compiler/desugarer/CoercionDesugarer.scala#  private val ranges = Map(', "The desugarer's copy of the ranges, one of three.", CHECK),
  ('code:' + SRC + 'runtimeSystem/Naming.java#    public static String sizeOutOfKind(java.math.BigInteger v, String shown, boolean nat, boolean intKind) {', "The one fit of a size to its kind, beside which the ranges' one table goes."),
  (REC + 'The rulings on tests written first, and the principles held for his review', 'No test first for a consolidation, which deletes every copy that it replaces.', CHECK),
  (DRIFT_SECTION, 'The decision sites that your skeptic names, and where to look in your rung.', CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

Z4_BRIEFING = [
  ('ledger:1584', "An object's condition inside its own coercions, which closes.", CHECK),
  ('ledger:1585', 'A constructor call whose static arguments are written, which closes.', CHECK),
  ('ledger:1586', 'A reference whose static arguments are written, passed as a value, which closes.', CHECK),
  ('ledger:1595', "The loader's crash at a power of a negative exponent read as a value, which closes.", CHECK),
  ('F-547', 'The size conditions as built, and where each path decides them.', CHECK),
  ('F-140', "A size's range, decided by Naming.sizeOutOfKind."),
  ('doc:explorations/reviews/size-conditions-design-2026-12-18.md#3.1 Step 1: compute each condition where its sizes are numerals', 'Step 1, within which you build, and its default for an open condition.', CHECK),
  ('code:' + SRC + 'scala_src/useful/STypesUtil.scala#  def clearStaticParams(typ: Type, sparams: List[StaticParam], keepConditions: Boolean = false): Type = {', "A written call's conditions kept, which a reference does not decide.", CHECK),
  ('code:' + SRC + 'scala_src/typechecker/staticenv/STypeEnv.scala#              // Generic arrow type for constructor.', "The constructor's arrow, which carries the object's where clause."),
  ('code:' + SRC + 'runtimeSystem/MethodInstantiater.java#    public void visitMethodInsn(int opcode, String owner, String name,', "The loader's stamp of a size read as a value.", CHECK),
  ('code:' + SRC + 'runtimeSystem/Naming.java#    public static String showSizeOp(String op, String left, boolean leftIsOp, String right, boolean rightIsOp) {', 'The one display of a size, which ErrorMsgMaker calls.'),
  ('code:' + SRC + 'nodes_util/ErrorMsgMaker.java#    public String forIntBinaryOp(IntBinaryOp node) {', "ErrorMsgMaker's own display of a size, which goes."),
  (DRIFT_SECTION, 'The decision sites that your skeptic names, and where to look in your rung.', CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

D4_BRIEFING = [
  ('ledger:1596', "Walk's method of a type instantiated nowhere, unheld, which closes.", CHECK),
  ('ledger:1597', "Walk's importer of an opr-parameterised api, stopped at its first call, which closes.", CHECK),
  ('ledger:1598', "The checker's crash in gatherMethods at an imported trait, D3's regression, which closes.", CHECK),
  ('ledger:1599', 'A valid importer with its own operator, refused, which closes.', CHECK),
  ('doc:explorations/reviews/run3-questions-2026-12-20.md#2.4 Recommendation (the default): (b)', "Item 698 settled: the rule read at each instance, D3's reading, and the work it leaves.", CHECK),
  ('doc:explorations/reviews/run3-questions-fable-read-2026-12-20.md#1. Question (a)', "The read's check of the reading, and its correction of the worked example's words."),
  ('F-573', "The checker's reading as D3 built it."),
  (SPEC + 'basic/trait-parameters.tex#Operator Parameters', 'The rule and its restrictions, whose text you revise.', CHECK),
  (SPEC + 'basic/overloading.tex#Principles of Overloading', "The rule's reach and the team's note that it will be relaxed."),
  ('code:' + SRC + 'scala_src/useful/STypesUtil.scala#  def gatherMethods(tt: TraitType, analyzer: TypeAnalyzer, includeSelf: Boolean):', 'Where the checker crashes at an imported trait.', CHECK),
  ('code:' + SRC + 'scala_src/typechecker/OverloadingChecker.scala#    private def providedBy(ti: TraitIndex): List[(JavaFunctional, StaticTypeReplacer, TraitType)] = {', "D3's reading of a type's methods, which calls it."),
  ('code:' + SRC + 'scala_src/typechecker/impls/Operators.scala#  def checkOperators(node: Node): Node = node match {', 'Where Operator not found is raised.'),
  ('code:' + SRC + 'interpreter/evaluator/BuildTopLevelEnvironments.java#    public Boolean for_RewriteFnOverloadDecl(_RewriteFnOverloadDecl x) {', "Where walk's importer stops."),
  ('code:' + SRC + 'interpreter/evaluator/BuildEnvironments.java#    public static void checkGenericFunctionalMethodMeets(FTypeGeneric g, HasAt at) {', "Walk's check of a generic type's methods, beside which your check goes."),
  (DRIFT_SECTION, 'The decision sites that your skeptic names, and where to look in your rung.', CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

W4_BRIEFING = [
  ('ledger:1578', "Map's two members, refused over every instance, which closes.", CHECK),
  ('ledger:1577', 'Two dotted methods of different lengths unread under walk, which closes on both paths.', CHECK),
  ('ledger:1567', 'The compiled checker grouping a lone Any parameter with no other length, which closes.', CHECK),
  ('doc:explorations/reviews/run3-questions-2026-12-20.md#3.4 Recommendation (the default): (a), repair Map and land the wider reading', 'The Map question settled: the library first, then the wider reading.', CHECK),
  ('doc:explorations/reviews/run3-questions-fable-read-2026-12-20.md#2. Question (b)', "The read's check, and the point it left open on IntMap and PrefixMap."),
  ('F-435', "Walk's load check as built, its stand-in and its limit at a left-out parameter type among it.", CHECK),
  ('P-79', 'Every team demo kept running, so the demos that call the removed member are respelled.'),
  (SPEC + 'advanced/overloading.tex#Subtype Rule', 'The rule that reads two declarations across lengths.', CHECK),
  (SPEC + 'basic/overloading.tex#Applicability to Dotted Method Calls', "A dotted call's argument read as one tuple."),
  ('code:' + SRC + 'interpreter/evaluator/values/OverloadedFunction.java#    static private DomainReading acrossLengths(SingleFcn f, SingleFcn g, boolean receivers) {', "Walk's reading of two declarations across lengths.", CHECK),
  ('code:' + SRC + 'interpreter/evaluator/values/Constructor.java#    public static void checkGenericObjectDottedMethods(FTypeObject t) {', 'The stand-in check, which reads a left-out parameter type at Any.'),
  ('code:' + SRC + 'scala_src/typechecker/OverloadingChecker.scala#    private def atOneParameter(first: (ArrowType,Option[Int],Option[JavaFunctional]),', "The checker's reading of a lone parameter, R-1567's site.", CHECK),
  (DRIFT_SECTION, 'The decision sites that your skeptic names, and where to look in your rung.', CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

G3_BRIEFING = [
  ('ledger:1516', 'A dotted and a functional method of one name in one body, loaded, which closes.', CHECK),
  ('ledger:1589', 'A hidden field refused beside an inherited method, which closes.', CHECK),
  ('doc:explorations/reviews/run3-questions-2026-12-20.md#4.4 Recommendation (the default): (a), the letter', 'The XXX9c question settled: the letter, the condition to restore and the test.', CHECK),
  ('doc:explorations/reviews/run3-questions-fable-read-2026-12-20.md#3. Question (c)', "The read's check of the letter against the team's XXX9c."),
  (SPEC + 'advanced/overloading.tex#Principles of Overloading', 'One name for a dotted and a functional method, directly or by inheritance.', CHECK),
  (SPEC + 'basic/traits.tex#hidden', 'A hidden field has no implicit getter.'),
  ('F-580', 'The refusal as run 3 built it, by name binding on both paths.'),
  ('code:' + SRC + 'scala_src/disambiguator/ExprDisambiguator.scala#  private def checkDottedBesideFunctional(params: Option[List[Param]], decls: List[Decl],', 'The refusal that the letter widens, with its own reading of fields.', CHECK),
  ('code:' + SRC + 'scala_src/disambiguator/ExprDisambiguator.scala#  private def checkAccessorsBesideInherited(params: Option[List[Param]], decls: List[Decl],', 'The getter rule, which counts every field as a getter.', CHECK),
  ('code:' + SRC + 'compiler/desugarer/DesugaringVisitor.java#    private LinkedList<Decl> makeGetterSetters(final Id owner,', "The desugarer's rule for which fields declare accessors."),
  (DRIFT_SECTION, 'The decision sites that your skeptic names, and where to look in your rung.', CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

A3_BRIEFING = [
  ('ledger:1590', 'An exported alias of an array type refused, which closes.', CHECK),
  ('ledger:1591', 'An exported alias compared as parsed, not as scanned text, which closes.', CHECK),
  ('ledger:1592', 'A type declaration in the reach of another of its name, accepted, which closes.', CHECK),
  ('ledger:1593', "An exported header's where clause ignored, which closes.", CHECK),
  ('P-197', 'Aliases as the Working Draft defines them.', CHECK),
  (SPEC + 'basic/components/source-code.tex#Export Statements', 'A declaration satisfied only by the same one, its footnote on the scanned text.', CHECK),
  (SPEC + 'basic/declarations.tex#Reach and Scope of Declarations', 'Two declarations of one name in one reach, a static error unless one shadows the other.'),
  ('F-550', 'The export check of an alias as built.'),
  ('code:' + SRC + 'scala_src/typechecker/ExportChecker.scala#  private def equalTypeAliases(inAPI: TypeAlias, inComp: TypeAlias): Boolean =', "The export check's comparison of two aliases.", CHECK),
  ('code:' + SRC + 'scala_src/typechecker/ExportChecker.scala#  private def equalTraitTypeHeaders(inAPI:  TraitTypeHeader,', 'The comparison of two headers, which reads no where clause.'),
  ('code:' + SRC + 'compiler/disambiguator/LocalTypeAliasEnv.java#public class LocalTypeAliasEnv extends DelegatingTypeNameEnv {', "A where clause's alias scope, which hides a type of the enclosing scope."),
  (DRIFT_SECTION, 'The decision sites that your skeptic names, and where to look in your rung.', CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

K3_BRIEFING = [
  ('doc:explorations/representation-design/00-rungs.md#The table@K3, one template-parameter rule', "The rung table's K3: the one function and its proof.", CHECK),
  ("doc:explorations/reviews/compiler-architecture-review-2026-12-14.md#1.11 Cells and generated classes' template parameters", 'The three copies, and the cells beside them.', CHECK),
  ('F-570', 'The byte oracle across two builds, its rule of work and its limits, the atomic programs among them.', CHECK),
  ('F-575', "K4's one cell emitter, as built."),
  ('F-561', 'A position takes a role, the field written at FIELD.'),
  ('code:' + SRC + 'compiler/codegen/CodeGen.java#    public String delegate(Expr x, String result, String init, List<VarCodeGen> freeVars, BASet<VarType> fvts) {', 'One of the three sites of the template-parameter lines.', CHECK),
  ('code:' + SRC + 'compiler/codegen/VarCodeGen.java#    static void castCellValue(MethodVisitor mv, Type fortressType, APIName ifNone) {', "One of the two casts after a cell's read."),
  ('code:' + SRC + 'runtimeSystem/BaseTask.java#    public static boolean inATransaction() {', 'One of the four answers to whether a transaction runs.'),
  ('doc:explorations/compile-ladder/rung-compiled-cell-access-emitter/SKEPTIC.md#The drift check', "K4's skeptic's places, from which the settled fixes come."),
  (REC + 'The rulings on tests written first, and the principles held for his review', 'No test first for a consolidation, which deletes every copy that it replaces.', CHECK),
  (DRIFT_SECTION, 'The decision sites that your skeptic names, and where to look in your rung.', CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

J_BRIEFING = [
  ('ledger:1069', 'The barrier that a schedule of the pool times out, which closes.', CHECK),
  ('doc:explorations/reviews/batch-42c-review.md#6. The gate, its red run judged, and microGPT', 'The reading of the schedule, and the three ways to repair the test.', CHECK),
  ('doc:explorations/compile-ladder/climb-batch-42c/JUDGE-gate.md#2. ArrayStoreJUTest', "The gate judge's ruling on the test."),
  ('code:' + SRC + 'compiler/runtimeValues/ArrayStoreJUTest.java#    public void testFourTasksAddIntoOneElementInsideAtomic() {', 'The case that you repair.', CHECK),
  ('code:' + SRC + 'runtimeSystem/FortressTaskRunnerGroup.java#    public FortressTaskRunnerGroup(int groupSize) {', 'The pool of exactly four threads.'),
  (DRIFT_SECTION, 'The decision sites that your skeptic names, and where to look in your rung.', CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

C6_BRIEFING = [
  ('ledger:1492', "The caller's own more specific plain declaration never reached at a generic call, which closes.", CHECK),
  ('ledger:1306', "A third component's more specific plain declaration never reached at a generic call, which closes.", CHECK),
  ('ledger:537', 'A set of two generic members, whose first failure the one reading reaches; it stays open.'),
  ('P-181', 'A compiled call dispatches over every visible declaration that its arguments reach, as walk does.', CHECK),
  ('P-46', 'The declaration that runs is chosen on declared parameter types; a generic one applies where an instance takes the arguments.'),
  ('P-204', 'The places that decide a set with a generic member made one before the change adds to them.', CHECK),
  ('F-444', 'The compiled reach at a generic call, whose limit the probe found narrower than the base.', CHECK),
  ('doc:explorations/compile-ladder/plan-42/probes/c6-mechanism/REPORT.md#3.3 What the guard keeps out: the obstacles, one change at a time', 'The four obstacles and the second check, one change at a time.', CHECK),
  ('doc:explorations/compile-ladder/plan-42/probes/c6-mechanism/REPORT.md#4. Where the decision is made, and in how many places (P-204)', 'The four sites that choose the set and the five that name and type it.', CHECK),
  ('doc:explorations/compile-ladder/plan-42/probes/c6-mechanism/REPORT.md#6. Every way to fix it', "Way A and way A', and the ways not taken.", CHECK),
  ('doc:explorations/compile-ladder/plan-42/probes/c6-mechanism/REPORT.md#8. The tests that observe the goal first', 'The tests first and their homes.', CHECK),
  (SPEC + 'basic/overloading.tex#Overloading Resolution', 'The declarations applicable at run time, a generic one by some instance.'),
  ('code:' + SRC + 'scala_src/useful/STypesUtil.scala#  def rewriteApplicand(fn: Expr,', 'The guard whose static-arguments clause goes.', CHECK),
  ('code:' + SRC + 'compiler/OverloadRewriteVisitor.java#    public Node forFnRefOnly(FnRef that, ExprInfo info,', "The rewrite's first copy of a set's name and type.", CHECK),
  ('code:' + SRC + 'compiler/codegen/CodeGen.java#    public void forFnRef(FnRef x) {', 'The first of the two readings of a template that a reference names.', CHECK),
  (DRIFT_SECTION, 'The decision sites that your skeptic names, and where to look in your rung.', CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

KEY_FIXES = {
  'code:' + SRC + 'compiler/NamingCzar.java#    public static String jvmMethodDesc(com.sun.fortress.nodes.Type type,':
    ('code:' + SRC + 'compiler/NamingCzar.java#    public static String jvmTypeDesc(final com.sun.fortress.nodes.Type type,',
     'K1 deleted jvmMethodDesc, folded into jvmTypeDesc (K1.skeptic.5); the key reads the declaration it folded into.'),
}


RUNS = {'1': ('H', 'A', 'C', 'Z', 'F', 'D', 'L', 'T', 'E', 'U', 'W1'),
        '2': ('K1', 'Q', 'G', 'S', 'B', 'W2', 'Z2', 'M1', 'M2'),
        '3': ('I', 'D2', 'D3', 'K2', 'K4', 'W3', 'Z3', 'G2', 'Q2', 'A2', 'P'),
        '4': ('V', 'I2', 'N', 'Z4', 'K3', 'C6', 'D4', 'W4', 'G3', 'A3', 'J')}
OPTIONAL = {'1': (), '2': (), '3': (), '4': ()}
ORDER = RUNS['1'] + RUNS['2'] + RUNS['3'] + RUNS['4']
_B = {'H': H_BRIEFING, 'A': A_BRIEFING, 'C': C_BRIEFING, 'Z': Z_BRIEFING, 'F': F_BRIEFING, 'D': D_BRIEFING, 'L': L_BRIEFING, 'T': T_BRIEFING, 'E': E_BRIEFING, 'U': U_BRIEFING, 'W1': W1_BRIEFING, 'K1': K1_BRIEFING, 'Q': Q_BRIEFING, 'G': G_BRIEFING, 'S': S_BRIEFING, 'B': B_BRIEFING, 'W2': W2_BRIEFING, 'Z2': Z2_BRIEFING, 'M1': M1_BRIEFING, 'M2': M2_BRIEFING, 'I': I_BRIEFING, 'D2': D2_BRIEFING, 'D3': D3_BRIEFING, 'K2': K2_BRIEFING, 'K4': K4_BRIEFING, 'W3': W3_BRIEFING, 'Z3': Z3_BRIEFING, 'G2': G2_BRIEFING, 'Q2': Q2_BRIEFING, 'A2': A2_BRIEFING, 'P': P_BRIEFING, 'V': V_BRIEFING, 'I2': I2_BRIEFING, 'N': N_BRIEFING, 'Z4': Z4_BRIEFING, 'D4': D4_BRIEFING, 'W4': W4_BRIEFING, 'G3': G3_BRIEFING, 'A3': A3_BRIEFING, 'K3': K3_BRIEFING, 'J': J_BRIEFING, 'C6': C6_BRIEFING}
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
