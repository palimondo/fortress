#!/usr/bin/env python3
"""audit.py <patched tree> <out-src> - copies of the patched sources in which every answer that a
patch takes a shorter way to is computed again the old way, and the two are compared. Probe counts
the comparisons and the differences of each kind and prints them when the JVM ends."""
import os, subprocess, sys
tree, out = sys.argv[1], sys.argv[2]
R = 'ProjectFortress/src/com/sun/fortress/scala_src/'
src = {}
for f in subprocess.run(['git', '-C', tree, 'diff', '--name-only', 'HEAD', '--', R], capture_output=True, text=True, check=True).stdout.split():
    src[f[len(R):]] = open(tree + '/' + f, encoding='utf-8').read()
def sub(f, a, b):
    assert src[f].count(a) == 1, (f, src[f].count(a), a)
    src[f] = src[f].replace(a, b)
P = '_root_.clg.Probe'

# the answers memo: each reused answer computed again with the memo off, its context reads beside it
A = 'types/TypeAnalyzer.scala'
sub(A, '    if (!cacheAnswers) compute\n', '    if (!cacheAnswers || %s.raw) compute\n' % P)
again = '''{ val r = traits.contextReads ; val again = %s.again(() => compute) ; %s.audit("answered " + judgement, v0 == again)
              if (!marked && traits.contextReads != r) %s.audit("answered " + judgement + ": context read unmarked", false)
              traits.contextReads = r }''' % (P, P, P)
sub(A, '        case Some((v, contextual)) => if (contextual) traits.readContext(); v\n        case None => traits.sharedAnswer',
       '        case Some((v, contextual)) => { val v0 = v ; val marked = contextual ; ' + again + ' } ; if (contextual) traits.readContext(); v\n        case None => traits.sharedAnswer')
sub(A, '          case shared => shared.booleanValue\n        }\n      }\n    }\n\n  /*',
       '          case shared => { val v0 = shared.booleanValue ; val marked = false ; ' + again + ' } ; shared.booleanValue\n        }\n      }\n    }\n\n  /*')

# a type's coercions
sub('typechecker/TraitTable.scala', '''        val raced = coercionArrows.putIfAbsent(name, result)
        if (raced == null) result else raced
      case v => v
''', '''        val raced = coercionArrows.putIfAbsent(name, result)
        if (raced == null) result else raced
      case v => %s.audit("coercions of a type", v == compute) ; v
''' % P)

# subtyping of domains and the Return Type Rule without static parameters
S = 'types/TypeSchemaAnalyzer.scala'
sub(S, 'getWhere(s).isEmpty && getWhere(t).isEmpty) ta.lteq(s, t)\n',
       'getWhere(s).isEmpty && getWhere(t).isEmpty) { val v = ta.lteq(s, t) ; val r = ta.traits.contextReads ; %s.audit("plain domains", v == subtypeEDGeneric(s, t)) ; ta.traits.contextReads = r ; v }\n' % P)
O = 'overloading/OverloadingOracle.scala'
sub(O, 'getStaticParams(y).isEmpty && !lteq(x, y)) true\n', 'getStaticParams(y).isEmpty && !lteq(x, y)) { %s.audit("return type rule of plain declarations", returnTypeRuleHolds(x, y)) ; true }\n' % P)

# the duplicates of a reference's type
sub(S, '  def removeDuplicates(ts: List[Type]): List[Type] = ts match {\n', '''  private def removeDuplicatesOld(ts: List[Type]): List[Type] = ts match {
    case Nil => Nil
    case t :: rest => t :: removeDuplicatesOld(rest.filterNot(s => syntacticEq(t, s)))
  }
  def removeDuplicates(ts: List[Type]): List[Type] = {
    val v = removeDuplicatesNew(ts) ; val w = removeDuplicatesOld(ts)
    %s.audit("duplicates of a list of types", v.size == w.size && v.zip(w).forall { case (a, b) => a eq b }) ; v }
  private def removeDuplicatesNew(ts: List[Type]): List[Type] = ts match {
''' % P)
sub(S, '    if (getStaticParams(t).exists(_.isLifted)) return false\n', '    val lifted = getStaticParams(t).exists(_.isLifted)\n    def answer(b: Boolean) = { if (lifted) %s.audit("a type with a lifted parameter", !b) ; b }\n    answer(syntacticEqGenericOld(s, t))\n  }\n  private def syntacticEqGenericOld(s: Type, t: Type): Boolean = {\n' % P)

# the early refusal of an inference with nothing to infer
U = 'useful/STypesUtil.scala'
sub(U, 'checkSubtype(argType, fnType.getDomain) == False) return None\n', 'checkSubtype(argType, fnType.getDomain) == False) { %s.audit("nothing to infer", inferStaticParamsOld(fnType, argType, context).isEmpty) ; return None }\n    inferStaticParamsOld(fnType, argType, context)\n  }\n  private def inferStaticParamsOld(fnType: ArrowType, argType: Type, context: Option[Type])(implicit analyzer: TypeAnalyzer): Option[(ArrowType, List[StaticArg])] = {\n' % P)
sub(U, 'if (sparams.isEmpty && getStaticParams(typ).isEmpty) return typ\n', 'if (sparams.isEmpty && getStaticParams(typ).isEmpty) { %s.audit("no parameters to insert", typ == insertStaticParamsOld(typ, sparams)) ; return typ }\n    insertStaticParamsOld(typ, sparams)\n  }\n  private def insertStaticParamsOld(typ: Type, sparams: List[StaticParam]): Type = {\n' % P)
for f, s in src.items():
    p = out + '/' + f ; os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w', encoding='utf-8').write(s)
