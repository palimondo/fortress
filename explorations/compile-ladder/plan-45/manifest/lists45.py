# The manifest fields of climb batch 45's rungs that the record, explorations/coordinator/CLIMB-BATCH-45.md, does not
# hold: when a rung runs (in run 1, which has landed, in run 2, or in reserve), each rung's one line for the batch's table
# (blurb), its briefing, and for a finished patch the field that the script reads (finished). The record's section 2 holds
# the rest (slug, title, phase, minutes), its section 4 each rung's section and points to report. gen45.py writes the block
# of climb-batch-workflow.js from both, and check45.js checks it. The three make run 2's block alone; run 1's is in git at
# its launch commit, 9885aa580d.
# A briefing entry is a key of explorations/coordinator/tools/facts-extract.sh, one line on why it is there, and CHECK where
# the skeptic, a judge and a round of repair read it too. The finished patches stand in the order of their stack
# (stack45.tsv).
#   python3 -B lists45.py [--with K] [--without M,A]    checks each key of the run's rungs, and of all with --all
import os, re, subprocess, sys
CHECK = 'check'
SRC = 'code:ProjectFortress/src/com/sun/fortress/'
SCALA = SRC + 'scala_src/'
SPEC = 'doc:Specification/'
PROBE = 'doc:explorations/perf-probes/'
REVIEW = 'doc:explorations/reviews/'
RUNG = 'doc:explorations/compile-ladder/'
RUNTIME = REVIEW + 'architecture-debt-2026-12-22/evidence/runtime.md#'
NAMES = PROBE + 'names/REPORT.md#'
LIST = REVIEW + 'cleanup-batch-candidates-2026-12-24.md#'
RUN1 = REVIEW + 'batch-44-review.md#'
SPEED = ('P-148', 'A rung that changes the checker makes its change fast.', CHECK)
ONE = ('P-204', 'Each decision of the compiler in one place.', CHECK)
KEPT = ('P-210', "The team's code is studied and kept, and when a piece may go.", CHECK)

R, WHEN = {}, {}


def rung(rid, when, blurb, briefing, finished=False):
    WHEN[rid] = when
    R[rid] = dict(blurb=blurb, briefing=briefing, **({'finished': True} if finished else {}))


rung('N', 'run 1', "some twenty places take the name of a compiled class apart as text; one reader and one writer take their place, with today's spelling and no class file changed; a field named as a static parameter (R-1630), an operator with a slash (R-1636) and two instances at different operators then run; finished patches.", [
  ONE, KEPT,
  ('P-194', "The curator's word on the names: one encoder and one decoder first; the rest is not this rung's.", CHECK),
  ('ledger:1630', 'The field that is renamed, which closes.', CHECK),
  ('ledger:1636', 'The operator with a slash, which closes.', CHECK),
  (NAMES + '2. What the team built', "The two spellings and the border between them, by the team's papers.", CHECK),
  (NAMES + '3. Piece 11', 'What each patch does, and what shows that nothing else changes.', CHECK),
  (NAMES + '7. Rows, defects, decisions', 'The rows, the defects, the decisions and the facts for your record.md.', CHECK),
  (NAMES + '8. Every place that writes or reads a name', 'Each place with what replaces it.', CHECK),
  (NAMES + '9. What the two rungs', "This rung's checks, in the words of the probe.", CHECK)], finished=True)
rung('B', 'run 1', "each generated task sets the current task and never puts the old one back, so the run time saves and restores it at three places: compute() is written once, in BaseTask; and a random draw in an atomic block that runs again depends on the schedule (R-1471).", [
  ONE,
  (RUNTIME + 'T6. The current task', 'The design of step 1, and the five defects behind it.', CHECK),
  ('F-507', 'The stand-in of an arm that runs in line.', CHECK),
  ('F-505', "The pedigree of walk's tasks, which step 2 keeps in line.", CHECK),
  ('P-187', "A draw depends on its task's place.", CHECK),
  ('ledger:1471', 'The draw that is drawn again, which closes.', CHECK),
  ('ledger:876', 'The draws that followed the schedule once.'),
  (SPEC + 'basic/expressions/atomic.tex#Atomic Expressions', 'What an abandoned evaluation leaves.', CHECK),
  (SRC + 'runtimeSystem/BaseTask.java#    public final void joinOrRun() {', 'The two copies that go, with their reason.', CHECK),
  (SRC + 'compiler/codegen/CodeGen.java#    private void generateTaskCompute(String className, Expr x, String result) {', 'The generated method that becomes body().', CHECK)])
