/*******************************************************************************
    Copyright 2009,2010, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

 ******************************************************************************/

package com.sun.fortress.scala_src.typechecker

import com.sun.fortress.compiler.index._
import com.sun.fortress.compiler.Types
import com.sun.fortress.compiler.typechecker.StaticTypeReplacer
import com.sun.fortress.nodes_util.NumeralNumbers
import com.sun.fortress.nodes_util.SizeConditions
import com.sun.fortress.nodes_util.Span
import com.sun.fortress.runtimeSystem.Naming
import com.sun.fortress.exceptions.CompilerError
import com.sun.fortress.exceptions.InterpreterBug.bug
import com.sun.fortress.nodes._
import com.sun.fortress.nodes_util.{ExprFactory => EF}
import com.sun.fortress.nodes_util.{NodeFactory => NF}
import com.sun.fortress.nodes_util.{NodeUtil => NU}
import com.sun.fortress.scala_src.nodes._
import com.sun.fortress.scala_src.overloading.ExtendsCondition
import com.sun.fortress.scala_src.overloading.OverloadingOracle
import com.sun.fortress.scala_src.overloading.Signature
import com.sun.fortress.scala_src.overloading.SizeCondition
import com.sun.fortress.scala_src.overloading.UnreadCondition
import com.sun.fortress.scala_src.typechecker.Formula._
import com.sun.fortress.scala_src.typechecker.staticenv.KindEnv
import com.sun.fortress.scala_src.types.TypeAnalyzer
import com.sun.fortress.scala_src.types.TypeAnalyzerUtil
import com.sun.fortress.scala_src.useful.ASTGenHelper._
import com.sun.fortress.scala_src.useful.Iterators._
import com.sun.fortress.scala_src.useful.ErrorLog
import com.sun.fortress.scala_src.useful.Lists._
import com.sun.fortress.scala_src.useful.Options._
import com.sun.fortress.scala_src.useful.PartialOrder
import com.sun.fortress.scala_src.useful.Sets._
import com.sun.fortress.scala_src.useful.SExprUtil._
import com.sun.fortress.scala_src.useful.SNodeUtil._
import com.sun.fortress.scala_src.useful.STypesUtil._

