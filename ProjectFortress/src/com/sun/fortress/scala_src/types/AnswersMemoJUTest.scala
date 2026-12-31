package com.sun.fortress.scala_src.types

import _root_.junit.framework._
import _root_.junit.framework.Assert._
import com.sun.fortress.nodes._
import com.sun.fortress.nodes_util.NodeFactory._
import com.sun.fortress.scala_src.nodes._
import com.sun.fortress.scala_src.typechecker.Formula._
import com.sun.fortress.scala_src.useful.TypeParser

/* A judgement on two types asked again is answered without computing it again, and never across a context. */
class AnswersMemoJUTest extends TestCase {

  def typeAnalyzer(str: String) = TypeParser.parse(TypeParser.typeAnalyzer, str).get
  def typ(str: String) = TypeParser.parse(TypeParser.typ, str).get
  def nTyp(str: String) = TypeParser.parse(TypeParser.namedType, str).get

  var computed = 0
  override def setUp() = { computed = 0 }

  def below(ta: TypeAnalyzer, x: String, y: String): Boolean =
    ta.answered("below", typ(x), typ(y)) { computed += 1; isTrue(ta.subtype(typ(x), typ(y)))(ta) }

  def tBoundedBy(bound: String): StaticParam = {
    val t = nTyp("T")
    SStaticParam(t.getInfo, 0, t.getName, List(nTyp(bound).asInstanceOf[BaseType]), Nil, None, false, SKindType(), false)
  }

  def testJudgementAskedAgainIsNotComputedAgain() = {
    val ta = typeAnalyzer("{trait Aa, trait Bb extends {Aa}}")
    assertTrue("Bb is below Aa", below(ta, "Bb", "Aa"))
    assertEquals("the first question is computed", 1, computed)
    assertTrue("the second question has the first's answer", below(ta, "Bb", "Aa"))
    assertEquals("the second question is not computed", 1, computed)
    assertFalse("the types the other way round are another question", below(ta, "Aa", "Bb"))
    assertTrue("another judgement on the types is another question", ta.answered("above", typ("Aa"), typ("Bb"))(true))
  }

  def testJudgementThatReadNoContextIsSharedByTheAnalyzersOfOneTable() = {
    val base = typeAnalyzer("{trait Aa, trait Bb extends {Aa}}")
    val one = base.extend(List(tBoundedBy("Aa")), None)
    val other = base.extend(List(tBoundedBy("Bb")), None)
    assertTrue(below(one, "Bb", "Aa"))
    assertTrue(below(other, "Bb", "Aa"))
    assertEquals("another analyzer over the table answers without computing", 1, computed)
  }

  def testJudgementOverTypeVariableIsEachAnalyzersOwn() = {
    val base = typeAnalyzer("{trait Aa, trait Cc}")
    for (order <- List(List("Aa", "Cc"), List("Cc", "Aa"))) {
      val analyzers = order.map(b => (b, base.extend(List(tBoundedBy(b)), None)))
      for ((b, ta) <- analyzers ++ analyzers)
        assertEquals("T extends " + b + ": T is below Aa", b == "Aa", below(ta, "T", "Aa"))
    }
    assertEquals("each of the four analyzers computes its answer once", 4, computed)
  }

  def testJudgementOverTypeVariableReadsTheContextEachTime() = {
    val ta = typeAnalyzer("{trait Aa}").extend(List(tBoundedBy("Aa")), None)
    val reads0 = ta.traits.contextReads
    assertTrue(below(ta, "T", "Aa"))
    val reads1 = ta.traits.contextReads
    assertTrue("the judgement reads T's bound", reads1 > reads0)
    assertTrue(below(ta, "T", "Aa"))
    assertEquals("the second question is not computed", 1, computed)
    assertTrue("the judgement asked again counts as a read of the context", ta.traits.contextReads > reads1)
  }

  def testJudgementThatOpenedASizeIsComputedEachTime() = {
    val ta = typeAnalyzer("{trait Aa}")
    for (n <- 1 to 2) {
      assertTrue(ta.answered("opens a size", typ("Aa"), typ("Aa")) { computed += 1; openedSizeName("n") != "n" })
      assertEquals("a size is opened anew for each question", n, computed)
    }
  }

  /** A rule that reads the environment says nothing of it: the environment counts the read. */
  def testJudgementThatReadsTheEnvironmentItselfIsEachAnalyzersOwn() = {
    val base = typeAnalyzer("{trait Aa, trait Cc}")
    val t = nTyp("T").getName
    def hasBound(ta: TypeAnalyzer, bound: String) = ta.answered("has the bound", typ("T"), typ(bound)) {
      computed += 1 ; ta.env.staticParam(t).exists(_.getExtendsClause.contains(typ(bound))) }
    val one = base.extend(List(tBoundedBy("Aa")), None)
    val other = base.extend(List(tBoundedBy("Cc")), None)
    assertTrue("T extends Aa", hasBound(one, "Aa"))
    assertFalse("T extends Cc, asked after an analyzer where T extends Aa", hasBound(other, "Aa"))
    assertTrue("each asked again has its own answer", hasBound(one, "Aa") && !hasBound(other, "Aa"))
    assertEquals("each analyzer computes its answer once", 2, computed)
  }

  def testEachReadOfTheEnvironmentCountsAndAnExtensionReadsNothing() = {
    val base = typeAnalyzer("{trait Aa}")
    val t = nTyp("T").getName
    def reads(read: => Any) = { val before = base.traits.contextReads ; read ; base.traits.contextReads - before }
    var ta = base
    assertEquals("an extension of the environment, and one of the extension", 0L,
                 reads { ta = base.extend(List(tBoundedBy("Aa")), None).extend(Nil, None) })
    for ((name, read) <- List[(String, () => Any)](("lookup", () => ta.env.lookup(t)), ("apply", () => ta.env(t)),
           ("staticParam", () => ta.env.staticParam(t)), ("contains", () => ta.env.contains(t)), ("getType", () => ta.env.getType(t)),
           ("isWhereVariable", () => ta.env.isWhereVariable(t)), ("conditions", () => ta.env.conditions),
           ("isEmpty", () => ta.env.isEmpty)))
      assertEquals(name + " is one read, however deep the environment", 1L, reads(read()))
  }
}
