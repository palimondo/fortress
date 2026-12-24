/*******************************************************************************
    Copyright 2009,2011, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

 ******************************************************************************/

package com.sun.fortress.scala_src.typechecker

import _root_.java.math.BigInteger
import com.sun.fortress.exceptions._
import com.sun.fortress.nodes._
import com.sun.fortress.nodes_util.{NodeUtil => NU}
import com.sun.fortress.nodes_util.Span
import com.sun.fortress.scala_src.nodes._
import com.sun.fortress.scala_src.useful.Options._
import com.sun.fortress.scala_src.useful.SNodeUtil.setSpan
import com.sun.fortress.scala_src.useful.STypesUtil._

/** What the choice of a call's declaration reads of an argument: its type and its kind, never its place. */
sealed abstract class ArgumentShape

/** A numeral, which converts by its value: P-173, P-174. */
case class NumeralShape(text: String, value: List[BigInteger], parenthesized: Boolean, typ: Type) extends ArgumentShape

/**
 * A constant that the numeral fold wrote, n / d or -(0.5), which a float type converts by its numerals'
 * values: with them, the declarations that its operator reaches, and its static arguments. Of a value,
 * what ValueShape holds. `numerals` is None in a question that does not hold them (QuestionShape), and
 * `operator`, / or -, stays: QQ converts a -(0.5), and not a quotient of the same type.
 */
case class ConstantShape(operator: String, numerals: Option[ConstantNumerals], value: ValueShape) extends ArgumentShape
case class ConstantNumerals(numerals: List[ArgumentShape], operator: List[IdOrOp], sargs: List[StaticArg],
                            parenthesized: Boolean)

/** Any other expression, whose value the call takes as it is: CallRules.isRetypable, and NumeralConversion.counts. */
case class ValueShape(typ: Type, retypable: Boolean, converted: Boolean) extends ArgumentShape

/** A declaration that a call offers: its arrow there, and its name and place, which tell two with one arrow apart. */
case class OfferedDeclaration(arrow: ArrowType, name: Option[IdOrOp], place: Option[Span], kind: Option[Class[_]])

/**
 * A call's question without the places of the call and of its arguments: all that its answer reads
 * beside the unit's trait table and the static parameters and conditions in scope, whose reads
 * TraitTable.readContext counts.
 */
case class QuestionShape(declarations: List[OfferedDeclaration],
                         args: List[ArgumentShape],
                         expected: Option[Type],
                         operator: Option[String],
                         fallBackWithoutExpected: Boolean) {

  /**
   * The question without its constants' numerals, where it holds a constant: most answers take a
   * constant as a value of its type, and are one answer for them all.
   */
  def withoutNumerals: Option[QuestionShape] =
    if (args.exists(_.isInstanceOf[ConstantShape]))
      Some(copy(args = args.map { case c: ConstantShape => c.copy(numerals = None) ; case a => a }))
    else None
}

/**
 * The answer to a call's question as it is kept: it names the declarations by their positions
 * among those that the call offers, and gives no expression of the call that asked first.
 */
sealed abstract class KeptChoice {
  /** The answer to a question of the same shape, at its own declarations and arguments; `sargs` are the call's written ones. */
  def at(q: CallQuestion, sargs: => List[StaticArg]): Choice
}

/** The answer that a constant's numerals decide: the question with them is another question (QuestionShape.withoutNumerals). */
case object ByNumerals extends KeptChoice {
  def at(q: CallQuestion, sargs: => List[StaticArg]) =
    throw new InterpreterBug("A question that a constant's numerals decide is answered without them.")
}

/** An answer that is not kept. */
case object NotKept extends KeptChoice {
  def at(q: CallQuestion, sargs: => List[StaticArg]) =
    throw new InterpreterBug("An answer that is not kept is given again.")
}