class CoercionOracle(traits: TraitTable,
                     current: CompilationUnitIndex,
                     errors: ErrorLog)
                    (implicit analyzer: TypeAnalyzer) {
  
  /** A coercion index and its arrow type with lifted params instantiated. */
  type LiftedCoercion = (Coercion, ArrowType, ArrowType)

  /**
   * Create the Id for an invocation of a coercion to trait U. If the trait's
   * name is Oof which is an imported alias of Foo from API A, then the coercion
   * name will include "Foo" instead of "Oof". In any case, if the trait was
   * imported explicitly (e.g. not via ellipsis), this coercion name will be
   * qualified.
   */
  def makeCoercionId(u: TraitType): Id = {
    val realTraitName = getRealName(u.getName, toListFromImmutable(current.ast.getImports))
    NF.makeLiftedCoercionId(NU.getSpan(u), realTraitName.asInstanceOf[Id])
  }

  /**
   * Get the most specific type out of a set of types under the `moreSpecific`
   * relation.
   */
  def mostSpecific(cs: Set[Type]): Option[Type] = {
    if (cs.isEmpty) {
      bug("Attempt to find the most specific type in an empty set")
    }
    else {
      var result: Option[Type] = None
      for (c <- cs ; if result.isEmpty || moreSpecific(c, result.get)) {
        result = Some(c)
      }
      result
    }
  }

  /** The `moreSpecific` relation; no less specific and unequal. */
  def moreSpecific(t: Type, u: Type): Boolean =
    analyzer.answered("moreSpecific", t, u)(byElement(t, u) match {
      case Some(es) => noLessSpecific(es) && !es.forall { case (a, b) => isTrue(analyzer.equivalent(a, b)) }
      case None => noLessSpecific(t, u) && !isTrue(analyzer.equivalent(t, u))
    })

  /**
   * The elements of two tuples of one size, pair by pair, where each is a trait's type or self at
   * one. Subtyping, exclusion and coercion of the tuples are then those of their elements, and a
   * program asks of many tuples of parameter types made of a few types.
   */
  private def byElement(t: Type, u: Type): Option[List[(Type, Type)]] = {
    // no such type is Bottom, below which a tuple is where one of its elements is
    def ofTrait(e: Type) = e match {
      case _: TraitType => true
      case s: TraitSelfType => s.getNamed.isInstanceOf[TraitType]
      case _ => false
    }
    (t, u) match {
      case (STupleType(_, ts, None, Nil), STupleType(_, us, None, Nil))
          if ts.size == us.size && ts.forall(ofTrait) && us.forall(ofTrait) => Some(ts.zip(us))
      case _ => None
    }
  }

  // The elements' answers make the tuples': a tuple is a subtype where each element is, two exclude
  // each other where two elements do, one coerces to the other where it is no subtype and each
  // element is substitutable (checkCoercionTuple), and no coercion is declared into a tuple to reject.
  private def noLessSpecific(es: List[(Type, Type)]): Boolean =
    es.forall { case (a, b) => substitutableFor(a, b) } &&
      (es.forall { case (a, b) => isTrue(analyzer.subtype(a, b)) } ||
       es.exists { case (a, b) => analyzer.definitelyExcludes(a, b) })

  /**
   * The `moreSpecific` relation on two declarations' arrows, compared on their
   * declared, quantified domains by subtyping, as the overloading oracle
   * compares declarations, at a call whose receiver has both: g takes each
   * call that f takes although g's condition asks more of their trait's
   * static parameters (Signature.atReceiver).
   */
  def moreSpecificDeclared(f: ArrowType, g: ArrowType): Boolean = {
    val oracle = new OverloadingOracle()(analyzer)
    oracle.lteq(f, Signature.atReceiver(g)) && !oracle.lteq(g, Signature.atReceiver(f))
  }

  /** The `noLessSpecific` relation. */
  def noLessSpecific(t: Type, u: Type): Boolean = byElement(t, u).map(noLessSpecific(_)).getOrElse(
    isTrue(analyzer.subtype(t, u)) ||
      (analyzer.definitelyExcludes(t, u) && coercesTo(t, u) && rejects(t, u)))

  /**
   * Determines if T rejects U. A numeral coercion's domain, a numeral type,
   * excludes every type but a numeral type: no type extends a numeral type,
   * which is valid only as a coercion's or an operator's parameter type, so
   * ZZ64 rejects QQ and is no less specific than it (P-174).
   */
  def rejects(t: Type, u: Type): Boolean =
    getCoercionsTo(t).forall(ca => analyzer.definitelyExcludes(ca._2.getDomain, u) ||
                                   (Types.isNumeralType(ca._2.getDomain) && !Types.isNumeralType(u)))

  /** The set of all arrow types for coercions from types T to U. */
  def getCoercionsTo(uu: Type): Set[LiftedCoercion] = {
    val u =
      if (uu.isInstanceOf[TraitSelfType] &&
          uu.asInstanceOf[TraitSelfType].getNamed.isInstanceOf[TraitType])
        uu.asInstanceOf[TraitSelfType].getNamed.asInstanceOf[TraitType]
      else uu

    if (!u.isInstanceOf[TraitType]) return Set()

    // Get name and possible static args out of the type.
    val STraitType(_, name, sargs, _) = u

    // Get all the coercions from the type U.
    val coercions = toOption(traits.typeCons(name)) match {
      case Some(ti:TraitIndex) => toSet(ti.coercions)
      case None => Set()
    }

    // Get the instantiated coercion arrow.
    def instantiateArrow(c: Coercion): Option[LiftedCoercion] = {
      makeArrowFromFunctional(c).flatMap(arrow =>
        staticInstantiation(sargs,
                            arrow,
                            applyLifted = true,
                            applyUnlifted = false)
          .map(instArrow => (c, instArrow.asInstanceOf[ArrowType], arrow)))
    }

    // Get all the arrows that were found, once for a type without static arguments.
    if (sargs.isEmpty) traits.memoCoercionArrows(name)(coercions.flatMap(instantiateArrow))
    else coercions.flatMap(instantiateArrow)
  }

  /** Determines if T is substitutable for U. */
  def substitutableFor(t: Type, u: Type): Boolean =
    isTrue(analyzer.subtype(t, u)) || coercesTo(t, u)

  /**
   * The trait types without static parameters that define a coercion from T or
   * a supertype of T: the types T can be coerced to, found from T where
   * `getCoercionsTo` goes from the target.
   */
  def getCoercionTargetsFrom(t: Type): List[TraitType] =
    analyzer.kept[List[TraitType]](("targets", t), _ => true)(coercionTargets(t, _ => true))

  /**
   * The type of the given name that T is, extends or can be coerced to. The
   * default type of a numeral is known by its name, so that no other type is
   * asked whether the numeral converts into it.
   */
  def typeReachedFrom(t: TraitType, name: String): Option[TraitType] = {
    def named(u: TraitType) = u.getName.getText == name
    analyzer.kept[Option[TraitType]](("reached", t, name), _ => true) {
      analyzer.ancestors(t).toList.collect { case u: TraitType if named(u) => u }.headOption.
        orElse(coercionTargets(t, named).headOption)
    }
  }

  /** The types that T can be coerced to among those wanted; no other type is tested. */
  private def coercionTargets(t: Type, wanted: TraitType => Boolean): List[TraitType] =
    traits.coercingTraits.filter(_.staticParameters.isEmpty).flatMap { ti =>
      toOption(ti.typeOfSelf).flatMap(getTraitType).filter(wanted).filter { _ =>
        val arrows = toSet(ti.coercions).toList.flatMap(c => makeArrowFromFunctional(c))
        val sources = arrows.filter(a => !hasStaticParams(a)).map(_.getDomain)
        // A numeral's type reaches a coercion generic over its four numbers.
        def generic = Types.isNumeralType(t) &&
          arrows.exists(a => hasStaticParams(a) && Types.isNumeralType(a.getDomain) &&
                             inferStaticParams(a, t, None).isDefined)
        sources.exists(s => isTrue(analyzer.subtype(t, s))) || generic
      }
    }

  /**
   * Determine if T is substitutable for U. If T <: U, then return Some(None).
   * If T ~~> U and expr given, then return Some(Some(c)) where c is the
   * coercion of expr to type U. If T ~~> U and expr not given, then return
   * Some(None). Otherwise, return None.
   */
  def checkSubstitutable(t: Type,
                         u: Type,
                         expr: Option[Expr])
                         : Option[Option[CoercionInvocation]] = {
    if (isTrue(analyzer.subtype(t, u)))
      Some(None)
    else
      checkCoercion(t, u, expr)
  }

  /** Determines if T ~~> U. */
  def coercesTo(t: Type, u: Type): Boolean =
    analyzer.answered("coercesTo", t, u)(checkCoercion(t, u, None).isSome)

  /**
   * The prefix minus of the type U applied to an expression of type U, checked;
   * the type checker that owns this oracle sets it.
   */
  var negator: (Expr, Type) => Option[Expr] = (_, _) => None

  /**
   * Whether the expression names one of a numeral coercion's four numbers,
   * as a value of its body; the type checker that owns this oracle sets it.
   */
  var isNumber: Expr => Boolean = _ => false

  /**
   * Determines if e:T ~~> U and if so returns the FnRefs for that coercion.
   * A numeral outside the range of U, one of the library's bounded number
   * types, has none. A numeral has no sign: at a program's own type a
   * negative constant is the type's own prefix minus on the coercion of the
   * numeral as written, and a folded static expression reaches no coercion
   * from the numeral types (its default does, through defaultFits).
   */
  def buildCoercion(e: Expr, u: Type): Option[Expr] =
    if (NumeralConversion.outOfRange(e, u).isDefined) None
    else (e, u) match {
      // A tuple that holds a numeral converts element by element where it
      // stands: no numeral value exists to bind to a variable at run time.
      case (STupleExpr(SExprInfo(span, paren, _), es, None, Nil, inApp), STupleType(_, us, None, Nil))
          if es.size == us.size && es.exists(x => NumeralConversion.isNumeral(x) || isNumber(x)) =>
        val nes = es.zip(us).map { case (x, t) =>
          if (getType(x).exists(xt => isTrue(analyzer.subtype(xt, t)))) Some(x) else buildCoercion(x, t) }
        if (nes.forall(_.isDefined)) Some(STupleExpr(SExprInfo(span, paren, Some(u)), nes.map(_.get), None, Nil, inApp))
        else None
      case _ => buildNonTuple(e, u)
    }

  private def buildNonTuple(e: Expr, u: Type): Option[Expr] =
    NumeralNumbers.of(e) match {
      // One of a numeral coercion's four numbers converts where it stands into
      // a bounded number type that its place fixes, from its exact value; into
      // QQ by QQ's coercion from ZZ, its default.
      case _ if isNumber(e) && !NumeralConversion.numbersAsZZ.value && NumeralConversion.numberTarget(u).isDefined =>
        Some(NumeralConversion.numberAt(e, NumeralConversion.numberTarget(u).get))
      case nn if nn != null && !NumeralConversion.libraryTarget(u) && nn.kind == NumeralNumbers.Kind.STATIC => None
      // A negated numeral at a type whose constant the code generator does not
      // sign itself, a program's own type or QQ: the type's prefix minus on the
      // coercion of the numeral as written.
      case nn if nn != null && nn.kind == NumeralNumbers.Kind.NEGATED &&
                 (!NumeralConversion.libraryTarget(u) || !NumeralConversion.signedConstant(u)) =>
        val pos = NumeralConversion.positive(e)
        checkCoercion(getType(pos).get, u, Some(pos)).flatMap(o => o).flatMap(c => negator(c, u)).
          map(NumeralConversion.countsAsCoercion)
      case _ => checkCoercion(getType(e).get, u, Some(e)).flatMap(o => o)
    }

  /**
   * The refusal of a numeral at a program's own type that declares a
   * coercion from its numeral type: one whose where clause the numeral's four
   * numbers do not meet, and a negative constant at a type without a prefix
   * minus.
   */
  def numeralRefusal(e: Expr, u: Type): Option[String] = (NumeralNumbers.of(e), u) match {
    case (nn, ut: TraitType) if nn != null && nn.kind != NumeralNumbers.Kind.STATIC && !NumeralConversion.libraryTarget(u) =>
      val pos = if (nn.kind == NumeralNumbers.Kind.NEGATED) NumeralConversion.positive(e) else e
      val t = getType(pos).get
      val inferred = getCoercionsTo(u).toList.flatMap(lc => inferStaticParams(lc._2, t, None).map(a => (lc._1, a._2)))
      if (inferred.nonEmpty && inferred.forall(p => !whereHolds(p._1, p._2, toListFromImmutable(ut.getArgs))))
        Some("The numeral %s does not meet the where clause of the coercion to %s.".format(e.asInstanceOf[Expr] match {
          case i: IntLiteralExpr => i.getIntVal.toString
          case f: FloatLiteralExpr => f.getText
          case _ => e.toString }, ut.getName.getText))
      else if (nn.kind == NumeralNumbers.Kind.NEGATED && inferred.exists(p => whereHolds(p._1, p._2, toListFromImmutable(ut.getArgs))) &&
               checkCoercion(t, u, Some(pos)).flatMap(o => o).flatMap(c => negator(c, u)).isEmpty)
        Some("The numeral %s at %s needs a prefix minus on %s, which it does not declare.".format(e match {
          case i: IntLiteralExpr => i.getIntVal.toString
          case f: FloatLiteralExpr => f.getText
          case _ => e.toString }, ut.getName.getText, ut.getName.getText))
      else None
    case _ => None
  }

  /**
   * Whether the coercion's condition is met at its own static arguments, with those of its
   * where clause's variables, and at those of its type, the target's: each comparison of
   * sizes, as v < 256 or v < 2^(2^b) (SizeConditions.Sizes.standing), and each constraint on
   * a static parameter of the type. One on a parameter of its own bounds it, and a
   * constraint that is not built is not asked, as at a function.
   */
  def whereHolds(c: Coercion, sargs: List[StaticArg], target: List[StaticArg]): Boolean = {
    val where = whereClauseRead(c)
    if (where.isEmpty) return true
    val signature = Signature.of(c, where).get
    val params = toJavaList(signature.ofTrait ++ signature.own ++ Signature.variablesAtCall(where, c.parameters))
    val args = toJavaList(target ++ sargs)
    lazy val sizes = new SizeConditions.Sizes().bind(params, args)
    lazy val at = new StaticTypeReplacer(params, args)
    signature.condition.forall {
      case k: SizeCondition =>
        sizes.standing(k.constraint, () => toJavaList(analyzer.env.conditions)) == SizeConditions.Standing.MET
      case e: ExtendsCondition => isTrue(analyzer.subtype(at.replaceIn(e.tested), at.replaceIn(e.bound)))
      case _: UnreadCondition => true
    }
  }

  /** Determines if T ~~> U and possibly builds a coercion. */
  private def checkCoercion(t: Type,
                            u: Type,
                            expr: Option[Expr])
                            : Option[Option[CoercionInvocation]] = (t, u) match {
    case (t:UnionType, _) => checkCoercionUnion(t, u, expr)
    case (_, u:TraitType) => checkCoercionTrait(t, u, expr)
    case (_, u:TraitSelfType) => checkCoercion(t, u.getNamed, expr)
    case (t:TupleType, u:TupleType) => checkCoercionTuple(t, u, expr)
    // one argument for a domain with varargs, as subtyping reads it
    case (_, u@STupleType(_, _, Some(_), _)) =>
      checkCoercion(t, TypeAnalyzerUtil.disjunctFromTuple(u, 1), expr)
    // The type of a generic function taken as a value is instantiated, not coerced.
    case (t:ArrowType, u:ArrowType) if hasStaticParams(t) || hasStaticParams(u) => None
    case (t:ArrowType, u:ArrowType) => checkCoercionArrow(t, u, expr)
    case _ => None
  }


  /*
   * The union of {T_i} coerces to U if all of the following hold:
   * - any of the T_i can be coerced to U
   * - the remaining T_i are substitutable for U
   * - the T_i all exclude each other
   */
  private def checkCoercionUnion(t: UnionType,
                                 u: Type,
                                 maybeArg: Option[Expr])
                                 : Option[Option[CoercionInvocation]] = {
    val SUnionType(_, telts) = t

    // Check that all of the T_i exclude.
    if (!isTrue(analyzer.allExclude(telts))) return None

    // Get all the possible coercions from T_i to U.
    val tiCoercions = telts.map(checkSubstitutable(_, u, maybeArg))

    // Check that all of them were at least substitutable.
    if (tiCoercions.exists(_.isNone)) return None

    // If there's an arg, build the coercion. Otherwise just say yes: Some(None).
    val arg = maybeArg.getOrElse(return Some(None))
    val info = SExprInfo(NU.getSpan(arg), false, Some(u))
    Some(Some(SUnionCoercionInvocation(info, u, arg, telts, tiCoercions.map(_.get))))
  }


  private def checkCoercionTrait(t: Type,
                                 u: TraitType,
                                 maybeArg: Option[Expr])
                                 : Option[Option[TraitCoercionInvocation]] = {
    // Most arguments that a call offers a parameter do not coerce: that answer is asked once.
    if (maybeArg.isDefined && !coercesTo(t, u)) return None
    maybeArg match {
      case None => coercionFunction(t, u, None, _ => ()).map(_ => None)
      case Some(arg) =>
        // The function that the coercion calls depends on the two types alone, but for the place of
        // its reference, and is found once; where the coercions tie, each argument signals the tie.
        var tied = false
        val fn = analyzer.kept[FnRef](("coercion", t, u), fn => !tied && analyzer.wellFormed(List(fn))) {
          coercionFunction(t, u, maybeArg, tie => { tied = true; errors.signal(tie, arg) }).get.get
        }
        val span = NU.getSpan(arg)
        Some(Some(STraitCoercionInvocation(SExprInfo(span, false, Some(u)), arg, u, setSpan(fn, span).asInstanceOf[FnRef])))
    }
  }

  /**
   * The function of the trait type U that converts a value of type T, where one does: the reference
   * to it where the coercion is built for an argument, at the argument's place; `onTie` gets the
   * message where the coercions into U tie.
   */
  private def coercionFunction(t: Type,
                               u: TraitType,
                               maybeArg: Option[Expr],
                               onTie: String => scala.Unit)
                               : Option[Option[FnRef]] = {
    // Get a list of all the (coercion, arrow, inferred args, original arrow)
    // tuples that worked. The inferred args returned are only the unlifted
    // ones, as the lifted args are given in U.
    // The coercions are taken in the order of their declarations' places
    // (Span.comparePlaces), not in that of a hashed set (P-181).
    // They are found once for the two types, for the question whether T
    // coerces to U and for the coercion that is built then.
    val liftedSargs = toListFromImmutable(u.getArgs)
    lazy val allLiftedCoercions = getCoercionsTo(u).toList.
      sortWith((c, d) => Span.comparePlaces(NU.getSpan(c._1.ast), NU.getSpan(d._1.ast)) < 0)
    val coercionsAndArgs = analyzer.kept[List[(Coercion, ArrowType, List[StaticArg], ArrowType)]](("coercions", t, u),
        cs => analyzer.wellFormed(cs.flatMap(_._3))) {
      allLiftedCoercions flatMap { liftedCoercion =>
        inferStaticParams(liftedCoercion._2, t, None).filter(a => whereHolds(liftedCoercion._1, a._2, liftedSargs)) map { arrowAndSargs =>
          (liftedCoercion._1,
           arrowAndSargs._1,
           liftedSargs ++ arrowAndSargs._2, // Prepend the lifted static args.
           liftedCoercion._3)
        }
      }
    }
    if (coercionsAndArgs.isEmpty) return None
    else if (maybeArg.isNone) return Some(None)
    val arg = maybeArg.get
    val argSpan = NU.getSpan(arg)

    // Build app candidates and sort them to find the SMA, in a linear
    // extension of the partial order moreSpecificCandidate.
    val built = coercionsAndArgs.map { caa => {
      if (false) {
          AppCandidate(caa._2, caa._3, List(arg), None, None)
      } else {
          // Trying to fake an overloading to see if we can get the schema right
          // So far this breaks things, but why?
          val caa_ast = caa._1.ast
          AppCandidate(caa._2, caa._3, List(arg),
                  Some(NF.makeOverloading(caa_ast.getInfo,
                       caa_ast.getUnambiguousName,
                       caa_ast.getHeader.getName,
                       Some(caa._2),
                       Some(caa._4))), None)
          }
      }
    }.toList
    val order = new PartialOrder[AppCandidate](built, (c1, c2) =>
      moreSpecificCandidate(c1, c2)(this))
    val candidates = order.linear
    // A tie, the most specific candidates with a coercion met twice counted
    // once, is P-60's where the coercions into U cover the overlap of each
    // pair of it, and names the first by place; any other is an ambiguous
    // coercion (P-181).
    val coercionOf = built.zip(coercionsAndArgs)
    def caaOf(c: AppCandidate) = coercionOf.find(_._1 eq c).get._2
    val top = order.minimal.foldLeft(List[AppCandidate]())((ds, c) =>
      if (ds.exists(d => caaOf(d)._1 eq caaOf(c)._1)) ds else ds :+ c)
    if (top.size > 1) {
      val oracle = new OverloadingOracle()(analyzer)
      val tied = top.map(c => (caaOf(c)._1, caaOf(c)._2))
      def covered(f: Coercion, fa: ArrowType, g: Coercion, ga: ArrowType) =
        oracle.coversOverlap(fa, ga, allLiftedCoercions.collect {
          case (h, ha, _) if !(h eq f) && !(h eq g) && oracle.lteq(ha, fa) && oracle.lteq(ha, ga) => ha })
      if (!tied.forall(f => tied.forall(g => (f._1 eq g._1) || covered(f._1, f._2, g._1, g._2))))
        onTie(("Ambiguous coercion in coercion to %s: of the declarations applicable to an argument of type %s " +
               "only by coercion, none is more specific than every other: %s.").
              format(u, t, tied.map(_._2.toString).mkString("; ")))
    }
    val AppCandidate(bestArrow, bestSargs, _, bestOverload, bestFnl) = candidates.head
    val coercionId = makeCoercionId(u)
    
    // Make an overloading for each lifted coercion to U.
    val overloadings = coercionsAndArgs map { caa =>
      
      // Compute the name here using the import information, but use the span
      // from the original coercion decl.
      val coercionNameSpan = NU.getSpan(caa._1.ast.getUnambiguousName)
      val overloadingId = setSpan(coercionId, coercionNameSpan).asInstanceOf[Id]
      
      // Use coercionId as originalName -- no idea what the real name should be
      SOverloading(SSpanInfo(coercionNameSpan),
                   coercionId,
                   coercionId,
                   Some(caa._2),
                   Some(caa._4))
    }

    // Make a dummy functional ref.
    val fnRef = EF.makeFnRefHelpScala(argSpan,
                             false,
                             coercionId,
                             toJavaList(Nil),
                             toJavaList(overloadings),
                             toJavaList(overloadings),
                             bestOverload.get.getType,
                             bestOverload.get.getSchema)

    // Rewrite the FnRef so that it filters out dynamically unapplicable arrows.
    Some(Some(rewriteApplicand(fnRef, candidates, true).asInstanceOf[FnRef]))
  }

  private def checkCoercionTuple(t: TupleType,
                                 u: TupleType,
                                 maybeArg: Option[Expr])
                                 : Option[Option[TupleCoercionInvocation]] = {
    val (x@STupleType(_, xelts, xvar, _), y@STupleType(_, yelts, yvar, _)) = (t, u)

    // 1. X is not a subtype of Y.
    if (isTrue(analyzer.subtype(x, y))) return None

    // 2. If X has more elts, then create the coercions for them.
    if (xelts.length > yelts.length) return None
    var xCoercionElts = (xelts, yelts).zipped.map { (xelt, yelt) =>
      val maybeDummy = maybeArg.map(_ => makeDummyFor(xelt))
      checkSubstitutable(xelt, yelt, maybeDummy)
    }

    // 3. Check for same number of plain types if neither have varargs.
    if (xelts.length != yelts.length && yvar.isNone) return None

    // 4. Check varargs types, possibly appending X's vararg to the coercions.
    val xCoercionVararg =
      if (xvar.isDefined && yvar.isDefined) {
        val maybeDummy = maybeArg.map(_ => makeDummyFor(xvar.get))
        Some(checkSubstitutable(xvar.get, yvar.get, maybeDummy))
      } else
        None

    // 5. Check that remainder of X is substitutable for Y's varargs.
    val xCoercionsMoreElts =
      if (yvar.isDefined)
        xelts.drop(yelts.length).map { xelt =>
          val maybeDummy = maybeArg.map(_ => makeDummyFor(xelt))
          checkSubstitutable(xelt, yvar.get, maybeDummy)
        }
      else
        Nil

    // Combine all the possible coercions.
    val xMaybeCoercions = xCoercionElts ++ xCoercionsMoreElts
    if (xMaybeCoercions.exists(_.isNone)) return None
    val coercions = xMaybeCoercions.map(_.get)

    // Peel out the vararg coercion, checking for failure.
    val varargCoercion = xCoercionVararg match {
      case Some(None) => return None // vararg coercion failed
      case Some(Some(oc)) => Some(oc)
      case None => None
    }

    // Are we building a coercion?
    if (maybeArg.isNone) return Some(None)
    val arg = maybeArg.get
    val argSpan = NU.getSpan(arg)

    // Make the tuple coercion.
    Some(Some(STupleCoercionInvocation(SExprInfo(argSpan, false, Some(u)),
                                       arg,
                                       u,
                                       coercions,
                                       varargCoercion)))
  }

  private def checkCoercionArrow(t: ArrowType,
                                 u: ArrowType,
                                 maybeArg: Option[Expr])
                                 : Option[Option[ArrowCoercionInvocation]] = {

    val (SArrowType(_, a, b, teff, _, _), SArrowType(_, d, e, ueff, _, _)) = (t, u)
    // Get throws types.
    val c = toOption(teff.getThrowsClause).map(toList[Type]).getOrElse(List[Type]())
    val f = toOption(ueff.getThrowsClause).map(toList[Type]).getOrElse(List[Type]())

    // 1. A -> B throws C is not a subtype of D -> E throws F
    if (isTrue(analyzer.subtype(t, u))) return None

    // 2. D substitutable for A
    val dummyD = maybeArg.map(_ => makeDummyFor(d))
    val domainCoercion = checkSubstitutable(d, a, dummyD).getOrElse(return None)

    // 3. B substitutable for E
    val dummyB = maybeArg.map(_ => makeDummyFor(b))
    val rangeCoercion = checkSubstitutable(b, e, dummyB).getOrElse(return None)

    // 4. for all X in C, there is a Y in F such that X is substitutable for Y
    if (!c.forall(x => f.exists(y => substitutableFor(x, y)))) return None

    // Are we building a coercion?
    if (maybeArg.isNone) return Some(None)
    val arg = maybeArg.get
    val argSpan = NU.getSpan(arg)

    // Build the invocation node.
    Some(Some(SArrowCoercionInvocation(SExprInfo(argSpan, false, Some(u)),
                                       arg,
                                       u,
                                       domainCoercion,
                                       rangeCoercion)))
  }

}

