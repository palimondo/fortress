/*******************************************************************************
    Copyright 2009,2011, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

 ******************************************************************************/

package com.sun.fortress.scala_src.typechecker

import com.sun.fortress.compiler.Types
import com.sun.fortress.compiler.index._
import com.sun.fortress.compiler.typechecker.TypeNormalizer
import com.sun.fortress.exceptions.{AmbiguousInstanceError, NoContextError, OverloadingError, StaticError}
import com.sun.fortress.nodes._
import com.sun.fortress.nodes_util.{NodeUtil => NU}
import com.sun.fortress.nodes_util.Span
import com.sun.fortress.scala_src.nodes._
import com.sun.fortress.scala_src.overloading.OverloadingOracle
import com.sun.fortress.scala_src.overloading.Signature
import com.sun.fortress.scala_src.typechecker.Formula._
import com.sun.fortress.scala_src.types.TypeAnalyzer
import com.sun.fortress.scala_src.useful.ErrorLog
import com.sun.fortress.scala_src.useful.Lists._
import com.sun.fortress.scala_src.useful.Options._
import com.sun.fortress.scala_src.useful.PartialOrder
import com.sun.fortress.scala_src.useful.SExprUtil._
import com.sun.fortress.scala_src.useful.STypesUtil._

/**
 * What a call asks: the declarations that it offers, its arguments, each
 * checked or a function expression that waits for its parameters' types, the
 * type that the call's place expects, and the operator's name at an operator's
 * call. With `fallBackWithoutExpected` a call that nothing accepts is refused
 * as it is without the expected type.
 */
case class CallQuestion(declarations: List[PreAppCandidate],
                        args: List[Either[Expr, FnExpr]],
                        expected: Option[Type],
                        operator: Option[Op],
                        fallBackWithoutExpected: Boolean)

/** Which declaration a call runs, or why none does. */
sealed abstract class Choice

/** The chosen declaration, then the others that take the call; and the call's type. */
case class Chosen(candidates: List[AppCandidate], callType: Type) extends Choice

/** No declaration takes the call: the reason of each. */
case class NoneApplies(reasons: List[OverloadingError]) extends Choice

/**
 * A declaration more specific than each that takes the call, whose size the
 * call does not fix, or whose instance no rule chooses.
 */
case class Unfixed(reasons: List[OverloadingError]) extends Choice

/**
 * Declarations that take the call, of which no rule orders one before every
 * other, tied among coercions or as they are, and the places of those tied as
 * they are.
 */
case class Tied(declarations: List[ArrowType], byCoercion: Boolean, places: List[Span]) extends Choice

/**
 * What the choice asks of the checker: about one declaration and about one
 * argument. An answer signals no error but a tie among a type's coercions,
 * which goes to the oracle's own log.
 */
trait CallRules {

  /**
   * Whether the declaration takes the arguments: the candidate with its static
   * arguments and its converted arguments, or why not.
   */
  def applicable(declaration: PreAppCandidate, expected: Option[Type], args: List[Either[Expr, FnExpr]],
                 operator: Option[Op], coerce: Boolean, promote: Option[List[StaticArg]]): Either[AppCandidate, OverloadingError]

  /** Why a declaration does not take the arguments, where its candidate is dropped after all. */
  def notApplicable(arrow: ArrowType, args: List[Either[Expr, FnExpr]]): OverloadingError

  /** The argument converted into the type by a coercion, or branch by branch where it is a join of numerals. */
  def converted(e: Expr, t: Type): Option[Expr]

  /** The argument that the type places anew: a folded constant, an array literal. */
  def placed(e: Expr, t: Type): Option[Expr]

  /** Whether the argument is a constant that the numeral fold wrote and that a place converts. */
  def isFoldedConstant(e: Expr): Boolean

  /** The expressions that give the argument's value: itself, or the results of a join. */
  def results(e: Expr): List[Expr]

  /** Whether the argument's type is a numeral's own. */
  def isNumeral(e: Expr): Boolean

  /** The type that numerals are read as where nothing fixes one. */
  def reading(es: List[Expr]): Option[Type]

  /** Whether the argument at i is a call or a reference whose static arguments were inferred without an expected type. */
  def isRetypable(i: Int): Boolean

  /** Whether the argument at i writes its static arguments. */
  def writesStaticArgs(i: Int): Boolean

  /** The argument at i, as it is written, checked again with an expected type. */
  def retyped(i: Int, expected: Type): Option[Expr]
}

/**
 * The choice among the declarations that a call offers. It takes the types of
 * the arguments and answers with a value: it signals nothing, and whoever asks
 * turns the value into a checked call or a message.
 *
 * @param ties The log of the coercion oracle: a tie that the oracle meets on
 *             the way to an answer is there, for whoever asks to report.
 */