rung('D', 'run 1', "the checker decides a size condition at two places, an operator that is a parameter by its text, an opened name at three places, counts by hand which answers read a scope, and never finds two types with a type parameter alike (R-1673): each gets one place.", [
  SPEED, ONE,
  ('F-235', 'The rule for every kept answer of the checker, and what counts as reading the context.', CHECK),
  ('F-586', 'The answers that are kept already.', CHECK),
  ('ledger:1673', 'The two types that are never alike, which closes.', CHECK),
  (LIST + 'Below the line', 'Piece 22 and the small doubles, which the first two steps take.'),
  (SCALA + 'typechecker/impls/Functionals.scala#  def unmetCondition(arrow: ArrowType, liftedArrow: ArrowType,', 'The first reading of a size condition.', CHECK),
  (SCALA + 'typechecker/CoercionOracle.scala#  def whereHolds(c: Coercion, sargs: List[StaticArg], target: List[StaticArg]): Boolean = {', 'The second.', CHECK),
  (SPEC + 'basic/trait-parameters.tex#Where Clauses', 'Where a size condition is decided.')])
rung('O', 'run 1', "six comparisons sort declarations, four by the file's name and two by its whole path, so a program's folder can change its class files: one comparison; and a component named FlatString dies compiled on the prelude, since the run time's table holds the one library's rows (R-1739).", [
  ONE,
  ('P-181', 'The order of declarations never decides a call.', CHECK),
  ('F-354', 'One source gives one set of class files.', CHECK),
  ('P-190', 'No name of the library decides anything.', CHECK),
  ('ledger:1739', "The component with a library's name, which closes.", CHECK),
  (RUN1 + '2. One decision in several places', 'The four copies that the review of run 1 found.', CHECK),
  (SRC + 'compiler/codegen/CodeGen.java#    private static final Comparator<scala.Tuple3<Functional, StaticTypeReplacer, TraitType>> PLACE_ORDER = new Comparator<scala.Tuple3<Functional, StaticTypeReplacer, TraitType>>() {', 'The order by the whole path.', CHECK),
  (SCALA + 'useful/STypesUtil.scala#  def declaredBefore(f: Functional, g: Functional): Boolean = {', "The order by the file's name.", CHECK)])
rung('C', 'run 1', "a check with one of the checker's switches turned off finds the old entry and checks nothing; walk's trees hold their folder's path; the build keeps the classes of a deleted source (R-1680); and the gate's last step moves files away between two programs for a reason that is gone.", [
  ('P-211', 'An incremental build is right by design, and nothing is cleared in place of a repair.', CHECK),
  ('F-589', 'What the name of a kept result covers.', CHECK),
  ('ledger:1680', 'The classes of a deleted source, which closes.', CHECK),
  ('ledger:1130', 'The reason of the move between two programs, closed long ago.', CHECK),
  (REVIEW + 'component-store-design-2026-12-23/NOTES.md#5. What is built', 'The store, and what a fingerprint holds.', CHECK),
  (REVIEW + 'workflow-redesign-2026-12-23/evidence/10-build/NOTES.md#6. The places that still empty a folder', 'The places, each with its reason.', CHECK),
  (RUN1 + '2. One decision in several places', 'The switches that the name lacks, its fifth point.', CHECK),
  (SRC + 'Shell.java#    public static String settings() {', 'The list by hand.', CHECK)])