/**
 * A numeral's conversions as the checker reads them: its default type, where
 * nothing fixes a type, ZZ32, or ZZ64 or ZZ when its value does not fit, and
 * RR64 with a radix point; a coercion of a numeral into its default type,
 * which ranks as no coercion wherever it is built; and a numeral outside the
 * range of the library's bounded number type that its place fixes, which has
 * no conversion there.
 */
object NumeralConversion {

  /** Whether the place's type is one the library declares: a numeral converts there by its value. */
  def libraryTarget(u: Type): Boolean = u match {
    case t: TraitType => toOption(t.getName.getApiName).exists(a => libraryApis(a.getText))
    case t: TraitSelfType => libraryTarget(t.getNamed)
    case _ => true
  }

  /** The numeral as written under a negative constant's minus, typed by its own numeral type. */
  def positive(e: Expr): Expr = e match {
    case i@SIntLiteralExpr(SExprInfo(span, paren, _), text, v) =>
      val p = SIntLiteralExpr(SExprInfo(span, paren, None), text.substring(1), v.negate)
      SIntLiteralExpr(SExprInfo(span, paren, Some(Types.numeralType(span, NumeralNumbers.of(p)))), text.substring(1), v.negate)
    case f@SFloatLiteralExpr(SExprInfo(span, paren, _), text, i, n, b, p) =>
      val q = SFloatLiteralExpr(SExprInfo(span, paren, None), text.substring(1), i, n, b, p)
      SFloatLiteralExpr(SExprInfo(span, paren, Some(Types.numeralType(span, NumeralNumbers.of(q)))), text.substring(1), i, n, b, p)
    case _ => e
  }

