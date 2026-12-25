/*******************************************************************************
    Copyright 2009,2010, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

 ******************************************************************************/

package com.sun.fortress.compiler.desugarer

import com.sun.fortress.compiler.Types
import com.sun.fortress.exceptions.CompilerError
import com.sun.fortress.nodes._
import com.sun.fortress.nodes_util.{ExprFactory => EF}
import com.sun.fortress.nodes_util.{NodeFactory => NF}
import com.sun.fortress.nodes_util.{NodeUtil => NU}
import com.sun.fortress.nodes_util.Span
import com.sun.fortress.runtimeSystem.Naming
import com.sun.fortress.scala_src.nodes._
import com.sun.fortress.scala_src.useful.Lists._
import com.sun.fortress.scala_src.useful.Options._
import com.sun.fortress.scala_src.useful.SExprUtil._
import com.sun.fortress.scala_src.useful.STypesUtil._

/**
 * A coercion of a folded constant into a library number type, a negative
 * constant among them, folds into the constant typed at that type, which
 * the code generator converts from its exact value (P-173): an integer in the
 * range of ZZ32, ZZ64, NN32, NN64, ZZ8, ZZ16, NN8 or NN16, any integer into ZZ, and any constant
 * into RR64 or RR32, rounded once. A numeral as written keeps its call of
 * the type's own numeral coercion, which the code generator folds from the
 * coercion's body (NumeralCoercionFold); only a numeral as written reaches a
 * numeral coercion. A constant out of range keeps its coercion call.
 */
object CoercionDesugarer {
  private val libraries = Set("CompilerBuiltin", "FortressBuiltin", "FortressLibrary")
  def foldsTo(e: Expr, t: Type): Boolean = t match {
    case tt: TraitType if tt.getArgs.isEmpty && tt.getName.getApiName.isSome &&
                          libraries(tt.getName.getApiName.unwrap.getText) =>
      val name = tt.getName.getText
      val numbers = com.sun.fortress.nodes_util.NumeralNumbers.of(e)
      if (numbers != null && numbers.kind == com.sun.fortress.nodes_util.NumeralNumbers.Kind.WRITTEN) false
      else e match {
        case i: IntLiteralExpr =>
          name == "RR64" || name == "RR32" || Option(Naming.integerRange(name)).exists(_.holds(i.getIntVal))
        case _: FloatLiteralExpr => name == "RR64" || name == "RR32"
        case _ => false
      }
    case _ => false
  }
}

/**
 * Desugars all CoercionInvocation nodes into function applications or
 * expressions composed thereof. No CoercionInvocation nodes of any kind will
 * remain.
 */
class CoercionDesugarer extends Walker {

  /** Oracle used for generating names. */
  private val naming = new NameOracle(this)

  /** Walk the AST, recursively desugaring any coercions. */
  override def walk(node: Any) = node match {
    case c @ SCoercionInvocation(_, _, expr) =>
      desugarCoercion(c, this.walk(expr).asInstanceOf[Expr])
    case t: TupleExpr if t.getVarargs.isNone && t.getKeywords.isEmpty =>
      asItsElements(t, super.walk(t).asInstanceOf[TupleExpr])
    case _ => super.walk(node)
  }

  /**
   * The walked tuple, with its elements' types where one of them has a type
   * of its own now: a pair that is coerced in another keeps the type of its
   * element that needs no coercion, and lies below the type coerced to.
   */
  private def asItsElements(before: TupleExpr, walked: TupleExpr): Expr = {
    def types(t: TupleExpr) = toListFromImmutable(t.getExprs).map(getType(_))
    val now = types(walked)
    if (now == types(before) || now.exists(_.isEmpty)) walked
    else addType(walked, NF.makeTupleType(NU.getSpan(walked), toJavaList(now.map(_.get))))
  }