rung('H', 'run 1', "no test sets the library's hand-written integer operations against a reference: one JUnit class runs each that the one library binds against BigInteger, at every type's limits, before the code generator writes these operations itself.", [
  (RUNTIME + 'T8. The native helpers', 'The design, and the seven rows that such a test would have shown.', CHECK),
  ('P-191', 'Who will write the operation next.', CHECK),
  ('P-66', "Java's defaults and where they are corrected.", CHECK),
  ('P-69', 'The shifts.', CHECK),
  ('P-70', 'GCD and LCM.', CHECK),
  ('P-71', 'The guard at the most negative value.', CHECK),
  ('P-72', 'What narrow keeps.', CHECK),
  ('ledger:378', 'Ten guards with one mistake, as an example.')])
rung('V', 'run 1', "five valid programs die compiled at a parameter: one of type () that is read (R-1706), an object that holds one () or one pair (R-1709, R-1055), a generic method over () (R-1710), a throw inside a tuple (R-1707), and a closure that captures a sized array (R-1720).", [
  ('ledger:1706', 'The parameter that is read, which closes.', CHECK),
  ('ledger:1709', 'The object that holds (), which closes.', CHECK),
  ('ledger:1055', 'The object that holds a pair, which closes.', CHECK),
  ('ledger:1710', 'The generic method, which closes.', CHECK),
  ('ledger:1707', 'The throw in a tuple, which closes.', CHECK),
  ('ledger:1720', 'The captured size, which closes.', CHECK),
  ('F-378', "How a tuple stands in a method's JVM parameters.", CHECK),
  ('F-561', "The one function that spreads a tuple, and a position's role.", CHECK),
  (SPEC + 'basic/types-vals-vars.tex#Special Types', 'The void type and BottomType.', CHECK),
  (SPEC + 'basic/objects.tex#Object Declarations', "An object's value parameters."),
  (SRC + 'compiler/codegen/CodeGen.java#    private List<VarCodeGen> addParams(List<Param> params, int selfIndex) {', 'What a function does with a lone pair, and with ().', CHECK),
  (SRC + 'compiler/codegen/CodeGen.java#   private CodeGen initializeInitMethod(List<Param> params) {', 'What a constructor lacks.', CHECK)])
rung('U', 'run 1', "four results die compiled where their declared type is wider: a function or a pair returned at a strict subtype (R-1719, R-1422), a pair out of an if (R-1715), a typecase of two number types (R-1711), and a throw of a trait's value (R-1542).", [
  ('ledger:1719', 'The narrower function or pair, which closes.', CHECK),
  ('ledger:1422', 'The overloaded function returned, which closes.', CHECK),
  ('ledger:1715', 'The pair out of an if, which closes.', CHECK),
  ('ledger:1711', "The typecase that the checker's coercion becomes, which closes.", CHECK),
  ('ledger:1542', "The trait's value thrown, which closes.", CHECK),
  ('F-640', 'What casts a stored function or tuple, and that a result is not.', CHECK),
  ('F-639', "How compiled code types a typecase clause's name."),
  (SPEC + 'basic/types-vals-vars.tex#Arrow Types', 'Which arrow lies below which.', CHECK),
  (SRC + 'compiler/codegen/CodeGen.java#    private void castTupleElement(Type from, Type to) {', 'The test and the cast that a result lacks.', CHECK),
  (SRC + 'compiler/desugarer/CoercionDesugarer.scala#  protected def desugarUnionCoercion(coercion: UnionCoercionInvocation, e: Expr): Expr = {', 'The typecase without an else.', CHECK)])