  /** Whether the expression is a numeral, as written or as the fold made it. */
  def isNumeral(e: Expr): Boolean = e match {
    case _: IntLiteralExpr | _: FloatLiteralExpr => true
    case _ => false
  }

  /** The name of a numeral's default type. */
  def defaultName(e: Expr): Option[String] = e match {
    case i: IntLiteralExpr => Some(Naming.integerDefault(i.getIntVal))
    case _: FloatLiteralExpr => Some("RR64")
    case _ => None
  }

  /** Whether the expression is a coercion of a numeral into its own default type. */
  def isDefault(e: Expr): Boolean = e match {
    case c: TraitCoercionInvocation =>
      defaultName(c.getArg).exists(_ == c.getToType.getName.getText) && libraryType(c.getToType)
    case _ => false
  }

  /** Whether the coercion is one the call needs: not a numeral's conversion into its default. */
  def counts(e: Expr): Boolean = (e.isInstanceOf[CoercionInvocation] && !isDefault(e)) || numberConversions.contains(e)

  /**
   * Whether a call is checked with a numeral coercion's numbers read as their
   * default, ZZ, so that none converts (Functionals.typedApplication).
   */
  val numbersAsZZ = new scala.util.DynamicVariable[Boolean](false)

  /** The bounded number types into which a numeral coercion's number converts where it stands. */
  private val numberTargetNames = Set("ZZ32", "ZZ64", "NN32", "NN64", "RR64", "RR32", "ZZ8", "ZZ16", "NN8", "NN16")

