package com.sun.fortress.scala_src.typechecker

import _root_.junit.framework._
import _root_.junit.framework.Assert._
import com.sun.fortress.exceptions.{NotApplicableError, OverloadingError}
import com.sun.fortress.nodes._
import com.sun.fortress.nodes_util.{NodeFactory => NF}
import com.sun.fortress.nodes_util.{NodeUtil => NU}
import com.sun.fortress.scala_src.nodes._
import com.sun.fortress.scala_src.typechecker.Formula._
import com.sun.fortress.scala_src.types.TypeAnalyzer
import com.sun.fortress.scala_src.useful.ErrorLog
import com.sun.fortress.scala_src.useful.Options._
import com.sun.fortress.scala_src.useful.SExprUtil._
import com.sun.fortress.scala_src.useful.STypesUtil._
import com.sun.fortress.scala_src.useful.TypeParser

/* The choice of a call's declaration on small sets of declarations: it takes types and gives a value, with no checker,
 * no program and no error signalled. The rules here know subtyping alone. */
class DeclarationChoiceJUTest extends TestCase {

  def typ(str: String) = TypeParser.parse(TypeParser.typ, str).get

  def at(line: Int) = NF.makeSpan("DeclarationChoiceTest.fss", line, 1, 9)

  /* The declarations, each at the line of its place in the list, from 1. */
  def declared(arrows: String*): List[PreAppCandidate] = arrows.toList.zipWithIndex.map { case (str, i) =>
    val a = TypeParser.parse(TypeParser.arrowTypeSchema, str).get
    PreAppCandidate(a, Some(NF.makeOverloading(NF.makeSpanInfo(at(i + 1)), NF.makeId(at(i + 1), "g at " + (i + 1)),
                                               NF.makeId(at(i + 1), "g"), toJavaOption(Some(a)), toJavaOption(Some(a)))), None)
  }

  class BySubtyping(implicit ta: TypeAnalyzer) extends CallRules {
    def applicable(pc: PreAppCandidate, expected: Option[Type], args: List[Either[Expr, FnExpr]],
                   operator: Option[Op], coerce: Boolean, promote: Option[List[StaticArg]]) =
      if (args.zip(zipWithDomain(args, pc.arrow.getDomain).map(_._2)).forall { case (Left(e), t) => isTrue(ta.subtype(getType(e).get, t)); case _ => false })
        Left(AppCandidate(pc.arrow, Nil, args.map(_.left.toOption.get), pc.overloading, pc.fnl))
      else Right(notApplicable(pc.arrow, args))
    def notApplicable(arrow: ArrowType, args: List[Either[Expr, FnExpr]]): OverloadingError =
      NotApplicableError(arrow, Nil, args.map(a => getType(a.left.toOption.get).get))
    def converted(e: Expr, t: Type) = None
    def placed(e: Expr, t: Type) = None
    def isFoldedConstant(e: Expr) = false
    def results(e: Expr) = List(e)
    def isNumeral(e: Expr) = false
    def reading(es: List[Expr]) = None
    def isRetypable(i: Int) = false
    def writesStaticArgs(i: Int) = false
    def retyped(i: Int, expected: Type) = None
  }

  def chosen(traits: String, declarations: List[PreAppCandidate], arguments: String*): Choice = {
    implicit val ta = TypeParser.parse(TypeParser.typeAnalyzer, traits).get
    val ties = new ErrorLog
    implicit val coercions = new CoercionOracle(ta.traits, TypeParser.makeComponentIndex("DeclarationChoiceTest", Nil), ties)
    val args = arguments.toList.map(t => Left(makeDummyFor(typ(t))))
    val choice = new DeclarationChoice(new BySubtyping, ta.traits, ties, "DeclarationChoiceTest.fss").
                   choose(CallQuestion(declarations, args, None, None, false))
    assertEquals("nothing is signalled", Nil, ties.errors)
    choice
  }