class DeclarationChoice(rules: CallRules, traits: TraitTable, ties: ErrorLog)
                       (implicit analyzer: TypeAnalyzer, coercions: CoercionOracle) {

  // The question with the numerals at the types of the values given.
  private type Places = List[Option[Beside]]

  /**
   * The declaration that the call runs. A numeral that stands beside a value
   * has the value's type (besideValues), so the call is resolved as the call
   * with a value of that type in its place. The value counts only where the
   * declaration so chosen takes both at one type (atOneType): the 10 of 10^n
   * does not stand at the type of an n that the power takes at AnyIntegral.
   * Where it does not count, and in a call that no declaration takes with the
   * numeral at its type, the next nearest value decides. Where none does, the
   * numeral goes to the most specific declaration that its own conversion
   * reaches, or else stays at its default, as with no value beside it; so it
   * does where that one type is wider than the value's, as Any, and such a
   * declaration is more specific than the one so chosen.
   */
  def choose(q: CallQuestion): Choice = choose(q, true) match {
    case Chosen(candidates, callType) => Chosen(candidates.map(forCall(q)), callType)
    case refusal => refusal
  }

  private def choose(q: CallQuestion, retry: Boolean): Choice = {
    val args = q.args
    def resolvedWith(places: Places): Choice = {
      val placed = places.map(_.map(_.numeral))
      new Resolution(q.copy(args = args.zip(placed).map { case (a, p) => p.map(Left(_)).getOrElse(a) }),
                     args.zip(placed).map { case (a, p) => p.flatMap(_ => a.left.toOption) }, retry).choice
    }
    val results = scala.collection.mutable.Map[List[Option[Type]], Option[Chosen]]()
    def tried(places: Places) = results.getOrElseUpdate(places.map(_.map(_.valueType)), trying(resolvedWith(places)))
    // The call decided with each numeral at the first of the values left to it.
    @scala.annotation.tailrec
    def decided(left: List[List[Beside]]): Choice = {
      val places = left.map(_.headOption)
      val none = places.forall(_.isEmpty)
      (if (none) None else tried(places)) match {
        case Some(atValues@Chosen(chosen :: _, _)) =>
          val apart = places.zipWithIndex.map { case (p, i) => p.exists(v => !atOneType(chosen, args, i, v)) }
          if (apart.contains(true))
            decided(left.zip(apart).map { case (vs, a) => if (a) vs.tail else vs })
          else {
            val params = zipWithDomain(args, chosen.arrow.getDomain).map(_._2)
            val rest = places.zipWithIndex.map { case (p, i) =>
              p.filterNot(v => params.lift(i).exists(u => isSubtype(v.valueType, u) && !isSubtype(u, v.valueType))) }
            if (rest == places) atValues
            else tried(rest) match {
              case Some(r@Chosen(own :: _, _)) if moreSpecificAt(q, schema(own), schema(chosen)) => r
              case _ => atValues
            }
          }
        case _ if left.exists(_.size > 1) => decided(left.map(vs => if (vs.size > 1) vs.tail else vs))
        case _ => resolvedWith(args.map(_ => None))
      }
    }
    decided(besideValues(args))
  }

  /**
   * A choice that is only tried: what it chooses, and None where it chooses
   * nothing or meets a tie among coercions on the way, of which no trace stays.
   */
  def trying(body: => Choice): Option[Chosen] = {
    val before = ties.errors
    ties.errors = Nil
    try {
      body match {
        case c: Chosen if ties.errors.isEmpty => Some(c)
        case _ => None
      }
    } catch { case _: StaticError => None }
    finally { ties.errors = before }
  }

  /**
   * Whether the candidate takes the numeral at position i and the value v
   * beside it at one type: at two parameters of one type, a type parameter of
   * the declaration's own being the same type only as itself, or at self and
   * at a parameter whose type lies below the trait that declares the method,
   * as at =(self, other: T) in Equality[\T\]. The arguments of a varargs
   * parameter whose type is wider than the value's are taken each by itself:
   * print(xs: Any...) relates no two of them.
   */
  private def atOneType(c: AppCandidate, args: List[Either[Expr, FnExpr]], i: Int, v: Beside): Boolean = {
    val j = v.at
    def paramsOf(domain: Type) = zipWithDomain(args, domain).map(_._2).lift
    val own = ownParams(schema(c))
    def ownAt(k: Int) = paramsOf(schema(c).getDomain)(k).collect { case v: VarType if own(v.getName) => v.getName }
    def below(t: Type, u: Type) = u match {
      case s: TraitSelfType => isSubtype(t, s.getNamed)
      case _ => false
    }
    def inVarargs(k: Int) = Signature.readings(c.arrow.getDomain, args.size).headOption.exists(k >= _.varargsFrom)
    def wider(t: Type) = isSubtype(v.valueType, t) && !isSubtype(t, v.valueType)
    if (ownAt(i).isDefined || ownAt(j).isDefined) ownAt(i) == ownAt(j)
    else if ((inVarargs(i) || inVarargs(j)) && paramsOf(c.arrow.getDomain)(i).exists(wider)) false
    else (paramsOf(c.arrow.getDomain)(i), paramsOf(c.arrow.getDomain)(j)) match {
      case (Some(t), Some(u)) => isSubtype(t, u) && isSubtype(u, t) || below(t, u) || below(u, t)
      case _ => true
    }
  }

  /** A value beside a numeral in a call: its position, the type of it that takes the numeral, and the numeral so converted. */
  private case class Beside(at: Int, valueType: Type, numeral: Expr)

  /**
   * For each argument that is a numeral, the values beside it whose types
   * take it: those on its left first, then those on its right, the nearest
   * first. A value's
   * type is its own, or, where that declares no coercion from a numeral, the
   * one narrowest above it that does. A value of a type that takes no
   * numeral, as Any, Number or a type parameter, fixes none. A constant that
   * the fold wrote, and a join whose every result is a numeral, stand as a
   * numeral does.
   */
  private def besideValues(args: List[Either[Expr, FnExpr]]): List[List[Beside]] = {
    def isNumeral(a: Either[Expr, FnExpr]) = a match {
      case Left(e) => rules.isFoldedConstant(e) || rules.results(e).forall(NumeralConversion.isNumeral)
      case _ => false
    }
    def into(e: Expr, t: Type): Option[Expr] =
      if (rules.isFoldedConstant(e)) (if (getType(e).exists(isSubtype(_, t))) Some(e) else rules.placed(e, t))
      else rules.converted(e, t)
    def takes(v: Expr, e: Expr): Option[(Type, Expr)] = getType(v).map(normalize).flatMap {
      case s: TraitSelfType => Some(s.getNamed)
      case t => Some(t)
    }.flatMap { t =>
      into(e, t).map((t, _)).orElse(t match {
        case tt: TraitType if !coercions.getCoercionsTo(tt).exists(c => Types.isNumeralType(c._2.getDomain)) =>
          val above = analyzer.ancestors(tt).toList.flatMap(a => into(e, a).map((a: Type, _)))
          above.find(a => above.forall(b => isSubtype(a._1, b._1)))
        case _ => None
      })
    }
    val numerals = args.map(isNumeral)
    if (!numerals.contains(true) || !numerals.contains(false)) return args.map(_ => Nil)
    args.zipWithIndex.map {
      case (Left(e), i) if numerals(i) =>
        ((i - 1 to 0 by -1) ++ (i + 1 until args.size)).toList.filterNot(numerals(_)).
          flatMap(j => args(j).left.toOption.flatMap(takes(_, e)).map { case (t, c) => Beside(j, t, c) })
      case _ => Nil
    }
  }

  /** Whether the first declaration is the more specific for the call, by their declared domains. */
  private def moreSpecificAt(q: CallQuestion, f: ArrowType, g: ArrowType): Boolean =
    coercions.moreSpecificDeclared(atCall(q, f), atCall(q, g))

  /**
   * The arrow of a declaration as the call meets it: one with a varargs parameter at its
   * expansion to the number of values that the call hands over (basic/overloading.tex,
   * "Applicability for Functionals with Varargs and Keyword Parameters").
   */
  private def atCall(q: CallQuestion, a: ArrowType): ArrowType =
    if (hasVarargs(a)) Signature.readings(a.getDomain, values(q)).headOption.map(r => withDomain(a, r.domain)).getOrElse(a)
    else a

  /** How many values the call hands over. */
  private def values(q: CallQuestion): Int = q.args match {
    case List(Left(e)) => getType(e).map(t => Signature.valuesOf(normalize(t))).getOrElse(1)
    case as => as.size
  }

  /**
   * The declaration, where it has a varargs parameter, at its expansion to one parameter, which
   * takes all of the call's values as one tuple; none where it takes no such tuple. It is
   * another declaration for the choice than the expansion that takes the values one by one, as a
   * varargs declaration stands for each of its expansions. Its arrow, without varargs where the
   * declaration has them, tells it (readAs). A function expression whose parameter types are
   * still open is no element of the tuple.
   */
  private def ofOneTuple(q: CallQuestion, pc: PreAppCandidate): Option[PreAppCandidate] =
    if (hasVarargs(pc.arrow) && pc.overloading.exists(_.getSchema.isSome) && q.args.forall(_.isLeft))
      Signature.readings(pc.arrow.getDomain, values(q)).find(_.whole).
        map(r => PreAppCandidate(withDomain(pc.arrow, r.domain), pc.overloading, pc.fnl))
    else None

  private def takesOneTuple(c: AppCandidate): Boolean =
    !hasVarargs(c.arrow) && c.overloading.exists(o => toOption(o.getSchema).exists(hasVarargs(_)))

  /**
   * The candidate as the call's tree holds it: the one that takes the call's values as one tuple
   * with its declared varargs parameter, which it hands no value or that tuple.
   */
  private def forCall(q: CallQuestion)(c: AppCandidate): AppCandidate =
    if (!takesOneTuple(c)) c
    else {
      val declared = q.declarations.find(pc => (pc.overloading eq c.overloading) && (pc.fnl eq c.fnl)).get.arrow
      val (lifted, own) = c.sargs.partition(_.isLifted)
      val arrow = staticInstantiationLiftedAndUnlifted(lifted, own, declared).get.asInstanceOf[ArrowType]
      AppCandidate(arrow, c.sargs, List(asOneArgument(c.args)), c.overloading, c.fnl)
    }

  private def isSubtype(t: Type, u: Type): Boolean = isTrue(analyzer.subtype(t, u))

  private def normalize(t: Type): Type = TypeNormalizer.normalize(t)

  /** The static parameters of the declaration's own, not those of the trait that declares it. */
  private def ownParams(d: ArrowType): Set[IdOrOp] =
    getStaticParams(d).filter(!_.isLifted).map(_.getName).toSet[IdOrOp]

  /** The arrow of the candidate's declaration, as it is declared. */
  private def schema(c: AppCandidate): ArrowType =
    c.overloading.flatMap(o => toOption(o.getSchema)).map(readAs(c.arrow, _)).getOrElse(c.arrow)

  // The span of the declaration that a call offers with the index entry fnl and
  // the overloading.
  private def spanOf(fnl: Option[Functional], overloading: Option[Overloading]): Option[Span] =
    fnl.flatMap(f => Option(f.getSpan)).orElse(overloading.map(o => NU.getSpan(o.getUnambiguousName)))

  /**
   * A candidate as it is ranked: with its declaration's arrow where it is
   * compared on its declared domain, and whether the promotion instantiated it.
   */
  private class Ranked(val candidate: AppCandidate, val generic: Option[ArrowType], val promoted: Boolean) {

    // The span of a candidate's declaration: its index entry's, or that of
    // its overloading's unambiguous name, which the declaration's span makes.
    // A candidate with neither, as an arrow of a variable's type, has none.
    lazy val span: Option[Span] = spanOf(candidate.fnl, candidate.overloading)

    // Whether the candidate comes before b: by its declaration's place
    // (Span.comparePlaces), then, where files of one name, as those of the
    // apis a.Shapes and b.Shapes, declare the two at one line and column, by
    // its declaration's printed form; one without a declaration comes first.
    // The candidates of an attempt are in this order, which the sort keeps
    // among those that neither precedes, so that a tie's head is the
    // program's, not the order of a hashed set of declarations.
    def before(b: Ranked): Boolean = (span, b.span) match {
      case (Some(s), Some(t)) =>
        val c = Span.comparePlaces(s, t)
        c < 0 || (c == 0 && s != t && printed.compareTo(b.printed) < 0)
      case (s, t) => s.isEmpty && t.isDefined
    }
    private def printed: String = candidate.fnl match {
      case Some(m: Method) => m.originalMethod.toString
      case _ => declared.toString
    }

    // The declaration that a candidate comes from, as it is declared: its
    // arrow before any static argument is inferred, a dotted method's with
    // the static parameters of the trait that declares it, and self at its
    // trait's type, as a functional method's self parameter has it in the
    // signature (FunctionalMethod.parameters). An arrow is read so once in the
    // unit's check, not at each call that offers it.
    lazy val declared: ArrowType = {
      val schema = candidate.overloading.flatMap(o => toOption(o.getSchema)).orElse(generic).getOrElse(candidate.arrow)
      val arrow = candidate.fnl match {
        // a dotted member, getters and setters among them, at its declaration with its
        // trait's static parameters lifted, so that they are bound where it is compared
        case Some(m: Method) => readAs(candidate.arrow, makeArrowFromFunctional(m.originalMethod, true).getOrElse(schema))
        case _ => readAs(candidate.arrow, schema)
      }
      analyzer.kept[ArrowType](("at its trait", arrow), _ => true)(atTrait(arrow).asInstanceOf[ArrowType])
    }

    def isDotted: Boolean = candidate.fnl.exists(_.isInstanceOf[Method])
    lazy val ofOneTuple: Boolean = takesOneTuple(candidate)

    /** The arrow by which a message names the candidate among those that coercions tie. */
    def shown: ArrowType = generic.getOrElse(candidate.arrow)
  }

  /** An arrow with self at its trait's type, where the trait lists the types that comprise it. */
  private object atTrait extends Walker {
    override def walk(node: Any): Any = node match {
      case t: TraitSelfType if !t.getComprised.isEmpty =>
        new TraitSelfType(t.getInfo, t.getNamed, java.util.Collections.emptyList[NamedType]())
      case _ => super.walk(node)
    }
  }

  // One of a call's declarations as an attempt finds it: its candidate or why
  // it does not take the call, with what Ranked holds beside the candidate.
  private case class Tried(answer: Either[AppCandidate, OverloadingError], generic: Option[ArrowType], promoted: Boolean)
  private type Attempt = List[Tried]

  /**
   * The choice for args whose numerals beside a value already stand at the
   * value's type, each of them in `written` as the program writes it, from
   * which it converts, exactly, into a parameter type that is not that type.
   * With `retry`, a call that no attempt keeps is tried by the argument retry
   * before the attempts' fallback.
   *
   * The candidates are tried by subtyping without the expected type; failing
   * that, by subtyping with it; failing that, with coercion and the expected
   * type; failing that, with coercion without it. An attempt is kept when the
   * most specific candidate's result converts to the expected type.
   */
  private class Resolution(q: CallQuestion, written: List[Option[Expr]], retry: Boolean) {
    private val args = q.args
    private val expected = q.expected

    // -------------------------------------------------------------------------
    // APPLICABILITY: which declarations take the call -------------------------

    // The candidate with each numeral that stands at a value's type and that
    // the candidate converts further converted instead as the program writes
    // it: one conversion, from its exact value. None where the parameter type
    // takes no such numeral, since coercions do not chain (P-174).
    private def fromWritten(c: AppCandidate): Option[AppCandidate] = {
      val ps = zipWithDomain(c.args, c.arrow.getDomain).map(_._2)
      if (c.args.size != args.size || ps.size != args.size) return Some(c)
      val as = c.args.zip(args).zip(written).zip(ps).map {
        case (((a, Left(e)), Some(w)), p) if !(a eq e) =>
          rules.converted(w, p).orElse(rules.placed(w, p)).getOrElse(return None)
        case (((a, _), _), _) => a
      }
      Some(AppCandidate(c.arrow, c.sargs, as, c.overloading, c.fnl))
    }

    private def check(pc: PreAppCandidate, ctx: Option[Type], coerce: Boolean, promote: Option[List[StaticArg]] = None) =
      rules.applicable(pc, ctx, args, q.operator, coerce, promote) match {
        case Left(c) if written.exists(_.isDefined) => fromWritten(c) match {
          case Some(w) => Left(w)
          case None => Right(rules.notApplicable(pc.arrow, args))
        }
        case e => e
      }

    // Filter the overloadings that are applicable, by subtyping or with
    // coercion. A candidate without static parameters is checked alike in
    // every attempt, so it is checked once. A varargs declaration is tried at its expansion to
    // one parameter too (ofOneTuple), but where the one that takes the values one by one applies
    // and is the more specific, as (Any, Any) is than Any. The value () is one argument and no
    // value: where no expansion takes none, the two are one.
    private val plain = scala.collection.mutable.Map[(Int, Boolean), Tried]()
    private def attempt(ctx: Option[Type], coerce: Boolean): Attempt = q.declarations.zipWithIndex.flatMap { case (pc, i) =>
      val oneByOne = answered(pc, (i, false), ctx, coerce)
      val one = ofOneTuple(q, pc).
        filter(one => oneByOne.answer.isRight || !moreSpecificAt(q, pc.arrow, one.arrow)).
        map(answered(_, (i, true), ctx, coerce)).filter(_.answer.isLeft).toList
      val same = one.nonEmpty && oneByOne.answer.isLeft && Signature.readings(pc.arrow.getDomain, values(q)).forall(_.whole)
      if (same) one else oneByOne :: one
    }
    private def answered(pc: PreAppCandidate, key: (Int, Boolean), ctx: Option[Type], coerce: Boolean): Tried =
      if (getStaticParams(pc.arrow).isEmpty)
        plain.getOrElseUpdate(key, Tried(check(pc, ctx, coerce), None, false))
      else check(pc, ctx, coerce) match {
        case Left(c) if !coerce && c.sargs.exists(isUnion) =>
          check(pc, ctx, false, Some(c.sargs.filter(!_.isLifted))) match {
            case Left(promoted) => Tried(Left(promoted), Some(pc.arrow), true)
            case _ => Tried(Left(c), None, false)
          }
        case Left(c) if coerce && isGeneric(pc) => Tried(Left(c), Some(pc.arrow), false)
        case e => Tried(e, None, false)
      }
    private def isUnion(sarg: StaticArg) = sarg match {
      case STypeArg(_, false, _: UnionType) => true
      case _ => false
    }
    private def isGeneric(pc: PreAppCandidate) = getStaticParams(pc.arrow).exists(!_.isLifted)

    private def candidatesOf(es: Attempt): List[Ranked] =
      es.collect { case Tried(Left(c), d, p) => new Ranked(c, d, p) }.filter(isThere).sortWith(_ before _)

    // Whether the call at its argument for self can name the candidate, a
    // functional method: not where the argument's type has another of the
    // call's declarations in its place (Members). A dotted call's candidates
    // are the methods that its receiver has.
    private def isThere(c: Ranked): Boolean = c.isDotted || (selfDeclaration(c) match {
      case Some((f, owner, i)) =>
        (c.candidate.args match {
          case List(a) => getType(a).flatMap(getTypeAt(_, i))
          case as => as.lift(i).flatMap(getType)
        }).forall(Members.isNamed(_, f, owner, offered, analyzer))
      case None => true
    })
    private lazy val offeredAt = q.declarations.flatMap(d => spanOf(d.fnl, d.overloading)).toSet
    private def offered(f: Functional): Boolean = offeredAt(f.getSpan)

    // A coercion the call needs, not one the promotion introduced, nor the
    // one that gave an arg of the call its type, a numeral beside a value.
    private def converted(c: Ranked): List[(Expr, Option[Expr])] = {
      val as = c.candidate.args
      if (as.size == args.size) as.zip(args).map { case (a, e) => (a, e.left.toOption) }
      else as.map((_, None))
    }.filter { case (a, e) => !e.exists(_ eq a) && NumeralConversion.counts(a) }
    private def counted(c: Ranked) = !c.promoted && converted(c).nonEmpty

    // An attempt by subtyping holds the candidates that fit the call without a
    // coercion it needs; an attempt with coercion holds all it finds.
    private def holds(es: Attempt, coerce: Boolean) =
      if (coerce) candidatesOf(es).nonEmpty else candidatesOf(es).exists(!counted(_))

    // -------------------------------------------------------------------------
    // RANKING: which candidate is more specific -------------------------------

    // By the instances at the call, but not against the order of the declared
    // domains: a declaration with static parameters whose instance is the more
    // specific, as =/=[\T\](a: T, b: T) at ZZ32 beside Equality[\ZZ32\]'s
    // =/=(self, other: ZZ32), stays the less specific where its declared
    // domain holds the other's (P-45), as walk orders the two.
    private def moreSpecific(a: Ranked, b: Ranked) = {
      def byInstance(a: Ranked, b: Ranked) =
        moreSpecificInstance(a.candidate, b.candidate, a.generic, b.generic, !counted(a), !counted(b))
      def against(a: Ranked, b: Ranked) =
        !counted(a) && !counted(b) && ownParams(a.declared).nonEmpty && above(b, a)
      if (byInstance(a, b)) !against(a, b) else byInstance(b, a) && against(b, a)
    }

    private def moreSpecificInstance(a: AppCandidate, b: AppCandidate, declaredA: Option[ArrowType], declaredB: Option[ArrowType],
                                     promotedA: Boolean, promotedB: Boolean) = {
      def at(c: AppCandidate) = AppCandidate(atCall(q, c.arrow), c.sargs, c.args, c.overloading, c.fnl)
      moreSpecificCandidate(at(a), at(b), declaredA.map(atCall(q, _)), declaredB.map(atCall(q, _)), promotedA, promotedB)
    }

    // The candidates no other candidate is more specific than.
    private def minimal(cs: List[Ranked]) = new PartialOrder[Ranked](cs, moreSpecific).minimal

    // The one that the rules order above every other: by its declaration's
    // parameter types as declared, self at its trait's type and a dotted
    // method's receiver among them, a declaration with static parameters on
    // its declared domain, with no static argument inferred
    // (overloading.tex, "Overloading Resolution"; P-45).
    private def above(a: Ranked, b: Ranked) = moreSpecificAt(q, a.declared, b.declared)

    private def paramTypes(c: Ranked) = zipWithDomain(c.candidate.args, c.candidate.arrow.getDomain).map(_._2)
    private def sameTypes(a: List[Type], b: List[Type]) =
      a.size == b.size && a.zip(b).forall(p => isTrue(analyzer.equivalent(p._1, p._2)))

    // -------------------------------------------------------------------------
    // TIES: which of the most specific candidates the call runs ---------------

    // Of the most specific candidates, one declaration met twice, as through
    // an api and an import, counts once; not one at two of its expansions.
    private def sameDeclaration(a: Ranked, b: Ranked) = (a.span, b.span) match {
      case (Some(f), Some(g)) => f == g && a.ofOneTuple == b.ofOneTuple
      case _ => false
    }
    private def distinctOf(top: List[Ranked]) =
      top.foldLeft(List[Ranked]())((ds, c) => if (ds.exists(sameDeclaration(_, c))) ds else ds :+ c)

    private def decide(distinct: List[Ranked]): Option[Ranked] =
      if (distinct.size == 1) distinct.headOption
      else if (distinct.exists(counted)) None
      else distinct.find(c => distinct.forall(d => (d eq c) || above(c, d)))

    // The type of a tie among declarations without static parameters that fit
    // the call as it is, where no declaration more specific than one of them
    // that the call may run has static parameters: the intersection of their
    // return types (P-60). A tie of two declarations whose parameter types
    // exclude each other is at a type that holds no value, which no comprises
    // clause covers: it is no P-60 tie (P-181). Nor is a tie among dotted
    // methods: two of them are compared by their receivers and their parameter
    // types both (overloading.tex, "Overloading Resolution"), and the
    // overloading check accepts a dotted method's set by the Meet Rule alone,
    // never by coverage (OverloadingChecker.coverageRule), so no declarations
    // are known to hold every value of the tied ones' overlap. Nor are they for
    // a varargs declaration's expansion to one parameter, at which that check
    // does not read it.
    private def tieType(top: List[Ranked]): Option[Type] =
      if (top.size > 1 && !top.exists(counted) && !top.exists(c => c.isDotted || c.ofOneTuple) &&
          top.forall(c => c.generic.isEmpty && !c.promoted && c.candidate.sargs.isEmpty && getStaticParams(c.declared).isEmpty) &&
          !top.forall(c => sameTypes(paramTypes(c), paramTypes(top.head))) &&
          !top.exists(c => top.exists(d => !(d eq c) && paramTypes(c).size == paramTypes(d).size &&
            paramTypes(c).zip(paramTypes(d)).exists(p => analyzer.definitelyExcludes(p._1, p._2)))) &&
          !q.declarations.exists { pc =>
            val d = pc.overloading.flatMap(o => toOption(o.getSchema)).getOrElse(pc.arrow)
            getStaticParams(d).nonEmpty &&
            top.exists(c => coercions.moreSpecificDeclared(d, c.declared)) && mayRun(d)
          })
        Some(analyzer.meet(top.map(_.candidate.arrow.getRange)))
      else None

    // Whether a declaration with static parameters may run at the call: no
    // argument's type excludes its parameter type there, read with its static
    // parameters in scope.
    private def mayRun(d: ArrowType): Boolean = {
      val within = analyzer.extend(getStaticParams(d), None)
      !zipWithDomain(args.map(_.left.toOption.flatMap(getType).getOrElse(Types.ANY)), d.getDomain).exists {
        case (t, p) => within.definitelyExcludes(t, p) }
    }

    // A candidate's declaration as a method or functional method, with its
    // declaring trait and self's position: its index entry, or, for a call of
    // a functional method, the entry of the trait that its arrow's self type
    // names whose span is the candidate's declaration's.
    private def selfDeclaration(c: Ranked): Option[(Functional, Id, Int)] = c.candidate.fnl match {
      case Some(f: HasSelfType) => Some((f.asInstanceOf[Functional], f.declaringTrait, f.selfPosition))
      case _ =>
        toOption(c.candidate.arrow.getMethodInfo).flatMap { mi =>
          (mi.getSelfType match {
            case t: TraitSelfType => t.getNamed
            case t => t
          }) match {
            case tt: TraitType => toOption(traits.typeCons(tt.getName)) match {
              case Some(ti: TraitIndex) =>
                com.sun.fortress.scala_src.useful.Sets.toSet(ti.functionalMethods.secondSet).find(m => c.span.exists(_ == m.getSpan)).
                  map(m => (m.asInstanceOf[Functional], tt.getName, m.selfPosition))
              case _ => None
            }
            case _ => None
          }
        }
    }

    // A tie among declarations whose declared domains are equivalent, which
    // the No Duplicates Rule refuses: the overloading check judges it, and its
    // refusal is the one reported, since StaticChecker reports the errors of
    // the first stage that finds any.
    private def duplicates(cs: List[Ranked]) = {
      val oracle = new OverloadingOracle()(analyzer)
      cs.forall(c => oracle.equiv(c.declared, cs.head.declared))
    }

    // A tie of a call with a numeral argument, whether the tied candidates
    // differ only where the argument is a numeral or elsewhere too:
    // each numeral is read as its default, ZZ32 (ZZ64 or ZZ by magnitude) or
    // RR64 with a radix point, and each constant that the fold wrote, n / d
    // or -(0.5), as its own default, the type its check gave it, QQ for a
    // quotient and RR64 with a radix point; the call
    // resolves as an argument of that type would, over every candidate: of
    // those the readings fit, the ones they fit without coercion first. At a
    // position whose declared type is a bare type parameter, a reading fits a
    // candidate compared on its declared arrow by that parameter's bound.
    private def decideByNumerals(candidates: List[Ranked], top: List[Ranked]): Option[Ranked] = {
      val exprs = args.map(_.left.toOption)
      val n = exprs.size
      if (top.exists(c => paramTypes(c).size != n)) return None
      def read(e: Expr) = rules.isNumeral(e) || rules.isFoldedConstant(e)
      if (!exprs.exists(_.exists(read))) return None
      val readings = (0 until n).toList.flatMap(i => exprs(i).filter(read).map(e =>
        (i, if (rules.isNumeral(e)) rules.reading(List(e)) else getType(e))))
      if (readings.exists(_._2.isEmpty)) return None
      // The types a reading must fit at position i of a candidate.
      def targets(c: Ranked, i: Int, r: Type): List[Type] = {
        val bare = c.generic.flatMap { d =>
          val sps = getStaticParams(d).filter(sp => !sp.isLifted && sp.getKind.isInstanceOf[KindType])
          zipWithDomain(args, d.getDomain).lift(i).map(_._2) match {
            case Some(v: VarType) => sps.find(_.getName == v.getName).map { sp =>
              object subst extends Walker {
                override def walk(node: Any): Any = node match {
                  case w: VarType if w.getName == v.getName => r
                  case _ => super.walk(node)
                }
              }
              toListFromImmutable(sp.getExtendsClause).map(b => subst(b).asInstanceOf[Type])
            }
            case _ => None
          }
        }
        bare.getOrElse(List(paramTypes(c)(i)))
      }
      def fitsBy(c: Ranked, rel: (Type, Type) => Boolean) = readings.forall { case (i, r) =>
        targets(c, i, r.get).forall(t => rel(r.get, t)) }
      val fits = candidates.filter(fitsBy(_, coercions.substitutableFor))
      val unconverted = fits.filter(fitsBy(_, (r, t) => isSubtype(r, t)))
      val among = if (unconverted.nonEmpty) unconverted else fits
      among.filter(c => !among.exists(d => !(d eq c) && moreSpecific(d, c))) match {
        case List(c) => Some(c)
        case _ => None
      }
    }

    // -------------------------------------------------------------------------
    // ATTEMPTS: which candidates the choice is made among ---------------------

    // The type of the call that the candidates resolve to: the decided
    // declaration's, else P-60's tie's, else the first candidate no other is
    // more specific than, or the first where each has one more specific.
    private def callType(cs: List[Ranked]): Type = {
      val top = minimal(cs)
      val distinct = distinctOf(top)
      decide(distinct).map(_.candidate.arrow.getRange).orElse(tieType(top)).
        getOrElse(top.headOption.getOrElse(cs.head).candidate.arrow.getRange)
    }
    private def isKept(es: Attempt, coerce: Boolean) = holds(es, coerce) && expected.forall(c =>
      coercions.substitutableFor(callType(candidatesOf(es)), c))

    // Each attempt: whether it is given the expected type, whether it coerces, and
    // the attempt itself.
    private val tried: LazyList[(Boolean, Boolean, Attempt)] = {
      val attempts: List[(Boolean, Boolean, () => Attempt)] =
        if (expected.isDefined)
          List((false, false, () => attempt(None, false)), (true, false, () => attempt(expected, false)),
               (true, true, () => attempt(expected, true)), (false, true, () => attempt(None, true)))
        else List((true, false, () => attempt(None, false)), (true, true, () => attempt(None, true)))
      attempts.to(LazyList).map { case (withExpected, coerce, a) => (withExpected, coerce, a()) }
    }
    private lazy val keptAttempt = tried.find { case (_, coerce, a) => isKept(a, coerce) }

    // No attempt is kept: of the attempts with the expected type, or for a call
    // written f(x) of those without it, the first that holds a candidate,
    // whatever its result, else the first that finds more than one
    // instance (AmbiguousInstanceError), and otherwise the first.
    private def fallBack: Attempt = {
      val from = tried.filter(_._1 != (q.fallBackWithoutExpected && expected.isDefined))
      from.find { case (_, coerce, a) => holds(a, coerce) }.
        orElse(from.find(_._3.exists { case Tried(Right(_: AmbiguousInstanceError), _, _) => true; case _ => false })).
        getOrElse(from.head)._3
    }

    // A call with a numeral argument, whose attempt by subtyping is kept: the
    // candidates that only the numerals' own coercions reach, each strictly
    // below, on its declared parameter types and by subtyping, every most
    // specific candidate of the attempt by subtyping. They are sought only
    // where such a candidate has a numeral at a parameter whose type is not
    // the numeral's default type: at its default type no other declaration
    // lies below by a numeral's coercion. A type parameter of the
    // declaration's own is no such type, though the call's instance has the
    // default there: g(5) runs g(x: NN32) beside g[\T\](x: T).
    private def numeralAttempt: Option[Attempt] = {
      val numeralAt = args.zipWithIndex.collect { case (Left(e), i) if NumeralConversion.isNumeral(e) => (i, e) }
      def atDefaultType(e: Expr, t: Type) = t match {
        case tt: TraitType => tt.getArgs.isEmpty && NumeralConversion.defaultName(e).exists(_ == tt.getName.getText)
        case _ => false
      }
      def onlyNumerals(c: Ranked) =
        c.candidate.args.size == args.size && converted(c).forall(_._2.forall(NumeralConversion.isNumeral))
      def declared(c: Ranked) = c.generic.getOrElse {
        if (ownParams(c.declared).isEmpty) c.candidate.arrow else c.declared
      }
      keptAttempt match {
        case Some((withExpected, false, a)) if numeralAt.nonEmpty =>
          val heads = minimal(candidatesOf(a).filter(!counted(_)))
          def open(h: Ranked) = {
            val ps = paramTypes(h)
            val own = ownParams(h.declared)
            val types = if (own.isEmpty) ps else zipWithDomain(args, h.declared.getDomain).map(_._2)
            def isOwn(i: Int) = types.lift(i) match {
              case Some(v: VarType) => own(v.getName)
              case _ => false
            }
            ps.size == args.size && numeralAt.exists { case (i, e) => !atDefaultType(e, ps(i)) || isOwn(i) }
          }
          if (!heads.exists(open)) None
          else {
            val below = attempt(if (withExpected) expected else None, true).filter {
              case Tried(Left(c), d, p) =>
                val r = new Ranked(c, d, p)
                counted(r) && onlyNumerals(r) &&
                heads.forall(h => moreSpecificAt(q, declared(r), declared(h)))
              case _ => false
            }
            if (below.isEmpty ||
                !expected.forall(t => coercions.substitutableFor(callType(candidatesOf(below)), t))) None
            else Some(below)
          }
        case _ => None
      }
    }

    // -------------------------------------------------------------------------
    // THE CHOICE --------------------------------------------------------------

    // The choice among an attempt's candidates, the most specific at the head.
    private def among(es: Attempt): Choice = {
      val candidates = candidatesOf(es)
      val refusals = es.collect { case Tried(Right(e), _, _) => e }
      if (candidates.isEmpty) return NoneApplies(refusals)

      // Sort the arrows and instantiations to find the statically most
      // applicable. The sort and the minimal candidates below read one order.
      val order = new PartialOrder[Ranked](candidates, moreSpecific)
      val sorted = order.linear

      // An overloading more specific than every candidate, whose size the call
      // does not fix, or whose instance no rule chooses, compared on its
      // declared domain, makes the call an error.
      val unfixed = refusals.filter {
        case NoContextError(_, _, Some(u)) =>
          candidates.forall(c => moreSpecificInstance(u, c.candidate, None, c.generic, false, c.promoted))
        case AmbiguousInstanceError(d, _, u) =>
          candidates.forall(c => moreSpecificInstance(u, c.candidate, Some(d), c.generic, false, c.promoted))
        case _ => false
      }
      if (!unfixed.isEmpty) return Unfixed(unfixed)

      // Ensure that the head is the most specific: the one candidate no other
      // is more specific than.
      val top = order.minimal
      val distinct = distinctOf(top)
      val decided: Option[Ranked] = decide(distinct)

      val head: Option[Ranked] =
        if (top.size == 1) top.headOption
        else if (decided.isDefined) decided
        // A tie with coercions, whose candidates differ in their parameter
        // types, is the numeral's or an ambiguity.
        else if (top.nonEmpty && top.exists(counted) &&
                 !top.forall(c => sameTypes(paramTypes(c), paramTypes(top.head))))
          decideByNumerals(candidates, top).orElse(return Tied(top.map(_.shown), true, Nil))
        // P-60's tie, typed by the intersection of its candidates' return
        // types, keeps the first in the order of place; so does a tie among
        // arrows that no declaration gives, as an intersection type's, and one
        // among duplicates.
        else if (top.isEmpty || tieType(top).isDefined || top.exists(_.span.isEmpty) ||
                 duplicates(distinct))
          sorted.headOption
        // A tie that the rules leave is a static error, among the unit's own
        // declarations as among imported ones (P-181).
        else return Tied(distinct.map(_.declared), top.exists(counted), distinct.flatMap(_.span))
      Chosen(head.toList.map(_.candidate) ++ sorted.filterNot(c => head.exists(_ eq c)).map(_.candidate),
             (if (decided.isDefined) None else tieType(top)).getOrElse(reduced(head.getOrElse(sorted.head).candidate.arrow.getRange)))
    }

    // The call's args, once they are converted into the type at which it
    // instantiates a declaration with static parameters, reach the most
    // specific declaration that takes them so, as a call of them does: n = i
    // for a ZZ64 and a ZZ32 runs ZZ64's own = and not =[\T\](a: T, b: T) at
    // ZZ64 (walk, OverloadedFunction.convertedCall).
    private def asConverted(chosen: Choice): Choice = chosen match {
      case Chosen(c :: _, _) if c.args.size == args.size && ownParams(schema(c)).nonEmpty &&
                                converted(new Ranked(c, None, false)).nonEmpty =>
        trying(new Resolution(q.copy(args = c.args.map(Left(_))), c.args.map(_ => None), false).choice) match {
          case Some(s@Chosen(d :: _, _)) if moreSpecificAt(q, schema(d), schema(c)) => s
          case _ => chosen
        }
      case _ => chosen
    }

    /** The choice: a retyped argument's where no attempt is kept, a numeral's own, or the kept attempt's. */
    def choice: Choice = {
      if (keptAttempt.isEmpty && retry) retyped.foreach(return _)
      val es = keptAttempt.map(_._3).getOrElse(fallBack)
      val byNumerals = numeralAttempt.flatMap(a => among(a) match {
        case c: Chosen => Some(c)
        case _ => None
      })
      asConverted(byNumerals.getOrElse(among(es)))
    }

    /**
     * The argument retry, for a call that no attempt keeps, an argument of
     * which is itself a call whose static args it inferred with no expected
     * type. Each candidate in turn: each such argument is checked again with
     * the candidate's parameter type at its position as its expected type, that
     * type instantiated, where the candidate has static parameters, by the other
     * arguments (writesStaticArgs) and the call's expected type alone; the call is then checked
     * against that candidate alone, and the candidate counts when the call's
     * type converts to the expected type. Where no candidate counts so, the
     * generic candidates are tried again, each parameter type instantiated also
     * by the types of the arguments checked again that are calls, as checked the
     * first time, so that a reference to a generic function beside such a call
     * takes its static arguments from the call's type. Of the candidates that
     * count, the one more specific on its declared parameter types than every
     * other is kept, with its arguments. Otherwise the call is refused as it was.
     */
    private def retyped: Option[Chosen] = {
      val positions = args.zipWithIndex.collect { case (Left(_), i) if rules.isRetypable(i) => i }.toSet
      if (positions.isEmpty) return None
      def same(a: Expr, b: Expr) = isTrue(analyzer.equivalent(getType(a).get, getType(b).get))
      def counting(byRetyped: Boolean): List[(PreAppCandidate, Chosen)] = q.declarations.flatMap { pc =>
        val domain =
          if (!hasStaticParams(pc.arrow)) { if (byRetyped) None else Some(pc.arrow.getDomain) }
          else {
            val tys = args.zipWithIndex.map {
              case (Left(e), i) if !positions(i) || !e.isInstanceOf[FunctionalRef] && rules.writesStaticArgs(i) => Some(getType(e).get)
              case (Left(e), i) if byRetyped && !e.isInstanceOf[FunctionalRef] => Some(getType(e).get)
              case _ => None
            }
            def constraint(inf: ArrowType, ops: Map[Op, Op]): CFormula =
              Formula.and(expected.map(c => analyzer.subtype(inf.getRange, c)).toList ++
                          zipWithDomain(tys, inf.getDomain).collect { case (Some(t), d) => analyzer.subtype(t, d) })
            inferStaticParamsHelper(pc.arrow, constraint, false, true, true).map(_._1.getDomain)
          }
        domain.toList.flatMap { dom =>
          val params = zipWithDomain(args, dom).map(_._2)
          val newArgs = args.zipWithIndex.map {
            case (Left(c), i) if positions(i) && i < params.size && !hasInferenceVars(params(i)) =>
              Left(rules.retyped(i, params(i)).filter(!same(_, c)).getOrElse(c))
            case (a, _) => a
          }
          if (newArgs.zip(args).forall { case (n, o) => n eq o }) Nil
          else trying(choose(q.copy(declarations = List(pc), args = newArgs), false)).
                 filter(r => expected.forall(coercions.substitutableFor(r.callType, _))).toList.map((pc, _))
        }
      }
      val found = counting(false) match {
        case Nil => counting(true)
        case some => some
      }
      def better(a: (PreAppCandidate, Chosen), b: (PreAppCandidate, Chosen)) =
        (a eq b) || moreSpecificInstance(a._2.candidates.head, b._2.candidates.head, Some(a._1.arrow), Some(b._1.arrow), false, false)
      found.filter(a => found.forall(better(a, _))) match {
        case List(best) =>
          Some(Chosen(best._2.candidates ++ found.filterNot(_ eq best).map(_._2.candidates.head), best._2.callType))
        case _ => None
      }
    }
  }
}