  /** Desugar the given coercion, using the given arg. */
  protected def desugarCoercion(c: CoercionInvocation, arg: Expr): Expr = {
  //  println("Desugaring " + c.toStringReadable + " on argument " + arg.toStringReadable)
   c match {
    case c:TraitCoercionInvocation => desugarTraitCoercion(c, arg)
    case c:TupleCoercionInvocation => desugarTupleCoercion(c, arg)
    case c:ArrowCoercionInvocation => desugarArrowCoercion(c, arg)
    case c:UnionCoercionInvocation => desugarUnionCoercion(c, arg)
  }}

  /** Desugar the given coercion, using its own arg. */
  protected def desugarCoercion(c: CoercionInvocation): Expr =
    desugarCoercion(c, c.getArg)

  /**
   * Desugars a coercion to a trait type into a function application. Because we
   * have already created and stored the required FnRef, this method is trivial.
   */
  protected def desugarTraitCoercion(coercion: TraitCoercionInvocation, expr: Expr): Expr = {
    val STraitCoercionInvocation(info, _, toType, fnRef) = coercion
    if (CoercionDesugarer.foldsTo(expr, toType)) addType(expr, toType)
    else addType(EF.make_RewriteFnApp(info.getSpan, fnRef, expr), toType)
  }

  /**
   * Desugars a coercion to a tuple type into a let-bound tuple:
   *   `(A, B).coerce(t)` is desugared to
   *   `(t_0, t_1) = t; (A.coerce(t_0), B.coerce(t_1))`.
   * Because we have already created and stored all the necessary
   * CoercionInvocations on the tuple's constituent types, we need only to copy
   * them onto the new `t_i` variables. 
   * TODO: Keywords args
   */
  protected def desugarTupleCoercion(coercion: TupleCoercionInvocation, expr: Expr): Expr = {
    val STupleCoercionInvocation(info, _, toType, eltCoercions, varargCoercion) = coercion

    // Get the types out of the expr.
    val exprType = getType(expr).get.asInstanceOf[TupleType]
    val exprTypes = maybeSnoc(toListFromImmutable(exprType.getElements),
                              toOption(exprType.getVarargs))

    // Create a fresh variable name for each element in the tuple type.
    val freshVars = exprTypes.map(naming.makeVarRef)

    // Assign the new names to the expr.
    val decl = TempVarDecl(freshVars, expr)

    // Get the list of all the optional constituent coercions, and desugar each
    // one or just use its new variable name if it shouldn't be coerced.
    val subCoercions = maybeSnoc(eltCoercions, varargCoercion)
    val subExprs = (subCoercions, freshVars).zipped.map {
      case (Some(c), freshVar) => desugarCoercion(copyCoercion(c, freshVar))
      case (None, freshVar) => freshVar
    }

    // Recomose these subexpressions into a tuple.
    val (subExprElts, subExprVararg) = maybeUnsnoc(varargCoercion.isSome, subExprs)
    // An element that needs no coercion can lie below toType's, and leaves the tuple below toType.
    val tupleType =
      if (varargCoercion.isSome) info.getExprType
      else some(NF.makeTupleType(info.getSpan, toJavaList(subExprElts.map(getType(_).get))).asInstanceOf[Type])
    val coercionsTuple = EF.makeTupleExpr(info.getSpan,
                                          info.isParenthesized,
                                          tupleType,
                                          toJavaList(subExprElts),
                                          toJavaOption(subExprVararg),
                                          toJavaList(List[KeywordExpr]()),
                                          false)

    // Wrap the decl around the tuple and insert in a do.
    decl.makeLocalVarDeclDo(NU.getSpan(coercion), coercionsTuple)
  }

