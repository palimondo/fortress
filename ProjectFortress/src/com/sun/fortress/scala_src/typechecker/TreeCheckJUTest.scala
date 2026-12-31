package com.sun.fortress.scala_src.typechecker

import _root_.junit.framework._
import _root_.junit.framework.Assert._
import com.sun.fortress.compiler.TreeCheck
import com.sun.fortress.compiler.Types
import com.sun.fortress.compiler.TreeCheck.Rule
import com.sun.fortress.compiler.TreeCheck.Stage
import com.sun.fortress.exceptions.CompilerBug
import com.sun.fortress.nodes._
import com.sun.fortress.nodes_util.{ExprFactory => EF}
import com.sun.fortress.nodes_util.{Modifiers, NodeFactory => NF}
import com.sun.fortress.scala_src.useful.Lists._
import com.sun.fortress.scala_src.useful.Options._
import com.sun.fortress.scala_src.useful.SExprUtil._
import com.sun.fortress.scala_src.useful.STypesUtil
import com.sun.fortress.scala_src.useful.TypeParser

/* The check of the tree that the type check leaves, on small trees made by hand, each with one node that breaks a rule. */
class TreeCheckJUTest extends TestCase {

  val traits = "{trait Aa, trait Bb extends {Aa}, trait Cc extends {Aa}}"

  def typ(str: String): Type = TypeParser.parse(TypeParser.typ, str).get
  def schema(str: String): ArrowType = TypeParser.parse(TypeParser.arrowTypeSchema, str).get

  val place = NF.makeSpan("TreeCheckTest.fss", 7, 1, 9)
  def id(name: String) = NF.makeId(place, name)

  /* f(x: Aa): R = body, alone in its component */
  def component(result: Type, body: Expr): Component = {
    val f = NF.makeFnDecl(place, Modifiers.None, id("f"), toJavaList(List(NF.makeParam(id("x"), typ("Aa")))),
                          toJavaOption(Some(result)), toJavaOption(Some(body)))
    NF.makeComponent(place, NF.makeAPIName(place, "TreeCheckTest"), toJavaList(Nil), toJavaList(List(f)), toJavaList(Nil))
  }

  def x(t: Option[Type]): Expr = EF.makeVarRef(place, toJavaOption(t), id("x"))
  def value(t: Type): Expr = makeDummyFor(t, place)
  def block(t: Option[Type], e: Expr): Block = EF.makeBlock(place, toJavaOption(t), toJavaList(List(e)))

  def typecase(t: Type, arms: Type*): Expr =
    EF.makeTypecase(place, false, toJavaOption(Some(t)), x(Some(typ("Aa"))),
                    toJavaList(arms.toList.map(a => NF.makeTypecaseClause(place, toJavaOption(None), a, block(Some(a), value(a))))),
                    toJavaOption(None))

  /* g at an arrow type, with the static arguments and the declaration's type that the call holds */
  def g(t: ArrowType, chosen: Option[Type], declared: Option[Type], sargs: StaticArg*): Expr =
    EF.makeFnRef(place, false, toJavaOption(Some(t)), toJavaList(sargs.toList), 0, id("g"), toJavaList(List(id("g"))),
                 toJavaList(Nil), toJavaList(Nil), toJavaOption(chosen), toJavaOption(declared))

  def typeArg(t: Type) = NF.makeTypeArg(place, t)

  def check(stage: Stage, result: Type, body: Expr) =
    TreeCheck.check(stage, component(result, body), TypeParser.parse(TypeParser.typeAnalyzer, traits).get)

  def refused(stage: Stage, says: String, result: Type, body: Expr) = {
    val said = try { check(stage, result, body); "" } catch { case e: CompilerBug => e.getMessage }
    assertTrue("'" + says + "' is said, in: " + said, said.contains(says))
    assertTrue("its place is said, in: " + said, said.contains("TreeCheckTest.fss:7:1-9: " + says.takeWhile(_ != ' ')))
  }

  /* What a listener is told of the tree that breaks a rule, each as stage, rule and kind. */
  def told(stage: Stage, result: Type, body: Expr): List[String] = {
    var broken = List[String]()
    TreeCheck.setListener(new TreeCheck.Listener {
      def answer(stage: Stage, rule: Rule, kind: String, node: Node, holds: Boolean, detail: String) =
        if (!holds) broken :+= stage + " " + rule + " " + kind
    })
    try check(stage, result, body) finally TreeCheck.setListener(null)
    broken
  }