rung('T', 'run 1', "the compiled path refuses tuples of numerals out of a branch or dies at them: two names bound to (1, 2) beside (3000000000, 4) (R-1701), such an if as an argument (R-1714), a numeral in a tuple at a type parameter (R-1735), and a clause's name over a pair that holds a conditional (R-1718).", [
  SPEED,
  ('ledger:1701', 'The unlike defaults, which closes.', CHECK),
  ('ledger:1714', 'The argument, which closes.', CHECK),
  ('ledger:1718', "The clause's name, which closes.", CHECK),
  ('ledger:1735', 'The numeral in the instance, which closes.', CHECK),
  ('ledger:1713', 'What is a question, and stays refused.', CHECK),
  ('P-173', 'A numeral beside a value takes its type.', CHECK),
  ('P-174', "A numeral's type exists only at compile time.", CHECK),
  (SPEC + 'basic/inference.tex#A Numeral Whose Conversions Tie', 'The one default of the numerals in the branches.', CHECK),
  (SPEC + 'basic/expressions/literals.tex#Literals', 'The default at a type parameter.'),
  (RUNG + 'rung-checker-accepts-what-dies/REPORT.md#3', 'What the last batch found when it built tupleJoin.'),
  (SCALA + 'typechecker/impls/Functionals.scala#  private def tupleJoin(e: Expr): Option[Expr] = {', 'Where each tuple takes its defaults alone.', CHECK),
  (SCALA + 'typechecker/impls/Misc.scala#  private def met(clause: Type, selector: Type): Type =', "The type of a clause's name.", CHECK)])
rung('X', 'run 1', "the compiled export check refuses four valid components: a mutable field for the api's settable one (R-1702), an extends clause in another order (R-1733), an api with the one that contains it (R-1734), and an untyped parameter beside an array type (R-1658).", [
  SPEED, ONE,
  ('ledger:1702', 'The mutable field, which closes.', CHECK),
  ('ledger:1733', 'The order in a header, which closes.', CHECK),
  ('ledger:1734', 'The compound api, which closes.', CHECK),
  ('ledger:1658', 'The untyped parameter, which closes.', CHECK),
  ('F-643', 'One definition for the declarations of two apis, which stays.', CHECK),
  ('F-612', "What the check compares of a header.", CHECK),
  (SPEC + 'basic/components/source-code.tex#Export Statements', 'What satisfies an exported declaration, and the footnote on the same header.', CHECK),
  (SPEC + 'basic/components/type-inference.tex#Type Inference for Components', 'The types that an api gives its component.', CHECK),
  (SRC + 'compiler/disambiguator/TopLevelEnv.java#    private Id apiQualifyIfComponentExports(ComponentIndex comp, Id name) {', "Which api qualifies a component's own type.", CHECK)])
rung('Q', 'run 1', "four wrong programs are accepted: a getter's name without a receiver where a top-level name is the same (R-1703), two parameters of one name (R-852), a size parameter written as a type (R-1730), and covariant on a function's parameter (R-1712).", [
  SPEED,
  ('ledger:1703', "The getter's naked name, which closes.", CHECK),
  ('ledger:852', 'The name twice, which closes.', CHECK),
  ('ledger:1730', 'The size as a type, which closes.', CHECK),
  ('ledger:1712', 'The modifier without a meaning, which closes.', CHECK),
  ('F-638', "A trait's field named without a receiver, refused already.", CHECK),
  ('F-606', 'Which fields have a setter, for the variance check.', CHECK),
  ('P-62', "The curator's word on covariant, whose piece V1 step 4 is.", CHECK),
  (SPEC + 'basic/declarations.tex#Reach and Scope of Declarations', 'What shadows what, and one name in one reach.', CHECK),
  (SPEC + 'basic/trait-parameters.tex#Nat and Int Parameters', 'What a size parameter is.'),
  (SCALA + 'disambiguator/ExprDisambiguator.scala#  private def extendWithMethods(definedDecls: Set[FnDecl], ownFields: Set[Id]): Unit = {', 'What a dotted method hides already.', CHECK),
  (SRC + 'compiler/disambiguator/TypeDisambiguator.java#    private Type handleTypeName(Type that, Id n, Thunk<Type> variableHandler, Lambda<Id, Type> typeConsHandler) {', 'The name that is any parameter.', CHECK)])