  /**
   * Whether u is a library number type whose constant the code generator
   * writes with its sign, as a JVM value: the integer and float types, not QQ.
   */
  def signedConstant(u: Type): Boolean = u match {
    case t: TraitSelfType => signedConstant(t.getNamed)
    case t: TraitType => t.getArgs.isEmpty && (numberTargetNames + "ZZ")(t.getName.getText) && libraryType(t)
    case _ => false
  }

  /**
   * Whether the numeral is exact at u, RR64 or RR32: an integer, or a numeral
   * with a radix point and no fraction, of at most 53 or 24 bits.
   */
  def exactFloat(e: Expr, u: Type): Boolean = {
    val bits = numberTarget(u).map(_.getName.getText) match {
      case Some("RR64") => 53
      case Some("RR32") => 24
      case _ => return false
    }
    e match {
      case i: IntLiteralExpr => i.getIntVal.abs.bitLength <= bits
      case f: FloatLiteralExpr => f.getNumerator.signum == 0 && f.getIntPart.abs.bitLength <= bits
      case _ => false
    }
  }

  /** The library's bounded number type that the place's type is, if it is one. */
  def numberTarget(u: Type): Option[TraitType] = u match {
    case t: TraitSelfType => numberTarget(t.getNamed)
    case t: TraitType if t.getArgs.isEmpty && numberTargetNames(t.getName.getText) && libraryType(t) => Some(t)
    case _ => None
  }

