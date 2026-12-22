#!/usr/bin/env python3
"""instrument.py <tree> <out-src> - copies of the checker's sources of <tree> with Probe's counters in them.

Each edit renames a method to <name>0 and puts a wrapper of the old name before it, or puts one
counting statement at a line that must exist. An edit whose text is not in the source stops the
script, unless it is marked optional (a patch may have removed the place)."""
import os, sys
tree, out = sys.argv[1], sys.argv[2]
B = tree + '/ProjectFortress/src/com/sun/fortress/scala_src/'
src = {}
def get(f):
    if f not in src: src[f] = open(B + f, encoding='utf-8').read()
    return src[f]
def sub(f, a, b, optional=False):
    s = get(f)
    if a not in s:
        if optional: print('skipped, not in', f, ':', a[:70]); return
        sys.exit('not in %s: %s' % (f, a))
    src[f] = s.replace(a, b, 1)
def wrap(f, name, header, params, args, result, cause, before='', optional=False):
    """header: the source's text from 'def name' to its first '(' (with its modifiers); params: the
    parameter lists as the wrapper writes them; args: the call's argument lists."""
    s = get(f)
    if header not in s:
        if optional: print('skipped, not in', f, ':', header[:70]); return
        sys.exit('not in %s: %s' % (f, header))
    w = '  def %s%s: %s = { %s ; _root_.clg.Probe.in[%s]("%s", () => %s0%s) }\n' % (name, params, result, before or '()', result, cause, name, args)
    src[f] = s.replace(header, w + header.replace('def ' + name, 'def ' + name + '0').replace('private ', '').replace('protected ', '').replace('override ', ''), 1)

# every node that the generated walker takes
sub('nodes/FortressAst.scala', '   def walk(node:Any):Any = walkCases0(node)', '   def walk(node:Any):Any = { _root_.clg.Probe.nodes += 1 ; walkCases0(node) }')

# the component's calls
F = 'typechecker/impls/Functionals.scala'
sub('useful/SExprUtil.scala', '  def addOverloadings(fnRef: FunctionalRef,', '''  def addOverloadings(fnRef: FunctionalRef, overs: List[Overloading], skipOverloads : Boolean)
                     (implicit ta: TypeAnalyzer): FunctionalRef = {
    _root_.clg.Probe.add("addOverloadings calls" + (if (skipOverloads) ", result thrown away" else ""), 1)
    _root_.clg.Probe.add("addOverloadings declarations", overs.size)
    if (overs.size >= 10) _root_.clg.Probe.add("addOverloadings of " + fnRef.getOriginalName.asInstanceOf[IdOrOp].getText + " with " + overs.size + " declarations", 1)
    _root_.clg.Probe.in[FunctionalRef]("C1 type of a reference (removeDuplicates)", () => addOverloadings0(fnRef, overs, skipOverloads)) }
  def addOverloadings0(fnRef: FunctionalRef,''')
sub('types/TypeSchemaAnalyzer.scala', '  def syntacticEq(s: Type, t: Type): Boolean =\n', '  def syntacticEq(s: Type, t: Type): Boolean = { _root_.clg.Probe.add("syntacticEq pairs", 1) ; syntacticEq0(s, t) }\n  def syntacticEq0(s: Type, t: Type): Boolean =\n')
sub('types/TypeSchemaAnalyzer.scala', '  protected def syntacticEqGeneric(s: Type, t: Type): Boolean = {\n', '  protected def syntacticEqGeneric(s: Type, t: Type): Boolean = {\n    _root_.clg.Probe.add("syntacticEq pairs, generic", 1)\n')
sub(F, '    def applicable(ctx: Option[Type], coerce: Boolean): Attempt = preCandidates', '    _root_.clg.Probe.add("calls", 1) ; _root_.clg.Probe.add("calls declarations", preCandidates.size)\n    def applicable(ctx: Option[Type], coerce: Boolean): Attempt = preCandidates')
wrap(F, 'checkApplicable', '  def checkApplicable(preCandidate: PreAppCandidate,',
     '''(preCandidate: PreAppCandidate, context: Option[Type], args: List[Either[Expr, FnExpr]], mOpName: Option[Op],
                      coerce: Boolean = false, promote: Option[List[StaticArg]] = None)(implicit errorFactory: ApplicationErrorFactory)''',
     '(preCandidate, context, args, mOpName, coerce, promote)', 'Either[AppCandidate, OverloadingError]', 'C4 applicability (checkApplicable)')
wrap('useful/STypesUtil.scala', 'moreSpecificCandidate', '  def moreSpecificCandidate(candidate1: AppCandidate,',
     '''(candidate1: AppCandidate, candidate2: AppCandidate, declared1: Option[ArrowType] = None, declared2: Option[ArrowType] = None,
    promoted1: Boolean = false, promoted2: Boolean = false)(implicit coercions: CoercionOracle)''',
     '(candidate1, candidate2, declared1, declared2, promoted1, promoted2)', 'Boolean', 'C2 ranking (moreSpecificCandidate)')
