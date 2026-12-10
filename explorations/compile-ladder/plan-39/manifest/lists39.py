# The briefing and checks lists of climb batch 39's rungs (CLIMB-BATCH-39.md, section 1, "The manifest, rung by
# rung"), for the batch workflow (explorations/coordinator/climb-batch-workflow.md, "The manifest and the scatter"),
# made from plan-38/manifest/lists38.py: each list holds what the rung's section cites, the decisions, the ledger
# rows, the facts that name them and the code they rest on, and no process position or harness fact, which the
# brief's role text and the fortress-repo skill carry. POSITIONS and FACTS entries are keyed by their numbers. Each
# briefing entry is its facts-extract.sh key, one line on why it is there, and CHECK where the record marks it
# (check): the checks list, read by the skeptic, a repair round and a judge, is those keys in order. No key holds a
# backslash, a backtick, a dollar sign or a double quote, which the script refuses; facts-extract matches a heading
# without its backticks.
# The record's four runs (section 6, "The generator"): run 1, climb batch 39, the rungs G, P, L and K; run 2, climb
# batch 39b, the rungs S, N, W and B, written on run 1's landed tree; run 3, climb batch 39c, D, O, T and V, on run 2's;
# run 4, climb batch 39d, E, C, H and A, on run 3's (RUNS; gen39.py and check39.js take --run). The briefings of runs 2
# to 4 beside S, added at the coordinator's amendment of 2026-12-08, take PLAN's list beside the target. At the
# amendment for run 3 (2026-12-09, after run 2's landing 2f1b01c2d1), D's briefing gains R-1280 and R-996 with their
# facts, sites and the judges' instructions, and V's R-1359, R-1358 and R-713 with theirs, as section 1 gives them. At the
# amendment for run 4 (2026-12-10, after run 3's landing 5591d372a1), E's briefing gains R-1349 and R-996's rest with
# F-354, their sites, TopSort's sort with a comparator and run 3's review's section on R-996; C's R-1350 with its site;
# H's R-12 with F-459 and its site, and F-401, as section 1 gives them.
# The keys are each rung's briefing bullets in section 1, in their order, each as the record writes it, its backticks
# dropped and REC, SPEC and SRC spelled out as section 1's opening paragraph gives them, each with the record's
# reason, its backticks dropped and its first letter capitalized but where it opens with a code name; a check is
# marked on its entry. The forks: the record's one forks key, REC "Forks the batch takes", section 3's forks whole,
# in every briefing once, as a check.
# KEY_FIXES: a key of the record that this file holds in another form, each with the reason; check39.js reads the
# record's key through it. None in this record: no key of section 1 holds a backtick, a backslash or a double quote.
# The lists of runs 2 to 4 are read again on the landed tree of the run before, before each launch (the record's
# section 6, "Before the launch").
# lists(ids) gives the lists of the rungs ids; LISTS and REASONS are lists(IDS).
# `python3 -B lists39.py [--run 1|2|3|4]` checks every key with facts-extract.sh --check (each must match exactly one
# place) and every reason's form, in $FORTRESS_HOME (this checkout by default), for the rungs of that run, or of all
# runs without --run, and prints the bytes of each rung's forks key; it is run again on the tree the batch is cut from.
import os
SRC = 'ProjectFortress/src/com/sun/fortress/'
REC = "doc:explorations/coordinator/CLIMB-BATCH-39.md#"
SPEC = "doc:Specification/"
_ROOT = os.environ.get('FORTRESS_HOME', os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../..')))
CHECK = True
# The record's one forks key, section 3's "Forks the batch takes" whole, which every rung reads.
FORKS_SECTION = REC + 'Forks the batch takes'

G_BRIEFING = [
  ('ledger:1169', "A nullary big operator as another call's argument, which closes.", CHECK),
  ('ledger:643', "An inherited generic method called by name inside another trait, as a Vector's + and -, which closes.", CHECK),
  ('ledger:1170', "An array's generic map or ivmap called through the type Array, which closes.", CHECK),
  ('ledger:1234', "The write m[i,j] := on the library's Matrix at offset of a pair, which closes.", CHECK),
  ('ledger:1281', "An override bridge reached through a supertrait not the first, run once after R-1234's fix.", CHECK),
  ('ledger:1140', "A failing assert with a message, run once after R-1170's fix."),
  ('ledger:1280', "A rank-2 range's every at BoundedRange's descriptor, run once after R-1234's fix."),
  ('P-180', 'A defect fixed as the work goes, and its workaround dropped.'),
  ('F-436', 'The bridges at a narrower return type, and the limits that your rows remove.', CHECK),
  ('F-378', 'A compiled method takes a declared tuple parameter as its elements, and the bridges join them.', CHECK),
  (SPEC + 'basic/traits.tex#Method Declarations', "Which declarations a trait's extenders inherit."),
  (SPEC + 'basic/expressions/reductions.tex#Summations and Other Reduction Expressions', "The big operators whose nullary form R-1169's site compiles."),
  ('code:' + SRC + 'compiler/codegen/CodeGen.java#public void forOpExpr(OpExpr x) {', "R-1169's site; evaluateSubExprsAppropriately follows it.", CHECK),
  ('code:' + SRC + 'compiler/codegen/CodeGen.java#private void narrowingBridges(TraitType tt) {', 'The object pass of the bridges, which leaves out generic methods.', CHECK),
  (REC + 'The probe: bridges not forwarded through a later supertrait', "The cause of R-1170 and R-1234 in the library's classes and in two pairs of small programs.", CHECK),
  (REC + "The probe: the call names the finder by the subtrait's instance", "R-643's two names."),
  (REC + 'The probe: a unit operand of a nullary operator', "R-1169's bytecode."),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

P_BRIEFING = [
  ('ledger:1054', "An object's dotted method overloaded at a pair and at another type, and its form in the library's Array2 and Array3, which closes.", CHECK),
  ('ledger:1278', "A dispatch method's generic arm cast at the arm's own static parameters, which closes where small.", CHECK),
  ('ledger:1171', "The read at the pair's elements, which stands behind your arm on the library's matrices and is run 2's."),
  ('P-180', 'A defect fixed as the work goes, and its workaround dropped.'),
  ('F-378', 'A compiled method takes a declared tuple parameter as its elements, and the bridges join them.', CHECK),
  (SPEC + 'basic/overloading.tex#Applicability to Dotted Method Calls', 'The rule your dispatch builds.'),
  (REC + 'The probe: the arm of a dispatch method for a pair', "The arm's bytecode in Array2's class.", CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

L_BRIEFING = [
  ('ledger:1343', "strToFloat takes an exponent's characters for digits, which closes.", CHECK),
  ('ledger:1342', 'The scalar extension answers the unsized Array, which closes once the sized declarations land.', CHECK),
  ('ledger:1263', "The api's String lacks the component's || at tuples of four to six, which closes.", CHECK),
  ('P-27', 'A form that the library has for one rank and lacks for another goes into the library, in its own way.', CHECK),
  ('P-157', "The arrays' scalar + and - stand beside the vectors' own, and the exclusion test that reads it.", CHECK),
  ('P-180', 'A defect fixed as the work goes, and its workaround dropped.'),
  ('P-172', "A decimal converts into RR64 with one rounding, the reading strToFloat's exact sum keeps."),
  ('code:Library/FortressLibrary.fss#strToFloat(s: String): RR64 = do', "R-1343's site.", CHECK),
  ('doc:explorations/perf-probes/self-type-exclusion/REPORT.md#In short', 'How the exclusion test came to accept the array block, and where it reads the self type and the bounds.', CHECK),
  (REC + 'The probe: the sized scalar extension under the checker', "The sixteen declarations, walk's run and the checker's refusal.", CHECK),
  (REC + "The check's probe: the shape of fork L1's refusal", 'The shape that the refusal needs and the one that passes, on the base build.', CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

K_BRIEFING = [
  ('ledger:837', "An object's field declared without a type, which closes.", CHECK),
  ('ledger:1174', 'A rank-2 subscripted assignment on the unsized Array, which closes.', CHECK),
  ('ledger:1341', 'An exported varargs function without its return type, which closes.', CHECK),
  ('ledger:1339', "A generic function passed beside a generic call, which closes at fork K1's default.", CHECK),
  ('ledger:1332', "The export check's cover reads no return clause at a generic declaration, which closes.", CHECK),
  ('ledger:1333', "The code generator's half under the same reading of the cover, run 2's."),
  ('P-51', "The checker retries a call written as another call's argument, to unify inference across contexts.", CHECK),
  ('P-156', 'A tuple of Index types is an Index, so m[i, j] passes one index.', CHECK),
  ('P-182', "The export check keeps the 2012 cover, a wider declaration satisfying the api's narrower ones.", CHECK),
  ('P-180', 'A defect fixed as the work goes, and its workaround dropped.'),
  ('F-370', "The checker takes each type a declaration leaves out from the exported api's declaration of it.", CHECK),
  (SPEC + 'basic/objects.tex#Field Declarations', 'A field declaration is syntactically a variable declaration.'),
  (SPEC + 'basic/inference.tex#The Static Arguments of a Call', "How a call's static arguments are inferred, R-1339's citation."),
  (SPEC + 'basic/components/source-code.tex#Export Statements', 'The cover and its return clause.'),
  ('code:' + SRC + 'scala_src/typechecker/Thunker.scala#Must provide type for initializer', "R-837's first site.", CHECK),
  ('code:' + SRC + 'scala_src/typechecker/impls/Operators.scala#case SSubscriptExpr(info @ SExprInfo(span, paren, _), obj, subs, Some(op), sargs) =>', "R-1174's site, where the subscripts and the value become the arguments.", CHECK),
  ('code:' + SRC + 'scala_src/typechecker/impls/Functionals.scala#private def retypedApplication(preCandidates: List[PreAppCandidate],', "The argument retry of P-51, R-1339's site.", CHECK),
  ('code:' + SRC + 'scala_src/typechecker/ExportChecker.scala#private def returnBelow(ta: TypeAnalyzer, g: JavaFunction, f: JavaFunction): Boolean =', "R-1332's site.", CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

S_BRIEFING = [
  ('ledger:1171', 'The read w[i,j] below Matrix, which closes.', CHECK),
  ('ledger:1363', 'The whole-array assignment v[:] := w on a vector, whose plain narrowing bridges a later supertrait does not pass on, which closes.', CHECK),
  ('ledger:1173', 'A call that opens a reflected size dies at load, which closes.', CHECK),
  ('ledger:1335', 'A closure that captures a sized local it does not read, which closes.', CHECK),
  ('ledger:983', 'The unread capture of a variable named as a static parameter, which closes with R-1335.'),
  ('ledger:1333', 'An api declaration that a generic one covers, called compiled, which closes.', CHECK),
  ('ledger:1364', "A dispatch method's arm whose return type names its trait's static parameters, cast to that type, which closes.", CHECK),
  ('ledger:1332', "The checker's half under the same reading, run 1's."),
  ('P-41', 'A size travels at run time as a descriptor, as a type argument does.', CHECK),
  ('P-85', "The array design's questions, which this rung leaves as they are."),
  ('P-182', 'The export check keeps the 2012 cover.'),
  ('P-180', 'A defect fixed as the work goes, and its workaround dropped.'),
  ('F-378', 'A compiled method takes a declared tuple parameter as its elements, and the bridges join them.', CHECK),
  ('F-270', 'The checker opens a value of a trait whose comprises clause lists a type at a where-clause size.', CHECK),
  ('F-129', 'A size travels as a descriptor, and a reflected size runs compiled when dispatched on.', CHECK),
  ('F-451', "Sized vectors run compiled, and the walls that this rung's rows are."),
  ('F-444', "A compiled call names an api's uncovered declaration where the cover drops one."),
  ('F-455', "The bridges that a class passes on from a later supertrait, and their two kinds, which R-1363's third kind joins.", CHECK),
  ('F-376', "The dispatcher's cast of an arm's answer to its range, and its two limits read in the code, which R-1364 removes.", CHECK),
  (SPEC + 'basic/trait-parameters.tex#Nat and Int Parameters', 'The opening of a NatParam to its size.'),
  ("doc:explorations/compile-ladder/plan-40/probes/rehearsal/REPORT.md#6. R-1173's run-time instance, attempted", "Probe A's attempt at fork S1's way, and the two places where it stopped, which R-1173's step covers.", CHECK),
  ('code:' + SRC + 'compiler/codegen/CodeGen.java#public void forFnExpr(FnExpr x) {', "R-1335's site, the closure's class and its captures."),
  ('code:' + SRC + 'compiler/codegen/CodeGen.java#Function apiDeclarationAbove(APIName api, Functional d) {', "R-1333's site.", CHECK),
  (REC + "The probe: the subscript at the pair's elements", 'Which classes answer the subscript, and at which descriptors.', CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

# The documents that the briefings of runs 2 to 4 cite: the numerals audit, the review queue's triage and the
# transaction-check review's way 2.
AUD = 'doc:explorations/reviews/numeral-places-audit-2026-12-08.md#'
TRI = 'doc:explorations/reviews/review-queue-triage-2026-12-08.md#'
TXW = 'doc:explorations/reviews/transaction-checks-ways-2026-11-17.md#Way 2. A lexical rule for uncaptured locals, in the code generator'

N_BRIEFING = [
  ('ledger:1151', "A numerals' array literal at a declared element type, refused, which closes.", CHECK),
  ('ledger:1295', 'A literal of numerals beside a typed value, refused, which closes.', CHECK),
  ('ledger:978', "A generic call at the union of a value's type and a numeral's, which closes.", CHECK),
  ('ledger:963', "A numeral as a typecase's selector, which closes."),
  ('ledger:1324', "A typecase's or a label's numerals left at their numeral types, which closes.", CHECK),
  ('ledger:1325', 'A join of numerals passed to a generic, instantiated at a union, which closes.'),
  ('ledger:1326', "A comprehension's numeral at a declared element type, refused, which closes."),
  ('ledger:1327', 'An untyped literal beside a typed value, typed at a union, which closes.'),
  ('ledger:1328', 'A negated numeral at QQ that loses its sign, which closes.', CHECK),
  ('ledger:1334', "R-1151's refusal at a tuple's element, which closes.", CHECK),
  ('ledger:980', 'A radix-point numeral that rounds to an infinity at its default, whose checker half is yours.'),
  ('ledger:1316', 'A folded quotient at a binding of RR64, whose checker half is yours.'),
  ('P-173', 'A numeral converts where it stands, at the type its place fixes, else into its default.', CHECK),
  ('P-174', "A numeral's type exists only at compile time, written only as a coercion's or an operator's parameter type."),
  ('P-180', 'A defect fixed as the work goes, and its workaround dropped.'),
  ('F-448', "The checker's numerals of an array literal, and the typecheck key without the fold.", CHECK),
  ('F-342', 'The rule at a place that fixes no type, and its departures.'),
  (AUD + 'The checker', 'Why the checker departs: a numeral typed by its own type and converted afterwards, by a list of shapes.', CHECK),
  (AUD + 'One mechanism in each path, against the row-by-row fixes', 'The mechanism you build, and what it replaces.', CHECK),
  (AUD + 'What it touches and costs', 'The files, the tests, the stages and the risk.'),
  ('code:' + SRC + 'scala_src/typechecker/impls/Functionals.scala#def numeralJoinInto(e: Expr, t: Type): Option[Expr] =', 'The first of the shapes that the one meeting rule replaces.'),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

W_BRIEFING = [
  ('ledger:49', 'An array literal not built where no declaration types it, which closes.'),
  ('ledger:511', 'A varargs parameter whose numerals are not promoted, which closes.', CHECK),
  ('ledger:1296', "An untyped if or try of numerals at the default of the branch that ran, which closes at fork W1.", CHECK),
  ('ledger:1025', 'An array literal assigned, not built, which closes.'),
  ('ledger:395', "An overloaded function's tuple parameter, with no coercion of a tuple, which closes."),
  ('ledger:1249', 'A tuple parameter (T, T) whose numerals are not promoted, which closes.'),
  ('ledger:977', 'A radix-point numeral beside a QQ, which closes.'),
  ('ledger:510', 'No static argument fixed by a declared type, which closes.', CHECK),
  ('ledger:1319', 'A numeral beside an NN32 value at a type parameter, met at ZZ64, which closes.'),
  ('ledger:1320', "A varargs numeral converted by its default's run-time type, which closes.", CHECK),
  ('ledger:1321', 'A list display of numerals at a declared List type, refused, which closes.'),
  ('ledger:1322', 'An array literal returned at a declared array type as a paste, which closes.'),
  ('ledger:1323', 'An array literal inside a tuple bound at a tuple type, not built, which closes.'),
  ('ledger:1211', 'The pair order refusing mixed numbers at a position, which closes.', CHECK),
  ('ledger:1317', "Joins whose taken result keeps its own default, run once after R-1296's fix."),
  ('P-173', 'A numeral converts where it stands, at the type its place fixes, else into its default.', CHECK),
  ('P-74', 'Mixed integer widths convert by declared coercions, the promotion that your meeting rule keeps.', CHECK),
  ('P-76', "An integer numeral's type, and coercion through tuple parameters."),
  ('P-12', 'Walk runs the checker after the switch-over, which takes the joins that need static types.'),
  ('P-180', 'A defect fixed as the work goes, and its workaround dropped.'),
  ('F-137', 'Walk takes the join of varargs and tuple elements, and fixes no static argument by a declared type.'),
  ('F-368', 'Walk builds an array literal only at a typed declaration.'),
  (AUD + 'Walk', 'Why walk departs, in five kinds of cell.', CHECK),
  (AUD + 'One mechanism in each path, against the row-by-row fixes', 'The mechanism you build.', CHECK),
  ('code:' + SRC + 'interpreter/evaluator/values/Numerals.java#public static List<FValue> forInference(List<FValue> args, GenericFunctionOrMethod g) {', 'Where inference sees each numeral at its default.'),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

B_BRIEFING = [
  ('ledger:1318', 'A tuple assignment that converts no numeral at its variables, which closes.', CHECK),
  ('ledger:1330', 'The typecheck command and key without the numeral fold, which closes.', CHECK),
  ('ledger:799', "AnyList's addLeft and addRight, which move into List, which closes.", CHECK),
  ('ledger:857', "char's code point outside 0 to 1114111 kept, which closes.", CHECK),
  ('P-151', 'The where-clause forms built, among them the move of addLeft and addRight into List.', CHECK),
  ('P-173', 'A numeral converts where it stands, also in a tuple assignment.'),
  ('P-161', 'The checked integer conversions raise IntegerOverflow.'),
  ('P-180', 'A defect fixed as the work goes, and its workaround dropped.'),
  ('F-448', 'The typecheck key that checks without the fold.', CHECK),
  ('F-251', "AnyList's comprises clause, live, and its operations."),
  ('F-307', "char's helper and the prelude's makeCharacter."),
  (TRI + 'The library', "The triage's answers on addLeft, CastError and char.", CHECK),
  (AUD + 'What it touches and costs', "The small fixes, R-1318's and R-1330's costs among them."),
  ('code:' + SRC + 'compiler/phases/PhaseOrder.java#static public final PhaseOrder[] typecheckPhaseOrder = {', "R-1330's site.", CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

D_BRIEFING = [
  ('ledger:641', 'The transaction check at every mutable local, which closes for a local that nothing captures.', CHECK),
  ('ledger:957', 'A numeral at a generic place, coerced at each evaluation, which closes.', CHECK),
  ('ledger:962', 'A size of 2^31 or more read as a value raises a Java Error, which closes.', CHECK),
  ('ledger:1329', 'A generic varargs call of numerals at ZZ64 raises CastError, which closes.', CHECK),
  ('ledger:1130', 'A call between a generic and a plain declaration that the caches decided, which closes.', CHECK),
  ('ledger:1280', "A rank-2 range's every and atMost, abstract in BoundedRange and given only Range2D's bodies, which closes.", CHECK),
  ('ledger:996', "A bridge's tie kept by the identity-hash order of its candidates, which closes.", CHECK),
  ('P-176', 'A numeral at a place denotes one value, made once.', CHECK),
  ('P-40', 'A size used as a value converts to ZZ32 as a numeral does.'),
  ('P-161', 'The checked integer conversions raise IntegerOverflow.', CHECK),
  ('P-180', 'A defect fixed as the work goes, and its workaround dropped.'),
  ('F-12', "Compiled code's transaction checks, and where they are emitted."),
  ('F-358', 'The cost of the checks in a loop over an array, measured.'),
  ('F-347', 'A place of a numeral, on the compiled path, is one value made before the program runs.', CHECK),
  ('F-455', 'The bridges of every supertrait, and the tie that R-996 and R-1280 leave in them.', CHECK),
  ('F-354', 'Two compiles need not give the same bytes, since the order follows the identity hashes.'),
  ('F-408', "The place order of a tie's candidates in the checker, which your bridge order follows."),
  (TXW, 'The way you build, its rule inside atomic, and its tests.', CHECK),
  (TRI + 'The code generator and the run time', "The triage's answer on a numeral's one value, item 450.", CHECK),
  ('code:' + SRC + 'compiler/codegen/VarCodeGen.java#public static class LocalMutableVar extends VarCodeGen {', "R-641's site.", CHECK),
  ('code:' + SRC + 'compiler/codegen/CodeGen.java#private void narrowingBridges(TraitType tt) {', "R-996's site, where a tie keeps the first candidate that it meets.", CHECK),
  ('code:Library/RangeInternals.fss#trait BoundedScalarRange', "The library's way for the scalar ranges' every and atMost, which the ranges of rank 2 and 3 follow."),
  ('doc:explorations/compile-ladder/climb-batch-39b/JUDGE-review.md#Instructions (climb batch 40; written as for a repair worker)', "The judges' steps for the ranges and the tie: the test of atMost, the repair, the probe, the order and the patch tools.", CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

O_BRIEFING = [
  ('ledger:786', 'Two generic declarations whose bounds exclude, refused, which closes.', CHECK),
  ('ledger:1037', 'A method redeclared on a second path of a self-typed generic trait, refused, which closes.', CHECK),
  ('ledger:871', 'A where constraint on a static parameter read as no bound, which closes.', CHECK),
  ('ledger:446', 'A call that cannot fix a sized declaration passes over it, which closes.', CHECK),
  ('ledger:1314', "Walk's half beside R-871, rung V's."),
  ('P-46', 'A conversion never changes which declaration runs; the most specific that the default fits runs.', CHECK),
  ('P-48', 'A type parameter that a call does not fix takes its bound, never Bottom.', CHECK),
  ('P-40', 'A call that cannot fix a size of the declaration that it would choose is refused.', CHECK),
  ('P-151', "A where condition on a function's own static parameters bounds them.", CHECK),
  ('P-157', "The self type's bounds in the exclusion test."),
  ('P-181', 'No tie among declarations that a third covers.'),
  ('P-180', 'A defect fixed as the work goes, and its workaround dropped.'),
  ('F-277', "The exclusion test's reading of bounds."),
  ('F-372', 'The redeclared method on two paths, in its plain form.'),
  ('F-446', 'The where clause read on each path.'),
  (TRI + 'The checker', "The triage's answers that you build: items 9, 559, 460 and 455.", CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

T_BRIEFING = [
  ('ledger:985', "A nested atomic block's reads not answered at the outer commit, which closes.", CHECK),
  ('ledger:952', 'tryatomic inside atomic run as plain code of the enclosing transaction, which closes.', CHECK),
  ('ledger:641', "The code generator's half of the check at a local that nothing captures, rung D's."),
  ('P-125', 'The suites run at four threads.'),
  ('P-180', 'A defect fixed as the work goes, and its workaround dropped.'),
  (TXW, 'The rule that your skip of the bookkeeping follows, inside and outside atomic.', CHECK),
  ('doc:Specification/basic/expressions/atomic.tex#Atomic Expressions', 'What a block undoes, and how tryatomic acts.', CHECK),
  ('code:' + SRC + 'interpreter/evaluator/Evaluator.java#public FValue forTryAtomicExpr(TryAtomicExpr x) {', "R-952's site.", CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

V_BRIEFING = [
  ('ledger:894', 'A top-level function more specific than a functional method, which walk loads, which closes.', CHECK),
  ('ledger:1314', 'A where-bounded generic beside an unbounded one, refused at load, which closes.', CHECK),
  ('ledger:1359', 'A call that only coercion makes applicable, stopped as ambiguous at a generic instance, which closes.', CHECK),
  ('ledger:1358', "A dotted call that writes a generic method's static argument and reads no bound, which closes where its trace finds it small.", CHECK),
  ('ledger:713', 'The Meet Rule pair of two bounds that walk refuses, whose test asserts the refusal, which closes where small.', CHECK),
  ('ledger:323', 'The row that item 539 rewrites to what R-1023 measures.'),
  ('ledger:871', "The checker's half beside R-1314, rung O's."),
  ('P-45', 'Overloaded declarations may differ in their static parameters.'),
  ('P-151', "A where condition on a function's own static parameters bounds them.", CHECK),
  ('P-167', "The ilk is the trait's name on both paths.", CHECK),
  ('P-156', 'A tuple of Index types is an Index, so m[i, j] passes one index.'),
  ('P-157', "The bounds in the exclusion test, by which R-713's pair passes on the compiled path."),
  ('P-180', 'A defect fixed as the work goes, and its workaround dropped.'),
  ('F-318', "Walk's reading of a generic beside a functional method."),
  ('F-274', "Walk's validity of a generic pair at load."),
  ('F-433', 'A call that writes static arguments reaches only the declarations whose static parameters take them.'),
  ('F-277', "The checker's exclusion test reading the bounds, by which it accepts R-713's pair."),
  (TRI + 'Walk', "The triage's answers that you build: items 356, 466, 469 and 539.", CHECK),
  ('code:' + SRC + 'interpreter/evaluator/values/OverloadedFunction.java#static private DomainReading genericPairValid(Overload o1, Overload o2, Collection<Overload> all) {', "R-1314's site.", CHECK),
  ('code:' + SRC + 'interpreter/evaluator/values/OverloadedFunction.java#private SingleFcn bestMatchWithCoercion(List<FValue> args, List<Overload> someOverloads, boolean[] ownCoercion) {', "R-1359's site, which compares the instances' domains.", CHECK),
  ('code:' + SRC + 'interpreter/evaluator/values/DottedMethodApplication.java#private static Method genericOverloadsAt(OverloadedMethod om, List<StaticArg> sargs,', 'Where walk admits a generic method at written static arguments, by number and kind; read in the code for R-1358, not traced.'),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

E_BRIEFING = [
  ('ledger:1041', 'An exit after its label has completed ends the program with LabelExit, which closes.', CHECK),
  ('ledger:890', "A try's finally clause skipped on an escape, which closes.", CHECK),
  ('ledger:987', 'The parallelism analyzer counts a call by where its function is declared, which closes.', CHECK),
  ('ledger:876', "drandom's values depend on the schedule, which closes.", CHECK),
  ('ledger:1349', "A field's initializer that reads an earlier field dies compiled, which closes.", CHECK),
  ('ledger:996', "A dispatch method's order of tests between arms that exclude each other follows the identity hashes, which closes.", CHECK),
  ('ledger:1040', "Walk's half of item 562, rung H's."),
  ('P-175', "A call's arguments run in parallel where the analyzer judges them worth it, every arm joined.", CHECK),
  ('P-180', 'A defect fixed as the work goes, and its workaround dropped.'),
  ('F-373', 'Exits through try, catch and finally, on each path.', CHECK),
  ('F-401', "An exit's leaving of atomic blocks."),
  ('F-350', "The parallelism analyzer's choices."),
  ('F-354', 'Two compiles need not give the same bytes, since the order follows the identity hashes.'),
  (TRI + 'The code generator and the run time', "The triage's answers that you build: items 501, 511 and 562.", CHECK),
  ("doc:explorations/reviews/batch-39c-review.md#R-996 at the curator's word, judged", "The curator's word, the rest of R-996, its site, the form of its fix and the compiles to compare.", CHECK),
  ('code:' + SRC + 'compiler/codegen/CodeGen.java#public void forTry(Try x) {', "R-890's site.", CHECK),
  ('code:' + SRC + 'compiler/codegen/CodeGen.java#public void forVarRef(VarRef v) {', "R-1349's site, beside isSizeInValuePosition.", CHECK),
  ('code:' + SRC + 'compiler/OverloadSet.java#public void split(boolean computeSubsets) {', "R-996's site, which sorts the arms in the order of a hash set.", CHECK),
  ('code:' + SRC + 'useful/TopSort.java#public static <T extends TopSortItem<T>> List<T> prioritized(Iterable<T> unsorted, Comparator<T> comp) {', 'The topological sort that breaks ties by a comparator.'),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

C_BRIEFING = [
  ('ledger:773', "A member checked under a conditional extension's condition, called where it fails.", CHECK),
  ('ledger:1082', "A built-in number type named as a value, which closes with H's half.", CHECK),
  ('ledger:941', "A type assumption that selects an abstract declaration, which closes with H's half.", CHECK),
  ('ledger:405', 'An untyped parameter, whose method half you build; its function half stays.', CHECK),
  ('ledger:1064', "A tuple arm's undefined name bound over Any, which closes.", CHECK),
  ('ledger:1350', "An object expression's field without a type, refused by the checker, which closes.", CHECK),
  ('ledger:962', "The run time's half of a size read as a value, rung D's."),
  ('P-174', "A numeral's type is written only as a coercion's or an operator's parameter type.", CHECK),
  ('P-151', "The condition's scope: the extension and its members."),
  ('P-40', 'A size used as a value converts as a numeral does.'),
  ('P-180', 'A defect fixed as the work goes, and its workaround dropped.'),
  ('F-370', "The checker takes each left-out type from the exported api's declaration.", CHECK),
  ('F-266', 'The refusal of an untyped parameter.'),
  ('F-382', "The typecase tuple arm's names."),
  (TRI + 'The checker', "The triage's answers that you build: items 177, 463, 599, 422, 551, 592 and 34.", CHECK),
  ('code:' + SRC + 'scala_src/typechecker/TypeWellFormedChecker.scala#private def numeralTypeWritten(t: TraitType, name: Id): Boolean =', "Item 463's site.", CHECK),
  ('code:' + SRC + 'scala_src/typechecker/impls/Misc.scala#case o@SObjectExpr(SExprInfo(span,parenthesized,_),', "R-1350's site, which binds the object expression's fields from their untyped lvalues.", CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

H_BRIEFING = [
  ('ledger:746', "Walk's if takes a Maybe as a clause, which closes.", CHECK),
  ('ledger:1040', 'An exit offered to a catch clause, which closes.', CHECK),
  ('ledger:1042', 'An exit that leaves the innermost evaluation of its label by name, which closes.', CHECK),
  ('ledger:941', 'A type assumption that selects an abstract declaration, whose walk half is yours.', CHECK),
  ('ledger:405', 'An untyped parameter, whose method half under walk is yours.'),
  ('ledger:1082', 'A built-in number type named as a value, whose walk half is yours.'),
  ('ledger:12', "Walk ignores an array literal's written static arguments, which closes where small.", CHECK),
  ('P-12', 'Walk is the reference path until it runs the checker.'),
  ('P-180', 'A defect fixed as the work goes, and its workaround dropped.'),
  ('F-373', 'Exits through try, catch and finally, on each path.', CHECK),
  ('F-401', "An exit's way out of atomic and tryatomic blocks under walk, which commits on LabelException."),
  ('F-239', "Walk's if on a Maybe."),
  ('F-459', "A place's declared type under walk, which builds an array literal at its element type."),
  (TRI + 'Walk', "The triage's answer on the if clause, item 631.", CHECK),
  (TRI + 'The code generator and the run time', "The triage's answer on exits, item 562.", CHECK),
  ('doc:Specification/basic/expressions/label.tex#Label and Exit', 'Which evaluation an exit leaves, and what it runs on its way.'),
  ('code:' + SRC + 'interpreter/evaluator/Evaluator.java#public FValue forArrayElements(ArrayElements x) {', "R-12's site, which reads no static argument.", CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

A_BRIEFING = [
  ('ledger:770', "The export section's note 2 against the export check's refusal, which closes.", CHECK),
  ('ledger:405', 'The untyped parameter, whose Appendix I entry you rewrite to what C and H build.'),
  ('ledger:538', 'The dispatcher that would build the dispatch rule, which neither path runs yet.'),
  ('P-48', "A type parameter that a call does not fix takes its bound, the paper's rule for dispatch.", CHECK),
  ('P-26', "The team's later decision wins over its earlier one."),
  ('P-95', 'Every change to the specification is recorded with its reason.', CHECK),
  ('P-182', 'The export check keeps the 2012 cover.', CHECK),
  ('P-124', "The specification's examples are a step of the gate."),
  ('P-180', 'A defect fixed as the work goes, and its workaround dropped.'),
  ('F-372', 'R-770 and the export check.'),
  (TRI + "The specification's text", "The triage's answers on the dispatch paragraph and the typecase clause.", CHECK),
  ("doc:explorations/reviews/bodiless-export-636-archaeology-2026-12-08.md#1. Note 2: its words, its place, its date, what the team's notes were", "Note 2's words and the team's 2012 rule.", CHECK),
  ('doc:Specification/basic/components/source-code.tex#Export Statements', 'The section you revise.', CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

# A key of the record's section 1 that this file holds in another form: {record's key: (this file's key, reason)}.
KEY_FIXES = {}

# The four runs of the record, each in the manifest's order (section 1's table).
RUNS = {'1': ('G', 'P', 'L', 'K'), '2': ('S', 'N', 'W', 'B'), '3': ('D', 'O', 'T', 'V'), '4': ('E', 'C', 'H', 'A')}
ORDER = RUNS['1'] + RUNS['2'] + RUNS['3'] + RUNS['4']
_B = {'G': G_BRIEFING, 'P': P_BRIEFING, 'L': L_BRIEFING, 'K': K_BRIEFING, 'S': S_BRIEFING, 'N': N_BRIEFING, 'W': W_BRIEFING,
      'B': B_BRIEFING, 'D': D_BRIEFING, 'O': O_BRIEFING, 'T': T_BRIEFING, 'V': V_BRIEFING, 'E': E_BRIEFING, 'C': C_BRIEFING,
      'H': H_BRIEFING, 'A': A_BRIEFING}
IDS = tuple(r for r in ORDER if _B[r])
assert all([e[0] for e in _B[r]].count(FORKS_SECTION) == 1 for r in IDS), 'each briefing names the forks once'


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
    import subprocess, re, sys
    root = _ROOT
    bad = 0
    print('tree', root)
    run = sys.argv[sys.argv.index('--run') + 1] if '--run' in sys.argv else None
    assert run is None or run in RUNS, 'usage: lists39.py [--run 1|2|3|4]'
    CHECKED = RUNS[run] if run else IDS
    print('rungs', ', '.join(CHECKED), '(run ' + run + ')' if run else '(all runs)')
    LISTS, REASONS = lists(IDS)

    def check(keys):
        r = subprocess.run(['bash', 'explorations/coordinator/tools/facts-extract.sh', '--check'] + list(keys), capture_output=True, text=True, cwd=root)
        return r, [int(x) for x in re.findall(r'\[([0-9]+) bytes\]', r.stdout)]
    # Each fixed key and the record's key it stands for: the same one place, file and lines.
    def place(key):
        r, _ = check([key])
        m = re.search(r'\s(\S+:[0-9]+-[0-9]+)\s+\[[0-9]+ bytes\]', r.stdout)
        return m.group(1) if r.returncode == 0 and m else None
    for rk, (lk, why) in KEY_FIXES.items():
        pr, pl = place(rk), place(lk)
        print('key fixed:', rk, '->', lk, '|', pr, 'and', pl, '|', why)
        if not pr or pr != pl:
            print('   PROBLEM the fixed key and the record\'s key are not one place'); bad += 1
    for rid in CHECKED:
        b, c = LISTS[rid]
        rp = reason_problems(rid, REASONS)
        print(rid, 'reasons', len(REASONS[rid]), 'for', len(b), 'briefing keys |', 'problems', len(rp))
        for k, why in rp: print('   PROBLEM', why, ':', k[:200])
        if rp: bad += 1
        for name, keys in (('briefing', b), ('checks', c)):
            if len(set(keys)) != len(keys):
                print('   PROBLEM duplicate key in', rid, name); bad += 1
            badk = [k for k in keys if not k.strip() or k.startswith('-') or re.search(r'["`$\\\n]', k) or any(ord(ch) > 127 for ch in k)]
            if badk:
                print('   PROBLEM keys the script refuses', rid, name, badk); bad += 1
            if name == 'checks':
                stray = [k for k in keys if k not in b]
                if stray:
                    print('   PROBLEM checks keys not in the briefing', rid, stray); bad += 1
            r, _ = check(keys)
            lines = r.stdout.strip().splitlines()
            probs = [l for l in lines if 'not one' in l or 'NOT FOUND' in l or 'no match' in l.lower() or 'no line of' in l or 'no such file' in l]
            total = [l for l in lines if l.startswith('Total')]
            print(rid, name, 'keys', len(keys), 'exit', r.returncode, '|', total[0] if total else r.stderr.strip()[:200])
            for l in probs: print('   PROBLEM', l[:300])
            if r.returncode or probs:
                bad += 1
                if os.environ.get('VERBOSE'): print(r.stdout)
        # The forks key alone: what the rung reads of section 3.
        fk = [k for k in b if k == FORKS_SECTION]
        r, sizes = check(fk)
        total = [l for l in r.stdout.strip().splitlines() if l.startswith('Total')]
        print(rid, 'forks', ', '.join(k.split('#')[-1] for k in fk), '(whole) |', ' + '.join(map(str, sizes)), '=', sum(sizes), 'bytes |', total[0] if total else r.stderr.strip()[:200])
        if r.returncode or len(sizes) != len(fk) or len(fk) != 1:
            print('   PROBLEM the forks key is not held once, or matches no one place'); bad += 1
    print('bad lists', bad)
    sys.exit(1 if bad else 0)
