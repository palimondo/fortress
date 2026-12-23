package com.sun.fortress.scala_src.typechecker

import _root_.junit.framework._
import _root_.junit.framework.Assert._
import com.sun.fortress.compiler.index._
import com.sun.fortress.exceptions.ApplicationErrorFactory
import com.sun.fortress.nodes._
import com.sun.fortress.nodes_util.{ExprFactory => EF}
import com.sun.fortress.nodes_util.{NodeFactory => NF}
import com.sun.fortress.nodes_util.{NodeUtil => NU}
import com.sun.fortress.scala_src.nodes._
import com.sun.fortress.scala_src.typechecker.staticenv.KindEnv
import com.sun.fortress.scala_src.typechecker.staticenv.STypeEnv
import com.sun.fortress.scala_src.types.TypeAnalyzer
import com.sun.fortress.scala_src.useful.ErrorLog
import com.sun.fortress.scala_src.useful.Options._
import com.sun.fortress.scala_src.useful.STypesUtil._
import com.sun.fortress.scala_src.useful.TypeParser

/* A question that a call asks again is not chosen again, and its answer never leaves the component,
 * nor the scope that it read. */
class KeptChoiceJUTest extends TestCase {

  def typ(str: String) = TypeParser.parse(TypeParser.typ, str).get
  def arrow(str: String) = TypeParser.parse(TypeParser.arrowTypeSchema, str).get
  def nTyp(str: String) = TypeParser.parse(TypeParser.namedType, str).get

  /* An analyzer that counts the choices that it makes, of the calls' questions. */
  class Counting(traits: TraitTable, env: KindEnv) extends TypeAnalyzer(traits, env) {
    var made = 0
    override def kept[A <: AnyRef](question: AnyRef, keeps: A => Boolean)(compute: => A): A =
      super.kept(question, keeps) { if (question.isInstanceOf[QuestionShape]) made += 1; compute }
  }

  /* The check of one component that declares the traits, open at the scope of the static parameters. */
  class Check(traits: String) {
    val component = TypeParser.makeComponentIndex("KeptChoiceTest",
                      TypeParser.parse(TypeParser.repsep(TypeParser.traitIndex | TypeParser.objectIndex, ","), traits).get)
    val table = new TraitTable(component, TypeParser.GLOBAL_ENV)
    val log = new ErrorLog
    private val top = TypeAnalyzer.make(table)
    def scope(params: StaticParam*): Scope = new Scope(this, new Counting(table, top.extend(params.toList, None).env))
  }

  class Scope(check: Check, val analyzer: Counting) {
    def made = analyzer.made

    /* The call g(x), where x is a variable of the type, at the line of the file. */
    def g(declarations: List[PreAppCandidate], argument: String, line: Int): Option[(List[AppCandidate], Type)] = {
      val x = NF.makeId(at(line), "x" + line)
      val checker = STypeCheckerFactory.make(check.component, check.table, STypeEnv.EMPTY, check.log)(
                      analyzer, new CyclicReferenceChecker(new ErrorLog)).
                    extend(List((x, typ(argument)))).asInstanceOf[STypeCheckerImpl]
      val arg = EF.makeVarRef(at(line), x)
      val fn = EF.makeFnRef(NF.makeId(at(line), "g"))
      val app = S_RewriteFnApp(SExprInfo(at(line), false, None), fn, arg)
      checker.typedApplication(declarations, List(arg), None, None, false)(new ApplicationErrorFactory(app, None, true))
    }
  }

  def at(line: Int) = NF.makeSpan("KeptChoiceTest.fss", line, 1, 9)

  /* The declaration g with the arrow, at the line. */
  def declared(str: String, line: Int): PreAppCandidate = {
    val a = arrow(str)
    PreAppCandidate(a, Some(NF.makeOverloading(NF.makeSpanInfo(at(line)), NF.makeId(at(line), "g at " + line),
                                               NF.makeId(at(line), "g"), toJavaOption(Some(a)), toJavaOption(Some(a)))), None)
  }

  def tBoundedBy(bound: String): StaticParam = {
    val t = nTyp("T")
    SStaticParam(t.getInfo, 0, t.getName, List(nTyp(bound).asInstanceOf[BaseType]), Nil, None, false, SKindType(), false)
  }

  /* The line of the declaration that the call runs. */
  def line(chosen: Option[(List[AppCandidate], Type)]): Int =
    NU.getSpan(chosen.get._1.head.overloading.get.getUnambiguousName).getBegin.getLine