# how often each source expression is checked: by its place and its node class
sub('typechecker/impls/Dispatch.scala', '  def checkExpr(expr: Expr, expected: Option[Type]): Expr = expr match {\n', '''  def checkExpr(expr: Expr, expected: Option[Type]): Expr = {
    _root_.clg.Probe.checked(expr.getClass.getSimpleName, String.valueOf(com.sun.fortress.nodes_util.NodeUtil.getSpan(expr)), expr.getInfo.getExprType.isSome)
    checkExpr0(expr, expected) }
  def checkExpr0(expr: Expr, expected: Option[Type]): Expr = expr match {
''')
O = 'typechecker/CoercionOracle.scala'
wrap(O, 'getCoercionsTo', '  def getCoercionsTo(uu: Type)', '(uu: Type)', '(uu)', 'Set[LiftedCoercion]', 'C3 coercions of a type (getCoercionsTo)', '_root_.clg.Probe.ask("getCoercionsTo", uu)')
sub(O, '    def instantiateArrow(c: Coercion): Option[LiftedCoercion] = {\n', '    def instantiateArrow(c: Coercion): Option[LiftedCoercion] = {\n      _root_.clg.Probe.add("coercion arrows made", 1)\n', True)
wrap(O, 'buildCoercion', '  def buildCoercion(e: Expr, u: Type)', '(e: Expr, u: Type)', '(e, u)', 'Option[Expr]', 'C3b coercion of an argument (buildCoercion)', '_root_.clg.Probe.add("buildCoercion", 1)')
sub(O, '    val coercionsAndArgs = allLiftedCoercions flatMap { liftedCoercion =>', '    _root_.clg.Probe.add("coercions tried", allLiftedCoercions.size)\n    val coercionsAndArgs = allLiftedCoercions flatMap { liftedCoercion =>')
sub(O, '    if (coercionsAndArgs.isEmpty) return None\n', '    if (maybeArg.isDefined) _root_.clg.Probe.add("coercion of an argument, " + (if (coercionsAndArgs.isEmpty) "none" else "built"), 1)\n    if (coercionsAndArgs.isEmpty) return None\n')
wrap(O, 'getCoercionTargetsFrom', '  def getCoercionTargetsFrom(t: Type)', '(t: Type)', '(t)', 'List[TraitType]', 'C3c targets of a type (getCoercionTargetsFrom)', '_root_.clg.Probe.ask("getCoercionTargetsFrom", t)')

# the overloading check
C = 'typechecker/OverloadingChecker.scala'
T = '(ArrowType,Option[Int],Option[JavaFunctional])'
wrap(C, 'returnTypeCheck', '    private def returnTypeCheck(name: IdOrOpOrAnonymousName,', '(name: IdOrOpOrAnonymousName, first: %s, second: %s, oa: OverloadingOracle)' % (T, T),
     '(name, first, second, oa)', 'scala.Unit', 'O1 return types of a pair, " + (if (first._1.getInfo.getStaticParams.isEmpty) "plain" else "generic") + " below " + (if (second._1.getInfo.getStaticParams.isEmpty) "plain" else "generic") + "',
     '_root_.clg.Probe.ask("returnTypeCheck", (first._1, second._1, typeAnalyzer.env.toString)) ; _root_.clg.Probe.ask("returnTypeCheck, by the pair alone" + (if (first._1.getInfo.getStaticParams.isEmpty && second._1.getInfo.getStaticParams.isEmpty) ", plain" else ", generic"), (first._1, second._1))')
wrap(C, 'validOverloadingInner', '    private def validOverloadingInner(first: (ArrowType,Option[Int],Option[JavaFunctional]),',
     '(first: %s, second: %s, signatures: List[%s], isMethod: Boolean, oa: OverloadingOracle, debug: Boolean)' % (T, T, T),
     '(first, second, signatures, isMethod, oa, debug)', 'Boolean', 'O2 overloading rules of a pair (validOverloading)', '_root_.clg.Probe.add("validOverloading", 1)')
wrap(C, 'checkOverridingReturnType', '    private def checkOverridingReturnType(name: IdOrOpOrAnonymousName,',
     '''(name: IdOrOpOrAnonymousName, o: (JavaFunctional, StaticTypeReplacer, TraitType), p: (JavaFunctional, StaticTypeReplacer, TraitType),
                                          equal: Boolean, oracle: OverloadingOracle)''', '(name, o, p, equal, oracle)', 'scala.Unit', 'O4 return types beside an overridden one',
     '_root_.clg.Probe.add("overriding pairs", 1)')