  /** The conversions of numbers that the checker builds, which rank as coercions a call needs. */
  private val numberConversions = java.util.Collections.synchronizedSet(
    java.util.Collections.newSetFromMap(new java.util.IdentityHashMap[Expr, java.lang.Boolean]()))

  /**
   * A conversion that is no coercion invocation, as a negated numeral's into
   * QQ, the type's prefix minus on the numeral's coercion, ranked as the
   * coercion that it makes: so truncate(-2.5) runs RR64's truncate, which
   * the numeral's default fits, not QQ's (P-173).
   */
  def countsAsCoercion(e: Expr): Expr = {
    numberConversions.add(e)
    e
  }

  /**
   * The number e converted where it stands into t: the reference typed at t,
   * which the code generator converts from the ZZ that holds the number.
   */
  def numberAt(e: Expr, t: TraitType): Expr = {
    val c = e match {
      case SVarRef(SExprInfo(span, paren, _), id, sargs, depth) => SVarRef(SExprInfo(span, paren, Some(t)), id, sargs, depth)
      case _ => e
    }
    numberConversions.add(c)
    c
  }

  private val libraryApis = Set("CompilerBuiltin", "CompilerLibrary", "FortressBuiltin", "FortressLibrary")

  /** Whether the trait type is one the library declares, not a program's of the same name. */
  private def libraryType(t: TraitType): Boolean =
    toOption(t.getName.getApiName).forall(a => libraryApis(a.getText))

