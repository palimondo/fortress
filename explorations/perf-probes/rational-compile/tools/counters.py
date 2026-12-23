#!/usr/bin/env python3
"""counters.py <tree> <out-src>: more counters in the checker's sources that instrument.py wrote to <out-src>.

They count, for each called name, its calls, the candidates offered, the attempts to resolve the call and
the applicability checks: "call NAME, ..." beside instrument.py's totals."""
import os, sys
tree, out = sys.argv[1], sys.argv[2]
F = 'typechecker/impls/Functionals.scala'
p = out + '/' + F
s = open(p, encoding='utf-8').read()
def sub(a, b, optional=False):
    global s
    if a not in s:
        if optional: print('counters.py: skipped, not in', F, ':', a[:70]); return
        sys.exit('counters.py: not in %s: %s' % (F, a))
    s = s.replace(a, b, 1)
P = '_root_.clg.Probe.add'
sub('trait Functionals { self: STypeChecker with Common =>\n', '''trait Functionals { self: STypeChecker with Common =>
  // what the resolution reads of an argument beside its type: a numeral, a constant that the fold wrote, another expression
  private def kindOf(e: Expr): String =
    if (NumeralConversion.isNumeral(e)) "numeral" + NumeralConversion.defaultName(e) else if (foldedConstant(e)) "folded" else e.getClass.getSimpleName
  private def calledName(app: Any): String = app match {
    case S_RewriteFnApp(_, f: FunctionalRef, _) => f.getOriginalName.asInstanceOf[IdOrOp].getText
    case o: OpExpr => o.getOp.getOriginalName.asInstanceOf[IdOrOp].getText
    case m: MethodInvocation => "." + m.getMethod.asInstanceOf[IdOrOp].getText
    case x => x.getClass.getSimpleName
  }
''')
sub('    // A candidate, with its declaration\'s arrow when it is compared on its\n',
    '    locally { val n = "call " + calledName(errorFactory.app) ; %s(n + ", resolutions", 1) ; %s(n + ", candidates", preCandidates.size) }\n' % (P, P) +
    '    // A candidate, with its declaration\'s arrow when it is compared on its\n')
sub('    def applicable(ctx: Option[Type], coerce: Boolean): Attempt = preCandidates.zipWithIndex.map { case (pc, i) =>\n',
    '    def applicable(ctx: Option[Type], coerce: Boolean): Attempt = { %s("call " + calledName(errorFactory.app) + (if (coerce) ", attempts by coercion" else ", attempts by subtyping"), 1) ; applicableAll(ctx, coerce) }\n' % P +
    '    def applicableAll(ctx: Option[Type], coerce: Boolean): Attempt = preCandidates.zipWithIndex.map { case (pc, i) =>\n')
sub('    // Check all the checkable args and make sure they all have types.\n    val args = partitionArgs(iargs).getOrElse(return None)\n',
    '    %s("call " + calledName(errorFactory.app) + ", applications typed", 1)\n' % P +
    '    // Check all the checkable args and make sure they all have types.\n    val args = partitionArgs(iargs).getOrElse(return None)\n')
# what each called name costs in itself, its arguments' own calls left out, and how many different questions it asks:
# the declarations offered, by their arrows and places, the arguments' types and the expected type
sub("""  def typedApplicationOfChecked(preCandidates: List[PreAppCandidate],
""", """  def typedApplicationOfChecked(preCandidates: List[PreAppCandidate], iargs: List[Expr], args: List[Either[Expr, FnExpr]],
      context: Option[Type], mOpName: Option[Op], fallBackWithoutContext: Boolean, retry: Boolean)
      (implicit errorFactory: ApplicationErrorFactory): Option[(List[AppCandidate], Type)] = {
    val n = calledName(errorFactory.app)
    val question = (args.map(_.left.toOption.map(getType(_))), context, retry, preCandidates.map(pc => (pc.arrow, pc.overloading.map(o => String.valueOf(NU.getSpan(o.getUnambiguousName))), pc.fnl.map(f => String.valueOf(f.getSpan)))))
    _root_.clg.Probe.ask("application " + n, question)
    val answer = _root_.clg.Probe.tagged[Option[(List[AppCandidate], Type)]](n, () => typedApplicationOfChecked0(preCandidates, iargs, args, context, mOpName, fallBackWithoutContext, retry))
    // whether a question asked again got the same answer: the declaration, its static arguments, the arguments' types and the call's type
    _root_.clg.Probe.answer("application", (n, question, args.map(_.left.toOption.map(kindOf))),
      answer.map { case (cs, t) => (cs.headOption.map(c => (c.overloading.map(o => String.valueOf(NU.getSpan(o.getUnambiguousName))), c.sargs, c.args.map(getType(_)))), t) })
    answer
  }
  def typedApplicationOfChecked0(preCandidates: List[PreAppCandidate],
""")
open(p, 'w', encoding='utf-8').write(s)