rung('L', 'run 1', "walk hangs at an import by name of an operator that the library has (R-1692), takes an imported type of a library's name for the library's (R-1731), cannot apply a function that a field holds (R-1721), and answers two calls by the wrong lists of parameters (R-1728, R-1738).", [
  ('ledger:1692', 'The import that hangs, which closes.', CHECK),
  ('ledger:1731', 'The imported type, which closes.', CHECK),
  ('ledger:1721', 'The function in a field, which closes.', CHECK),
  ('ledger:1728', 'The pair of a functional method, which closes.', CHECK),
  ('ledger:1738', 'The generic function at (), which closes.', CHECK),
  ('P-209', 'Both paths give the same answer.', CHECK),
  (SPEC + 'basic/components/source-code.tex#Import Statements', 'What an import names and what an except clause leaves out.', CHECK),
  (SPEC + 'basic/overloading.tex#Applicability to Named Functional Calls', 'The parameters of a functional method.', CHECK),
  (SRC + 'interpreter/rewrite/DesugarerVisitor.java#    public boolean injectAtTopLevel(String putName,', 'Where a name of two sources is dropped.', CHECK),
  (SRC + 'interpreter/Driver.java#    private static boolean injectLibraryTraits(List<ComponentWrapper> components, APIWrapper lib) {', "Where the library's names come back.", CHECK)])
rung('F', 'run 1', "fortress api writes run into the api of a component that exports Executable, which the compiler then refuses (R-1227); a refused Java import does not name the method (R-1250); and a mended dispatch and six compiled programs are held by no gated test.", [
  ('ledger:1227', 'The api tool, which closes.', CHECK),
  ('ledger:1250', 'The refusal, which closes.', CHECK),
  ('ledger:368', 'The refusal of the whole import.', CHECK),
  ('ledger:1506', 'The mended dispatch, which closes.', CHECK),
  (RUNG + 'climb-batch-44b/RECORD.md#Left for the coordinator', 'The six programs.', CHECK)])
TOGETHER = PROBE + 'together/REPORT.md#'
ENTRY = PROBE + 'entry/REPORT.md#'
TREE = PROBE + 'tree-check/REPORT.md#'
NATIVE = PROBE + 'native-node/REPORT.md#'
PLAN = PROBE + 'class-plan/REPORT.md#'
EVALUATOR = PROBE + 'one-evaluator/REPORT.md#'
MERGES = (TOGETHER + '2. The conflicts', 'Where the five pieces met, and what stands there with its reason.', CHECK)
UNSEEN = (TOGETHER + '3. What git does not show', 'Three pairs that merge without a stop and still needed an edit.', CHECK)
BOTH = ('P-209', 'Both paths give the same answer.', CHECK)

rung('E', 'run 2', "the checker finds which declaration a method call, a field read or an assignment to a field runs, and keeps only its type, so the code generator searches again: the tree now holds the declaration, and one function says in which JVM method its code stands; finished patch of the probe session.", [
  ONE, KEPT, MERGES,
  ('P-191', "The code generator owns each value's representation.", CHECK),
  ('P-45', 'Which of two generic declarations is more specific.', CHECK),
  ('F-392', "What the last batch changed in a dotted call on a type variable's value.", CHECK),
  ('F-473', 'What the entry on a function as a value says today, which this piece makes false.', CHECK),
  ('ledger:1420', 'The overloaded function as a value, of which one half closes.', CHECK),
  ('ledger:1696', 'The inherited method of an imported trait, which closes.', CHECK),
  (ENTRY + '1. What the branch brings', "The piece's commits and what each brings.", CHECK),
  (ENTRY + '3. Piece 3', 'The function that says where the code stands, and what is deleted.', CHECK),
  (ENTRY + '4. Function values', 'What a program sees otherwise.', CHECK),
  (ENTRY + '6. The tests', 'Each test with its failure on the old code.', CHECK),
  (ENTRY + '7. What was compared', 'What need not run again.', CHECK),
  (ENTRY + '8. For the coordinator', 'The rows, the decisions and the lines for your record.md.', CHECK)], finished=True)