  def testQuestionAskedAgainIsNotChosenAgain() = {
    val s = new Check("trait Aa, trait Bb extends {Aa}").scope()
    val g = List(declared("Aa -> Aa", 1), declared("Bb -> Bb", 2), declared("[T extends {Aa}] T -> T", 3))
    val first = s.g(g, "Bb", 11)
    assertEquals("g of a Bb runs the declaration for Bb", 2, line(first))
    assertEquals("the first question is chosen", 1, s.made)
    val second = s.g(g, "Bb", 12)
    assertEquals("the second call runs the same", 2, line(second))
    assertEquals("the second question is not chosen", 1, s.made)
    assertEquals("the call has the first's type", first.get._2, second.get._2)
    assertEquals("the second call keeps its own argument", 12, NU.getSpan(second.get._1.head.args.head).getBegin.getLine)
    assertEquals("an Aa is another question", 1, line(s.g(g, "Aa", 13)))
    assertEquals("and is chosen", 2, s.made)
  }

  def testDeclarationsAreToldApartByTheirPlaces() = {
    val s = new Check("trait Aa").scope()
    assertEquals(1, line(s.g(List(declared("Aa -> Aa", 1)), "Aa", 11)))
    assertEquals("a declaration with the same arrow at another place", 2, line(s.g(List(declared("Aa -> Aa", 2)), "Aa", 12)))
    assertEquals(2, s.made)
  }

  def testDeclarationsInAnotherOrderGiveTheSameOne() = {
    // A kept answer names a declaration by its position, so it holds for the declarations in this order alone.
    val s = new Check("trait Aa, trait Bb extends {Aa}").scope()
    val g = List(declared("Aa -> Aa", 1), declared("Bb -> Bb", 2), declared("ANY -> ANY", 3))
    for (_ <- 1 to 2; order <- g.permutations) {
      val lines = order.map(d => NU.getSpan(d.overloading.get.getUnambiguousName).getBegin.getLine)
      assertEquals("g of a Bb, its declarations in the order " + lines, 2, line(s.g(order, "Bb", 11)))
    }
  }

  def testComponentsInOneJVMAnswerForThemselves() = {
    // The two declare traits of the same names, and offer g at the same places; one is checked in the midst of the other.
    val g = List(declared("Aa -> Aa", 1), declared("ANY -> ANY", 2))
    val one = new Check("trait Aa, trait Bb extends {Aa}").scope()
    assertEquals("Bb is an Aa in the first", 1, line(one.g(g, "Bb", 11)))
    val other = new Check("trait Aa, trait Bb").scope()
    assertEquals("Bb is no Aa in the second", 2, line(other.g(g, "Bb", 11)))
    assertEquals("the first goes on", 1, line(one.g(g, "Bb", 12)))
    assertEquals("the second goes on", 2, line(other.g(g, "Bb", 12)))
    assertEquals("each chose once", List(1, 1), List(one.made, other.made))
  }

  def testAnswerThatReadTheScopeStaysInIt() = {
    val g = List(declared("Aa -> Aa", 1), declared("ANY -> ANY", 2))
    for (order <- List(List("Aa", "Cc"), List("Cc", "Aa"))) {
      val check = new Check("trait Aa, trait Cc")
      val scopes = order.map(b => (b, check.scope(tBoundedBy(b))))
      for ((b, s) <- scopes ++ scopes)
        assertEquals("T extends " + b, if (b == "Aa") 1 else 2, line(s.g(g, "T", 11)))
      assertEquals("each scope chose once", List(1, 1), scopes.map(_._2.made))
    }
  }

  def testAnswerThatReadNoScopeIsSharedByTheScopes() = {
    val check = new Check("trait Aa, trait Bb extends {Aa}")
    val g = List(declared("Aa -> Aa", 1), declared("ANY -> ANY", 2))
    val (one, other) = (check.scope(tBoundedBy("Aa")), check.scope(tBoundedBy("Bb")))
    assertEquals(1, line(one.g(g, "Bb", 11)))
    assertEquals(1, line(other.g(g, "Bb", 12)))
    assertEquals("the second scope has the first's answer", List(1, 0), List(one.made, other.made))
  }

  def testRefusalIsReportedAtEachCall() = {
    val check = new Check("trait Aa, trait Cc")
    val s = check.scope()
    val g = List(declared("Aa -> Aa", 1))
    assertEquals(None, s.g(g, "Cc", 11))
    assertEquals(None, s.g(g, "Cc", 12))
    assertEquals("the second question is not chosen", 1, s.made)
    val errors = check.log.errors.reverse.map(_.toString)
    assertEquals("each call is refused", 2, errors.size)
    assertTrue(errors(0), errors(0).contains("KeptChoiceTest.fss:11:"))
    assertEquals("at its own place, and otherwise alike", errors(0).replace("fss:11:", "fss:12:"), errors(1))
  }
}