sub(C, '                case _ => var signatures = List[(ArrowType,Option[Int],Option[JavaFunctional])]()\n',
    '''                case _ => var signatures = List[(ArrowType,Option[Int],Option[JavaFunctional])]()
                          locally { val n = triples.size ; val k = if (isMethod) "sets of a type" else "sets of a unit"
                            _root_.clg.Probe.add(k, 1) ; _root_.clg.Probe.add(k + ", declarations", n) ; _root_.clg.Probe.add(k + ", pairs", n * (n - 1) / 2)
                            if (!isMethod && n >= 20) _root_.clg.Probe.add("unit set " + name.asInstanceOf[IdOrOp].getText + ", declarations", n) }
''')
wrap(C, 'checkOverloading', '    private def checkOverloading(containingKindAndName: String,',
     '(containingKindAndName: String, name: IdOrOpOrAnonymousName, triples: List[%s], isMethod: Boolean, oracle: OverloadingOracle)' % T,
     '(containingKindAndName, name, triples, isMethod, oracle)', 'scala.Unit', 'O3 duplicates of a set (equiv of each pair)')
wrap(C, 'checkDuplicatesBesideLibrary', '    private def checkDuplicatesBesideLibrary(name: IdOrOpOrAnonymousName,',
     '(name: IdOrOpOrAnonymousName, own: List[%s])' % T, '(name, own)', 'scala.Unit', 'O5 duplicates beside the implicit library')
wrap(C, 'checkFancyRule', '    private def checkFancyRule(name: IdOrOpOrAnonymousName,',
     '(name: IdOrOpOrAnonymousName, dFunctions: List[%s], fMethods: List[%s], oracle: OverloadingOracle)' % (T, T), '(name, dFunctions, fMethods, oracle)', 'scala.Unit', 'O6 functions beside functional methods')
sub(C, 'val (methodsR, overridden) = providedAndOverridden(tt, methods, typeAnalyzer, paramsWithoutSelf, self)',
    'val (methodsR, overridden) = _root_.clg.Probe.in[(Relation[IdOrOpOrAnonymousName, (JavaFunctional, StaticTypeReplacer, TraitType)], List[(IdOrOpOrAnonymousName, (JavaFunctional, StaticTypeReplacer, TraitType), (JavaFunctional, StaticTypeReplacer, TraitType), Boolean)])]("O7 methods a type provides (providedAndOverridden)", () => providedAndOverridden(tt, methods, typeAnalyzer, paramsWithoutSelf, self))')
sub('types/TypeAnalyzer.scala', '            val result = compute\n            if (openedSizeCount == opened) {\n              if (traits.contextReads != before) answersMemo', '            val result = compute\n            _root_.clg.Probe.add("answered, computed: " + judgement, 1)\n            if (openedSizeCount == opened) {\n              if (traits.contextReads != before) answersMemo', True)
sub('types/TypeAnalyzer.scala', '      val question = (judgement, x, y)\n', '      val question = (judgement, x, y) ; _root_.clg.Probe.add("answered, asked: " + judgement, 1)\n', True)
sub('overloading/OverloadingOracle.scala', '  def equiv(fa: ArrowType, ga: ArrowType): Boolean =', '  def equiv(fa: ArrowType, ga: ArrowType): Boolean = { _root_.clg.Probe.add("oracle.equiv", 1) ; equiv0(fa, ga) }\n  private def equiv0(fa: ArrowType, ga: ArrowType): Boolean =')
sub('overloading/OverloadingOracle.scala', '  def lteq(fa: ArrowType, ga: ArrowType): Boolean = {\n', '  def lteq(fa: ArrowType, ga: ArrowType): Boolean = {\n    _root_.clg.Probe.add("oracle.lteq", 1)\n')

# the questions beneath
A = 'types/TypeAnalyzer.scala'
sub(A, '  protected def pSubInner(x: Type, y: Type)(implicit negate: Boolean, history: Set[hType]): CFormula = (x, y) match {', '  protected def pSubInner(x: Type, y: Type)(implicit negate: Boolean, history: Set[hType]): CFormula = { _root_.clg.Probe.add("subtype questions computed", 1) ; pSubInner0(x, y) }\n  protected def pSubInner0(x: Type, y: Type)(implicit negate: Boolean, history: Set[hType]): CFormula = (x, y) match {')
sub(A, '  protected def pExcInner(x: Type, y: Type)(implicit negate: Boolean, history: Set[hType]): CFormula = (removeSelf(x), removeSelf(y)) match {', '  protected def pExcInner(x: Type, y: Type)(implicit negate: Boolean, history: Set[hType]): CFormula = { _root_.clg.Probe.add("exclusion questions computed", 1) ; pExcInner0(x, y) }\n  protected def pExcInner0(x: Type, y: Type)(implicit negate: Boolean, history: Set[hType]): CFormula = (removeSelf(x), removeSelf(y)) match {')

# the sources that the tree changes beside its commit, as they are: a patch under study
import subprocess
R = B[len(tree) + 1:]
for f in subprocess.run(['git', '-C', tree, 'diff', '--name-only', 'HEAD', '--', R], capture_output=True, text=True, check=True).stdout.split():
    if f.endswith('.scala'): get(f[len(R):])

for f, s in src.items():
    p = out + '/' + f ; os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w', encoding='utf-8').write(s)