  /**
   * The refusal of a numeral at a place of a bounded number type that cannot
   * hold it: an integer numeral outside ZZ32, ZZ64, NN32, NN64, ZZ8, ZZ16, NN8 or NN16, and a
   * numeral whose one rounding into RR64 or RR32 is an infinity.
   */
  def outOfRange(e: Expr, u: Type): Option[String] = outOfRangeAt(e, u).map(_._2)

  /**
   * The numeral that outOfRange refuses, the expression itself, an element of
   * a tuple at a tuple type, or a numeral in a result position of a join,
   * which converts where it stands (Functionals.joinInto); and the refusal.
   */
  def outOfRangeAt(e: Expr, u: Type): Option[(Expr, String)] = (e, u) match {
    case (STupleExpr(_, es, None, Nil, _), STupleType(_, us, None, Nil)) if es.size == us.size =>
      es.zip(us).flatMap { case (x, t) => outOfRangeAt(x, t) }.headOption
    case (SBlock(_, _, _, _, es), _) if es.nonEmpty => outOfRangeAt(es.last, u)
    case (SDo(_, List(front)), _) => outOfRangeAt(front, u)
    case (SAtomicExpr(_, body), _) => outOfRangeAt(body, u)
    case (STryAtomicExpr(_, body), _) => outOfRangeAt(body, u)
    case (SIf(_, clauses, Some(els)), _) => (clauses.map(_.getBody) :+ els).flatMap(outOfRangeAt(_, u)).headOption
    case (SCaseExpr(_, _, _, _, _, clauses, els), _) =>
      (clauses.map(_.getBody) ++ els.toList).flatMap(outOfRangeAt(_, u)).headOption
    // a finally clause, of type (), gives the try no value
    case (STry(_, body, catchC, _, _), _) =>
      val clauses = catchC.toList.flatMap { case SCatch(_, _, cs) => cs.map { case SCatchClause(_, _, b) => b } }
      (body :: clauses).flatMap(outOfRangeAt(_, u)).headOption
    case (SLetExpr(_, body), _) => outOfRangeAt(body, u)
    case (STypecase(_, _, clauses, els), _) =>
      (clauses.map(_.getBody) ++ els.toList).flatMap(outOfRangeAt(_, u)).headOption
    case (SLabel(_, name, body), _) =>
      var exits = List[Expr]()
      object finder extends Walker {
        override def walk(node: Any): Any = node match {
          case SExit(_, Some(t), Some(r)) if t.getText == name.getText => exits ::= r; super.walk(node)
          case _ => super.walk(node)
        }
      }
      finder(body)
      (body :: exits.reverse).flatMap(outOfRangeAt(_, u)).headOption
    case _ => numeralOutOfRange(e, u).map((e, _))
  }

  private def numeralOutOfRange(e: Expr, u: Type): Option[String] = (e, u) match {
    // the self parameter of a type's functional method, as at 300 + c
    case (_, t: TraitSelfType) => numeralOutOfRange(e, t.getNamed)
    case (i: IntLiteralExpr, t: TraitType) if libraryType(t) =>
      val name = t.getName.getText
      val v = i.getIntVal
      Option(Naming.integerRange(name)) match {
        case Some(r) if !r.holds(v) =>
          Some("The numeral %s is out of range for %s, whose values are %s to %s.".format(v, name, r.least, r.greatest))
        case Some(_) => None
        case None => roundsToInfinity(new java.math.BigDecimal(v), name).map(_ =>
          "The numeral %s rounds to infinity in %s.".format(v, name))
      }
    case (f: FloatLiteralExpr, t: TraitType) if libraryType(t) =>
      // The fraction is below one, so it does not carry the integer part past
      // the largest finite value's rounding boundary, an integer.
      roundsToInfinity(new java.math.BigDecimal(f.getIntPart), t.getName.getText).map(name =>
        "The numeral %s rounds to infinity in %s.".format(f.getText, name))
    case _ => None
  }

  private def roundsToInfinity(v: java.math.BigDecimal, name: String): Option[String] = name match {
    case "RR64" if v.doubleValue.isInfinite => Some(name)
    case "RR32" if v.floatValue.isInfinite => Some(name)
    case _ => None
  }