/** A refusal: of what its reasons name, only the static arguments that the call writes are the call's own. */
case class KeptRefusal(refusal: Choice) extends KeptChoice {
  def at(q: CallQuestion, sargs: => List[StaticArg]) = {
    def reason(e: OverloadingError) = e match {
      case r: NotApplicableError => r.copy(sargs = sargs)
      case _ => e
    }
    refusal match {
      case NoneApplies(reasons) => NoneApplies(reasons.map(reason))
      case Unfixed(reasons) => Unfixed(reasons.map(reason))
      case c => c
    }
  }
}

/** The instances of the declarations chosen, the most specific first, with that one's conversion of each argument. */
case class KeptInstances(instances: List[(Int, ArrowType, List[StaticArg])],
                         conversions: List[Option[TraitCoercionInvocation]],
                         callType: Type) extends KeptChoice {

  def at(q: CallQuestion, sargs: => List[StaticArg]) = {
    val args = q.args.map(_.left.toOption.get)
    val converted = args.zip(conversions).map {
      case (e, Some(c)) => KeptChoice.convertedAt(c, e)
      case (e, None) => e
    }
    Chosen(instances.zipWithIndex.map { case ((d, arrow, inferred), i) =>
      val declaration = q.declarations(d)
      AppCandidate(arrow, inferred, if (i == 0) converted else args, declaration.overloading, declaration.fnl)
    }, callType)
  }
}

object KeptChoice {

  /** The question's shape, or None where an argument has none: the choice may read more of it. */
  def shapeOf(q: CallQuestion, shape: Expr => Option[ArgumentShape]): Option[QuestionShape] = {
    val args = q.args.map(_.left.toOption.flatMap(shape).getOrElse(return None))
    Some(QuestionShape(q.declarations.map(offered), args, q.expected, q.operator.map(_.getText), q.fallBackWithoutExpected))
  }

  private def offered(pc: PreAppCandidate) =
    OfferedDeclaration(pc.arrow, pc.overloading.map(_.getUnambiguousName), pc.fnl.map(_.getSpan), pc.fnl.map(_.getClass))

  /**
   * The answer as it is kept. The conversions of the arguments that the chosen declaration needs
   * are kept where each is a coercion into a trait type of the argument as it is; an answer with
   * any other, as a negated numeral's into QQ, is not kept. Those of the other candidates are
   * not kept: a call reads their arrows and static arguments alone.
   */
  def of(q: CallQuestion, choice: Choice): KeptChoice = choice match {
    case Chosen(candidates@(best :: _), callType) if best.args.size == q.args.size =>
      val conversions = best.args.zip(q.args).map {
        case (a, Left(e)) if a eq e => None
        case (c: TraitCoercionInvocation, Left(e)) if c.getArg eq e => Some(c)
        case _ => return NotKept
      }
      KeptInstances(candidates.map { c =>
        val i = q.declarations.indexWhere(pc => (pc.overloading eq c.overloading) && (pc.fnl eq c.fnl))
        if (i < 0) return NotKept
        (i, c.arrow, c.sargs)
      }, conversions, callType)
    case Chosen(_, _) => NotKept
    case NoneApplies(reasons) if reasons.exists(_.isInstanceOf[FnInferenceError]) => NotKept
    case refusal => KeptRefusal(refusal)
  }

  /** The types, references and static arguments that the choice makes and that the checked call then holds. */
  def madeBy(choice: Choice): List[Any] = choice match {
    case Chosen(best :: _, callType) =>
      callType :: best.arrow :: best.sargs ++
        best.args.collect { case c: TraitCoercionInvocation => List(c.getToType, c.getCoercionFn) }.flatten
    case _ => Nil
  }

  /** The coercion of another argument of the same shape: the same coercion, at that argument's place. */
  def convertedAt(c: TraitCoercionInvocation, e: Expr): TraitCoercionInvocation = {
    val span = NU.getSpan(e)
    val STraitCoercionInvocation(SExprInfo(_, paren, typ), _, to, fn) = c
    STraitCoercionInvocation(SExprInfo(span, paren, typ), e, to, setSpan(fn, span).asInstanceOf[FnRef])
  }
}
