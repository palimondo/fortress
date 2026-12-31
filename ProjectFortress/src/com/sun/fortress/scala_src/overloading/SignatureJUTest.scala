package com.sun.fortress.scala_src.overloading

import junit.framework.Assert._
import junit.framework.TestCase
import com.sun.fortress.compiler.Types.ANY
import com.sun.fortress.nodes._
import com.sun.fortress.nodes_util.{NodeFactory => NF}
import com.sun.fortress.scala_src.nodes._
import com.sun.fortress.scala_src.useful.Lists._
import com.sun.fortress.scala_src.useful.Options._
import com.sun.fortress.scala_src.useful.STypesUtil
import com.sun.fortress.scala_src.useful.TypeParser

/** How many values a declaration takes and where each goes (Signature.readings), and the declaration at static arguments. */
class SignatureJUTest extends TestCase {

  private def arrow(s: String) = TypeParser.parse(TypeParser.arrowTypeSchema, s).get
  private def typ(s: String) = TypeParser.parse(TypeParser.typ, s).get
  private def taking(domain: Type) = Signature.of(NF.makeArrowType(NF.typeSpan, domain, typ("Aa")))
  private def varargs(plain: List[Type], v: Type): Type =
    NF.makeTupleType(NF.typeSpan, false, toJavaList(plain), some(v), toJavaList(List[KeywordType]()))

  /** Each reading at n values, by the types asked, "whole" where one tuple goes into one parameter. */
  private def at(s: Signature, n: Int): List[(List[Type], Boolean)] = s.readings(n).map(r => (r.types, r.whole))
  private def side(ts: Type*) = (ts.toList, false)
  private def whole(t: Type) = (List(t), true)

  private val (a, b) = (typ("Aa"), typ("Bb"))

  def testPlainParametersTakeTheirNumber() = {
    val two = Signature.of(arrow("(Aa, Bb) -> Aa"))
    assertEquals(List(side(a, b)), at(two, 2))
    assertEquals(Nil, at(two, 1))
    assertEquals(Nil, at(two, 3))
    val none = Signature.of(arrow("() -> Aa"))
    assertEquals(List(side()), at(none, 0))
    assertEquals(Nil, at(none, 1))
    val one = Signature.of(arrow("Aa -> Aa"))
    assertEquals(List(side(a)), at(one, 1))
    assertEquals(Nil, at(one, 0))
    assertEquals(Nil, at(one, 2))
  }

  def testOneParameterTakesATuple() = {
    val any = Signature.of(arrow("ANY -> Aa"))
    assertEquals(List(side(ANY)), at(any, 1))
    assertEquals(List(whole(ANY)), at(any, 0))
    assertEquals(List(whole(ANY)), at(any, 2))
    val t = Signature.of(arrow("[T] T -> Aa"))
    assertEquals(List(whole(typ("T"))), at(t, 3))
  }

  def testVarargsOneByOneAndThenAsOneTuple() = {
    val anys = taking(varargs(Nil, ANY))
    assertEquals(List(side(), whole(ANY)), at(anys, 0))
    assertEquals(List(side(ANY)), at(anys, 1))
    assertEquals(List(side(ANY, ANY), whole(ANY)), at(anys, 2))
    assertEquals(0, anys.readings(2).head.varargsFrom)
    val pair = NF.makeTupleType(toJavaList(List(a, b)))
    // {k |-> v}: one pair, or its two halves, which are no pairs
    assertEquals(List(side(pair, pair), whole(pair)), at(taking(varargs(Nil, pair)), 2))
    assertEquals(List(side(pair, pair, pair)), at(taking(varargs(Nil, pair)), 3))
    // a plain parameter before the varargs: the expansion to one parameter is that parameter
    val after = taking(varargs(List(pair), ANY))
    assertEquals(List(side(pair, ANY), whole(pair)), at(after, 2))
    assertEquals(1, after.readings(2).head.varargsFrom)
    // two plain parameters: no expansion has one parameter
    assertEquals(List(side(a, b, ANY)), at(taking(varargs(List(a, b), ANY)), 3))
    assertEquals(Nil, at(taking(varargs(List(a, b), ANY)), 1))
  }

  def testAtStaticArguments() = {
    val s = Signature.of(arrow("[T, U extends {Eq[T]}] (T, U) -> List[U]"))
    val t = s.staticParams.head
    // the U of the argument is another one than the declaration's
    val r = s.at(List(t), List(NF.makeTypeArg(typ("List[U]"))))
    val List(u) = r.staticParams
    assertEquals("U$1", u.getName.getText)
    assertEquals(List(typ("Eq[List[U]]")), toListFromImmutable(u.getExtendsClause))
    val renamed = NF.makeVarType(NF.typeSpan, u.getName.asInstanceOf[Id])
    assertEquals(List(typ("List[U]"), renamed), r.plain)
    // one parameter whose type becomes a tuple's takes the tuple's values
    val one = Signature.of(arrow("[T] T -> T"))
    val pair = one.at(one.staticParams, List(NF.makeTypeArg(typ("(Aa, Bb)"))))
    assertEquals(List(side(a, b)), at(pair, 2))
    assertTrue(pair.readings(2).head.elements)
  }

  def testWhatIsLeftOfTheCondition() = {
    val List(e, t) = STypesUtil.getStaticParams(arrow("[E, T] (E, T) -> Aa"))
    val lifted = new StaticParam(e.getInfo, e.getVariance, e.getName, e.getExtendsClause, e.getDominatesClause,
                                 e.getDimParam, e.isAbsorbsParam, e.getKind, true)
    def extendsAa(n: String): WhereConstraint =
      new WhereExtends(NF.makeSpanInfo(NF.typeSpan), NF.makeId(NF.typeSpan, n), toJavaList(List(a.asInstanceOf[BaseType])))
    val coerces: WhereConstraint = NF.makeWhereCoerces(NF.typeSpan, a, b, true, false)
    val clause = NF.makeWhereClause(NF.typeSpan, toJavaList(List[WhereBinding]()),
                                    toJavaList(List(extendsAa("E"), extendsAa("T"), coerces)))
    // T's is a bound; the trait's parameter E is asked; one that is not built is not lost
    val left = Signature.leftOf(Some(clause), List(lifted, t))
    assertEquals(List(extendsAa("E"), coerces), toListFromImmutable(left.get.getConstraints))
    val s = Signature.of(NF.makeArrowType(NF.typeSpan, false, typ("(E, T)"), a, NF.makeEffect(NF.typeSpan),
      toJavaList(List(NF.makeStaticParam(lifted, NF.makeId(NF.typeSpan, "E"), toJavaList(List(a.asInstanceOf[BaseType]))), t)), left))
    assertEquals(Nil, toListFromImmutable(s.staticParams.head.getExtendsClause))
    val asked = s.at(List(s.staticParams.head), List(NF.makeTypeArg(b))).condition
    asked match {
      case List(c: ExtendsCondition, u: UnreadCondition) =>
        assertEquals(b, c.tested)
        assertEquals(a, c.bound)
        assertEquals(coerces, u.node)
      case _ => fail("" + asked)
    }
  }
}
