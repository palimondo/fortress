#!/usr/bin/env python3
"""audit-kept.py <Functionals.scala> <out file>: an instrumented copy in which each kept choice that is given again is
also made again and compared: its declarations, arrows, static arguments and call type as printed, and the chosen
declaration's arguments with the place of every node. At exit it prints '@@KEPT', the counts by outcome, and
'@@DIFFERS' for each difference. For a scratch class folder ahead of the build, never for the tree."""
import sys
s = open(sys.argv[1]).read()
def put(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old)
    s = s.replace(old, new)
put('      case None => made._1\n', '''      case None =>
        KeptAudit.count("no shape: " + question.args.map {
          case Left(e) => if (shapeOf(e).isEmpty) e.getClass.getSimpleName else "."
          case _ => "unchecked function" }.distinct.sorted.mkString(" "))
        made._1
''')
put('          if (ofShape) KeptChoice.of(question, choice) else NotKept\n', '''          val k = if (ofShape) KeptChoice.of(question, choice) else NotKept
          KeptAudit.count(if (!ofShape) "made: not of its shape" else if (k eq NotKept) "made: " + KeptAudit.why(question, choice)
                          else "made: may be kept, " + choice.getClass.getSimpleName)
          if (System.getenv("KEPT_SHAPES") != null) System.err.println("@@SHAPE\\t" + shape.declarations.size + " " +
            shape.declarations.head.name.map(_.getText) + "\\t" + shape.args + "\\t" + shape.expected + "\\t" + System.identityHashCode(analyzer))
          k
''')
put('        first.getOrElse(given.at(question, getStaticArgsFromApp(errorFactory.app).getOrElse(Nil)))\n',
    '''        first.getOrElse {
          val again = given.at(question, getStaticArgsFromApp(errorFactory.app).getOrElse(Nil))
          KeptAudit.compare(errorFactory.app, again, made._1)
          again
        }
''')
s += '''
object KeptAudit {
  private val counts = new _root_.java.util.TreeMap[String, Integer]()
  Runtime.getRuntime.addShutdownHook(new Thread(() => counts.forEach((k, n) => System.err.println("@@KEPT\\t" + n + "\\t" + k))))
  def count(s: String): scala.Unit = counts.merge(s, 1, (a: Integer, b: Integer) => a + b)
  def why(q: CallQuestion, c: Choice): String = c match {
    case Chosen(best :: _, _) => "not kept, " + (if (best.args.size != q.args.size) "another number of arguments" else
      best.args.zip(q.args).collect { case (a, Left(e)) if !(a eq e) && (a match { case c: TraitCoercionInvocation => !(c.getArg eq e); case _ => true }) =>
        e.getClass.getSimpleName + " to " + a.getClass.getSimpleName }.distinct.mkString(", "))
    case _ => "not kept, " + c.getClass.getSimpleName
  }
  private def dump(x: Any): String = x match {
    case t: AbstractNode => val b = new _root_.java.lang.StringBuilder; new com.sun.fortress.nodes_util.Printer(false, false, true).dump(t, b); b.toString
    case l: List[_] => l.map(dump).mkString("[", ";", "]")
    case Some(y) => "Some " + dump(y)
    case _ => String.valueOf(x)
  }
  private def plain(s: String) = s.replaceAll("@(~|\\"[^\\"]*\\"|[0-9:,.#-])*", "").replaceAll("\\\\s+", "")
  private def shown(c: Choice): (String, String) = c match {
    case Chosen(cs, t) =>
      (plain(cs.map(a => dump(a.arrow) + dump(a.sargs) + a.overloading.map(o => dump(o.getUnambiguousName)) + a.fnl.map(_.getSpan)).mkString("|") + dump(t)),
       dump(cs.head.args))
    case NoneApplies(rs) => (rs.map(r => r.getClass.getName + r.toString).mkString("|"), "")
    case Unfixed(rs) => (rs.map(r => r.getClass.getName + r.toString).mkString("|"), "")
    case Tied(ds, a, b) => (ds.map(_.toString).mkString("|") + a + b, "")
  }
  def compare(app: Expr, again: Choice, made: Choice): scala.Unit = {
    val (x, y) = (shown(again), shown(made))
    val how = if (x == y) "given again: the same" else if (x._1 != y._1) "given again: ANOTHER CHOICE" else
      if (plain(x._2) == plain(y._2)) "given again: the same, another place within an argument" else "given again: ANOTHER ARGUMENT"
    count(how)
    if (x != y) System.err.println("@@DIFFERS\\t" + how + "\\t" + (if (app == null) "" else NU.getSpan(app)) + "\\n  kept " + x + "\\n  made " + y)
  }
}
'''
open(sys.argv[2], 'w').write(s)
