# The briefing and checks lists of climb batch 38's rungs (CLIMB-BATCH-38.md, section 1, "The manifest, rung by
# rung"), for the batch workflow (explorations/coordinator/climb-batch-workflow.md, "The manifest and the scatter"),
# made from plan-37/manifest/lists37.py: each list holds what the rung's section cites, the decisions, the ledger
# rows, the facts that name them and the code they rest on, and no process position or harness fact, which the
# brief's role text and the fortress-repo skill carry. POSITIONS and FACTS entries are keyed by their numbers. Each
# briefing entry is its facts-extract.sh key, one line on why it is there, and CHECK where the record marks it
# (check): the checks list, read by the skeptic, a repair round and a judge, is those keys in order. No key holds a
# backslash, a backtick, a dollar sign or a double quote, which the script refuses; facts-extract matches a heading
# without its backticks.
# The record's three runs (section 6, "The generator"): run 1, climb batch 38, the rungs K, W, G and L; run 2, climb
# batch 38b, the rungs O, T, V and M, written on run 1's landed tree; run 3, climb batch 38c, the rungs D, C and E,
# written on run 2's landed tree (RUNS; gen38.py and check38.js take --run).
# The keys are each rung's briefing bullets in section 1, in their order, each as the record writes it, its backticks
# dropped and REC, SPEC and SRC spelled out as section 1's opening paragraph gives them, each with the record's
# reason, its backticks dropped and its first letter capitalized but where it opens with a code name; a check is
# marked on its entry. The forks: the record's one forks key, REC "Forks the batch takes", section 3's forks whole,
# in every briefing once, as a check.
# KEY_FIXES: a key of the record that this file holds in another form, each with the reason; check38.js reads the
# record's key through it. None in this record: no key of section 1 holds a backtick, a backslash or a double quote.
# At the record's second check (2026-12-05, main at 67c779b2c) V's and D's briefings gained F-433, M's ledger:1258,
# F-417 and R-1258's site, and C's ledger:1259, Value Traits and checkDeclComprises, as the record's section 1 has them.
# At the record's amendment for review-queue item 616 (2026-12-07, main at e83ef9f4b, after P-182) D's briefing gained
# ledger:1098, ledger:1266, ledger:1265, P-182, the dispatch-way note's section 3, Export Statements and
# uncoveredDeclarations; C's ledger:1260, F-268 and Array Expressions; E's P-182, P-96 and Export Statements.
# At the record's amendment after run 1's landing (2026-12-07, main at 128944f93), run 2's briefings follow the record:
# V's lost ledger:1123, closed by run 1's rung W, and gained ledger:1267, R-1147's sibling from run 1's review, with
# F-405's and F-429's reasons rewritten; T's gained F-408 and ledger:1286, for its step on run 1's review's finding 1.
# At the record's amendment after run 2's landing (2026-12-08, main at 79e55aeb91), run 3's briefings follow the record:
# C's gained ledger:1302, R-1240's sibling from run 2's review, and R-1302's site, checkProvider, with F-255's reason
# rewritten.
# Each run's lists are read again on the tree that run is cut from: run 1's on main, run 2's on run 1's landed tree,
# run 3's on run 2's (the record's section 6, "Before the launch").
# lists(ids) gives the lists of the rungs ids; LISTS and REASONS are lists(IDS).
# `python3 -B lists38.py [--run 1|2|3]` checks every key with facts-extract.sh --check (each must match exactly one
# place) and every reason's form, in $FORTRESS_HOME (this checkout by default), for the rungs of that run, or of all
# runs without --run, and prints the bytes of each rung's forks key; it is run again on the tree the batch is cut from.
import os
SRC = 'ProjectFortress/src/com/sun/fortress/'
REC = "doc:explorations/coordinator/CLIMB-BATCH-38.md#"
SPEC = "doc:Specification/"
_ROOT = os.environ.get('FORTRESS_HOME', os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../..')))
CHECK = True
# The record's one forks key, section 3's "Forks the batch takes" whole, which every rung reads.
FORKS_SECTION = REC + 'Forks the batch takes'

K_BRIEFING = [
  ('ledger:1136', "The tie among a unit's own declarations kept by place, which closes.", CHECK),
  ('ledger:1145', 'The error reported that follows the first declaration by place, which closes.', CHECK),
  ('ledger:1144', 'The choice among coercions that follows identity hashes, which closes.', CHECK),
  ('ledger:1142', 'Two on-demand imports of one signature not refused, which closes.', CHECK),
  ('ledger:1150', "A component's own declaration at a library operator's parameter types, which closes.", CHECK),
  ('ledger:579', "A numeral's brackets, truncate and even through the self-typed Integral, which closes.", CHECK),
  ('P-181', 'The order of declarations never decides a call: a rule decides it, or it is a static error.', CHECK),
  ('P-180', 'A defect fixed as the work goes, and its workaround dropped.'),
  ('P-46', 'A numeral runs a more specific declaration that its coercion reaches.', CHECK),
  ('F-408', "The checker's choice by declared signatures, and the order of places it keeps.", CHECK),
  ('F-429', "An import adds an api's declarations to the unit's overload set, beside the library's."),
  ('doc:explorations/reviews/tie-rule-2026-11-24.md#(9) The decisions', 'The five cases of a tie and the way that P-181 takes for each.', CHECK),
  ('code:' + SRC + 'scala_src/typechecker/impls/Functionals.scala#def callType(cs: List[Ranked]): Type = {', "R-1145's site; the head's branches follow it."),
  ('code:' + SRC + 'scala_src/typechecker/OverloadingChecker.scala#def checkOverloading(): JavaList[StaticError] = {', 'The sets of a name that the No Duplicates Rule reads, imports among them.', CHECK),
  ('code:' + SRC + 'scala_src/typechecker/CoercionOracle.scala#private def checkCoercionTrait(t: Type,', "R-1144's site, the head of a linear extension."),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

W_BRIEFING = [
  ('ledger:780', "Two nested generic functional methods of a generic trait stopping at an object's first instance, which closes.", CHECK),
  ('ledger:1139', 'The inherited generic methods with no declaration at their meet, which closes.', CHECK),
  ('ledger:1133', 'Generic dotted methods that differ in their bounds, covered by a third, which closes.', CHECK),
  ('ledger:1134', "Two bounds of one simple name read as one key, which closes.", CHECK),
  ('P-45', 'Overloads that differ in their static parameters, read on their declared domains.', CHECK),
  ('P-180', 'A defect fixed as the work goes, and its workaround dropped.'),
  ('F-405', "Walk's generic dotted methods of one name, each at its symbolic instance.", CHECK),
  ('F-26', 'Walk chooses between a generic and another declaration on declared domains.'),
  ('F-257', 'A pair refused in the name of the rule that it breaks.'),
  (SPEC + 'advanced/overloading.tex#Declarations with Static Parameters', 'The rules on declared domains that the load check applies.', CHECK),
  ('code:' + SRC + 'interpreter/evaluator/values/OverloadedFunction.java#static private DomainReading methodPairValid(Overload o1, Overload o2) {', "R-1133's site; the Meet Rule's readers follow it.", CHECK),
  ('code:' + SRC + 'interpreter/evaluator/values/Constructor.java#private static String genericKey(String s, GenericMethod g) {', "R-1134's key."),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

G_BRIEFING = [
  ('ledger:1137', "A closure in a generic method holding self at a trait's type, which closes.", CHECK),
  ('ledger:1138', "A narrowing bridge's target named by a parent's parameter, which closes.", CHECK),
  ('ledger:1149', "A getter's narrower answer with no method at the inherited descriptor, which closes.", CHECK),
  ('ledger:1140', "The failing assert's message under the one library, which gains its test.", CHECK),
  ('ledger:643', "An inherited generic method called by name, run once after R-1138's fix."),
  ('P-180', 'A defect fixed as the work goes, and its workaround dropped.'),
  ('P-37', 'The prelude gains no declaration.'),
  ('F-396', 'The one library compiled to jars, and the walls a run meets.', CHECK),
  ('F-34', 'The code generator refuses no declaration of the fourteen components.'),
  ('code:' + SRC + 'compiler/codegen/CodeGen.java#private void generateForwardingFor(Functional from_fnl, Functional to_fnl, boolean forward_to_non_overload,', 'The bridges, R-1138 and R-1149.', CHECK),
  ('code:' + SRC + 'compiler/codegen/CodeGen.java#public void forFnExpr(FnExpr x) {', "Where a function expression's class is made, R-1137."),
  ("doc:explorations/coordinator/PLAN-history.md#Climb batch 36b's landing, 2026-11-29@review-routed.2 five programs", 'The programs to trace under the one library.'),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

L_BRIEFING = [
  ('ledger:1159', "PureList's api without its subscripts, which closes.", CHECK),
  ('ledger:1167', "Condition's api without getDefault, which closes.", CHECK),
  ('ledger:1168', "QuickCheck's GenGenerator generate at the wrong type, which closes.", CHECK),
  ('ledger:1254', 'The where constraint widens or coerces refused by the grammar, which closes.', CHECK),
  ('ledger:1255', 'The modifier widens refused on a coercion, which closes.', CHECK),
  ('ledger:1160', "The harness's load keys and the syntax check's refusal, which closes.", CHECK),
  ('ledger:1120', "The overview's three operator shorthands that the operators appendix does not give, which closes.", CHECK),
  ('P-180', 'A defect fixed as the work goes, and its workaround dropped.'),
  ('P-37', 'The prelude gains no declaration.'),
  ('P-96', "The revision form of a change of the specification's text."),
  ('doc:explorations/coordinator/process-engineering/owed-checks-35b-2026-12-05.md#3. E.skeptic.2 (R-1120)', "Why the operators appendix's names hold, and the overview's lines to revise.", CHECK),
  ('F-285', "The clause forms' static arguments, and PureList's subscripts."),
  ('F-383', "What walk's harness counts as a refusal at load.", CHECK),
  (SPEC + 'basic/conversions-coercions.tex#Coercion Declarations', 'The widening coercion and the where constraint it names.', CHECK),
  ('code:' + SRC + 'parser/MayNewlineHeader.rats#transient WhereConstraint WhereConstraint =', "R-1254's rule, its alternatives in order."),
  ('code:' + SRC + "tests/unit_tests/FileTests.java#Thrown while the interpreter built the program's environments", "R-1160's site.", CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

O_BRIEFING = [
  ('ledger:1094', "An object's narrower return type over a self-typed or comprising trait's dotted method, which closes.", CHECK),
  ('ledger:1107', 'An override under a conditional extension, which closes.', CHECK),
  ('ledger:1108', 'An override in an object expression not checked, which closes.', CHECK),
  ('ledger:570', 'An object expression checked by no per-provider rule, which closes with R-1108.', CHECK),
  ('ledger:1097', "An object expression's getter return type not checked, run after R-1108's fix."),
  ('ledger:770', 'An api trait and an object below it with one functional method, which closes.', CHECK),
  ('P-146', "The self-typed traits' signatures at the plain trait type.", CHECK),
  ('P-180', 'A defect fixed as the work goes, and its workaround dropped.'),
  ('F-225', "Self in a self-typed trait's bodies, and R-1094's departure.", CHECK),
  ('F-394', "A getter's return type checked against the one it hides."),
  ('F-88', 'What a trait provides and what an override overrides, and R-1107 and R-1108.', CHECK),
  (SPEC + 'basic/traits.tex#Method Declarations', 'Inheritance, overriding and the return type.', CHECK),
  ('code:' + SRC + 'scala_src/typechecker/OverloadingChecker.scala#private def checkOverridingReturnType(name: IdOrOpOrAnonymousName,', "R-1094's check.", CHECK),
  ('code:' + SRC + 'scala_src/typechecker/OverloadingChecker.scala#private def toMethodArrows(set: Set[(JavaFunctional, StaticTypeReplacer, TraitType)])', "Where a dotted method's receiver is read."),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

T_BRIEFING = [
  ('ledger:1156', "A try with a finally typed as the join with the finally's type, which closes.", CHECK),
  ('ledger:1151', "A numerals' array literal at a declared number array type, which closes in part.", CHECK),
  ('ledger:1128', 'A typecase without a binding that does not narrow its variable, which closes.', CHECK),
  ('ledger:1165', 'A nested tuple pattern under Any refused as unreachable, which closes.', CHECK),
  ('ledger:1162', 'Outcome not bound in an ensures clause, which closes.', CHECK),
  ('ledger:837', "An object's field without a type refused, which closes.", CHECK),
  ('P-173', 'A numeral converts where it stands, and takes its default elsewhere.', CHECK),
  ('P-180', 'A defect fixed as the work goes, and its workaround dropped.'),
  ('F-380', 'A numeral at the end of a block, a case, an atomic expression or a try.', CHECK),
  ('F-408', "The checker's ties and the held tie, and a refused override that a tie with no value hides (step 7)."),
  ('ledger:1286', "A refused set's tie reported as ambiguous beside another type error, which stays: its way waits for review-queue item 632."),
  (SPEC + 'basic/expressions/try.tex#Try Expressions', "The try's value and the finally clause's type.", CHECK),
  (SPEC + 'basic/expressions/typecase.tex#Typecase Expressions', 'What a typecase binds, and its clauses.', CHECK),
  (SPEC + 'basic/functions.tex#Function Contracts', 'Outcome bound to the return value.'),
  ('code:' + SRC + 'scala_src/typechecker/impls/Misc.scala#case STry(SExprInfo(span, paren, _), body, catchC, forbidC, finallyC) => {', "R-1156's case, the precedent of the others in this file.", CHECK),
  ('code:' + SRC + 'scala_src/typechecker/Thunker.scala#Must provide type for initializer', "R-837's refusal."),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

V_BRIEFING = [
  ('ledger:1109', "An object's override hiding every inherited overload of its name, which closes.", CHECK),
  ('ledger:1126', 'An assumed receiver of overloaded generic dotted methods, which closes.', CHECK),
  ('ledger:760', 'A generic dotted method beside a plain one, run after R-1126.'),
  ('ledger:1146', "The unit's overloads covered by an imported declaration refused, which closes.", CHECK),
  ('ledger:1147', 'Two imported declarations of one signature loaded, which closes.', CHECK),
  ('ledger:1267', "Two on-demand imports with nothing at their meet loaded and run by one body, run after R-1147's fix."),
  ('ledger:744', 'A dotted call writing static arguments to a plain and a generic method, which closes.', CHECK),
  ('P-181', 'The order of declarations never decides a call: a rule decides it, or it is a static error.', CHECK),
  ('P-180', 'A defect fixed as the work goes, and its workaround dropped.'),
  ('F-400', 'The modifier override as the code generator compiles it, and R-1109.'),
  ('F-405', "Walk's generic dotted methods, and R-1126.", CHECK),
  ('F-429', "An import adds an api's declarations to the unit's overload set, and R-1147 and R-1267.", CHECK),
  ('F-433', 'A call that writes static arguments reaches only the declarations whose static parameters take them, and R-744.', CHECK),
  ('P-26', "The team's later decision, here its checker's rule for written static arguments.", CHECK),
  ('doc:explorations/coordinator/process-engineering/owed-checks-35b-2026-12-05.md#2. L.worker.1 (R-744)', "Why a call's written static arguments leave a plain declaration out, and R-744's way.", CHECK),
  (SPEC + 'basic/components/source-code.tex#Import Statements', 'One overload set from the declarations declared and imported.', CHECK),
  ('code:' + SRC + 'interpreter/evaluator/values/DottedMethodApplication.java#private static FValue asMethodOverloads(OverloadedFunction of, String mname, Environment selfEnv) {', "R-1126's site."),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

M_BRIEFING = [
  ('ledger:724', "An object's generic functional method beside a plain one, which closes.", CHECK),
  ('ledger:1104', 'A field bound by a tuple binding to a call, which closes.', CHECK),
  ('ledger:1158', 'A nested tuple or arrow static argument in an extends clause, which closes.', CHECK),
  ('ledger:1166', "A try that ignores a pair, failing verification, which closes.", CHECK),
  ('ledger:1250', "The wrapper generator's message that names no method, which closes.", CHECK),
  ('ledger:1258', "A name inside a typecase clause's nested tuple pattern read as a top-level variable, which closes.", CHECK),
  ('ledger:368', 'The public half, which stays: its way is not settled.'),
  ('P-180', 'A defect fixed as the work goes, and its workaround dropped.'),
  ('F-399', "The dispatch method of a functional method, and R-724.", CHECK),
  ('F-268', "Any in an extends clause's static argument, the precedent of R-1158's fix.", CHECK),
  ('F-417', "A typecase pattern's names bound by position, and what the compiled path binds."),
  (SPEC + 'basic/objects.tex#Field Declarations', 'A field declaration is a variable declaration.'),
  ('code:' + SRC + 'compiler/codegen/CodeGen.java#private void generateTypeReference(CodeGenMethodVisitor mv2,', "R-1158's method.", CHECK),
  ('code:' + SRC + 'compiler/codegen/CodeGen.java#private void bindElementsAndGenerateClauseBody(Pattern p, TupleType typ, Block body) {', "R-1258's site, the top-level names bound."),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

D_BRIEFING = [
  ('ledger:1098', "A call of an api declaration that the api's cover drops, naming the declaration's own method, which closes.", CHECK),
  ('ledger:1266', 'The cover that accepts a covering declaration of wider return type, which closes.', CHECK),
  ('ledger:1141', "A compiled call that never runs another component's more specific declaration, which closes.", CHECK),
  ('ledger:1265', "A caller's overload method naming another component's renamed body, run after R-1141's dispatch, which closes.", CHECK),
  ('ledger:1143', "A covered tie across components decided by the apis' file names, which closes.", CHECK),
  ('ledger:1257', 'A compiled call that writes static arguments running the plain declaration its checker left out, which closes.', CHECK),
  ('P-181', 'A compiled call dispatches over every visible declaration that its arguments can reach.', CHECK),
  ('P-182', "The six api prints struck, the cover kept, and the call that names the api's wider declaration, with no forwarder.", CHECK),
  ('P-60', "The tie that a comprises clause covers, and the call's type.", CHECK),
  ('P-180', 'A defect fixed as the work goes, and its workaround dropped.'),
  ('F-408', "The checker's choice, and the order of places that names the head.", CHECK),
  ('F-429', "An import adds an api's declarations to the unit's overload set."),
  ('F-433', 'A call that writes static arguments reaches only the declarations whose static parameters take them, and R-1257.', CHECK),
  ('doc:explorations/coordinator/process-engineering/owed-checks-35b-2026-12-05.md#2. L.worker.1 (R-744)', "The compiled run time's dispatch to the plain declaration, the new row of section 2, What follows."),
  ('doc:explorations/reviews/tie-rule-2026-11-24.md#(9) The decisions', "The way taken for case B, a dispatch at the call over the set's members.", CHECK),
  ("doc:explorations/reviews/export-rule-616-dispatch-way-2026-12-07.md#3. The change that reaches the component's declarations, and its cost (item 3)", "The call's repair, each site that names an api declaration's method, and the return type that the cover does not read.", CHECK),
  (SPEC + 'basic/components/source-code.tex#Cross-Component Overloading', 'One overload set across components.', CHECK),
  (SPEC + 'basic/components/source-code.tex#Export Statements', 'What satisfies an exported function, and the return clause that R-1266 asks.', CHECK),
  ('code:' + SRC + 'scala_src/useful/STypesUtil.scala#def rewriteApplicand(fn: Expr,', 'Where the checker names the declaration that a call calls.', CHECK),
  ('code:' + SRC + 'scala_src/typechecker/ExportChecker.scala#private def uncoveredDeclarations(checker: OverloadingChecker,', "The cover, the one helper that the call is to read with the check, and R-1266's site.", CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

C_BRIEFING = [
  ('ledger:1240', "The readers of a type's parents that ignore a conditional parent's where clause, which closes.", CHECK),
  ('ledger:1302', "An inherited declaration read without its conditional extension's bound by a provider's overloading check, run after R-1240's fix, which closes.", CHECK),
  ('ledger:1252', 'The inherited excludes clauses read at every instance, which closes.', CHECK),
  ('ledger:1259', 'A reference object below a value trait accepted, which closes.', CHECK),
  ('ledger:1260', 'An object that extends a generic trait at an abbreviated array type refused, which closes.', CHECK),
  ('P-151', 'Conditional extension, one of the three where forms built.', CHECK),
  ('P-180', 'A defect fixed as the work goes, and its workaround dropped.'),
  ('F-255', "The subtype relation and an override's reading hold conditional extension; the readers of the parents, of the inherited excludes clauses and of a provider's inherited declarations do not.", CHECK),
  ('F-268', "A generic trait's static argument in an extends clause, and R-1260."),
  (SPEC + 'basic/trait-parameters.tex#Where Clauses', 'A type extends the entry exactly where the constraints hold.', CHECK),
  (SPEC + 'basic/traits.tex#Value Traits', 'Every subtrait and every object below a value trait is a value type.', CHECK),
  (SPEC + 'basic/expressions/aggregate.tex#Array Expressions', 'The abbreviated array type and the trait it stands for.', CHECK),
  ("doc:explorations/compile-ladder/rung-checker-conditional-extension/REPORT.md#10. The other readers of a type's extends clause, and what each does with a conditional parent", 'Each reader, and what it does today.', CHECK),
  ('code:' + SRC + 'scala_src/types/TypeAnalyzer.scala#def ancestors(t: TraitType): Set[BaseType] =', "R-1240's reader."),
  ('code:' + SRC + 'scala_src/typechecker/OverloadingChecker.scala#private def checkProvider(kindAndName: String, tt: TraitType,', "R-1302's site, where a provider's inherited declarations meet its overloading check."),
  ('code:' + SRC + 'scala_src/typechecker/TypeHierarchyChecker.scala#def checkDeclComprises(decl: Id,', "The check of each extends entry, R-1252's, R-1259's and R-1260's."),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

E_BRIEFING = [
  ('ledger:1163', "A postfix operator after a subscripted element's power, which closes.", CHECK),
  ('ledger:1105', 'An array literal inside a tuple bound at a tuple type, which closes.', CHECK),
  ('ledger:1157', "An object whose opr parameter names its own operator method, which closes.", CHECK),
  ('ledger:1248', 'Two generic overloads whose where clauses differ sharing one instantiation, which closes.', CHECK),
  ('ledger:1256', "A call that breaks a function's where clause, which closes.", CHECK),
  ('ledger:1247', "An object's generic method outside its bound, an internal error, which closes.", CHECK),
  ('P-180', 'A defect fixed as the work goes, and its workaround dropped.'),
  ('P-151', "A function's own where clause, checked at a call.", CHECK),
  ('P-182', "The specification's text to state the note's rule, which the export check's cover builds.", CHECK),
  ('P-96', "The revision form of a change of the specification's text."),
  ('F-363', 'The math items after a primary, and R-1163.', CHECK),
  ('F-39', 'An opr static argument, and R-1157.'),
  ('F-253', "A generic method's static arguments inferred under walk, and R-1247."),
  (SPEC + 'basic/operators/juxtameaning.tex#Juxtaposition', 'Which items may follow an exponentiation.', CHECK),
  (SPEC + 'basic/components/source-code.tex#Export Statements', "The union sentence and the team's note beside it that the revision takes into the text.", CHECK),
  ('code:' + SRC + 'interpreter/evaluator/Evaluator.java#public FValue forMathPrimary(MathPrimary x) {', "R-1163's site."),
  ('code:' + SRC + 'interpreter/evaluator/values/Coercions.java#private static FValue coerceTuple(FTypeTuple target, FValue v) {', "R-1105's site."),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

# A key of the record's section 1 that this file holds in another form: {record's key: (this file's key, reason)}.
KEY_FIXES = {}

# The three runs of the record, each in the manifest's order (section 1's table).
RUNS = {'1': ('K', 'W', 'G', 'L'), '2': ('O', 'T', 'V', 'M'), '3': ('D', 'C', 'E')}
ORDER = RUNS['1'] + RUNS['2'] + RUNS['3']
_B = {'K': K_BRIEFING, 'W': W_BRIEFING, 'G': G_BRIEFING, 'L': L_BRIEFING, 'O': O_BRIEFING, 'T': T_BRIEFING,
      'V': V_BRIEFING, 'M': M_BRIEFING, 'D': D_BRIEFING, 'C': C_BRIEFING, 'E': E_BRIEFING}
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
    assert run is None or run in RUNS, 'usage: lists38.py [--run 1|2|3]'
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