rung('J', 'run 2', "what the later phases may rely on in the checked tree is written nowhere: one walk says for each node what it must hold, counts what breaks it, and refuses the kinds whose count is zero; a typecase gets its right type (R-1479); finished patch of the probe session.", [
  SPEED, ONE, MERGES, UNSEEN,
  ('ledger:1479', "The check that dies in place of its message, which closes.", CHECK),
  ('ledger:1481', 'The local function that the checker leaves unchecked, which the walk now names.', CHECK),
  ('F-377', 'What casts an arm of a conditional, to which a typecase now belongs.', CHECK),
  ('F-635', 'How a walk over the checked tree passes over types and references.', CHECK),
  (TREE + '1. What the branch brings', 'Each file with what changes in it.', CHECK),
  (TREE + '2. What each node holds', 'The ten rules.', CHECK),
  (TREE + '4. The causes', 'The kinds that stay open, and why.', CHECK),
  (TREE + '5. The evidence', 'The failing run, and what need not run again.', CHECK),
  (TREE + '9. For the record', 'The rows, the corrections and the fact for your record.md.', CHECK),
  (TREE + '10. Decisions', 'What the probe decided.', CHECK)], finished=True)
rung('P', 'run 2', "the parser turns a native binding into an import of Java and a call under a made-up name that four later parts take apart again; the tree now holds a node with the helper and its types, and one table and one rule say which helper fits, on both paths; finished patch of the probe session.", [
  ONE, KEPT, BOTH, MERGES, UNSEEN,
  ('P-58', 'What the curator decided of a binding, all of which stays.', CHECK),
  ('F-298', 'What the entry on the rewrite says today, which this piece makes false.', CHECK),
  ('F-299', "Walk's words for a string that names no helper.", CHECK),
  ('ledger:865', 'The local function that the rewrite misses, which closes.', CHECK),
  ('ledger:849', 'The varargs binding, which closes by a refusal with its reason.', CHECK),
  ('ledger:877', "Under walk, a program's own type of a library type's name, of which one half closes.", CHECK),
  (NATIVE + '2. How a rung takes it', 'Each file with the methods that change.', CHECK),
  (NATIVE + '3. The rows', 'Each row with its test and its failure on the old code.', CHECK),
  (NATIVE + '4. Decisions of piece 7', 'The rule, and what the probe decided.', CHECK),
  (NATIVE + '6. What was run', 'What need not run again.', CHECK),
  (NATIVE + '7. Findings', 'Three defects near by.', CHECK),
  (NATIVE + '8. For the record', 'The corrections and the facts for your record.md.', CHECK)], finished=True)
rung('M', 'run 2', "seven passes decide one after another which methods the class of a trait or an object holds, each with a gap that the next one fills, and some programs run a wrong body in silence (R-1688, R-1740): one plan decides it from the checker's index; finished patch of the probe session.", [
  ONE, KEPT, BOTH, MERGES,
  ('P-45', 'The choice is made on the arguments, and static parameters line up place by place.', CHECK),
  ('ledger:1688', 'A wrong body in silence, which closes.', CHECK),
  ('ledger:1740', 'Another, which closes.', CHECK),
  ('ledger:1695', 'The method that an api does not declare, which closes.', CHECK),
  ('ledger:1244', 'Two methods that meet at an instance, which closes with a program at last.', CHECK),
  ('ledger:1264', "The hidden method beside an exported one, which stays.", CHECK),
  ('ledger:1086', 'The varargs method beside another, of which one half closes.', CHECK),
  (SPEC + 'basic/traits.tex#Method Declarations', 'What a type inherits and what overrides.', CHECK),
  (SPEC + 'advanced/overloading.tex#Declarations with Static Parameters', 'Declarations are compared as they are written, over all their instances.', CHECK),
  (PLAN + 'The plan', 'What the plan is.', CHECK),
  (PLAN + 'The rows that the switch closes', 'Each row with its test, and those that stay open.', CHECK),
  (PLAN + 'The design of the switch', 'The eleven decisions, with what is built of each.', CHECK),
  (PLAN + 'How far the switch is', "The failing runs, what was compared, and the team's code that goes.", CHECK),
  (PLAN + 'With', 'How the plan and the entry work together.', CHECK),
  (PLAN + 'Drafts of new rows', 'The rows for your record.md.'),
  (PLAN + 'For FACTS', 'The facts for your record.md.')], finished=True)