  /**
   * Desugars a coercion to an arrow type into a FnExpr:
   *   `(A -> B).coerce(f)` where f: C -> D is desugared to
   *   `fn (x: A) => B.coerce(f(C.coerce(x)))`.
   * Because we have already created and stored the necessary
   * CoercionInvocations on the domain and range types, we need only to copy
   * them onto the appropriate expressions.
   */
  protected def desugarArrowCoercion(coercion: ArrowCoercionInvocation, f: Expr): Expr = {
    val SArrowCoercionInvocation(info, _, toType, domCoercion, rngCoercion) = coercion

    // Get the types out of the expr.
    val fType = getType(f).get.asInstanceOf[ArrowType]
    val fDomain = fType.getDomain
    val fRange = fType.getRange

    // Make a new variable as the outer FnRef parameter.
    val x = naming.makeVarRef(toType.getDomain)

    // Make the coercion argument to f.
    val fArg = domCoercion match {
      case Some(c) => desugarCoercion(copyCoercion(c, x))
      case None => x
    }

    // Make the application of f to this argument.
    val fApp = addType(EF.make_RewriteFnApp(f, fArg), fRange)

    // Wrap this application in a coercion.
    val body = rngCoercion match {
      case Some(c) => desugarCoercion(copyCoercion(c, fApp))
      case None => fApp
    }

    // Put the body in a new FnExpr.
    val params = List(NF.makeParam(x.getVarId, getType(x).get))
    val fnExpr = EF.makeFnExpr(info.getSpan,
                               toJavaList(params),
                               some(toType.getRange),
                               body)
    addType(fnExpr, toType)
  }

  /**
   * Desugars a coercion from a union type into a Typecase. For each constituent
   * type of the union, there is a typecase clause that evaluates to either
   * the name (which is bound to the coerced expr) if that type is a subtype of
   * the target, or to a desugared coercion expression if that type coerces to
   * the target. The clauses cover the union, so there is no else clause.
   * A numeral's value holds its default type and not its own, so no clause
   * could tell the values of a union of numerals' own types apart.
   */
  protected def desugarUnionCoercion(coercion: UnionCoercionInvocation, e: Expr): Expr = {
    val SUnionCoercionInvocation(SExprInfo(span, _, _), toType, _, fromTypes, fromCoercions) = coercion

    val parts = constituents(fromTypes, fromCoercions)

    def holdsNumeralType(t: Type): Boolean = t match {
      case STupleType(_, es, _, _) => es.exists(holdsNumeralType)
      case _ => Types.isNumeralType(t)
    }
    if (parts.exists(p => holdsNumeralType(p._1)))
      throw new CompilerError(span, "Can't convert a value of one of several numerals' own types yet: " + getType(e).get)

    // A fresh Id for the bound name of the typecase.
    val boundVarName = naming.makeId

    // Create the clauses, one for each constituent type of the union.
    val clauses = parts.map {

      // Subtype, so no coercion.
      case (t, None) =>
        val typedBoundVar = EF.makeVarRef(span, Some(t), boundVarName)
        STypecaseClause(SSpanInfo(span), Some(boundVarName), t, EF.makeBlock(typedBoundVar))

      // Coerce the bound variable to this type.
      case (t, Some(c)) =>
        val typedBoundVar = EF.makeVarRef(span, Some(t), boundVarName)
        val coercedVar = desugarCoercion(copyCoercion(c, typedBoundVar))
        STypecaseClause(SSpanInfo(span), Some(boundVarName), t, EF.makeBlock(coercedVar))
    }
    STypecase(SExprInfo(span, true, Some(toType)),
              e,
              clauses,
              None)
  }

  /**
   * The constituents of a union with their coercions, those of a union among
   * them in its place, but Bottom, the type of a throw and an exit, which give
   * no value.
   */
  private def constituents(types: List[Type], coercions: List[Option[CoercionInvocation]])
                           : List[(Type, Option[CoercionInvocation])] =
    types.zip(coercions).flatMap {
      case (_: BottomType, _) => Nil
      case (_, Some(SUnionCoercionInvocation(_, _, _, ts, cs))) => constituents(ts, cs)
      case (SUnionType(_, ts), None) => constituents(ts, ts.map(_ => None))
      case part => List(part)
    }

}