  def testATreeThatHoldsEveryRulePasses() = {
    val arrow = schema("Aa -> Aa")
    check(Stage.CHECKED, typ("Aa"), block(Some(typ("Aa")), x(Some(typ("Aa")))))
    check(Stage.CHECKED, typ("Aa"), typecase(typ("Aa"), typ("Aa"), typ("Bb")))
    check(Stage.CHECKED, typ("Aa -> Aa"), g(arrow, Some(arrow), Some(schema("[T extends {Aa}] T -> T")), typeArg(typ("Aa"))))
  }

  def testANodeOfTheSourceThatTheTypeCheckLeft() = {
    val left = component(typ("Aa"), EF.makeJuxt(place, false, toJavaList(List(x(None), x(None))), false, false))
    try {
      STypesUtil.assertAfterTypeChecking(left)
      fail("a juxtaposition that the check left is not refused")
    } catch {
      case e: CompilerBug => assertTrue(e.getMessage, e.getMessage.contains("TreeCheckTest.fss:7:1-9: Juxt should be gone"))
    }
  }

  def testANodeThatTheDesugaringLeft() =
    refused(Stage.DESUGARED, "DummyExpr should be gone", typ("Aa"), value(typ("Aa")))

  def testAnExpressionWithoutAType() = refused(Stage.CHECKED, "VarRef has no type", typ("Aa"), x(None))

  def testATypeWithAnInferenceVariable() = refused(Stage.CHECKED, "VarRef holds a type that is not solved", typ("Aa"), x(Some(typ("a"))))

  def testATypeThatNamesAStaticParameterOfAnotherPlace() =
    refused(Stage.CHECKED, "VarRef holds a type that names a static parameter that is not in scope: T", typ("Aa"), x(Some(typ("T"))))

  def testATypeThatIsNotInNormalForm() =
    refused(Stage.CHECKED, "Typecase holds a type that is not in normal form", typ("Aa"), typecase(typ("||{Aa, Bb}"), typ("Aa"), typ("Bb")))

  /* The two types that the checker writes otherwise go wherever the value goes, so no kind of node is refused for one. */
  def testATypeThatTheCheckerIsKnownToWriteOtherwise() = {
    val name = typ("&&{Aa, ||{Aa, Bb}}")
    val pair = NF.makeTupleType(place, toJavaList(List(Types.BOTTOM, typ("Aa"))))
    for ((t, kind) <- List((name, "IntersectionType"), (pair, "TupleType"))) {
      check(Stage.CHECKED, typ("ANY"), value(t))
      assertEquals(List("CHECKED NORMAL " + kind), told(Stage.CHECKED, typ("ANY"), value(t)))
    }
  }

  def testAnOverloadedFunctionAsAValueHasTheTypesOfAllItsDeclarations() = {
    check(Stage.CHECKED, typ("ANY"), value(typ("&&{Aa -> Aa, Bb -> Aa}")))
    refused(Stage.CHECKED, "DummyExpr holds a type that is not in normal form", typ("ANY"), value(typ("&&{Aa -> Aa, Bb -> ||{Aa, Bb}}")))
  }

  def testTheDeclarationOfACallHasItsUnionAsItIsWritten() = {
    val twice = schema("Aa -> ||{Aa, Aa}")
    check(Stage.CHECKED, typ("ANY"), g(twice, Some(twice), Some(schema("[T extends {Aa}] T -> ||{T, Aa}")), typeArg(typ("Aa"))))
    refused(Stage.CHECKED, "DummyExpr holds a type that is not in normal form", typ("ANY"), value(twice))
  }

  def testAValueOfAGenericType() =
    refused(Stage.CHECKED, "DummyExpr has a type whose static arguments are not given", typ("ANY"), value(schema("[T] T -> T")))

  def testACallWithoutItsDeclaration() =
    refused(Stage.CHECKED, "FnRef does not hold the declaration that was chosen for it", typ("ANY"), g(schema("Aa -> Aa"), None, None))

  def testANativeOperationWithoutItsJavaMethod() = {
    def native(helper: Option[NativeHelper]): Expr =
      new NativeOperation(NF.makeExprInfo(place, false, toJavaOption(Some(typ("Aa")))), "nativeHelpers.h.m",
                          toJavaList(List(x(Some(typ("Aa"))))), toJavaOption(helper))
    def helper(domain: Type*) =
      Some(NF.makeNativeHelper(place, "nativeHelpers.h", "m", "(I)I", toJavaList(domain.toList), typ("Aa")))
    check(Stage.CHECKED, typ("Aa"), native(helper(typ("Aa"))))
    refused(Stage.CHECKED, "NativeOperation does not hold the declaration that was chosen for it: nativeHelpers.h.m", typ("Aa"), native(None))
    refused(Stage.CHECKED, "NativeOperation.arguments has a type that does not fit its parts: 1 for m(I)I", typ("Aa"), native(helper()))
  }