rung('A', 'run 2', "five methods of the code generator evaluate the arguments of a call, each a little otherwise, and a field tells one what another left: one evaluator, asked with what the called method takes, and one rule for the cast; finished patch of the probe session.", [
  ONE, KEPT, BOTH, MERGES, UNSEEN,
  ('P-191', "The code generator owns each value's representation.", CHECK),
  ('F-640', 'What casts a stored function or tuple.', CHECK),
  ('F-507', 'The arms that run in line.', CHECK),
  ('ledger:1056', 'The generic operator at a tuple, which closes.', CHECK),
  ('ledger:1420', 'The overloaded function as a value, whose other half this piece takes.', CHECK),
  (SPEC + 'basic/expressions/operator-app.tex#Operator Applications', "An operator's operands are evaluated in parallel.", CHECK),
  (EVALUATOR + '2. The evaluator', 'What asks, what answers, and what is gone.', CHECK),
  (EVALUATOR + '3. Decisions', 'What the probe decided.', CHECK),
  (EVALUATOR + '4. The tests', 'Each test with its failure on the old code.', CHECK),
  (EVALUATOR + '5. What was compared', 'What need not run again.', CHECK),
  (EVALUATOR + '6. For the coordinator', "The rows, the corrections and the team's code that went.", CHECK)], finished=True)
rung('K', 'reserve', "four answers of the checker on references and operator parameters: a reference beside another argument (R-1674), one with a written size to a functional method (R-1634), an inherited operator read under its parameter's name (R-1569), and an instance written as a type that no restriction reads (R-1571).", [
  SPEED,
  ('ledger:1674', 'The reference beside an argument, which closes.', CHECK),
  ('ledger:1634', 'The written size, which closes.', CHECK),
  ('ledger:1569', "The operator under its parameter's name, which closes.", CHECK),
  ('ledger:1571', 'The instance written as a type, which closes.', CHECK),
  ('F-594', 'What the checker holds of operator parameters, and where it departs.', CHECK),
  (SPEC + 'basic/trait-parameters.tex#Operator Parameters', 'The rules that steps 3 and 4 carry out.', CHECK),
  (SPEC + 'basic/inference.tex#The Static Arguments of a Call', 'What a reference beside an argument fixes.', CHECK)])


def chosen(argv):
    def flag(name):
        ids = argv[argv.index(name) + 1].split(',') if name in argv else []
        if any(r not in R for r in ids):
            sys.exit('%s names no rung: %s' % (name, ids))
        return ids
    add, out = flag('--with'), flag('--without')
    return [r for r in R if (WHEN[r] == 'run 2' or r in add) and r not in out]


def problems(ids):
    root = os.environ.get('FORTRESS_HOME') or os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../..'))
    out = []
    for rid in ids:
        f = R[rid]
        keys = [b[0] for b in f['briefing']]
        if len(set(keys)) != len(keys):
            out.append((rid, 'a key twice'))
        for t in [f['blurb']] + [b[1] for b in f['briefing']]:
            if not t.endswith('.') or any(ord(c) > 127 for c in t) or '`' in t or '\n' in t:
                out.append((rid, 'a text that is not one ASCII sentence line: ' + t[:80]))
        for b in f['briefing']:
            k = b[0]
            if re.search(r'["`$\\\n]', k) or k.startswith('-') or '.claude/skills/' in k:
                out.append((rid, 'a key that the script refuses: ' + k))
                continue
            r = subprocess.run(['bash', 'explorations/coordinator/tools/facts-extract.sh', '--check', k], capture_output=True, text=True, cwd=root)
            if r.returncode or len(re.findall(r'\[([0-9]+) bytes\]', r.stdout)) != 1:
                out.append((rid, 'a key that is not one place: ' + k + ' | ' + (r.stdout + r.stderr).strip()[-200:]))
        print(rid, len(keys), 'keys,', sum(CHECK in b for b in f['briefing']), 'checks')
    return out


if __name__ == '__main__':
    ids = list(R) if '--all' in sys.argv else chosen(sys.argv)
    bad = problems(ids)
    for b in bad:
        print('PROBLEM', *b)
    print('rungs', ', '.join(ids), 'problems', len(bad))
    sys.exit(1 if bad else 0)