  def lines(c: Choice): List[Int] = c match {
    case Chosen(cs, _) => cs.map(a => NU.getSpan(a.overloading.get.getUnambiguousName).getBegin.getLine)
    case _ => fail("no declaration is chosen: " + c); Nil
  }

  def testTheMostSpecificDeclarationIsFirst() = {
    val traits = "{trait Aa, trait Bb extends {Aa}, trait Cc extends {Bb}}"
    val g = declared("ANY -> ANY", "Aa -> Aa", "Cc -> Cc", "Bb -> Bb")
    val c = chosen(traits, g, "Bb")
    assertEquals("Bb's own, then the wider ones", List(4, 2, 1), lines(c))
    c match { case Chosen(_, t) => assertEquals("the call has its return type", typ("Bb"), t) ; case _ => fail() }
  }

  def testEveryParameterCounts() = {
    val traits = "{trait Aa, trait Bb extends {Aa}}"
    val g = declared("(Aa, Aa) -> Aa", "(Bb, Aa) -> Aa", "(Aa, Bb) -> Aa", "(Bb, Bb) -> Aa")
    assertEquals(4, lines(chosen(traits, g, "Bb", "Bb")).head)
    assertEquals(3, lines(chosen(traits, g, "Aa", "Bb")).head)
  }

  def testWhereNoneAppliesEachReasonIsGiven() =
    chosen("{trait Aa, trait Bb}", declared("Aa -> Aa", "(Bb, Bb) -> Aa"), "Bb") match {
      case NoneApplies(reasons) => assertEquals(2, reasons.size)
      case c => fail("chosen: " + c)
    }

  /* The declarations as the files first and second hold them, each at its line 3, offered in either order. */
  def headOfTwoFiles(first: String, second: String): List[Type] = {
    val traits = "{trait Aa, trait Bb, trait Cc}"
    def in(file: String, str: String) = {
      val sp = NF.makeSpan(file, 3, 1, 9)
      val a = TypeParser.parse(TypeParser.arrowTypeSchema, str).get
      PreAppCandidate(a, Some(NF.makeOverloading(NF.makeSpanInfo(sp), NF.makeId(sp, "g in " + file), NF.makeId(sp, "g"),
                                                 toJavaOption(Some(a)), toJavaOption(Some(a)))), None)
    }
    val (g, h) = (in(first, "Aa -> Bb"), in(second, "Aa -> Cc"))
    List(List(g, h), List(h, g)).map(chosen(traits, _, "Aa") match {
      case Chosen(c :: _, _) => c.arrow.getRange
      case c => throw new AssertionFailedError("no declaration is chosen: " + c)
    })
  }

  def testTheFirstOfDeclarationsInTwoFilesWhateverTheirFolders() = {
    val bb = List(typ("Bb"), typ("Bb"))
    assertEquals("Aa.fsi's before Bb.fsi's", bb, headOfTwoFiles("/x/Aa.fsi", "/y/Bb.fsi"))
    assertEquals("Aa.fsi's before Bb.fsi's, with their folders the other way round", bb, headOfTwoFiles("/y/Aa.fsi", "/x/Bb.fsi"))
    assertEquals("one of two files of one name, however they are offered", bb, headOfTwoFiles("/x/Aa.fsi", "/y/Aa.fsi"))
    assertEquals("the same with their folders the other way round", bb, headOfTwoFiles("/y/Aa.fsi", "/x/Aa.fsi"))
  }

  def testDeclarationsThatNoRuleOrdersAreATie() =
    chosen("{trait Aa, trait Bb, trait Cc extends {Aa, Bb}}", declared("[T extends {Aa}] Aa -> Aa", "Bb -> Bb"), "Cc") match {
      case Tied(declarations, byCoercion, ofUnit) =>
        assertEquals("each tied declaration is named", 2, declarations.size)
        assertFalse("no coercion is in it", byCoercion)
        assertTrue("both are of the unit", ofUnit)
      case c => fail("chosen: " + c)
    }
}