  def testAFunctionNamedWithStaticArgumentsThatADeclarationDoesNotTake() = {
    val arrow = schema("Aa -> Aa")
    refused(Stage.CHECKED, "FnRef has static arguments that a declaration of its name does not take", typ("ANY"),
            g(arrow, Some(arrow), Some(arrow), typeArg(typ("Aa"))))
  }

  def testAStaticArgumentThatTheCheckerOpened() =
    refused(Stage.CHECKED, "VarRef.argument has a static argument of which there is no class: E#22", typ("Aa"),
            EF.makeVarRef(place, false, toJavaOption(Some(typ("Aa"))), id("x"),
                          toJavaList(List(typeArg(NF.makeVarType(place, "E#22")))), 0))

  def testABodyAboveItsFunctionsResult() =
    refused(Stage.CHECKED, "FnDecl.body has a type that does not fit its parts: Aa is not a subtype of Bb", typ("Bb"), x(Some(typ("Aa"))))

  def testANameAtAnotherTypeThanItsBinding() =
    refused(Stage.CHECKED, "VarRef.binding has a type that does not fit its parts", typ("Aa"), x(Some(typ("Bb"))))

  def testAnArmAboveItsTypecase() =
    refused(Stage.CHECKED, "Typecase.arm has a type that does not fit its parts: Cc is not a subtype of Bb", typ("Aa"), typecase(typ("Bb"), typ("Bb"), typ("Cc")))

  /* A written tuple among the results of a join has the join's type, which may lie above its parts'. */
  def testATupleAboveOrBelowItsParts() = {
    def pair(t: Type): Expr = EF.makeTupleExpr(place, false, toJavaOption(Some(t)), toJavaList(List(value(typ("Aa")), value(typ("Bb")))))
    check(Stage.CHECKED, typ("ANY"), pair(typ("(Aa, Bb)")))
    check(Stage.CHECKED, typ("ANY"), pair(typ("(Aa, Aa)")))
    refused(Stage.CHECKED, "TupleExpr has a type that does not fit its parts: (Aa, Bb) is not a subtype of (Bb, Bb)", typ("ANY"), pair(typ("(Bb, Bb)")))
    refused(Stage.CHECKED, "TupleExpr has a type that does not fit its parts: Any is not (Aa, Bb)", typ("ANY"), pair(typ("ANY")))
  }

  /* A function ascribed a wider arrow type is called at that type's range, and the desugaring leaves the function alone. */
  def testACallAboveOrBesideItsFunctionsRange() = {
    val arrow = schema("Aa -> Bb")
    def call(t: Type): Expr =
      EF.make_RewriteFnApp(place, false, toJavaOption(Some(t)), g(arrow, Some(arrow), Some(arrow)), x(Some(typ("Aa"))))
    check(Stage.DESUGARED, typ("ANY"), call(typ("Aa")))
    assertTrue(told(Stage.DESUGARED, typ("ANY"), call(typ("Aa"))).contains("DESUGARED FITS _RewriteFnApp.above"))
    refused(Stage.CHECKED, "_RewriteFnApp.above has a type that does not fit its parts: Aa is not a subtype of Bb", typ("ANY"), call(typ("Aa")))
    refused(Stage.DESUGARED, "_RewriteFnApp has a type that does not fit its parts: Cc is not a subtype of Bb", typ("ANY"), call(typ("Cc")))
  }

  /* An open kind stops no compile, and whoever counts is told of it; no kind is refused while somebody counts. */
  def testAnOpenKindIsToldAndNotRefused() = {
    val open = block(None, x(Some(typ("Aa"))))
    check(Stage.CHECKED, typ("Aa"), open)
    assertEquals(List("CHECKED TYPED Block"), told(Stage.CHECKED, typ("Aa"), open))
    assertTrue(TreeCheck.open.contains("CHECKED TYPED Block"))
    assertEquals(List("CHECKED TYPED VarRef"), told(Stage.CHECKED, typ("Aa"), x(None)))
  }
}
