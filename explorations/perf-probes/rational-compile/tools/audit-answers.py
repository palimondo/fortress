#!/usr/bin/env python3
"""audit-answers.py <TypeAnalyzer.scala> <out file>: an instrumented copy in which each answer that TypeAnalyzer.kept
gives again is also computed again and compared, by the question's name; inside such a second computation the kept
answers are taken as they are. The choices of calls, whose question is a QuestionShape, are audit-kept.py's. At exit it
prints '@@ANSWERS' lines, and '@@UNLIKE' for each difference. For a scratch class folder, never for the tree."""
import sys
s = open(sys.argv[1]).read()
def put(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old)
    s = s.replace(old, new)
put('case Some((v, contextual)) => if (contextual) traits.readContext(); v.asInstanceOf[A]\n',
    'case Some((v, contextual)) => if (contextual) traits.readContext(); AnswersAudit.again(question, v, compute); v.asInstanceOf[A]\n')
put('        case shared => shared.asInstanceOf[A]\n', '        case shared => AnswersAudit.again(question, shared, compute); shared.asInstanceOf[A]\n')
put('          val result = compute\n          if (openedSizeCount == opened && keeps(result)) {\n',
    '          val result = compute\n          AnswersAudit.count(question, if (openedSizeCount == opened && keeps(result)) "kept" else "not kept")\n          if (openedSizeCount == opened && keeps(result)) {\n')
s += '''
object AnswersAudit {
  private val counts = new _root_.java.util.TreeMap[String, Integer]()
  private var inside = false
  Runtime.getRuntime.addShutdownHook(new Thread(() => counts.forEach((k, n) => System.err.println("@@ANSWERS\\t" + n + "\\t" + k))))
  private def name(q: AnyRef) = q match { case p: Product if p.productArity > 0 && p.productElement(0).isInstanceOf[String] => p.productElement(0).toString; case _ => q.getClass.getSimpleName }
  private def add(s: String): scala.Unit = counts.merge(s, 1, (a: Integer, b: Integer) => a + b)
  def count(q: AnyRef, how: String): scala.Unit = add(name(q) + ": " + how)
  def again[A](q: AnyRef, was: A, compute: => A): scala.Unit =
    if (inside) add("(inside a second computation)")
    else if (name(q) != "QuestionShape") {
      inside = true
      val now = try { compute } finally { inside = false }
      // of a reference, its reader takes the overloadings, their types and its own type (withOverloadingsOf)
      def shown(x: Any) = x match {
        case f: FunctionalRef => (f.getNewOverloadings.toArray.toList.map { case o: Overloading => (o.getUnambiguousName, o.getType, o.getSchema) }, f.getOverloadingType, f.getOverloadingSchema, f.getInfo.getExprType).toString
        case _ => x.toString
      }
      val same = shown(now) == shown(was) && (now == was || now.isInstanceOf[FunctionalRef])
      count(q, if (same) "given again, the same" else "given again, ANOTHER")
      if (!same) System.err.println("@@UNLIKE\\t" + q + "\\n  kept " + was + "\\n  now  " + now)
    }
}
'''
open(sys.argv[2], 'w').write(s)