  /**
   * The refusals of each numeral with a radix point that the checked
   * component leaves at its own type, where nothing fixes one, so that it is
   * its default, RR64, and that rounds to an infinity there: a numeral
   * converts into its default by the conversion of a typed place, which
   * refuses it (P-173). A numeral that a coercion converts is the coercion's.
   */
  def infiniteDefaults(c: Component): List[(Node, String)] = {
    val refusals = scala.collection.mutable.ListBuffer[(Node, String)]()
    (c: Node).accept(new NodeDepthFirstVisitor_void {
      override def forTraitCoercionInvocation(x: TraitCoercionInvocation): scala.Unit = ()
      override def forFloatLiteralExprOnly(x: FloatLiteralExpr): scala.Unit =
        if (toOption(x.getInfo.getExprType).exists(com.sun.fortress.compiler.Types.isRadixPointNumeralType))
          roundsToInfinity(new java.math.BigDecimal(x.getIntPart), "RR64").foreach(name =>
            refusals += ((x, "The numeral %s rounds to infinity in %s.".format(x.getText, name))))
    })
    refusals.toList
  }

  /**
   * The refusals of a numeral coercion's numbers that do not fit where its
   * body converts them, read once every declaration of the checked component
   * is checked: for each numeral as written that the component converts into
   * a type of a program's own by that type's numeral coercion, declared in
   * the component, each number that the coercion's body converts into a
   * bounded number type, at the numeral's value of that number, refused at
   * the numeral's place. A coercion declared in another component is not
   * read: its compiled method raises IntegerOverflow where such a number
   * does not fit.
   */
  def numberRefusals(c: Component): List[(Node, String)] = {
    val own = numberUses(c)
    if (own.values.forall(_._2.isEmpty)) return Nil
    // Each numeral that the component converts by such a coercion, at its numbers.
    val refusals = scala.collection.mutable.ListBuffer[(Node, String)]()
    (c: Node).accept(new NodeDepthFirstVisitor_void {
      override def forTraitCoercionInvocationOnly(x: TraitCoercionInvocation): scala.Unit = {
        val point = x.getArg.isInstanceOf[FloatLiteralExpr]
        // A numeral as written at a program's type; at a library type a
        // numeral converts from its exact value, which outOfRange checks.
        if (!isNumeral(x.getArg) || libraryTarget(x.getToType) ||
            NumeralNumbers.of(x.getArg).kind != NumeralNumbers.Kind.WRITTEN) return
        val fn = x.getCoercionFn
        val names0 = toListFromImmutable(fn.getNames)
        val api = if (names0.size == 1) toOption(names0.head.getApiName) else toOption(fn.getOriginalName.getApiName)
        if (api.exists(_.getText != c.getName.getText)) return
        val (names, at) = own.get((fn.getOriginalName.getText, point)).getOrElse(return)
        val sargs = toListFromImmutable(fn.getStaticArgs)
        if (at.isEmpty || sargs.size < names.size) return
        val values = sargs.drop(sargs.size - names.size).map {
          case SIntArg(_, _, b: IntBase) => Some(b.getIntVal.getIntVal)
          case _ => None
        }
        if (values.exists(_.isEmpty)) return
        val numeral = x.getArg match {
          case i: IntLiteralExpr => i.getIntVal.toString
          case f: FloatLiteralExpr => f.getText
          case e => e.toString
        }
        for ((name, target) <- at) {
          val v = values(names.indexOf(name)).get
          val gives = "The numeral %s gives the coercion to %s the number %s = %s, which ".format(
            numeral, x.getToType.getName.getText, name, v)
          Option(Naming.integerRange(target)) match {
            case Some(r) if !r.holds(v) =>
              refusals += ((x, gives + "is out of range for %s, whose values are %s to %s.".format(target, r.least, r.greatest)))
            case Some(_) =>
            case None => roundsToInfinity(new java.math.BigDecimal(v), target).foreach(_ =>
              refusals += ((x, gives + "rounds to infinity in %s.".format(target))))
          }
        }
      }
    })
    refusals.toList
  }

  /**
   * Each lifted numeral coercion of the component, by its name and kind: the
   * names of its four numbers, and each number with the bounded number type
   * into which its body converts it, where no variable of the body hides it.
   */
  private def numberUses(c: Component): Map[(String, Boolean), (List[String], List[(String, String)])] = {
    val uses = scala.collection.mutable.Map[(String, Boolean), (List[String], List[(String, String)])]()
    toListFromImmutable(c.getDecls).foreach {
      case f: FnDecl if f.getBody.isSome && (NU.getName(f) match {
          case id: Id => com.sun.fortress.compiler.NamingCzar.isLiftedCoercionName(id.getText)
          case _ => false }) =>
        val pt = toListFromImmutable(f.getHeader.getParams) match {
          case List(p) => toOption(p.getIdType).collect { case t: Type if Types.isNumeralType(t) => t }
          case _ => None
        }
        pt.foreach { t =>
          val point = Types.isRadixPointNumeralType(t)
          val k = if (point) 4 else 3
          val sps = toListFromImmutable(f.getHeader.getStaticParams)
          if (sps.size >= k) {
            val names = sps.drop(sps.size - k).map(_.getName.getText)
            val bound = scala.collection.mutable.Set[String]()
            val at = scala.collection.mutable.ListBuffer[(String, String)]()
            (f.getBody.unwrap: Node).accept(new NodeDepthFirstVisitor_void {
              override def forVarRefOnly(x: VarRef): scala.Unit =
                if (x.getVarId.getApiName.isNone && x.getStaticArgs.isEmpty && names.contains(x.getVarId.getText))
                  toOption(x.getInfo.getExprType).flatMap(numberTarget).foreach(u =>
                    at += ((x.getVarId.getText, u.getName.getText)))
              override def forLValueOnly(x: LValue): scala.Unit = bound += x.getName.getText
              override def forParamOnly(x: Param): scala.Unit = bound += x.getName.getText
            })
            uses((NU.getName(f).asInstanceOf[Id].getText, point)) = (names, at.toList.filter(u => !bound(u._1)).distinct)
          }
        }
      case _ =>
    }
    uses.toMap
  }
}
