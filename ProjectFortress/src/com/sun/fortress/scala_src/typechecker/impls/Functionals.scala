/*******************************************************************************
    Copyright 2009,2011, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

 ******************************************************************************/

package com.sun.fortress.scala_src.typechecker.impls

import com.sun.fortress.compiler.Types
import com.sun.fortress.compiler.WellKnownNames
import com.sun.fortress.compiler.index._
import com.sun.fortress.exceptions._
import com.sun.fortress.exceptions.InterpreterBug.bug
import com.sun.fortress.exceptions.StaticError.errorMsg
import com.sun.fortress.nodes._
import com.sun.fortress.nodes_util.{ExprFactory => EF}
import com.sun.fortress.nodes_util.{NodeFactory => NF}
import com.sun.fortress.nodes_util.{NodeUtil => NU}
import com.sun.fortress.nodes_util.Span
import com.sun.fortress.nodes_util.SizeConditions
import com.sun.fortress.scala_src.nodes._
import com.sun.fortress.scala_src.useful.Lists._
import com.sun.fortress.scala_src.useful.Options._
import com.sun.fortress.scala_src.useful.PartialOrder
import com.sun.fortress.scala_src.useful.SExprUtil._
import com.sun.fortress.scala_src.useful.SNodeUtil._
import com.sun.fortress.scala_src.useful.STypesUtil._
import com.sun.fortress.scala_src.typechecker._
import com.sun.fortress.exceptions.StaticError
import com.sun.fortress.useful.{HasAt, NI}
import com.sun.fortress.repository.ProjectProperties
import com.sun.fortress.runtimeSystem.Naming
import com.sun.fortress.compiler.codegen.FnNameInfo
/**
 * Provides the implementation of cases relating to functionals and functional
 * application.
 *
 * This trait must be mixed in with an `STypeChecker with Common` instance
 * in order to provide the full type checker implementation.
 *
 * (The self-type annotation at the beginning declares that this trait must be
 * mixed into STypeChecker along with the Common helpers. This is what
 * allows this trait to implement abstract members of STypeChecker and to
 * access its protected members.)
 */
/** The kinds of dotted member that one lookup gathers: a call's dotted methods, a field
 *  read's getters, a field assignment's setters (traits.tex, "Method Declarations"). The
 *  kinds never share a name in a valid program (traits.tex:555, :573), so each is judged
 *  as the dotted methods are. */
object DottedKind {
  val Method = 0
  val Getter = 1
  val Setter = 2
}

trait Functionals { self: STypeChecker with Common =>

  // ---------------------------------------------------------------------------
  // HELPER METHODS ------------------------------------------------------------

  /**
   * Signal a static error for an application for which there were no applicable
   * functions.
   */
  protected def noApplicableFunctions(application: Expr,
                                      fn: Expr,
                                      fnType: Type,
                                      argType: Type) = {
    val kind = fn match {
      case _:FnRef => "function"
      case _:OpRef => "operator"
      case _ => ""
    }
    val argTypeStr = normalize(argType) match {
      case tt:TupleType => tt.getElements.toString
      case ty => if (fn.isInstanceOf[OpRef]) "[" + ty + "]" else ty
    }
    val message = fn match {
      case fn:FunctionalRef =>
        val name = fn.getOriginalName
        val sargs = fn.getStaticArgs
        if (sargs.isEmpty)
          "Call to %s %s has invalid arguments, %s".format(kind, name, argTypeStr)
        else
          "Call to %s %s with static arguments %s has invalid arguments, %s".format(kind, name, sargs, argTypeStr)
      case _ =>
        "Expression of type %s is not applicable to argument type %s.".format(normalize(fnType), argTypeStr)
      }
      signal(application, message)
    }

  /** Given a single argument expr, break it into a list of args. */
  def getArgList(arg: Expr): List[Expr] = arg match {
    case STupleExpr(_, exprs, _, _, _) => exprs
    case _:VoidLiteralExpr => Nil
    case _ => List(arg)
  }

  /**
   * Whether a call whose every argument is a type assumption selects, by its
   * chosen overloading, an abstract method: the assumed types are the call's
   * static and dynamic types, so that the selected declaration's body would
   * run, and it has none (type-annotation.tex, "Type Assumption"). A method is
   * abstract by its modifier, or where it has no body outside an api.
   */
  def selectsAbstractByAssumption(args: List[Expr], overloading: Option[Overloading]): Boolean =
    args.nonEmpty && args.forall(_.isInstanceOf[AsIfExpr]) &&
    overloading.toList.flatMap(o => env.getFnIndices(o.getUnambiguousName).getOrElse(Nil)).exists(isAbstractMethod)

  // A method of an api declares no body, and is abstract only by its modifier.
  def isAbstractMethod(fnl: Functional): Boolean = fnl match {
    // a getter or setter: its declaration, if it has one; a field's has a value
    case g: FieldGetterOrSetterMethod => toOption(g.fnDecl).exists(f =>
      NU.getMods(f).isAbstract || (f.getBody.isNone && !NU.getSpan(f).getFileName.endsWith(".fsi")))
    case m: HasSelfType => m.ast match {
      case f: FnDecl =>
        NU.getMods(f).isAbstract ||
        (f.getBody.isNone && !NU.getSpan(f).getFileName.endsWith(".fsi"))
      case _ => false
    }
    case _ => false
  }


  /**
   * Given a list of arguments, partition it into a list of eithers, where Left is checked and Right
   * is unchecked.
   */
  def partitionArgs(args: List[Expr]): Option[List[Either[Expr, FnExpr]]] = {
    val partitioned = args.map(checkExprIfCheckable)
    if (partitioned.exists(_.fold(getType(_).isNone, x => false)))
      None
    else
      Some(partitioned)
  }

  /**
   * Get the full argument type from the partitioned list of args, filling in with the bottom
   * arrow.
   */
  def getArgType(args: List[Either[Expr, FnExpr]]): Type = getArgType(args, NF.typeSpan)

  /** Same as other but provides a location for the span on the new type. */
  def getArgType(args: List[Either[Expr, FnExpr]], span: Span): Type = {
    val argTypes = args.map {
      case Left(e) => getType(e).get
      case Right(_) => Types.BOTTOM_ARROW
    }
    NF.makeMaybeTupleType(span, toJavaList(argTypes))
  }

  /**
   * Given an arrow type, an expected type context, and a list of partitioned args (where Left is
   * checked and Right is an unchecked arg (usually an anonymous function)), determine if the arrow is applicable to these args.
   * This method will infer static arguments on the arrow and parameter types on any FnExpr args.
   * The result is an AppCandidate, which contains the inferred arrow type, the list of static
   * args that were inferred, and the checked arguments.
   */
  def checkApplicable(preCandidate: PreAppCandidate,
                      context: Option[Type],
                      args: List[Either[Expr, FnExpr]],
                      mOpName: Option[Op],
                      coerce: Boolean = false,
                      promote: Option[List[StaticArg]] = None)
                     (implicit errorFactory: ApplicationErrorFactory)
                      : Either[AppCandidate, OverloadingError] = {
    val arrow = preCandidate.arrow

    // Make sure all uncheckable args correspond to arrow type params.
    zipWithDomain(args, arrow.getDomain).foreach {
      case (Right(_), pt) if !possiblyArrows(pt, getStaticParams(arrow)) =>
        return Right(errorFactory.makeNotApplicableError(arrow, args))
      case _ =>
    }

    // Infer lifted static params.
    val argType = getArgType(args)
    /* If we are checking an operator we need to get the name of the overloading in order
     * to check if it is a parametric operator
     */
    val mOpNames = mOpName match {
      case Some(opName) => 
        // If we are checking an operator the overloading in preCandidate should be some
        val PreAppCandidate(_, Some(ovName), _) = preCandidate // DRC breakpoint
        Some((opName, ovName.getOriginalName.asInstanceOf[Op]))
      case None => None
    }
    // The op parameter corresponding to a parametric operator must be lifted
    val (liftedArrow, liftedSargs) =
      inferLiftedStaticParams(arrow, argType, mOpNames).getOrElse{
        return Right(errorFactory.makeNotApplicableError(arrow, args))
      }

    // Are there static params? i.e., do we need more inference?
    val candidateOrError =
      if (hasStaticParams(liftedArrow))
        if (coerce || promote.isDefined)
          checkApplicableWithCoercion(liftedArrow, preCandidate, context, args, promote)
        else checkApplicableWithInference(liftedArrow, preCandidate, context, args) match {
          // A static argument that a numeral fixes at the numeral's own type is
          // left to the attempt with coercion, which reads the numeral by its
          // default, where that attempt can check the call: where no argument
          // is a function expression still unchecked.
          case Left(c) if args.forall(_.isLeft) && numeralFixesOwnType(c, args) =>
            Right(errorFactory.makeNotApplicableError(arrow, args))
          case r => r
        }
      else
        checkApplicableWithoutInference(liftedArrow, preCandidate, args)

    // If applicable, then inject the lifted static args into the result.
    // A declaration whose size condition is false at the call's static
    // arguments, or open and stated by no hypothesis, is not applicable.
    candidateOrError.left.map { c =>
      AppCandidate(c.arrow, liftedSargs ++ c.sargs, c.args, c.overloading, c.fnl)
    } match {
      case Left(c) => unmetCondition(arrow, liftedArrow, liftedSargs, c.sargs.drop(liftedSargs.size),
                                     preCandidate.overloading.exists(isConstructor(_))) match {
        case Some(msg) => Right(UnmetConditionError(arrow, c.sargs.drop(liftedSargs.size), msg))
        case None => Left(c)
      }
      case r => r
    }
  }

  /**
   * The first size condition of the arrow's declaration that the call does
   * not meet, as its message: one false at the static arguments, or one that
   * names a size still open and that no where clause around the call states
   * alike (the design's decision 2). None where every condition is met. At
   * an object's constructor, whose arrow carries the object's where clause,
   * the condition is decided as at a use of the object's type: an open one
   * where the instance is made.
   */
  def unmetCondition(arrow: ArrowType, liftedArrow: ArrowType,
                     liftedSargs: List[StaticArg], sargs: List[StaticArg],
                     atConstructor: Boolean = false): Option[String] =
    getWhere(arrow) match {
      case Some(SWhereClause(_, _, cs)) if cs.exists(SizeConditions.isCondition) =>
        val vals = new java.util.HashMap[String, java.math.BigInteger]()
        val exprs = new java.util.HashMap[String, IntExpr]()
        def bind(ps: List[StaticParam], as: List[StaticArg]) = if (ps.size == as.size) {
          SizeConditions.addBindings(vals, toJavaList(ps), toJavaList(as))
          ps.zip(as).foreach { case (p, SIntArg(_, _, e)) => exprs.put(p.getName.getText, e); case _ => }
        }
        bind(getStaticParams(arrow).filter(_.isLifted), liftedSargs)
        bind(getStaticParams(liftedArrow).filter(!_.isLifted), sargs)
        cs.filter(SizeConditions.isCondition).flatMap { c =>
          SizeConditions.decide(c, vals) match {
            case java.lang.Boolean.TRUE => None
            case java.lang.Boolean.FALSE => Some(SizeConditions.show(c, vals))
            case _ if SizeConditions.isClosed(c, vals) => Some(SizeConditions.explain(c, vals))
            case _ if atConstructor => None
            case _ =>
              val here = SizeConditions.substitute(c, exprs)
              if (analyzer.env.conditions.exists(h => SizeConditions.alike(h, here))) None
              else Some(SizeConditions.show(here, vals) + ", which nothing here states")
          }
        }.headOption
      case _ => None
    }

  /**
   * Why a reference to the overloading at these static arguments is refused,
   * where a size condition of its declaration is not met at them, as at a
   * call (unmetCondition). None also for a constructor, whose reference uses
   * its object's type (TypeWellFormedChecker), and for a functional method of
   * a generic type, whose lifted static parameters its call fixes.
   */
  def unmetAtReference(o: Overloading, sargs: List[StaticArg]): Option[OverloadingError] =
    if (isConstructor(o)) None
    else toOption(o.getSchema).filter(!getStaticParams(_).exists(_.isLifted)).flatMap(arrow =>
      unmetCondition(arrow, arrow, Nil, sargs).map(UnmetConditionError(arrow, sargs, _)))

  private def signalUnmetReference(fn: FunctionalRef, unmet: OverloadingError) =
    signal(fn, "Could not check reference to function %s\n    - %s".format(fn.getOriginalName, unmet))

  /**
   * Check that the arrow type is applicable to these args with static argument
   * inference and no coercion. An overloaded function value whose arrows give
   * more than one instance is refused at the arrow (ambiguousInstances).
   */
  def checkApplicableWithInference(
          arrow: ArrowType,
          preCandidate: PreAppCandidate,
          context: Option[Type],
          args0: List[Either[Expr, FnExpr]])
          (implicit errorFactory: ApplicationErrorFactory)
           : Either[AppCandidate, OverloadingError] = {

    val originalArrow = preCandidate.arrow
    val args = preDefault(arrow, context, args0)

    // Try to check the unchecked args, constructing a new list of
    // (checked, unchecked) arg pairs.
    def updateArgs(argsAndParam: (Either[Expr, FnExpr], Type))
                     : (Either[Expr, FnExpr], Option[BodyError]) = argsAndParam match {

      // This arg is checkable if there are no more inference vars
      // in the param type (which must be an arrow).
      case (Right(unchecked), paramType:ArrowType) =>
        if (hasInferenceVars(paramType.getDomain))
          (Right(unchecked), None)
        else {

          // Try to check the arg given this new expected type.
          inferFnExprParams(unchecked, paramType, false) match {
            // Move this arg out of unchecked and into checked.
            case Left(checked) => (Left(checked), None)
            // This arg might be checkable later, so keep going.
            case Right(bodyError) => (Right(unchecked), Some(bodyError))
          }

        }

      // If the parameter type is not an arrow, skip it.
      case (Right(unchecked), _) => (Right(unchecked), None)

      // Skip args that are already checked.
      case (Left(checked), _) => (Left(checked), None)
    }

    // Update all args until we have checked as much as possible.
    def recurOnArgs(args: List[Either[Expr, FnExpr]])
                    : Either[AppCandidate, OverloadingError] = {

      // Build the single type for all the args, inserting the least arrow
      // type for any that aren't checkable.
      val argType = getArgType(args)

      // Do type inference to get the inferred static args.
      val (resultArrow, sargs) =
        inferStaticParams(arrow, argType, context).getOrElse {
          return Right(errorFactory.makeNotApplicableError(originalArrow, args))
        }

      // Match up checked/unchecked args and param types and try to check the unchecked args,
      // constructing a new list of (checked, unchecked) arg pairs.
      val newArgsAndErrors = zipWithDomain(args, resultArrow.getDomain).
                               map(updateArgs)
      val (newArgs, maybeErrors) = (newArgsAndErrors).unzip

      // If progress was made, keep going. Otherwise return.
      if (newArgs.count(_.isRight) < args.count(_.isRight))
        recurOnArgs(newArgs)
      else {

        // If not all args were checked, gather the errors.
        if (newArgs.count(_.isRight) != 0) {
          return Right(makeOverloadingError(originalArrow,
                                            resultArrow.getDomain,
                                            newArgsAndErrors))
        }

        // If there are inference variables left, inform the user that there
        // wasn't enough context.  A size left unknown is an error only where it
        // reaches a type or a static argument of this call.
        if (hasInferenceVars(resultArrow) || hasSizeInferenceVars(sargs)) {
          val unfixedSize =
            if (hasSizeInferenceVars(sargs) && !hasInferenceVars(resultArrow.getDomain))
              Some(AppCandidate(resultArrow,
                                sargs,
                                newArgs.map(_.left.get),
                                preCandidate.overloading,
                                preCandidate.fnl))
            else None
          return Right(errorFactory.makeNoContextError(originalArrow, sargs, unfixedSize))
        }

        // We've reached a fixed point and all args are checked! The call
        // fits at one instance, unless an overloaded function value among the
        // args fits it at another too.
        val checked = newArgs.map(_.left.get)
        val candidate = AppCandidate(resultArrow,
                                     sargs,
                                     defaultAtUnfixedEach(checked, resultArrow.getDomain),
                                     preCandidate.overloading,
                                     preCandidate.fnl)
        def instance(types: List[Type]): Option[List[StaticArg]] =
          inferStaticParams(arrow, NF.makeMaybeTupleType(NF.typeSpan, toJavaList(types)), context).
            filter(r => !hasInferenceVars(r._1) && !hasSizeInferenceVars(r._2)).map(_._2)
        ambiguousInstances(arrow, zipWithDomain(checked.map(e => getType(e).get), arrow.getDomain), instance) match {
          case Some(instances) => Right(AmbiguousInstanceError(originalArrow, instances, candidate))
          case None => Left(candidate)
        }
      }
    }

    // Do the recursion to check the args. A declaration that a numeral's
    // default at a parameter of its default type makes applicable, and whose
    // size the call then leaves unknown, keeps that error, so that the call
    // is refused where the declaration is the most specific, not passed over
    // to a wider one (P-40).
    recurOnArgs(args)
  }

  /**
   * The instances at which a generic arrow fits a call, where they are more
   * than one. An arg that is an overloaded function value, whose type is an
   * intersection of arrow types, at a parameter whose type mentions a static
   * parameter of the arrow other than as its whole type, is taken at one of
   * its arrows at a time, and `instance` infers the static args from the arg
   * types so chosen. Within one arrow the rules of inference give one
   * instance; between the arrows no rule ranks the instances they give, so a
   * call that they give more than one is refused, and the call writes its
   * static arguments (P-181; inference.tex, "A reference to a generic
   * function", the mirror case). At a parameter whose whole type is a static
   * parameter, the value fixes it whole, at one instance. A value that is an
   * element of a tuple arg, at a tuple parameter of its size, is taken so too.
   * Each choice of one arrow for each such value is tried, or, past 64
   * choices, each choice of one arg with the other args whole. None where the
   * args give one instance.
   */
  private def ambiguousInstances(arrow: ArrowType,
                                 positions: List[(Type, Type)],
                                 instance: List[Type] => Option[List[StaticArg]])
                                : Option[List[List[StaticArg]]] = {
    val names: Set[IdOrOp] = getStaticParams(arrow).filter(!_.isLifted).map(_.getName).toSet
    def mentions(t: Type): Boolean = {
      var found = false
      object finder extends Walker {
        override def walk(node: Any): Any = node match {
          case n: VarType if names(n.getName) => found = true; node
          case n: IntRef if names(n.getName) => found = true; node
          case _ => super.walk(node)
        }
      }
      finder(t); found
    }
    // Each choice of one type of each list, a type whose list is empty
    // standing for itself.
    def product(lists: List[(List[Type], Type)]): List[List[Type]] =
      lists.foldRight(List(List[Type]())) { case ((ts, x), acc) =>
        for (t <- if (ts.isEmpty) List(x) else ts; m <- acc) yield t :: m }
    // The types that an arg's type stands for, one at a time: an overloaded
    // function value's arrows, or, for a tuple at a tuple parameter of its
    // size, each tuple of its elements' choices; Nil where it is taken whole.
    def arrows(a: Type, d: Type): List[Type] = (a, d) match {
      case (_, v: VarType) if names(v.getName) => Nil
      case (SIntersectionType(_, ts), _) if ts.size > 1 && ts.forall(_.isInstanceOf[ArrowType]) && mentions(d) => ts
      case (STupleType(_, as, None, Nil), STupleType(_, ds, None, Nil)) if as.size == ds.size =>
        val each = as.zip(ds).map { case (x, y) => arrows(x, y) }
        if (each.forall(_.isEmpty)) Nil
        else product(each.zip(as)).map(es => NF.makeTupleType(NU.getSpan(a), toJavaList(es)))
      case _ => Nil
    }
    val split = positions.map { case (a, d) => arrows(a, d) }
    if (split.forall(_.isEmpty)) return None
    val whole = positions.map(_._1)
    val choices =
      if (split.foldLeft(1L)((p, ts) => (p * (ts.size max 1)) min 65) <= 64) product(split.zip(whole))
      else split.zipWithIndex.flatMap { case (ts, i) => ts.map(t => whole.updated(i, t)) }
    def same(a: List[StaticArg], b: List[StaticArg]) = a.size == b.size && a.zip(b).forall {
      case (STypeArg(_, _, s), STypeArg(_, _, t)) => Formula.isTrue(analyzer.equivalent(s, t))
      case (s, t) => s.toString == t.toString
    }
    val distinct = choices.flatMap(instance).foldLeft(List[List[StaticArg]]()) { (ds, s) =>
      if (ds.exists(same(_, s))) ds else ds :+ s }
    if (distinct.size > 1) Some(distinct) else None
  }

  /**
   * Check that the arrow type is applicable to these args with static argument
   * inference and coercion. The static args are inferred from the args whose
   * parameter types mention a static parameter other than as the whole type,
   * and from the context. A type parameter that is the whole type of a
   * parameter and appears in no other parameter type takes the narrowest type,
   * under the coercion chapter's no-less-specific relation, among its args'
   * types, the types they coerce to, its declared bound and the intersection
   * of its upper bounds (its declared bound, Any if none, and what the context
   * requires), that each of its args is substitutable for; where numerals
   * alone fix it and no one type is narrowest, the numerals are read as ZZ32
   * (ZZ64 or ZZ by magnitude). Every
   * arg is then admitted against the instantiated parameter type by subtyping
   * or by a coercion. With `promote`, the static args inference by subtyping
   * found: only a type parameter they bind to a union is chosen again. An
   * overloaded function value whose arrows give more than one instance is
   * refused at the arrow, as without coercion (ambiguousInstances).
   */
  def checkApplicableWithCoercion(
          arrow: ArrowType,
          preCandidate: PreAppCandidate,
          context: Option[Type],
          args: List[Either[Expr, FnExpr]],
          promote: Option[List[StaticArg]])
          (implicit errorFactory: ApplicationErrorFactory)
           : Either[AppCandidate, OverloadingError] = {
    def notApplicable = Right(errorFactory.makeNotApplicableError(preCandidate.arrow, args))
    if (args.exists(_.isRight)) return notApplicable
    val checked = args.map(_.left.get)
    val params = getStaticParams(arrow).filter(!_.isLifted)
    // The order in which inferStaticParams returns the static args.
    val order = params.filter(_.getDominatesClause.isEmpty) ++ params.filterNot(_.getDominatesClause.isEmpty)
    val names: Set[IdOrOp] = params.map(_.getName).toSet
    val typeNames: Set[IdOrOp] = params.filter(_.getKind.isInstanceOf[KindType]).map(_.getName).toSet
    def mentioned(t: Type): Set[IdOrOp] = {
      var found = Set[IdOrOp]()
      object finder extends Walker {
        override def walk(node: Any): Any = node match {
          case n: VarType if names(n.getName) => found += n.getName; node
          case n: IntRef if names(n.getName) => found += n.getName; node
          case _ => super.walk(node)
        }
      }
      finder(t); found
    }
    def bare(d: Type): Option[IdOrOp] = d match {
      case v: VarType if typeNames(v.getName) => Some(v.getName)
      case _ => None
    }
    // An argument whose trait's comprises clause lists one type at where-clause
    // sizes (TypeAnalyzer.opensSizes) is opened once for the call, so that its
    // admission below meets the size its inference bound; a subtype check would
    // open it afresh.
    def opened(t: Type): Type = t match {
      case tt: TraitType if analyzer.opensSizes(tt) => analyzer.comprisedTypes(tt) match {
        case Some(cs) if cs.size == 1 => cs.head
        case _ => t
      }
      case _ => t
    }
    val argTypes = checked.map(e => opened(normalize(getType(e).get)))
    // A tuple argument at a parameter type that is a tuple of its size stands
    // element by element, so that a type parameter that is the whole type of
    // its elements, as T of (T, T), takes the narrowest type into which the
    // elements convert, as at parameters of type T.
    def flatten(a: Type, d: Type, e: Expr): List[(Type, Type, Expr)] = (a, d) match {
      case (STupleType(_, ts, None, Nil), STupleType(_, ds, None, Nil)) if ts.size == ds.size =>
        val es = e match {
          case STupleExpr(_, xs, None, Nil, _) if xs.size == ts.size => xs
          case _ => ts.map(_ => e)
        }
        ts.zip(ds).zip(es).flatMap { case ((t, x), y) => flatten(t, x, y) }
      case _ => List((a, d, e))
    }
    def flattenLike(a: Type, d: Type, x: Type): List[Type] = (a, d, x) match {
      case (STupleType(_, ts, None, Nil), STupleType(_, ds, None, Nil), STupleType(_, xs, None, Nil))
          if ts.size == ds.size && xs.size == ds.size =>
        ts.zip(ds).zip(xs).flatMap { case ((t, dd), xx) => flattenLike(t, dd, xx) }
      case _ => List(x)
    }
    val declared = zipWithDomain(argTypes, arrow.getDomain)
    val flat = declared.zip(checked).flatMap { case ((a, d), e) => flatten(a, d, e) }
    val positions = flat.map(p => (p._1, p._2))
    val flatChecked = flat.map(_._3)
    def flatDomain(dom: Type): List[Type] =
      declared.zip(zipWithDomain(checked, dom).map(_._2)).flatMap { case ((a, d), x) => flattenLike(a, d, x) }
    val numerals = zipWithDomain(checked, arrow.getDomain).map(p => isNumeral(p._1))
    val fixedElsewhere = positions.filter(p => bare(p._2).isEmpty).flatMap(p => mentioned(p._2)).toSet
    val chosen = positions.flatMap(p => bare(p._2)).distinct.filterNot(fixedElsewhere)
    def valueOf(sargs: List[StaticArg], n: IdOrOp): Option[Type] =
      order.zip(sargs).collectFirst { case (sp, STypeArg(_, _, t)) if sp.getName == n => t }
    def own(n: IdOrOp): List[(Type, Expr)] =
      positions.zip(flatChecked).collect { case ((t, d), e) if bare(d) == Some(n) &&
        !t.isInstanceOf[BottomType] && !hasInferenceVars(t) => (t, e) }
    // The types a chosen parameter may take: its args' types, the types they
    // coerce to, and its declared bound. None leaves it to its upper bounds.
    def named(n: IdOrOp): List[Type] = {
      val ts = own(n).map(_._1)
      val bound = params.find(_.getName == n).toList.
                    flatMap(sp => toListFromImmutable(sp.getExtendsClause)).
                    filter(b => b.isInstanceOf[TraitType] && mentioned(b).isEmpty &&
                                !Set("Object", "Any")(b.asInstanceOf[TraitType].getName.getText))
      val all = (ts ++ tupleMeeting(ts) ++ ts.flatMap(coercions.getCoercionTargetsFrom(_)) ++ bound).distinct
      // A numeral's own type is no static argument that the numeral fixes.
      if (own(n).exists(p => NumeralConversion.isNumeral(p._2))) all.filterNot(isNumeralType) else all
    }
    // A parameter that numerals alone fix, with no expected type, takes the
    // narrowest default that holds them all; where no candidate is found so,
    // it is chosen as any other parameter.
    def numeralsAlone(n: IdOrOp) = own(n).nonEmpty && own(n).forall(p => NumeralConversion.isNumeral(p._2))
    // The expected type fixes a type parameter only where the declared return
    // type mentions it other than as its whole type (inference.tex, "The
    // Static Arguments of a Call"), so idg(0.5) for idg[\T\](x: T): T takes
    // the numeral's default also at a declared QQ.
    val range = arrow.getRange
    def fixedByContext(n: IdOrOp) = context.isDefined && bare(range) != Some(n) && mentioned(range)(n)
    def byDefaultAt(n: IdOrOp) = numeralsAlone(n) && !fixedByContext(n)
    val byDefault = promote.isEmpty && chosen.exists(byDefaultAt)
    // Where the expected type fixes no static parameter, the attempt at the
    // numerals' default is made without it: the call's result is then held
    // against the expected type as any call's is, by subtyping or coercion.
    val contextFixesNone = !names.exists(fixedByContext)
    def choicesOf(useDefault: Boolean): List[List[Option[Type]]] = chosen.map { n =>
      promote match {
        case Some(sargs) => valueOf(sargs, n) match {
          case Some(_: UnionType) => None :: named(n).map(Some(_))
          case v => List(v)
        }
        case None if useDefault && byDefaultAt(n) => numeralDefault(own(n).map(_._2)).toList.map(Some(_))
        case None => None :: named(n).map(Some(_))
      }
    }
    if (promote.isDefined && !chosen.exists(n => valueOf(promote.get, n).exists(_.isInstanceOf[UnionType])))
      return notApplicable
    // Each combination of the choices. A type that some arg of its parameter
    // does not convert into gives no candidate, and is left out; where more
    // than 64 combinations are left, as for the three parameters of a pair of
    // triples, each parameter that has a narrowest type takes that one alone.
    def combosOf(choices: List[List[Option[Type]]]) = {
      def fits(n: IdOrOp, t: Type) = own(n).forall { case (a, e) =>
        (if (isNumeral(e)) isSubtype(a, t) else coercions.substitutableFor(a, t)) ||
        numeralJoinInto(e, t).orElse(coercions.buildCoercion(e, t)).orElse(defaultFits(e, t)).
          orElse(placedAt(e, t)).isDefined }
      val fitting = chosen.zip(choices).map { case (n, cs) => cs.filter(_.forall(fits(n, _))) }
      def alone(cs: List[Option[Type]]) = {
        val ts = cs.flatten
        ts.find(t => ts.forall(coercions.noLessSpecific(t, _))).map(t => List(Some(t))).getOrElse(cs)
      }
      val kept = if (fitting.map(_.size.toLong).product > 64) fitting.map(alone) else fitting
      if (kept.map(_.size.toLong).product > 64) None
      else Some(kept.foldRight(List(List[Option[Type]]())) { (cs, acc) => for (c <- cs; m <- acc) yield c :: m })
    }
    val combos = combosOf(choicesOf(byDefault)).getOrElse(return notApplicable)
    // The candidate that the types at the positions give: the args' own, or
    // an overloaded function value's taken at one of its arrows
    // (ambiguousInstances).
    def select(types: List[Type]): Option[AppCandidate] = {
      def attempt(combo: List[Option[Type]], useContext: Boolean = true): Option[AppCandidate] = {
        val pick = Map(chosen.zip(combo): _*)
        // Only the positions that fix a static parameter by subtyping, the
        // chosen types and the context constrain the inference.
        val tys = positions.zip(types).map { case ((_, d), a) => bare(d) match {
          case Some(n) => pick.getOrElse(n, None)
          case None => if (mentioned(d).isEmpty) None else Some(a)
        }}
        def constraint(inf: ArrowType, ops: Map[Op, Op]): CFormula =
          Formula.and(context.filter(_ => useContext).map(c => analyzer.subtype(inf.getRange, c)).toList ++
                      tys.zip(flatDomain(inf.getDomain)).collect { case (Some(t), d) => analyzer.subtype(t, d) })
        val (resultArrow, sargs) =
          inferStaticParamsHelper(arrow, constraint, false, true, true).getOrElse(return None)
        if (hasInferenceVars(resultArrow) || hasSizeInferenceVars(sargs)) return None
        val newArgs = zipWithDomain(checked.zip(argTypes), resultArrow.getDomain).map { case ((e, a), p) =>
          if (isSubtype(a, p)) defaultAtUnfixed(e, p)
          else numeralJoinInto(e, p).orElse(coercions.buildCoercion(e, p)).orElse(defaultFits(e, p)).
                 orElse(placedAt(e, p)).getOrElse(return None)
        }
        val newArgTypes = newArgs.zip(checked.zip(argTypes)).map { case (n, (e, a)) => if (n eq e) a else getType(n).get }
        if (!isSubtype(NF.makeMaybeTupleType(NF.typeSpan, toJavaList(newArgTypes)), resultArrow.getDomain)) return None
        Some(AppCandidate(resultArrow, sargs, newArgs, preCandidate.overloading, preCandidate.fnl))
      }
      val found = combos.flatMap(attempt(_, !(byDefault && contextFixesNone))) match {
        case Nil if byDefault =>
          combosOf(choicesOf(false)).getOrElse(return None).flatMap(attempt(_))
        case f => f
      }
      def noWider(a: AppCandidate, b: AppCandidate) = chosen.forall { n =>
        (valueOf(a.sargs, n), valueOf(b.sargs, n)) match {
          case (Some(s), Some(t)) => coercions.noLessSpecific(s, t)
          case _ => false
        }
      }
      def narrowest(cs: List[AppCandidate]) = cs.find(a => cs.forall(noWider(a, _)))
      narrowest(found).orElse {
        // A parameter that numerals alone fix, with no one type narrowest: the
        // numerals are read as ZZ32, or as ZZ64 or ZZ by magnitude. One that a
        // numeral and a typed value fix takes the type at which the two meet
        // (numeralMeeting), as an array literal's elements do: the numeral's
        // default, of the narrowest types that tie.
        val (byNumerals, mixed) = chosen.filter(n => own(n).exists(p => isNumeral(p._2))).
                                    partition(n => own(n).forall(p => isNumeral(p._2)))
        val readings = byNumerals.map(n => numeralReading(own(n).map(_._2)))
        val meetings = mixed.map(n => numeralMeeting(own(n).map(_._2)))
        if (byNumerals.isEmpty && mixed.isEmpty || (readings ++ meetings).exists(_.isEmpty)) None
        else narrowest(found.filter(c =>
               byNumerals.zip(readings.map(_.get)).forall { case (n, r) =>
                 valueOf(c.sargs, n).exists(coercions.substitutableFor(r, _)) } &&
               mixed.zip(meetings.map(_.get)).forall { case (n, m) =>
                 valueOf(c.sargs, n).exists(t => isSubtype(t, m) && isSubtype(m, t)) }))
      }
    }
    select(positions.map(_._1)) match {
      case Some(c) => ambiguousInstances(arrow, positions, ts => select(ts).map(_.sargs)) match {
        case Some(instances) => Right(AmbiguousInstanceError(preCandidate.arrow, instances, c))
        case None => Left(c)
      }
      case None => notApplicable
    }
  }

  /**
   * Whether the expression is a numeral, with or without a radix point, or a
   * size used as a value, which the checker types as one.
   */
  def isNumeral(e: Expr): Boolean = getType(e) match {
    case Some(t) => Types.isNumeralType(t)
    case None => false
  }

  /**
   * The type numerals are read as when nothing narrower fixes them: ZZ32, or
   * ZZ64 or ZZ when a numeral's value does not fit, and RR64 when one has a
   * radix point; the supertype or coercion target of the numeral type with
   * that name.
   */
  def numeralReading(es: List[Expr]): Option[Type] = {
    val big = es.collect { case l: IntLiteralExpr => l.getIntVal }
    val point = es.exists(e => getType(e).exists(Types.isRadixPointNumeralType))
    val name = if (point) "RR64" else Naming.integerDefault(big: _*)
    // The numeral types now carry each numeral's four numbers, so the targets
    // are found from one numeral's own type.
    val from = es.flatMap(e => getType(e).filter(Types.isNumeralType)).collect { case t: TraitType => t }.headOption.getOrElse(return None)
    (analyzer.ancestors(from).toList.collect { case t: TraitType => t } ++
     coercions.getCoercionTargetsFrom(from)).find(_.getName.getText == name)
  }

  /**
   * Check that the arrow type is applicable to these args without any static
   * argument inference. The resulting args may have coercions.
   */
  def checkApplicableWithoutInference(
          arrow: ArrowType,
          preCandidate: PreAppCandidate,
          args: List[Either[Expr, FnExpr]])
          (implicit errorFactory: ApplicationErrorFactory)
           : Either[AppCandidate, OverloadingError] = {
    
    val originalArrow = preCandidate.arrow

    // Gather up either-args and option-errors.
    val newArgsAndErrors = zipWithDomain(args, arrow.getDomain).map {

      // If `checked` is a subtype of the param type, use it. Otherwise, try to
      // build a coercion to the param type and use that. If it does not coerce
      // to the param type, this is a NotApplicableError.
      case (Left(checked), paramType) =>
        if (isSubtype(getType(checked).get, paramType))
          (Left(defaultAtUnfixed(checked, paramType)), None)
        else numeralJoinInto(checked, paramType).orElse(
             coercions.buildCoercion(checked, paramType)).orElse(defaultFits(checked, paramType)).orElse(
             placedAt(checked, paramType)) match {
          case Some(coercion) => (Left(coercion), None)
          case None =>
            return Right(errorFactory.makeNotApplicableError(originalArrow, args))
        }

      // For each unchecked FnExpr arg, try to infer its parameter type and
      // check it. We don't need to add coercions because arrow types don't have them.
      case (Right(unchecked), paramType:ArrowType) =>
        inferFnExprParams(unchecked, paramType, true).
          fold(checked => (Left(checked), None),
               err => (Right(unchecked), Some(err)))

      // Unchecked FnExpr arg with a non-arrow parameter type -- error.
      case (Right(unchecked), _) =>
        return Right(errorFactory.makeNotApplicableError(originalArrow, args))
    }

    // Make sure that all the args were checked. If any remain unchecked, gather
    // up all the inference errors into an overloading error.
    val (newArgs, maybeErrors) = arrow.getDomain match {
          case d:AnyType => (args.map {
                               case Left(e) => Left(defaultAtUnfixed(e, d))
                               case a => a
                             }, None)
          case _ => (newArgsAndErrors).unzip
        }
    if (newArgs.count(_.isRight) != 0) {
      Right(makeOverloadingError(originalArrow,
                                 arrow.getDomain,
                                 newArgsAndErrors))
    } else {

      // We need to make sure there are the right number of args for the domain.
      // Now that coercions are in place, we can simply check if the new arg
      // type is a subtype of the domain type.
      val argType = getArgType(newArgs)
      if (isSubtype(argType,arrow.getDomain) && (newArgs.size == args.size))
        Left(AppCandidate(arrow,
                          Nil,
                          newArgs.map(_.left.get),
                          preCandidate.overloading,
                          preCandidate.fnl))
      else
        Right(errorFactory.makeNotApplicableError(originalArrow, args))
    }
  }

  /**
   * Try to infer the parameter type on the given unchecked FnExpr. This will
   * check the expression, then return either the checked expression (possibly
   * applying a coercion) or a BodyError on failure.
   */
  def inferFnExprParams(unchecked: FnExpr,
                        paramType: ArrowType,
                        doCoercion: Boolean)
                       (implicit errorFactory: ApplicationErrorFactory)
                        : Either[Expr, BodyError] = {

    // Try to check the arg given this new expected type.
    val domain = paramType.getDomain
    val expectedArrow = NF.makeArrowType(NU.getSpan(paramType),
                                         domain,
                                         Types.ANY)
    val tryChecker = STypeCheckerFactory.makeTryChecker(this)
    val result : Option[Expr] =
      if (doCoercion)
        // Coercion is applied since we are passing in a type.
        tryChecker.tryCheckExpr(unchecked, expectedArrow)
      else
        // Coercion is NOT applied since we are passing in an option type.
        tryChecker.tryCheckExpr(unchecked, Some(expectedArrow))

    result match {
      case Some(checked) => Left(checked)
      case None =>
        Right(errorFactory.makeBodyError(unchecked,
                                         domain,
                                         tryChecker.getError.get))
    }
  }

  /**
   * Make an overloading error that collects up errors from uncheckable
   * arguments, or makes a NotApplicableError.
   */
  def makeOverloadingError(originalArrow: ArrowType,
                           infDomain: Type,
                           newArgsAndErrors: List[(Either[Expr, FnExpr], Option[BodyError])])
                          (implicit errorFactory: ApplicationErrorFactory)
                           : OverloadingError = {
    // For each unchecked arg, get its body error if it had one. If it did
    // not but the parameter type was an arrow, it is a parameter
    // inference error. Otherwise it is a not applicable error.
    val argsErrorsParams = zipWithDomain(newArgsAndErrors, infDomain)
    val fnErrors = argsErrorsParams flatMap {
      case ((Right(_), Some(bodyError)), _) => Some(bodyError)

      // If the parameter type is an inference variable or an arrow, then a
      // parameter could have been inferred but wasn't.
      case ((Right(unchecked), None), _:_InferenceVarType) =>
        Some(errorFactory.makeParameterError(unchecked))
      case ((Right(unchecked), None), _:ArrowType) =>
        Some(errorFactory.makeParameterError(unchecked))

      // If the parameter type was not one of those, then there is no FnExpr
      // parameter that could have made this applicable.
      case ((Right(_), None), _) =>
        return errorFactory.makeNotApplicableError(originalArrow, newArgsAndErrors.map(_._1))

      case ((Left(_), _), _) => None
    }
    errorFactory.makeFnInferenceError(originalArrow, fnErrors)
  }

  /**
   * The call that a reduction with generators desugars to,
   * __bigOperator(BIG OP(), clauses), where the reduction writes no static
   * argument of its big operator. Right is the call's candidates and type
   * where it is accepted: as it is written, where the big operator typed alone
   * has an instance and the call's type converts to the expected type; else
   * with the big operator's static argument written, as the reduction's
   * expected type, where the call so written is accepted and its type converts
   * to the expected type, and else as the type of the reduction's body. So a
   * big operator whose bound names its own static parameter, which has no
   * instance alone, is instantiated by the reduction's declared type or its
   * body, and a call that is accepted as written is not changed. Left is the
   * argument to check for the refusal where no form is accepted and the big
   * operator has no instance alone: with the body's type written, or else the
   * expected type, where the big operator has an instance at it. A static
   * argument is written only for a big operator with one static parameter, a
   * type, and only a type that meets its bounds. None for any other call.
   */
  private def reductionApplication(preCandidates: List[PreAppCandidate],
                                   arg: Expr,
                                   context: Option[Type],
                                   fallBackWithoutContext: Boolean)
                                  (implicit errorFactory: ApplicationErrorFactory)
                                   : Option[Either[Expr, (List[AppCandidate], Type)]] = {
    def bigOperator(pc: PreAppCandidate) = pc.overloading.exists(_.getOriginalName match {
      case id: Id => id.getText == WellKnownNames.bigOperator
      case _ => false
    })
    if (preCandidates.isEmpty || !preCandidates.forall(bigOperator)) return None
    arg match {
      case STupleExpr(info, List(op @ SOpExpr(opInfo, ref, Nil), clauses: FnExpr), None, Nil, inApp)
           if ref.getStaticArgs.isEmpty =>
        val tryChecker = STypeCheckerFactory.makeTryChecker(this)
        def writtenOp(t: Type): Expr =
          SOpExpr(opInfo, addStaticArgs(ref, List(NF.makeTypeArg(NU.getSpan(op), t, false))), Nil)
        def written(t: Type): Expr = STupleExpr(info, List(writtenOp(t), clauses), None, Nil, inApp)
        // The one static parameter, a type, of each declaration of the big
        // operator that takes no argument; a type fits where it meets the
        // bounds of one, which a written static argument is not checked
        // against.
        val params: List[StaticParam] = tryChecker.tryCheckExpr(ref) match {
          case Some(f: FunctionalRef) => toListFromImmutable(f.getNewOverloadings).flatMap {
            case SOverloading(_, _, _, Some(a @ SArrowType(_, STupleType(_, Nil, None, _), _, _, _, _)), _) =>
              getStaticParams(a) match {
                case List(sp) if !sp.isLifted && sp.getKind.isInstanceOf[KindType] => Some(sp)
                case _ => None
              }
            case _ => None
          }
          case _ => Nil
        }
        def instance(t: Type) = params.exists { sp =>
          object subst extends Walker {
            override def walk(node: Any): Any = node match {
              case v: VarType if v.getName == sp.getName => t
              case _ => super.walk(node)
            }
          }
          toListFromImmutable(sp.getExtendsClause).forall(b => isSubtype(t, subst(b).asInstanceOf[Type]))
        }
        def accepted(a: Expr) = (try {
          tryChecker.typedApplication(preCandidates, getArgList(a), context, None, fallBackWithoutContext)
        } catch { case _: StaticError => None }).filter(r => context.forall(coercions.substitutableFor(r._2, _)))
        def acceptedAt(t: Type) = if (instance(t)) accepted(written(t)) else None
        val alone = tryChecker.tryCheckExpr(op).isDefined
        (if (alone) accepted(arg) else None).map(Right(_)).orElse {
          val declared = context.filter(!hasInferenceVars(_))
          // A comprehension's expected type gives its big operator's instance
          // by its element type, a static argument of it, as List[\RR64\]
          // gives RR64; its body then has that type.
          def elementTypes: List[Type] = declared.toList.flatMap {
            case t: TraitType => toListFromImmutable(t.getArgs).collect { case ta: TypeArg => ta.getTypeArg }
            case _ => Nil
          }
          declared.flatMap(acceptedAt).orElse(elementTypes.to(LazyList).flatMap(acceptedAt).headOption).
            map(Right(_)).orElse {
            val body = reductionBodyType(preCandidates, clauses)
            body.flatMap(acceptedAt).map(Right(_)).orElse(
              if (alone) None else body.filter(instance).orElse(declared.filter(instance)).map(t => Left(written(t))))
          }
        }
      case _ => None
    }
  }

  /**
   * The type of the body of a reduction with generators, from its desugared
   * clauses fn (r, u) => __generate(g, r, fn x => u(body)): the clauses are
   * checked at the parameter type of a candidate of __bigOperator with each
   * of its static parameters at Any, and the type is that of the argument of
   * u, a numeral at its default.
   */
  private def reductionBodyType(preCandidates: List[PreAppCandidate], clauses: FnExpr): Option[Type] = {
    val unitName = toListFromImmutable(clauses.getHeader.getParams) match {
      case List(_, u) => u.getName.getText
      case _ => return None
    }
    val tryChecker = STypeCheckerFactory.makeTryChecker(this)
    preCandidates.to(LazyList).flatMap { pc =>
      val sps = getStaticParams(pc.arrow)
      val arrow: Option[Type] =
        if (sps.isEmpty) Some(pc.arrow)
        else if (sps.forall(sp => !sp.isLifted && sp.getKind.isInstanceOf[KindType]))
          staticInstantiation(sps.map(sp => NF.makeTypeArg(NU.getSpan(sp), Types.ANY, false)), pc.arrow)
        else None
      val checked = arrow.flatMap {
        case a: ArrowType => getTypeAt(a.getDomain, 1)
        case _ => None
      }.flatMap {
        case p: ArrowType =>
          tryChecker.tryCheckExpr(clauses, Some(NF.makeArrowType(NU.getSpan(p), p.getDomain, Types.ANY)))
        case _ => None
      }
      checked.flatMap { c =>
        var found: Option[Type] = None
        object finder extends Walker {
          override def walk(node: Any): Any = node match {
            case S_RewriteFnApp(_, SVarRef(_, id, _, _), a) if found.isEmpty && id.getText == unitName =>
              found = getType(a); node
            case _ => if (found.isEmpty) super.walk(node) else node
          }
        }
        finder(c)
        found
      }
    }.headOption
  }

  /**
   * A reference to a generic function where an arrow type is expected, as an
   * argument at a parameter of arrow type or the value of a variable declared
   * with one: the reference with the static arguments that make its type a
   * subtype of the arrow type. None where the reference writes its static
   * arguments, has several declarations or one without static parameters,
   * where the expected type is no arrow type, and where no instance is a
   * subtype of it. A static parameter that the arrow type does not fix, or a
   * size condition not met at the static arguments (unmetAtReference), is an
   * error, signalled on the reference as instantiated.
   */
  private def instantiatedReference(fn: FunctionalRef,
                                    overloadings: List[Overloading],
                                    expected: Option[Type]): Option[Expr] = {
    if (!fn.getStaticArgs.isEmpty) return None
    overloadings match {
      case List(o@SOverloading(info, name, origName, Some(ty: ArrowType), schema))
           if getStaticParams(ty).nonEmpty && getStaticParams(ty).forall(!_.isLifted) =>
        val arrow = expected.map(normalize) match {
          case Some(a: ArrowType) if !hasStaticParams(a) && !hasInferenceVars(a) => a
          case _ => return None
        }
        def constraint(inf: ArrowType, ops: Map[Op, Op]): CFormula = analyzer.subtype(inf, arrow)
        val (inst, sargs) = inferStaticParamsHelper(ty, constraint, false, true, false).getOrElse(return None)
        val open = getStaticParams(ty).zip(sargs).collect {
          case (sp, STypeArg(_, _, t)) if t.isInstanceOf[BottomType] || hasInferenceVars(t) => sp.getName
          case (sp, SIntArg(_, _, _: _InferenceVarInt)) => sp.getName
        }
        if (open.nonEmpty)
          signal(fn, ("A reference to the generic function %s takes its static arguments from the arrow type " +
                      "that receives it, and %s does not fix %s.").format(fn.getOriginalName, normalize(arrow),
                                                                         open.mkString(", ")))
        else unmetAtReference(o, sargs).foreach(signalUnmetReference(fn, _))
        Some(addType(addStaticArgs(addOverloadings(fn, List(SOverloading(info, name, origName, Some(inst), schema)), false),
                                   sargs),
                     inst))
      case _ => None
    }
  }

  /**
   * Type check the application of the given arrow candidates to the given arg.
   * This returns the statically applicable candidates (with their corresponding
   * inferred static args and updated arguments) with the most specific one at
   * the head. The resulting AppCandidates will contain the single arg as a
   * singleton list.
   */
  def checkApplication(preCandidates: List[PreAppCandidate],
                       arg: Expr,
                       context: Option[Type],
                       fallBackWithoutContext: Boolean)
                      (implicit errorFactory: ApplicationErrorFactory)
                       : Option[List[AppCandidate]] =
    typedApplicationOfArg(preCandidates, arg, context, fallBackWithoutContext).map(_._1)

  /** checkApplication with the call's type beside the candidates. */
  def typedApplicationOfArg(preCandidates: List[PreAppCandidate],
                            arg: Expr,
                            context: Option[Type],
                            fallBackWithoutContext: Boolean)
                           (implicit errorFactory: ApplicationErrorFactory)
                            : Option[(List[AppCandidate], Type)] = {

    // A reduction's desugared call is checked with its big operator's static
    // argument where it needs one; any other call, and a reduction that is
    // refused, using the args extrapolated from arg.
    val reduction = reductionApplication(preCandidates, arg, context, fallBackWithoutContext)
    val args = getArgList(reduction.flatMap(_.left.toOption).getOrElse(arg))
    val typed = reduction.flatMap(_.toOption).orElse(
      typedApplication(preCandidates, args, context, None, fallBackWithoutContext))

    // The value of a variable whose type is a generic function's, which no
    // arrow type instantiated: the call has no place for its static arguments.
    if (typed.exists(_._1.headOption.exists(c => c.overloading.isEmpty && c.sargs.nonEmpty))) {
      signal(errorFactory.app, "The applicand is the value of a generic function that no arrow type received: " +
                               "a reference to a generic function takes its static arguments from the arrow type " +
                               "that receives it, as the declared type of the variable it is bound to, or writes them.")
      return None
    }

    typed map { case (candidates, callType) =>

      // Combine the separated args back into a single arg in the resulting app
      // candidate.
      (candidates.map(_.mergeArgs(NU.getSpan(arg))), callType)
    }

  }

  /**
   * Type check the application of the given arrow candidates to the given args.
   * This returns the statically applicable candidates (with their corresponding
   * inferred static args and updated arguments) with the most specific one at
   * the head.
   *
   * The candidates are tried by subtyping without the context; failing that,
   * by subtyping with the context; failing that, with coercion and the
   * context; failing that, with coercion without it. So a candidate that fits
   * the call as it is is not passed over for one reached by coercion whose
   * result fits the context. An attempt by
   * subtyping counts only the candidates that fit without a coercion the call
   * needs, so that when none does, the attempt with coercion ranks every
   * candidate applicable with coercion, generic or not, a generic one on its
   * declared domain. An attempt is kept when the most specific candidate's
   * result converts to the context, so that a coercion of the result still
   * applies. A call no attempt accepts takes the first attempt with the
   * context that holds a candidate, and with `fallBackWithoutContext` the first
   * without it, so that the refusal is reported where and as it is without it. A
   * candidate inferred by subtyping whose static args bind a type parameter to
   * a union is instantiated by the promotion instead, and is ranked on its
   * declared domain with the promotion's coercions uncounted. A call with no
   * most specific candidate is an error when coercions are in the tie, unless
   * the tie is a numeral's, which the numeral read as ZZ32 settles.
   *
   * A call with a numeral argument is the exception to the order of the
   * attempts: where the attempt by subtyping is kept and its most specific
   * candidate leaves a numeral at a parameter that fixes no type for it, the
   * candidates that only the numerals' own coercions reach are compared with
   * it, and one whose declared parameter types lie strictly below its own, by
   * subtyping, is the call's (numeralAttempt). Where two declarations are not
   * ordered so, the one that the numeral's default fits stays.
   */
  def checkApplication(preCandidates: List[PreAppCandidate],
                       iargs: List[Expr],
                       context: Option[Type],
                       mOpName: Option[Op] = None,
                       fallBackWithoutContext: Boolean = false)
                      (implicit errorFactory: ApplicationErrorFactory)
                       : Option[List[AppCandidate]] =
    typedApplication(preCandidates, iargs, context, mOpName, fallBackWithoutContext).map(_._1)

  /**
   * checkApplication with the call's type beside the candidates: the most
   * specific candidate's return type, or, for a tie among declarations without
   * static parameters that fit the call without coercion, where no declaration
   * more specific than one of them that the call may run has static
   * parameters, the intersection of the tied candidates' return types. Such a tie arises where the argument's static
   * type sits between closed traits whose overlap other declarations cover;
   * the declaration that runs is below every tied one, and its return type
   * below each of theirs by the Return Type Rule.
   */
  def typedApplication(preCandidates: List[PreAppCandidate],
                       iargs: List[Expr],
                       context: Option[Type],
                       mOpName: Option[Op],
                       fallBackWithoutContext: Boolean)
                      (implicit errorFactory: ApplicationErrorFactory)
                       : Option[(List[AppCandidate], Type)] = {

    // Check all the checkable args and make sure they all have types.
    val args = partitionArgs(iargs).getOrElse(return None)
    // A numeral coercion's number is a ZZ, its default, at a call that a
    // declaration takes so; it converts where it stands only at a call that
    // none takes so (P-174).
    if (!NumeralConversion.numbersAsZZ.value && args.exists(_.left.toOption.exists(coercions.isNumber))) {
      val asZZ = NumeralConversion.numbersAsZZ.withValue(true) {
        try {
          STypeCheckerFactory.makeTryChecker(this).typedApplicationOfChecked(preCandidates, iargs, args, context,
                                                                             mOpName, fallBackWithoutContext, true)
        } catch { case _: StaticError => None }
      }
      if (asZZ.isDefined)
        return NumeralConversion.numbersAsZZ.withValue(true) {
          typedApplicationOfChecked(preCandidates, iargs, args, context, mOpName, fallBackWithoutContext, true)
        }
    }
    typedApplicationOfChecked(preCandidates, iargs, args, context, mOpName, fallBackWithoutContext, true)
  }

  /**
   * typedApplication over its args checked without an expected type. A
   * numeral that stands beside a value has the value's type
   * (besideValues), so the call is resolved as the call with a value of that
   * type in its place. The value counts only where the declaration so chosen
   * takes both at one type (atOneType): the 10 of 10^n does not stand at the
   * type of an n that the power takes at AnyIntegral. Where it does not
   * count, and in a call that no declaration takes with the numeral at its
   * type, the next nearest value decides. Where none does, or where that one
   * type is wider than the value's, as Any, the numeral goes to the most
   * specific declaration that its own conversion reaches, or else stays at
   * its default, as with no value beside it.
   */
  def typedApplicationOfChecked(preCandidates: List[PreAppCandidate],
                                iargs: List[Expr],
                                args: List[Either[Expr, FnExpr]],
                                context: Option[Type],
                                mOpName: Option[Op],
                                fallBackWithoutContext: Boolean,
                                retry: Boolean)
                               (implicit errorFactory: ApplicationErrorFactory)
                                : Option[(List[AppCandidate], Type)] = {
    // The call with the numerals at the types of the values given.
    type Places = List[Option[Beside]]
    def resolvedWith(checker: Functionals, places: Places) = {
      val placed = places.map(_.map(_.numeral))
      checker.resolvedApplication(preCandidates, iargs,
                                  args.zip(placed).map { case (a, p) => p.map(Left(_)).getOrElse(a) },
                                  args.zip(placed).map { case (a, p) => p.flatMap(_ => a.left.toOption) },
                                  context, mOpName, fallBackWithoutContext, retry)
    }
    val results = scala.collection.mutable.Map[List[Option[Type]], Option[(List[AppCandidate], Type)]]()
    def tried(places: Places) = results.getOrElseUpdate(places.map(_.map(_.valueType)),
      try { resolvedWith(STypeCheckerFactory.makeTryChecker(this), places) } catch { case _: StaticError => None })
    def sameDeclaration(a: AppCandidate, b: AppCandidate) =
      a.overloading.isDefined && a.overloading.map(_.getUnambiguousName) == b.overloading.map(_.getUnambiguousName)
    // The call decided with each numeral at the first of the values left to it.
    @scala.annotation.tailrec
    def decided(left: List[List[Beside]]): Option[(List[AppCandidate], Type)] = {
      val places = left.map(_.headOption)
      val none = places.forall(_.isEmpty)
      (if (none) None else tried(places)) match {
        case Some(atValues@(chosen :: _, _)) =>
          val apart = places.zipWithIndex.map { case (p, i) => p.exists(v => !atOneType(chosen, args, i, v.at)) }
          if (apart.contains(true))
            decided(left.zip(apart).map { case (vs, a) => if (a) vs.tail else vs })
          else {
            val params = zipWithDomain(args, chosen.arrow.getDomain).map(_._2)
            val rest = places.zipWithIndex.map { case (p, i) =>
              p.filterNot(v => params.lift(i).exists(u => isSubtype(v.valueType, u) && !isSubtype(u, v.valueType))) }
            if (rest == places) Some(atValues)
            else tried(rest) match {
              case r@Some((own :: _, _))
                   if sameDeclaration(own, chosen) || coercions.moreSpecificDeclared(schema(own), schema(chosen)) => r
              case _ => Some(atValues)
            }
          }
        case _ if left.exists(_.size > 1) => decided(left.map(vs => if (vs.size > 1) vs.tail else vs))
        case _ => resolvedWith(this, args.map(_ => None))
      }
    }
    decided(besideValues(args))
  }

  /**
   * Whether the candidate takes the args at positions i and j at one type: at
   * two parameters of one type, a type parameter of the declaration's own
   * being the same type only as itself, or at self and at a parameter whose
   * type lies below the trait that declares the method, as at
   * =(self, other: T) in Equality[\T\].
   */
  private def atOneType(c: AppCandidate, args: List[Either[Expr, FnExpr]], i: Int, j: Int): Boolean = {
    def paramsOf(domain: Type) = zipWithDomain(args, domain).map(_._2).lift
    val own = ownParams(schema(c))
    def ownAt(k: Int) = paramsOf(schema(c).getDomain)(k).collect { case v: VarType if own(v.getName) => v.getName }
    def below(t: Type, u: Type) = u match {
      case s: TraitSelfType => isSubtype(t, s.getNamed)
      case _ => false
    }
    if (ownAt(i).isDefined || ownAt(j).isDefined) ownAt(i) == ownAt(j)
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
      case Left(e) => foldedConstant(e) || resultLeaves(e).forall(NumeralConversion.isNumeral)
      case _ => false
    }
    def into(e: Expr, t: Type): Option[Expr] =
      if (foldedConstant(e)) (if (getType(e).exists(isSubtype(_, t))) Some(e) else placedAt(e, t))
      else numeralJoinInto(e, t).orElse(coercions.buildCoercion(e, t))
    def takes(v: Expr, e: Expr): Option[(Type, Expr)] = getType(v).map(normalize).flatMap {
      case s: TraitSelfType => Some(s.getNamed)
      case t => Some(t)
    }.flatMap { t =>
      into(e, t).map((t, _)).orElse(t match {
        case tt: TraitType if !coercions.getCoercionsTo(tt).exists(c => isNumeralType(c._2.getDomain)) =>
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

  /**
   * typedApplicationOfChecked for args whose numerals beside a value already
   * stand at the value's type, each of them in `written` as the program
   * writes it, from which it converts, exactly, into a parameter type that
   * is not that type. With `retry`, a call that no attempt keeps is tried by
   * the argument retry before the attempts' fallback.
   */
  private def resolvedApplication(preCandidates: List[PreAppCandidate],
                                  iargs: List[Expr],
                                  args: List[Either[Expr, FnExpr]],
                                  written: List[Option[Expr]],
                                  context: Option[Type],
                                  mOpName: Option[Op],
                                  fallBackWithoutContext: Boolean,
                                  retry: Boolean)
                                 (implicit errorFactory: ApplicationErrorFactory)
                                  : Option[(List[AppCandidate], Type)] = {

    // A candidate, with its declaration's arrow when it is compared on its
    // declared domain, and whether the promotion instantiated it.
    type Ranked = (AppCandidate, Option[ArrowType], Boolean)
    type Attempt = List[(Either[AppCandidate, OverloadingError], Option[ArrowType], Boolean)]
    def isUnion(sarg: StaticArg) = sarg match {
      case STypeArg(_, false, _: UnionType) => true
      case _ => false
    }
    def generic(pc: PreAppCandidate) = getStaticParams(pc.arrow).exists(!_.isLifted)

    // Filter the overloadings that are applicable, by subtyping or with
    // coercion. A candidate without static parameters is checked alike in
    // every attempt, so it is checked once.
    val plain = scala.collection.mutable.Map[Int, (Either[AppCandidate, OverloadingError], Option[ArrowType], Boolean)]()
    def check(pc: PreAppCandidate, ctx: Option[Type], coerce: Boolean, promote: Option[List[StaticArg]] = None) =
      checkApplicable(pc, ctx, args, mOpName, coerce, promote) match {
        case Left(c) if written.exists(_.isDefined) => fromWritten(c) match {
          case Some(w) => Left(w)
          case None => Right(errorFactory.makeNotApplicableError(pc.arrow, args))
        }
        case e => e
      }
    // The candidate with each numeral that stands at a value's type and that
    // the candidate converts further converted instead as the program writes
    // it: one conversion, from its exact value. None where the parameter type
    // takes no such numeral, since coercions do not chain (P-174).
    def fromWritten(c: AppCandidate): Option[AppCandidate] = {
      val ps = zipWithDomain(c.args, c.arrow.getDomain).map(_._2)
      if (c.args.size != args.size || ps.size != args.size) return Some(c)
      val as = c.args.zip(args).zip(written).zip(ps).map {
        case (((a, Left(e)), Some(w)), p) if !(a eq e) =>
          numeralJoinInto(w, p).orElse(coercions.buildCoercion(w, p)).orElse(placedAt(w, p)).getOrElse(return None)
        case (((a, _), _), _) => a
      }
      Some(AppCandidate(c.arrow, c.sargs, as, c.overloading, c.fnl))
    }
    def applicable(ctx: Option[Type], coerce: Boolean): Attempt = preCandidates.zipWithIndex.map { case (pc, i) =>
      if (getStaticParams(pc.arrow).isEmpty)
        plain.getOrElseUpdate(i, (check(pc, ctx, coerce), None, false))
      else check(pc, ctx, coerce) match {
        case Left(c) if !coerce && c.sargs.exists(isUnion) =>
          check(pc, ctx, false, Some(c.sargs.filter(!_.isLifted))) match {
            case Left(promoted) => (Left(promoted), Some(pc.arrow), true)
            case _ => (Left(c), None, false)
          }
        case Left(c) if coerce && generic(pc) => (Left(c), Some(pc.arrow), false)
        case e => (e, None, false)
      }
    }
    // The span of a candidate's declaration: its index entry's, or that of
    // its overloading's unambiguous name, which the declaration's span makes.
    // A candidate with neither, as an arrow of a variable's type, has none.
    def declarationSpan(c: Ranked): Option[Span] =
      c._1.fnl.flatMap(f => Option(f.getSpan)).orElse(c._1.overloading.map(o => NU.getSpan(o.getUnambiguousName)))
    // A candidate's place: its declaration's file, then its position there;
    // one without a declaration comes first. The candidates of an attempt are
    // in this order, which the sort keeps among those that neither precedes,
    // so that a tie's head is the program's, not the order of a hashed set of
    // declarations.
    def place(c: Ranked): (String, Int, Int) = declarationSpan(c) match {
      case Some(s) => (s.getFileName, s.getBegin.getLine, s.getBegin.column)
      case None => ("", 0, 0)
    }
    def candidatesOf(es: Attempt): List[Ranked] =
      es.collect { case (Left(c), d, p) => (c, d, p) }.sortBy(place)
    // A coercion the call needs, not one the promotion introduced, nor the
    // one that gave an arg of the call its type, a numeral beside a value.
    def converted(c: Ranked): List[(Expr, Option[Expr])] = {
      val as = c._1.args
      if (as.size == args.size) as.zip(args).map { case (a, e) => (a, e.left.toOption) }
      else as.map((_, None))
    }.filter { case (a, e) => !e.exists(_ eq a) && NumeralConversion.counts(a) }
    def counted(c: Ranked) = !c._3 && converted(c).nonEmpty
    // By the instances at the call, but not against the order of the declared
    // domains: a declaration with static parameters whose instance is the more
    // specific, as =/=[\T\](a: T, b: T) at ZZ32 beside Equality[\ZZ32\]'s
    // =/=(self, other: ZZ32), stays the less specific where its declared
    // domain holds the other's (P-45), as walk orders the two.
    def moreSpecific(a: Ranked, b: Ranked) = {
      def byInstance(a: Ranked, b: Ranked) =
        moreSpecificCandidate(a._1, b._1, a._2, b._2, !counted(a), !counted(b))
      def against(a: Ranked, b: Ranked) =
        !counted(a) && !counted(b) && ownParams(declaredOf(a)).nonEmpty && above(b, a)
      if (byInstance(a, b)) !against(a, b) else byInstance(b, a) && against(b, a)
    }
    // An attempt by subtyping holds the candidates that fit the call without a
    // coercion it needs; an attempt with coercion holds all it finds.
    def holds(es: Attempt, coerce: Boolean) =
      if (coerce) candidatesOf(es).nonEmpty else candidatesOf(es).exists(!counted(_))
    def paramTypes(c: Ranked) = zipWithDomain(c._1.args, c._1.arrow.getDomain).map(_._2)
    def sameTypes(a: List[Type], b: List[Type]) =
      a.size == b.size && a.zip(b).forall(p => Formula.isTrue(analyzer.equivalent(p._1, p._2)))
    // The candidates no other candidate is more specific than.
    def minimal(cs: List[Ranked]) = new PartialOrder[Ranked](cs, moreSpecific).minimal
    // The declaration that a candidate comes from, as it is declared: its
    // arrow before any static argument is inferred, a dotted method's with
    // the static parameters of the trait that declares it, and self at its
    // trait's type, as a functional method's self parameter has it in the
    // signature (FunctionalMethod.parameters).
    object atTrait extends Walker {
      override def walk(node: Any): Any = node match {
        case t: TraitSelfType if !t.getComprised.isEmpty =>
          new TraitSelfType(t.getInfo, t.getNamed, java.util.Collections.emptyList[NamedType]())
        case _ => super.walk(node)
      }
    }
    def declaredOf(c: Ranked): ArrowType = {
      val schema = c._1.overloading.flatMap(o => toOption(o.getSchema)).orElse(c._2).getOrElse(c._1.arrow)
      atTrait(c._1.fnl match {
        // a dotted member, getters and setters among them, at its declaration with its
        // trait's static parameters lifted, so that they are bound where it is compared
        case Some(m: Method) => makeArrowFromFunctional(m.originalMethod, true).getOrElse(schema)
        case _ => schema
      }).asInstanceOf[ArrowType]
    }
    def schemaOf(pc: PreAppCandidate): ArrowType =
      pc.overloading.flatMap(o => toOption(o.getSchema)).getOrElse(pc.arrow)
    // Whether a declaration with static parameters may run at the call: no
    // argument's type excludes its parameter type there, read with its static
    // parameters in scope.
    def mayRun(d: ArrowType): Boolean = {
      val within = analyzer.extend(getStaticParams(d), None)
      !zipWithDomain(args.map(_.left.toOption.flatMap(getType).getOrElse(Types.ANY)), d.getDomain).exists {
        case (t, p) => within.definitelyExcludes(t, p) }
    }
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
    // are known to hold every value of the tied ones' overlap.
    def dotted(c: Ranked) = c._1.fnl.exists(_.isInstanceOf[Method])
    def tieType(top: List[Ranked]): Option[Type] =
      if (top.size > 1 && !top.exists(counted) && !top.exists(dotted) &&
          top.forall(c => c._2.isEmpty && !c._3 && c._1.sargs.isEmpty && getStaticParams(declaredOf(c)).isEmpty) &&
          !top.forall(c => sameTypes(paramTypes(c), paramTypes(top.head))) &&
          !top.exists(c => top.exists(d => !(d eq c) && paramTypes(c).size == paramTypes(d).size &&
            paramTypes(c).zip(paramTypes(d)).exists(p => analyzer.definitelyExcludes(p._1, p._2)))) &&
          !preCandidates.exists { pc =>
            val d = schemaOf(pc)
            getStaticParams(d).nonEmpty &&
            top.exists(c => coercions.moreSpecificDeclared(d, declaredOf(c))) && mayRun(d)
          })
        Some(analyzer.meet(top.map(_._1.arrow.getRange)))
      else None
    // Of the most specific candidates, one declaration met twice, as through
    // an api and an import, counts once.
    def sameDeclaration(a: Ranked, b: Ranked) = (declarationSpan(a), declarationSpan(b)) match {
      case (Some(f), Some(g)) => f == g
      case _ => false
    }
    def distinctOf(top: List[Ranked]) =
      top.foldLeft(List[Ranked]())((ds, c) => if (ds.exists(sameDeclaration(_, c))) ds else ds :+ c)
    // The one that the rules order above every other: by its declaration's
    // parameter types as declared, self at its trait's type and a dotted
    // method's receiver among them, a declaration with static parameters on
    // its declared domain, with no static argument inferred
    // (overloading.tex, "Overloading Resolution"; P-45).
    def above(a: Ranked, b: Ranked) = coercions.moreSpecificDeclared(declaredOf(a), declaredOf(b))
    def decide(distinct: List[Ranked]): Option[Ranked] =
      if (distinct.size == 1) distinct.headOption
      else if (distinct.exists(counted)) None
      else distinct.find(c => distinct.forall(d => (d eq c) || above(c, d)))
    // Whether the trait or object named n extends the one named m, at any
    // depth.
    def inherits(n: Id, m: Id): Boolean = {
      var seen = Set[String]()
      var work = List(n)
      while (work.nonEmpty) {
        val t = work.head
        work = work.tail
        toOption(traits.typeCons(t)) match {
          case Some(ti: TraitIndex) =>
            val ps = toListFromImmutable(ti.extendsTypes).map(_.getBaseType).collect { case tt: TraitType => tt.getName }
            if (ps.exists(p => NU.nameString(p) == NU.nameString(m))) return true
            ps.foreach { p => if (!seen(NU.nameString(p))) { seen += NU.nameString(p); work = p :: work } }
          case _ =>
        }
      }
      false
    }
    // Whether a's declaration, with the modifier override, overrides b's: a
    // method or functional method of a type below b's declaring type, with
    // self at the same position. A call that both take has a receiver of a's
    // type, which does not inherit b's (traits.tex, "Method Declarations").
    def overrides(a: Ranked, b: Ranked): Boolean = (selfDeclaration(a), selfDeclaration(b)) match {
      case (Some((f, ft, fp)), Some((g, gt, gp))) =>
        f.mods.isOverride && fp == gp && f.isInstanceOf[FunctionalMethod] == g.isInstanceOf[FunctionalMethod] &&
        inherits(ft, gt)
      case _ => false
    }
    // A candidate's declaration as a method or functional method, with its
    // declaring trait and self's position: its index entry, or, for a call of
    // a functional method, the entry of the trait that its arrow's self type
    // names whose span is the candidate's declaration's.
    def selfDeclaration(c: Ranked): Option[(Functional, Id, Int)] = c._1.fnl match {
      case Some(f: HasSelfType) => Some((f.asInstanceOf[Functional], f.declaringTrait, f.selfPosition))
      case _ =>
        val span = declarationSpan(c)
        toOption(c._1.arrow.getMethodInfo).flatMap { mi =>
          (mi.getSelfType match {
            case t: TraitSelfType => t.getNamed
            case t => t
          }) match {
            case tt: TraitType => toOption(traits.typeCons(tt.getName)) match {
              case Some(ti: TraitIndex) =>
                com.sun.fortress.scala_src.useful.Sets.toSet(ti.functionalMethods.secondSet).find(m => span.exists(_ == m.getSpan)).
                  map(m => (m.asInstanceOf[Functional], m.declaringTrait, m.selfPosition))
              case _ => None
            }
            case _ => None
          }
        }
    }
    // A tie that the rules leave, which an override decides: of the tied
    // declarations without the ones that another of them overrides, the one
    // that the rules order above every other.
    def decideByOverride(distinct: List[Ranked]): Option[Ranked] = {
      val unhidden = distinct.filterNot(d => distinct.exists(c => !(c eq d) && overrides(c, d)))
      if (unhidden.size < distinct.size) decide(unhidden) else None
    }
    // The type of the call that the candidates resolve to: the decided
    // declaration's, else P-60's tie's, else the one an override decides,
    // else the first candidate no other is more specific than, or the first
    // where each has one more specific.
    def callType(cs: List[Ranked]): Type = {
      val top = minimal(cs)
      val distinct = distinctOf(top)
      decide(distinct).map(_._1.arrow.getRange).orElse(tieType(top)).
        orElse(decideByOverride(distinct).map(_._1.arrow.getRange)).
        getOrElse(top.headOption.getOrElse(cs.head)._1.arrow.getRange)
    }
    def kept(es: Attempt, coerce: Boolean) = holds(es, coerce) && context.forall(c =>
      coercions.substitutableFor(callType(candidatesOf(es)), c))
    // Each attempt: whether it is given the context, whether it coerces, and
    // the attempt itself.
    val attempts: List[(Boolean, Boolean, () => Attempt)] =
      if (context.isDefined)
        List((false, false, () => applicable(None, false)), (true, false, () => applicable(context, false)),
             (true, true, () => applicable(context, true)), (false, true, () => applicable(None, true)))
      else List((true, false, () => applicable(None, false)), (true, true, () => applicable(None, true)))
    val tried = attempts.to(LazyList).map { case (withContext, coerce, a) => (withContext, coerce, a()) }
    val keptAttempt = tried.find { case (_, coerce, a) => kept(a, coerce) }
    if (keptAttempt.isEmpty && retry)
      retypedApplication(preCandidates, iargs, args, context, mOpName, fallBackWithoutContext).
        foreach(r => return Some(r))
    val es = keptAttempt.map(_._3).getOrElse {
      // No attempt is kept: of the attempts with the context, or for a call
      // written f(x) of those without it, the first that holds a candidate,
      // whatever its result, else the first that finds more than one
      // instance (ambiguousInstances), and otherwise the first.
      val from = tried.filter(_._1 != (fallBackWithoutContext && context.isDefined))
      from.find { case (_, coerce, a) => holds(a, coerce) }.
        orElse(from.find(_._3.exists { case (Right(_: AmbiguousInstanceError), _, _) => true; case _ => false })).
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
    val numeralAt = args.zipWithIndex.collect { case (Left(e), i) if NumeralConversion.isNumeral(e) => (i, e) }
    def atDefaultType(e: Expr, t: Type) = t match {
      case tt: TraitType => tt.getArgs.isEmpty && NumeralConversion.defaultName(e).exists(_ == tt.getName.getText)
      case _ => false
    }
    def onlyNumerals(c: Ranked) =
      c._1.args.size == args.size && converted(c).forall(_._2.forall(NumeralConversion.isNumeral))
    def declared(c: Ranked) = c._2.getOrElse {
      val d = declaredOf(c)
      if (ownParams(d).isEmpty) c._1.arrow else d
    }
    def numeralAttempt: Option[Attempt] = keptAttempt match {
      case Some((withContext, false, a)) if numeralAt.nonEmpty =>
        val heads = minimal(candidatesOf(a).filter(!counted(_)))
        def open(h: Ranked) = {
          val ps = paramTypes(h)
          val own = ownParams(declaredOf(h))
          val written = if (own.isEmpty) ps else zipWithDomain(args, declaredOf(h).getDomain).map(_._2)
          def isOwn(i: Int) = written.lift(i) match {
            case Some(v: VarType) => own(v.getName)
            case _ => false
          }
          ps.size == args.size && numeralAt.exists { case (i, e) => !atDefaultType(e, ps(i)) || isOwn(i) }
        }
        if (!heads.exists(open)) None
        else {
          val below = applicable(if (withContext) context else None, true).filter {
            case (Left(c), d, p) =>
              val r = (c, d, p)
              counted(r) && onlyNumerals(r) &&
              heads.forall(h => coercions.moreSpecificDeclared(declared(r), declared(h)))
            case _ => false
          }
          if (below.isEmpty ||
              !context.forall(t => coercions.substitutableFor(callType(candidatesOf(below)), t))) None
          else Some(below)
        }
      case _ => None
    }

    // The call's candidates from an attempt, the most specific at the head.
    // With `quiet`, an attempt that does not resolve to one candidate signals
    // nothing and gives none.
    def resolved(es: Attempt, quiet: Boolean): Option[(List[AppCandidate], Type)] = {
    val candidates = candidatesOf(es)
    val overloadingErrors = es.collect { case (Right(e), _, _) => e }

    // If there were no candidates, report errors, and each numeral outside
    // the range of a parameter type that would take it.
    if (candidates.isEmpty) {
      if (quiet) return None
      errors.signal(errorFactory.makeApplicationError(overloadingErrors))
      signalNumeralRanges(preCandidates, args)
      return None
    }

    // Sort the arrows and instantiations to find the statically most
    // applicable. Then update each candidate's Overloading node. The sort and
    // the minimal candidates below read one order.
    val order = new PartialOrder[Ranked](candidates, moreSpecific)
    val sorted = order.linear

    // An overloading more specific than every candidate, whose size the call
    // does not fix, or whose instance no rule chooses, compared on its
    // declared domain, makes the call an error.
    val unfixed = overloadingErrors.filter {
      case NoContextError(_, _, Some(u)) => candidates.forall(c => moreSpecificCandidate(u, c._1, None, c._2, false, c._3))
      case AmbiguousInstanceError(d, _, u) => candidates.forall(c => moreSpecificCandidate(u, c._1, Some(d), c._2, false, c._3))
      case _ => false
    }
    if (!unfixed.isEmpty) {
      if (quiet) return None
      errors.signal(errorFactory.makeApplicationError(unfixed))
      return None
    }

    // Ensure that the head is the most specific: the one candidate no other
    // is more specific than.
    val top = order.minimal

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
    def numeralTie(): Option[Ranked] = {
      val exprs = args.map(_.left.toOption)
      val n = exprs.size
      if (top.exists(c => paramTypes(c).size != n)) return None
      def read(e: Expr) = isNumeral(e) || foldedConstant(e)
      if (!exprs.exists(_.exists(read))) return None
      val readings = (0 until n).toList.flatMap(i => exprs(i).filter(read).map(e =>
        (i, if (isNumeral(e)) numeralReading(List(e)) else getType(e))))
      if (readings.exists(_._2.isEmpty)) return None
      // The types a reading must fit at position i of a candidate.
      def targets(c: Ranked, i: Int, r: Type): List[Type] = {
        val bare = c._2.flatMap { d =>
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

    val distinct = distinctOf(top)
    val decided: Option[Ranked] = decide(distinct)
    // A candidate declared in the unit being checked.
    val unitFile = NU.getSpan(current.ast).getFileName
    def ofThisUnit(c: Ranked) = declarationSpan(c).exists(_.getFileName == unitFile)
    // A tie among declarations whose declared domains are equivalent, which
    // the No Duplicates Rule refuses: the overloading check judges it, and its
    // refusal is the one reported, since StaticChecker reports the errors of
    // the first stage that finds any.
    def duplicates(cs: List[Ranked]) = {
      val oracle = new com.sun.fortress.scala_src.overloading.OverloadingOracle()(analyzer)
      cs.forall(c => oracle.equiv(declaredOf(c), declaredOf(cs.head)))
    }

    val head: Option[Ranked] =
      if (top.size == 1) top.headOption
      else if (decided.isDefined) decided
      // A tie with coercions, whose candidates differ in their parameter
      // types, is the numeral's or an ambiguity.
      else if (top.nonEmpty && top.exists(counted) &&
               !top.forall(c => sameTypes(paramTypes(c), paramTypes(top.head))))
        numeralTie().orElse {
          if (!quiet) signalAmbiguity(top.map(c => c._2.getOrElse(c._1.arrow)), args)
          return None
        }
      // P-60's tie, typed by the intersection of its candidates' return
      // types, keeps the first in the order of place; so does a tie among
      // arrows that no declaration gives, as an intersection type's, and one
      // among duplicates.
      else if (top.isEmpty || tieType(top).isDefined || top.exists(declarationSpan(_).isEmpty) ||
               duplicates(distinct))
        sorted.headOption
      // A tie that an override decides; any other tie that the rules leave
      // is a static error, among the unit's own declarations as among
      // imported ones (P-181). Among the unit's own declarations, its error
      // is held: it waits for the overloading check, whose refusal of the
      // set, where it refuses one, is reported in its place (fork K1).
      else decideByOverride(distinct).orElse {
        if (!quiet) signalAmbiguity(distinct.map(declaredOf), args, top.exists(counted), top.forall(ofThisUnit))
        return None
      }
    Some((head.toList.map(_._1) ++ sorted.filterNot(c => head.exists(_ eq c)).map(_._1),
          (if (decided.isDefined) None else tieType(top)).getOrElse(head.getOrElse(sorted.head)._1.arrow.getRange)))
    }

    // The call's args, once they are converted into the type at which it
    // instantiates a declaration with static parameters, reach the most
    // specific declaration that takes them so, as a call of them does: n = i
    // for a ZZ64 and a ZZ32 runs ZZ64's own = and not =[\T\](a: T, b: T) at
    // ZZ64 (walk, OverloadedFunction.convertedCall).
    def asConverted(r: (List[AppCandidate], Type)): (List[AppCandidate], Type) = r match {
      case (c :: _, _) if c.args.size == args.size && ownParams(schema(c)).nonEmpty &&
                          converted((c, None, false)).nonEmpty =>
        val quiet: Functionals = STypeCheckerFactory.makeTryChecker(this)
        val reached = try {
          quiet.resolvedApplication(preCandidates, iargs, c.args.map(Left(_)), c.args.map(_ => None), context,
                                    mOpName, fallBackWithoutContext, false)
        } catch { case _: StaticError => None }
        reached match {
          case Some(s@(d :: _, _)) if coercions.moreSpecificDeclared(schema(d), schema(c)) => s
          case _ => r
        }
      case _ => r
    }
    numeralAttempt.flatMap(resolved(_, true)).orElse(resolved(es, false)).map(asConverted)
  }

  /** The static parameters of the declaration's own, not those of the trait that declares it. */
  private def ownParams(d: ArrowType): Set[IdOrOp] =
    getStaticParams(d).filter(!_.isLifted).map(_.getName).toSet[IdOrOp]

  /** The arrow of the candidate's declaration, as it is declared. */
  private def schema(c: AppCandidate): ArrowType =
    c.overloading.flatMap(o => toOption(o.getSchema)).getOrElse(c.arrow)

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
  private def retypedApplication(preCandidates: List[PreAppCandidate],
                                 iargs: List[Expr],
                                 args: List[Either[Expr, FnExpr]],
                                 context: Option[Type],
                                 mOpName: Option[Op],
                                 fallBackWithoutContext: Boolean)
                                (implicit errorFactory: ApplicationErrorFactory)
                                 : Option[(List[AppCandidate], Type)] = {
    val positions = args.zipWithIndex.collect { case (Left(c), i) if retypable(c) => i }.toSet
    if (positions.isEmpty || iargs.size != args.size) return None
    val tryChecker = STypeCheckerFactory.makeTryChecker(this)
    def same(a: Expr, b: Expr) = Formula.isTrue(analyzer.equivalent(getType(a).get, getType(b).get))
    def counted(byRetyped: Boolean) = preCandidates.flatMap { pc =>
      val domain =
        if (!hasStaticParams(pc.arrow)) { if (byRetyped) None else Some(pc.arrow.getDomain) }
        else {
          val tys = args.zipWithIndex.map {
            case (Left(e), i) if !positions(i) || writesStaticArgs(iargs(i)) => Some(getType(e).get)
            case (Left(e), i) if byRetyped && !e.isInstanceOf[FunctionalRef] => Some(getType(e).get)
            case _ => None
          }
          def constraint(inf: ArrowType, ops: Map[Op, Op]): CFormula =
            Formula.and(context.map(c => analyzer.subtype(inf.getRange, c)).toList ++
                        zipWithDomain(tys, inf.getDomain).collect { case (Some(t), d) => analyzer.subtype(t, d) })
          inferStaticParamsHelper(pc.arrow, constraint, false, true, true).map(_._1.getDomain)
        }
      domain.toList.flatMap { dom =>
        val params = zipWithDomain(args, dom).map(_._2)
        val newArgs = args.zipWithIndex.map {
          case (Left(c), i) if positions(i) && i < params.size && !hasInferenceVars(params(i)) =>
            Left(tryChecker.tryCheckExpr(iargs(i), Some(params(i))).filter(!same(_, c)).getOrElse(c))
          case (a, _) => a
        }
        if (newArgs.zip(args).forall { case (n, o) => n eq o }) Nil
        else (try {
          tryChecker.typedApplicationOfChecked(List(pc), iargs, newArgs, context, mOpName,
                                               fallBackWithoutContext, false)
        } catch { case _: StaticError => None }).
          filter(r => context.forall(coercions.substitutableFor(r._2, _))).toList.map(r => (pc, r))
      }
    }
    val found = counted(false) match {
      case Nil => counted(true)
      case some => some
    }
    def better(a: (PreAppCandidate, (List[AppCandidate], Type)), b: (PreAppCandidate, (List[AppCandidate], Type))) =
      (a eq b) || moreSpecificCandidate(a._2._1.head, b._2._1.head, Some(a._1.arrow), Some(b._1.arrow))
    found.filter(a => found.forall(better(a, _))) match {
      case List(best) => Some((best._2._1 ++ found.filterNot(_ eq best).map(_._2._1.head), best._2._2))
      case _ => None
    }
  }

  /**
   * An argument the retry checks again: a call whose checked form carries
   * static args. Where they are written, the check again gives the same
   * type, and the retry passes over the argument.
   */
  private def retypable(c: Expr): Boolean = c match {
    case f: FunctionalRef =>
      f.getStaticArgs.isEmpty && getType(f).exists(t => conjuncts(t).exists(hasStaticParams(_, true)))
    case S_RewriteFnApp(_, f: FunctionalRef, _) => !f.getStaticArgs.isEmpty
    case SOpExpr(_, f, _) => !f.getStaticArgs.isEmpty
    case m: MethodInvocation => !m.getStaticArgs.isEmpty
    case _ => false
  }

  /**
   * Whether an unchecked argument is a call that writes its static args, as
   * mk[\ZZ64\]() does. Such an argument instantiates a generic candidate in
   * the retry as any other argument does.
   */
  private def writesStaticArgs(e: Expr): Boolean = e match {
    case SJuxt(_, _, _, front::_, _, true) => writesStaticArgs(front)
    case SMathPrimary(_, _, _, front, _) => writesStaticArgs(front)
    case S_RewriteFnApp(_, f, _) => writesStaticArgs(f)
    case S_RewriteFnRef(_, _, sargs) => !sargs.isEmpty
    case f: FunctionalRef => !f.getStaticArgs.isEmpty
    case SOpExpr(_, f, _) => !f.getStaticArgs.isEmpty
    case m: MethodInvocation => !m.getStaticArgs.isEmpty
    case _ => false
  }

  /**
   * Signal that no candidate of a call is more specific than every other: of
   * a call with coercion, or of a tie that the rules leave among declarations
   * that fit it as it is (byCoercion false). A held error (held true) is
   * signalled through the log's hold, for StaticChecker to report only where
   * the overloading check refuses nothing.
   */
  private def signalAmbiguity(tied: List[ArrowType], args: List[Either[Expr, FnExpr]], byCoercion: Boolean = true,
                              held: Boolean = false)
                             (implicit errorFactory: ApplicationErrorFactory): scala.Unit = {
    val app = errorFactory.app
    if (app == null) {
      if (held) errors.hold(errorFactory.makeApplicationError(Nil))
      else errors.signal(errorFactory.makeApplicationError(Nil))
      return
    }
    val kind = app match {
      case S_RewriteFnApp(_, f: FunctionalRef, _) => "call to function %s".format(f.getOriginalName)
      case _: _RewriteFnApp => "function application"
      case o: OpExpr => "call to operator %s".format(o.getOp.getOriginalName)
      case m: MethodInvocation => "method invocation %s.%s".format(errorFactory.recvrType.getOrElse(""), m.getMethod)
      case f: FieldRef => "getter read %s.%s".format(errorFactory.recvrType.getOrElse(""), f.getField)
      case SAssignment(_, List(f: FieldRef), _, _, _) =>
        "setter assignment %s.%s".format(errorFactory.recvrType.getOrElse(""), f.getField)
      case o: SubscriptExpr => "call to subscript operator %s.%s".format(errorFactory.recvrType.getOrElse(""), o.getOp.unwrap)
      case _ => "call"
    }
    val msg =
      if (byCoercion)
        "Ambiguous coercion in %s: of the declarations applicable to an argument of type %s only by coercion, none is more specific than every other: %s.".
          format(kind, normalize(getArgType(args)), tied.map(_.toString).mkString("; "))
      else
        "Ambiguous %s: of the declarations applicable to an argument of type %s, none is more specific than every other: %s.".
          format(kind, normalize(getArgType(args)), tied.map(_.toString).mkString("; "))
    if (held) hold(app, msg) else signal(app, msg)
  }

  /**
   * A function expression applied where it stands, a parameter of which has
   * no written type: each such parameter typed as a binding is typed, one
   * name at its argument's static type as x = e gives it, its sizes kept,
   * and a tuple of names at the elements of the argument's tuple type as
   * (a, b) = e gives them (type-inference.tex, "Type Inference for
   * Components"). None for any other function, or where the argument has no
   * type or its type does not fit the parameters' form.
   */
  def typedWhereItStands(fn: Expr, arg: Expr): Option[Expr] = fn match {
    case SFnExpr(fi, SFnHeader(a, b, c, d, e, f, params, rt), body)
        if makeDomainType(params).isEmpty =>
      // the argument is checked again as the call's: a first check that
      // reports nothing
      val checkedArg = STypeCheckerFactory.makeTryChecker(this).tryCheckExpr(arg, None).map(defaultNumeral)
      checkedArg.flatMap(getType(_)).flatMap(t => addParamTypes(normalize(t), params)).
        map(typed => SFnExpr(fi, SFnHeader(a, b, c, d, e, f, typed, rt), body))
    case _ => None
  }

  /** Whether the type is a numeral's own type. */
  def isNumeralType(t: Type): Boolean =
    Types.isNumeralType(t)

  /**
   * The narrowest default type that holds every numeral of es: RR64 where one
   * has a radix point, its supertype or coercion target of that name, and
   * otherwise numeralReading's ZZ32, ZZ64 or ZZ by their values.
   */
  def numeralDefault(es: List[Expr]): Option[Type] =
    if (es.exists(_.isInstanceOf[FloatLiteralExpr])) {
      val from = es.collect { case f: FloatLiteralExpr => f }.flatMap(getType(_)).collect { case t: TraitType => t }.headOption
      from.flatMap(f => (analyzer.ancestors(f).toList.collect { case t: TraitType => t } ++
                         coercions.getCoercionTargetsFrom(f)).find(_.getName.getText == "RR64"))
    }
    else numeralReading(es)

  /** The numeral converted into the type t: as it is where it is one, else by its coercion. */
  private def numeralInto(e: Expr, t: Type): Option[Expr] =
    if (isSubtype(getType(e).get, t)) Some(e) else coercions.buildCoercion(e, t)

  /**
   * The expression with each numeral in its result positions converted into
   * its default: a numeral alone, each element of a tuple on its own, and the
   * branches of an if or case expression, or of a block's last expression,
   * all numerals, together, into the narrowest default that holds them all.
   * Any other expression is returned as it is: the default applies to a
   * numeral, never to an expression of a numeral's type.
   */
  def defaultNumeral(e: Expr): Expr = e match {
    case n if NumeralConversion.isNumeral(n) => numeralDefault(List(n)).flatMap(numeralInto(n, _)).getOrElse(n)
    case t@STupleExpr(SExprInfo(span, paren, _), es, None, Nil, inApp) =>
      val nes = es.map(defaultNumeral)
      if (nes.zip(es).forall(p => p._1 eq p._2) || nes.exists(getType(_).isEmpty)) t
      else STupleExpr(SExprInfo(span, paren, Some(NF.makeTupleType(span, toJavaList(nes.map(getType(_).get))))),
                      nes, None, Nil, inApp)
    case _ =>
      val leaves = resultLeaves(e)
      if (leaves.exists(NumeralConversion.isNumeral))
        numeralMeeting(leaves).flatMap(joinInto(e, _)).orElse(numeralsAtDefault(e, leaves)).getOrElse(e)
      else tupleJoin(e).getOrElse(e)
  }

  /**
   * A join whose numerals and typed values meet at no one type, as a String
   * beside 1: each numeral converts into the numerals' narrowest default, as
   * where nothing fixes a type (P-173), and the join's type is the join of
   * the typed values' types and that default.
   */
  private def numeralsAtDefault(e: Expr, leaves: List[Expr]): Option[Expr] = {
    val numerals = leaves.filter(NumeralConversion.isNumeral)
    if (numerals.exists(getType(_).isEmpty)) return None
    val typed = leaves.filter(l => !NumeralConversion.isNumeral(l) &&
                                   !getType(l).exists(_.isInstanceOf[BottomType]))
    val types = typed.map(l => getType(l).getOrElse(return None))
    numeralDefault(numerals).flatMap(d => joinInto(e, normalize(analyzer.join(types :+ d)), d))
  }

  /**
   * The one meeting rule where no expected type reaches a join, an aggregate
   * or a type parameter (basic/inference.tex, the whole type of an
   * expression; P-173): the narrowest type that holds each numeral and each
   * typed value of the results. Where every result is a numeral, their
   * narrowest default; else the join of the typed values where each numeral
   * converts into it, as a ZZ64 value beside 1 meets at ZZ64; else the
   * numerals' default where it holds each typed value. None where no such
   * type is found, or a result has no type: the results stay as they are. A
   * result of type Bottom, an exit or a throw, gives no value.
   */
  def numeralMeeting(leaves: List[Expr], more: List[Type] = Nil): Option[Type] = {
    val numerals = leaves.filter(NumeralConversion.isNumeral)
    // a numeral without a type is one whose check failed, as in a non-last
    // expression refused for its value, and is left as it is
    if (numerals.isEmpty || numerals.exists(getType(_).isEmpty)) return None
    val typed = leaves.filter(l => !NumeralConversion.isNumeral(l) &&
                                   !getType(l).exists(_.isInstanceOf[BottomType]))
    val types = typed.map(l => getType(l).getOrElse(return None)) ++ more
    val default = numeralDefault(numerals)
    if (types.isEmpty) return default
    val j = normalize(analyzer.join(types))
    def converts(t: Type) = numerals.forall(n => !isSubtype(getType(n).get, t) && coercions.buildCoercion(n, t).isDefined)
    if (!hasInferenceVars(j) && converts(j)) Some(j)
    else default.filter(d => types.forall(isSubtype(_, d))).orElse {
      // else the narrowest of the typed values' types, the default and the
      // types they coerce to, that every typed value is substitutable for and
      // every numeral converts into, as a type parameter's arguments meet
      // (inference.tex, "The Static Arguments of a Call"): an NN32 value
      // beside -1 meets at ZZ64
      val cands = (types ++ default.toList).flatMap(t => t :: coercions.getCoercionTargetsFrom(t)).
                    distinct.filter(t => !hasInferenceVars(t) && converts(t) &&
                                         types.forall(coercions.substitutableFor(_, t)))
      // a numeral whose conversions tie, as 2.5's into QQ and RR64, reads
      // its default (P-173)
      cands.find(c => cands.forall(coercions.noLessSpecific(c, _))).orElse(
        default.filter(d => cands.contains(d) && !cands.exists(c => c != d &&
          coercions.noLessSpecific(c, d) && !coercions.noLessSpecific(d, c))))
    }
  }

  /**
   * The narrowest type that typed values alone meet at, where their types
   * differ and none holds the others: among their types and the types they
   * coerce to, the narrowest that each is substitutable for, as a type
   * parameter's arguments meet (inference.tex, "The Static Arguments of a
   * Call"), so a ZZ32 beside a ZZ64 meets at ZZ64. None where one type holds
   * the others, or no such type is found.
   */
  def typedMeeting(types: List[Type]): Option[Type] = {
    val ts = types.distinct
    if (ts.size < 2 || ts.exists(hasInferenceVars) || ts.exists(t => ts.forall(isSubtype(_, t)))) return None
    val cands = ts.flatMap(t => t :: coercions.getCoercionTargetsFrom(t)).distinct.
                  filter(c => ts.forall(coercions.substitutableFor(_, c)))
    cands.find(c => cands.forall(coercions.noLessSpecific(c, _)))
  }

  /**
   * The tuple type at which tuples of one size meet, element by element: the
   * type that holds each, or the narrowest that typedMeeting gives, as a pair
   * of a ZZ64 and a ZZ32 beside one of a ZZ32 and a ZZ64 at (ZZ64, ZZ64).
   * None for other types, and where some elements meet at none.
   */
  private def tupleMeeting(types: List[Type]): Option[Type] = {
    val elements = types.map {
      case STupleType(_, es, None, Nil) if es.size > 1 => es
      case _ => return None
    }
    if (elements.size < 2 || elements.exists(_.size != elements.head.size)) return None
    val met = elements.transpose.map(ts =>
      ts.find(t => ts.forall(isSubtype(_, t))).orElse(tupleMeeting(ts)).orElse(typedMeeting(ts)).getOrElse(return None))
    Some(NF.makeTupleType(NU.getSpan(types.head), toJavaList(met)))
  }

  /**
   * A join whose every result is a tuple, each tuple's numerals at their
   * defaults: numerals of different values have different types, so the
   * branches meet at one type only once their numerals take their defaults.
   */
  private def tupleJoin(e: Expr): Option[Expr] = {
    def block(b: Block): Option[Block] = tupleJoin(b).map(_.asInstanceOf[Block])
    def same(ts: List[Type]): Option[Type] =
      if (ts.nonEmpty && ts.forall(t => isSubtype(t, ts.head) && isSubtype(ts.head, t))) Some(ts.head) else None
    def typed(x: Expr) = getType(x)
    def all[A](rs: List[Option[A]]): Option[List[A]] =
      if (rs.forall(_.isDefined)) Some(rs.map(_.get)) else None
    e match {
      case t: TupleExpr =>
        val d = defaultNumeral(t)
        if (d eq t) None else Some(d)
      case SBlock(SExprInfo(sp, p, _), loc, at, wd, es) if es.nonEmpty =>
        tupleJoin(es.last).flatMap(l => typed(l).map(ty => SBlock(SExprInfo(sp, p, Some(ty)), loc, at, wd, es.init :+ l)))
      case SDo(SExprInfo(sp, p, _), List(front)) =>
        block(front).flatMap(f => typed(f).map(ty => SDo(SExprInfo(sp, p, Some(ty)), List(f))))
      case SAtomicExpr(SExprInfo(sp, p, _), body) =>
        tupleJoin(body).flatMap(b => typed(b).map(ty => SAtomicExpr(SExprInfo(sp, p, Some(ty)), b)))
      case STryAtomicExpr(SExprInfo(sp, p, _), body) =>
        tupleJoin(body).flatMap(b => typed(b).map(ty => STryAtomicExpr(SExprInfo(sp, p, Some(ty)), b)))
      // a block's last element after a local declaration is the declaration's body
      case SLocalVarDecl(SExprInfo(sp, p, _), body, lhs, rhs) if !body.getExprs.isEmpty =>
        block(body).flatMap(b => typed(b).map(ty => SLocalVarDecl(SExprInfo(sp, p, Some(ty)), b, lhs, rhs)))
      case SLetFn(SExprInfo(sp, p, _), body, fns) if !body.getExprs.isEmpty =>
        block(body).flatMap(b => typed(b).map(ty => SLetFn(SExprInfo(sp, p, Some(ty)), b, fns)))
      case SIf(SExprInfo(sp, p, _), clauses, Some(els)) =>
        for (ne <- block(els);
             ncs <- { val rs = clauses.map { case SIfClause(i, t, b) => block(b).map(SIfClause(i, t, _)) }
                      if (rs.forall(_.isDefined)) Some(rs.map(_.get)) else None };
             ty <- same((ne :: ncs.map(_.getBody)).flatMap(typed(_))))
          yield SIf(SExprInfo(sp, p, Some(ty)), ncs, Some(ne))
      case SCaseExpr(SExprInfo(sp, p, _), param, cmp, eq, in, clauses, els) if clauses.nonEmpty =>
        for (ne <- all(els.toList.map(block));
             ncs <- all(clauses.map { case SCaseClause(i, m, b, o) => block(b).map(SCaseClause(i, m, _, o)) });
             ty <- same((ne ++ ncs.map(_.getBody)).flatMap(typed(_))))
          yield SCaseExpr(SExprInfo(sp, p, Some(ty)), param, cmp, eq, in, ncs, ne.headOption)
      // a finally clause, of type (), gives the try no value
      case STry(SExprInfo(sp, p, _), body, catchC, forbid, fin) =>
        for (nb <- block(body);
             nc <- catchC match {
               case None => Some(None)
               case Some(SCatch(i, name, cs)) =>
                 all(cs.map { case SCatchClause(ci, t, b) => block(b).map(SCatchClause(ci, t, _)) })
                   .map(ncs => Some(SCatch(i, name, ncs)))
             };
             ty <- same((nb :: nc.toList.flatMap { case SCatch(_, _, cs) => cs.map(_.getBody) }).flatMap(typed(_))))
          yield STry(SExprInfo(sp, p, Some(ty)), nb, nc, forbid, fin)
      case _ => None
    }
  }

  def numeralJoinInto(e: Expr, t: Type): Option[Expr] =
    if (NumeralConversion.isNumeral(e) || !numeralResult(e)) None else joinInto(e, t)

  /**
   * Whether some result position of the join is a numeral, or one of a
   * numeral coercion's four numbers, which converts where it stands as a
   * numeral does.
   */
  def numeralResult(e: Expr): Boolean = e match {
    case STupleExpr(_, es, None, Nil, _) => es.exists(numeralResult)
    case _ => resultLeaves(e).exists(n => NumeralConversion.isNumeral(n) || coercions.isNumber(n))
  }

  /**
   * The result positions of a join, each a value that the join can give: a
   * block's last expression, a do's one block, an atomic body, an if's or a
   * case's or a typecase's clauses and else, a try's block and catch clauses,
   * a label's body and the with value of each exit to it; any other
   * expression is its own one result.
   */
  def resultLeaves(e: Expr): List[Expr] = e match {
    case SBlock(_, _, _, _, es) if es.nonEmpty => resultLeaves(es.last)
    case SDo(_, List(front)) => resultLeaves(front)
    case SAtomicExpr(_, body) => resultLeaves(body)
    case STryAtomicExpr(_, body) => resultLeaves(body)
    // a block's last element after a local declaration is the declaration's body
    case SLetExpr(_, body) if !body.getExprs.isEmpty => resultLeaves(body)
    case SIf(_, clauses, Some(els)) => (els :: clauses.map(_.getBody)).flatMap(resultLeaves)
    case SCaseExpr(_, _, _, _, _, clauses, els) if clauses.nonEmpty => (els.toList ++ clauses.map(_.getBody)).flatMap(resultLeaves)
    case STypecase(_, _, clauses, els) if clauses.nonEmpty => (clauses.map(_.getBody) ++ els.toList).flatMap(resultLeaves)
    case STry(_, body, catchC, _, _) =>
      (body :: catchC.toList.flatMap { case SCatch(_, _, cs) => cs.map { case SCatchClause(_, _, b) => b } }).flatMap(resultLeaves)
    case SLabel(_, name, body) => resultLeaves(body) ++ exitValues(body, name).flatMap(resultLeaves)
    case _ => List(e)
  }

  /** The with values of the exits to the label name in its body. */
  private def exitValues(body: Expr, name: Id): List[Expr] = {
    var found = List[Expr]()
    object exits extends Walker {
      override def walk(node: Any): Any = node match {
        case SExit(_, Some(t), Some(r)) if t.getText == name.getText => found ::= r; walk(r); node
        case _ => super.walk(node)
      }
    }
    exits(body)
    found.reverse
  }

  /**
   * The join with each numeral, or number, in its result positions converted
   * into leaf, d unless given, each typed value that is not of type d coerced
   * into it, and its type d.
   */
  private def joinInto(e: Expr, d: Type, leaf: Type = null): Option[Expr] = {
    val into = if (leaf == null) d else leaf
    def joinInto(x: Expr, t: Type): Option[Expr] = Functionals.this.joinInto(x, t, if (t eq d) into else null)
    def block(b: Block): Option[Block] = joinInto(b, d).map(_.asInstanceOf[Block])
    def each[A](as: List[A], f: A => Option[A]): Option[List[A]] = {
      val rs = as.map(f)
      if (rs.forall(_.isDefined)) Some(rs.map(_.get)) else None
    }
    e match {
      case n if NumeralConversion.isNumeral(n) || coercions.isNumber(n) => numeralInto(n, into)
      case SBlock(SExprInfo(sp, p, _), loc, at, wd, es) =>
        joinInto(es.last, d).map(l => SBlock(SExprInfo(sp, p, Some(d)), loc, at, wd, es.init :+ l))
      case SDo(SExprInfo(sp, p, _), List(front)) =>
        block(front).map(f => SDo(SExprInfo(sp, p, Some(d)), List(f)))
      case SAtomicExpr(SExprInfo(sp, p, _), body) =>
        joinInto(body, d).map(b => SAtomicExpr(SExprInfo(sp, p, Some(d)), b))
      case STryAtomicExpr(SExprInfo(sp, p, _), body) =>
        joinInto(body, d).map(b => STryAtomicExpr(SExprInfo(sp, p, Some(d)), b))
      case SIf(SExprInfo(sp, p, _), clauses, Some(els)) =>
        for (ne <- block(els);
             ncs <- each(clauses, (c: IfClause) => c match {
               case SIfClause(i, t, b) => block(b).map(SIfClause(i, t, _)) }))
          yield SIf(SExprInfo(sp, p, Some(d)), ncs, Some(ne))
      case SCaseExpr(SExprInfo(sp, p, _), param, cmp, eq, in, clauses, els) =>
        for (ne <- each(els.toList, block);
             ncs <- each(clauses, (c: CaseClause) => c match {
               case SCaseClause(i, m, b, o) => block(b).map(SCaseClause(i, m, _, o)) }))
          yield SCaseExpr(SExprInfo(sp, p, Some(d)), param, cmp, eq, in, ncs, ne.headOption)
      case STry(SExprInfo(sp, p, _), body, catchC, forbid, fin) =>
        for (nb <- block(body);
             nc <- catchC match {
               case None => Some(None)
               case Some(SCatch(i, name, cs)) =>
                 each(cs, (c: CatchClause) => c match {
                   case SCatchClause(ci, t, b) => block(b).map(SCatchClause(ci, t, _)) })
                   .map(ncs => Some(SCatch(i, name, ncs)))
             })
          yield STry(SExprInfo(sp, p, Some(d)), nb, nc, forbid, fin)
      // a block's last element after a local declaration is the declaration's body
      case SLocalVarDecl(SExprInfo(sp, p, _), body, lhs, rhs) if !body.getExprs.isEmpty =>
        block(body).map(b => SLocalVarDecl(SExprInfo(sp, p, Some(d)), b, lhs, rhs))
      case SLetFn(SExprInfo(sp, p, _), body, fns) if !body.getExprs.isEmpty =>
        block(body).map(b => SLetFn(SExprInfo(sp, p, Some(d)), b, fns))
      case STypecase(SExprInfo(sp, p, _), bind, clauses, els) if clauses.nonEmpty =>
        for (ne <- each(els.toList, block);
             ncs <- each(clauses, (c: TypecaseClause) => c match {
               case STypecaseClause(i, n, m, b) => block(b).map(STypecaseClause(i, n, m, _)) }))
          yield STypecase(SExprInfo(sp, p, Some(d)), bind, ncs, ne.headOption)
      // a label's body, and the with value of each exit to it
      case SLabel(SExprInfo(sp, p, _), name, body) =>
        var all = true
        object exits extends Walker {
          override def walk(node: Any): Any = node match {
            case SExit(i, Some(t), Some(r)) if t.getText == name.getText =>
              joinInto(walk(r).asInstanceOf[Expr], d) match {
                case Some(nr) => SExit(i, Some(t), Some(nr))
                case None => all = false; node
              }
            case _ => super.walk(node)
          }
        }
        val withExits = exits(body).asInstanceOf[Block]
        if (!all) None else block(withExits).map(b => SLabel(SExprInfo(sp, p, Some(d)), name, b))
      // an exit or a throw gives the join no value
      case x if getType(x).exists(_.isInstanceOf[BottomType]) => Some(x)
      // a tuple converts element by element, each element where it stands
      case t@STupleExpr(SExprInfo(sp, p, _), es, None, Nil, inApp) => d match {
        case STupleType(_, ds, None, Nil) if ds.size == es.size =>
          val nes = es.zip(ds).map { case (x, xt) =>
            if (numeralResult(x)) joinInto(x, xt)
            else if (getType(x).exists(isSubtype(_, xt))) Some(x)
            else coercions.buildCoercion(x, xt) }
          if (nes.forall(_.isDefined)) Some(STupleExpr(SExprInfo(sp, p, Some(d)), nes.map(_.get), None, Nil, inApp))
          else None
        case _ => if (getType(t).exists(isSubtype(_, d))) Some(t) else None
      }
      // a result that the join's own typing coerced into its winner, as a
      // numeral or a ZZ32 variable beside a number into ZZ: its own value,
      // converted or coerced into d where it stands
      case c: CoercionInvocation if getType(c.getArg).isDefined => numeralInto(c.getArg, into)
      // a result that already has the type stays as it is
      case x if !NumeralConversion.isNumeral(x) && !numeralResult(x) && getType(x).exists(t => isSubtype(t, d)) => Some(x)
      // a typed value of another type is coerced into it where it stands
      case x if !NumeralConversion.isNumeral(x) && !numeralResult(x) && getType(x).isDefined => coercions.buildCoercion(x, d)
      case _ => None
    }
  }

  /** Whether a numeral's default could change the expression. */
  private def mayDefault(e: Expr): Boolean = e match {
    case _: IntLiteralExpr | _: FloatLiteralExpr | _: TupleExpr | _: If | _: CaseExpr | _: Do |
         _: Typecase | _: Label | _: Try | _: Block | _: AtomicExpr | _: TryAtomicExpr | _: LetExpr => true
    case _ => false
  }

  def defaultAtUnfixed(e: Expr, p: Type): Expr =
    if (!mayDefault(e) || isNumeralType(p)) e
    else {
      val d = defaultNumeral(e)
      if ((d ne e) && getType(d).exists(isSubtype(_, p))) d else e
    }

  /** defaultAtUnfixed for each argument at its parameter type. */
  private def defaultAtUnfixedEach(args: List[Expr], domain: Type): List[Expr] =
    if (!args.exists(mayDefault)) args
    else {
      val ps = zipWithDomain(args, domain)
      if (ps.size != args.size) args else ps.map { case (e, p) => defaultAtUnfixed(e, p) }
    }

  def defaultFits(e: Expr, p: Type): Option[Expr] =
    if (!mayDefault(e)) None
    else {
      val d = defaultNumeral(e)
      if ((d ne e) && getType(d).exists(isSubtype(_, p))) Some(d) else None
    }

  /**
   * A numeral written as a dotted receiver takes its default where the
   * default type has the member; otherwise it stays, as for the prelude's
   * own (1).asNN32.
   */
  def defaultReceiver(e: Expr, has: Type => Boolean): Expr =
    if (!NumeralConversion.isNumeral(e)) e
    else {
      val d = defaultNumeral(e)
      if ((d ne e) && getType(d).exists(has)) d else e
    }

  /**
   * The arguments of a call before its inference by subtyping, each numeral
   * given its default where nothing else fixes a type: at a parameter whose
   * type is a bare type parameter that numerals alone fix and no other
   * parameter type mentions, with no expected type, the narrowest default
   * that holds them all; and at a parameter of the numeral's own default
   * type, that default, which ranks as no coercion, so that the declaration
   * fits the numeral as it is.
   */
  private def preDefault(arrow: ArrowType,
                         context: Option[Type],
                         args: List[Either[Expr, FnExpr]]): List[Either[Expr, FnExpr]] = {
    if (!args.exists(_.left.toOption.exists(a => NumeralConversion.isNumeral(a) || numeralResult(a)))) return args
    val domain = zipWithDomain(args, arrow.getDomain)
    if (domain.size != args.size) return args
    val sparams = getStaticParams(arrow).filter(sp => !sp.isLifted && sp.getKind.isInstanceOf[KindType]).
                    map(_.getName).toSet[IdOrOp]
    def bare(d: Type): Option[IdOrOp] = d match {
      case v: VarType if sparams(v.getName) => Some(v.getName)
      case _ => None
    }
    def named(t: Type): Set[IdOrOp] = {
      var found = Set[IdOrOp]()
      object finder extends Walker {
        override def walk(node: Any): Any = node match {
          case v: VarType => found += v.getName; node
          case _ => super.walk(node)
        }
      }
      finder(t)
      found
    }
    // A tuple argument at a parameter type that is a tuple of its size stands
    // element by element, each element at its own declared type, as an
    // argument stands at its parameter type: so the order on pairs meets the
    // numerals 2 and 2.5 of (1,2) < (1,2.5) at their second position. An
    // argument of a tuple type that is no tuple expression gives its
    // elements' types (Right).
    type Arg = Either[Either[Expr, FnExpr], Type]
    def flat(a: Arg, d: Type): List[(Arg, Type)] = (a, d) match {
      case (Left(Left(STupleExpr(_, es, None, Nil, _))), STupleType(_, ds, None, Nil)) if es.size == ds.size =>
        es.zip(ds).flatMap { case (e, t) => flat(Left(Left(e)), t) }
      case (Left(Left(e)), STupleType(_, ds, None, Nil)) if !mayDefault(e) => getType(e) match {
        case Some(t@STupleType(_, ts, None, Nil)) if ts.size == ds.size => flat(Right(t), d)
        case _ => List((a, d))
      }
      case (Right(STupleType(_, ts, None, Nil)), STupleType(_, ds, None, Nil)) if ts.size == ds.size =>
        ts.zip(ds).flatMap { case (t, x) => flat(Right(t), x) }
      case _ => List((a, d))
    }
    val flatDomain = domain.flatMap { case (a, d) => flat(Left(a), d) }
    val elsewhere = flatDomain.collect { case (_, d) if bare(d).isEmpty => named(d) }.flatten.toSet
    val groups: Map[IdOrOp, Type] =
      if (context.isDefined) Map()
      else flatDomain.flatMap(p => bare(p._2)).distinct.filterNot(elsewhere).flatMap { n =>
        // the arguments at one type parameter meet by the one meeting rule:
        // numerals, joins of numerals and typed values (numeralMeeting)
        val at = flatDomain.collect { case (a, d) if bare(d) == Some(n) => a }
        val exprs = at.collect { case Left(Left(e)) => e }
        if (at.exists { case Left(Right(_)) => true; case _ => false }) None
        else if (exprs.exists(e => NumeralConversion.isNumeral(e) || numeralResult(e)))
          numeralMeeting(exprs.flatMap(resultLeaves), at.collect { case Right(t) => t }).map(n -> _)
        else None
      }.toMap
    def converted(e: Expr, d: Type): Expr = (e, d) match {
      case (t@STupleExpr(SExprInfo(sp, p, _), es, None, Nil, inApp), STupleType(_, ds, None, Nil)) if es.size == ds.size =>
        val nes = es.zip(ds).map { case (x, xt) => converted(x, xt) }
        if (nes.zip(es).forall(q => q._1 eq q._2) || nes.exists(getType(_).isEmpty)) t
        else STupleExpr(SExprInfo(sp, p, Some(NF.makeTupleType(sp, toJavaList(nes.map(getType(_).get))))),
                        nes, None, Nil, inApp)
      case _ if NumeralConversion.isNumeral(e) => bare(d) match {
        case Some(n) => groups.get(n).flatMap(numeralInto(e, _)).getOrElse(e)
        case None => d match {
          case t: TraitType if NumeralConversion.defaultName(e).exists(_ == t.getName.getText) &&
                               t.getArgs.isEmpty =>
            coercions.buildCoercion(e, t).filter(NumeralConversion.isDefault).getOrElse(e)
          case _ => e
        }
      }
      case _ if numeralResult(e) && bare(d).exists(groups.contains) =>
        joinInto(e, groups(bare(d).get)).getOrElse(e)
      // a tuple that a type parameter takes whole: its numerals stand at their
      // defaults, unless the expected type fixes the parameter
      case (_: TupleExpr, v: VarType) if numeralResult(e) && bare(d).isDefined && !(context.isDefined && named(arrow.getRange)(v.getName)) =>
        defaultNumeral(e)
      case _ => e
    }
    domain.map {
      case (Left(e), d) => Left(converted(e, d))
      case (a, _) => a
    }
  }

  /** Whether a numeral argument fixed a static argument of the candidate at the numeral's own type. */
  private def numeralFixesOwnType(c: AppCandidate, args: List[Either[Expr, FnExpr]]): Boolean =
    args.exists(_.left.toOption.exists(NumeralConversion.isNumeral)) &&
    c.sargs.exists { case STypeArg(_, _, t) => isNumeralType(t); case _ => false }

  /** Signal each numeral argument outside the range of a parameter type of a candidate. */
  private def signalNumeralRanges(preCandidates: List[PreAppCandidate], args: List[Either[Expr, FnExpr]]): scala.Unit = {
    if (!args.exists(_.left.toOption.exists(NumeralConversion.isNumeral))) return
    val ranges = preCandidates.flatMap { pc =>
      zipWithDomain(args, pc.arrow.getDomain).collect {
        case (Left(e), p) if NumeralConversion.isNumeral(e) => NumeralConversion.outOfRange(e, p).map((e, _))
      }.flatten
    }
    ranges.distinct.foreach { case (e, m) => signal(e, m) }
  }

  /**
   * Given a receiver type and a method name, return the list of all the arrow types for each
   * method overloading. Ignores any arrows that were for getters or setters.
   */
  def getCandidatesForMethod(recvrType: Type,
                             name: IdOrOp,
                             sargs: List[StaticArg],
                             loc: HasAt,
                             kind: Int = DottedKind.Method): Option[List[PreAppCandidate]] = {
    // the members of the kind asked for: a getter is read, a setter assigned, a method called
    def ofKind(m: Method): Option[Method] = m match {
      case g:FieldGetterMethod => if (kind == DottedKind.Getter) Some(m) else None
      case s:FieldSetterMethod => if (kind == DottedKind.Setter) Some(m) else None
      case m => if (kind == DottedKind.Method) Some(m) else None
    }
    val methods = findMethodsInTraitHierarchy(name, recvrType).toList.flatMap(ofKind)
    var arrowsAndSchemataAndMethods = methods.flatMap{ m =>
      (makeArrowFromFunctional(m), makeArrowFromFunctional(m.originalMethod)) match {
        case (Some(s), Some(t)) => Some((s,t,m))
        case _ => None
      }
    }
    // Make sure all of the functions had return types declared or inferred
    // TODO: This could be handled more gracefully
    if (arrowsAndSchemataAndMethods.size != methods.size) {
      signal(loc, "The return type for %s could not be inferred".format(name))
      return None
    }

    // A method whose where clause constrains its trait's or object's static
    // parameter applies only where the receiver's static argument meets the
    // constraint. Each method comes instantiated at the receiver, its self
    // type at the arguments that its original's self type gives the trait's
    // parameters. A constraint whose bound names the method's own static
    // parameters or where-clause variables is not read here.
    import com.sun.fortress.scala_src.types.TypeAnalyzerUtil.substitute
    def unmetWhere(m: Method): Option[(Type, Type)] = (m, m.originalMethod) match {
      case (d: DeclaredMethod, o: DeclaredMethod) => toOption(o.ast.getHeader.getWhereClause) match {
        case Some(SWhereClause(_, bindings, cs)) if cs.exists(_.isInstanceOf[WhereExtends]) =>
          def selfArgs(st: Option[SelfType]): Option[List[StaticArg]] = st match {
            case Some(STraitSelfType(_, STraitType(_, _, as, _), _)) => Some(as)
            case _ => None
          }
          val params = toListFromImmutable(o.traitStaticParameters)
          val args = selfArgs(toOption(d.selfType)).getOrElse(return None)
          if (args.size != params.size) return None
          val own = (toListFromImmutable(o.staticParameters).map(_.getName.getText) ++
                     bindings.map(_.getName.getText)).toSet
          var named = false
          object finder extends Walker {
            override def walk(node: Any): Any = node match {
              case v: VarType if own(v.getName.getText) => named = true; node
              case r: IntRef if own(r.getName.getText) => named = true; node
              case _ => super.walk(node)
            }
          }
          cs.collect { case SWhereExtends(_, n, supers) => (n, supers) }.flatMap { case (n, supers) =>
            params.find(_.getName.getText == n.getText) match {
              case Some(p) if p.getKind.isInstanceOf[KindType] =>
                val arg = substitute(args, params, NF.makeVarType(NU.getSpan(n), n))
                supers.flatMap { b =>
                  named = false; finder(b)
                  if (named) None
                  else {
                    val bound = substitute(args, params, b)
                    if (isSubtype(arg, bound)) None else Some((arg, bound))
                  }
                }
              case _ => Nil
            }
          }.headOption
        case _ => None
      }
      case _ => None
    }
    val unmet = arrowsAndSchemataAndMethods.map(a => unmetWhere(a._3))
    if (unmet.exists(_.isDefined)) {
      val kept = arrowsAndSchemataAndMethods.zip(unmet).filter(_._2.isEmpty).map(_._1)
      if (kept.isEmpty) {
        val (arg, bound) = unmet.flatten.head
        signal(loc, "Method %s.%s is not applicable: its where clause requires %s to extend %s.".
                      format(normalize(recvrType), name, normalize(arg), normalize(bound)))
        return None
      }
      arrowsAndSchemataAndMethods = kept
    }

    // Instantiate the arrows if you were given static args
    if (!sargs.isEmpty) {
      arrowsAndSchemataAndMethods = arrowsAndSchemataAndMethods.
        flatMap(a => staticInstantiationForApp(sargs, a._1).
            map(x => (x.asInstanceOf[ArrowType],a._2, a._3)))
    }

    // Methods have no Overloading nodes.
    Some(arrowsAndSchemataAndMethods.map(a => PreAppCandidate(a._1, 
        Some(SOverloading(a._1.getInfo, name, name, Some(a._1), Some(a._2))), Some(a._3))))
  }

  /**
   * Given an applicand, return the list of all arrow type candidates for each
   * overloading.
   */
  def getCandidatesForFunction(fn: Expr, loc: HasAt): Option[List[PreAppCandidate]] = {
    TypeError.b1(fn);
    val fnType = getType(fn).getOrElse(return None)
    if (!isArrows(fnType)) {
      signal(loc, "Applicand has a type that is not an arrow: %s".format(normalize(fnType)))
      return None
    }
    Some(fn match {
      case f:FunctionalRef =>
        toListFromImmutable(f.getNewOverloadings).map { ov =>
          // The fn has already been type checked, so each overloading has an
          // arrow type.
          val arrow = ov.getType.get.asInstanceOf[ArrowType]
          PreAppCandidate(arrow, Some(ov), None) //DRC break here, None is wrong
        }
      case _ =>
        conjuncts(fnType).toList.map { t =>
          val arrow = t.asInstanceOf[ArrowType]
          PreAppCandidate(arrow, None, None) //DRC break here, None is wrong
        }
    })
  }

  /**
   * Whether the overloading o is declared before p: by the place of its
   * unambiguous name, the name of its file without the folder, then its line
   * and column, then by its printed arrow.  It reads no identity hash and no
   * folder.
   */
  private def declaredBefore(o: Overloading, p: Overloading): Boolean = {
    val a = NU.getSpan(o.getUnambiguousName)
    val b = NU.getSpan(p.getUnambiguousName)
    var c = if (a.getFileName == b.getFileName) 0
            else new java.io.File(a.getFileName).getName.compareTo(new java.io.File(b.getFileName).getName)
    if (c == 0) c = Integer.compare(a.getBegin.getLine, b.getBegin.getLine)
    if (c == 0) c = Integer.compare(a.getBegin.column, b.getBegin.column)
    if (c == 0) c = o.getType.unwrap.toString.compareTo(p.getType.unwrap.toString)
    c < 0
  }

  // ---------------------------------------------------------------------------
  // CHECK IMPLEMENTATION ------------------------------------------------------

  def checkFunctionals(node: Node): Node = node match {

    case SOverloading(info, unambigName, origName, _, _) => {
      val checkedName = check(unambigName).asInstanceOf[IdOrOp]

      // Should have one arrow type for this unambiguous name.
      getTypeFromName(checkedName) match {
        case Some(arrow: ArrowType) =>
          SOverloading(info, checkedName, origName, Some(arrow), Some(arrow))
        case Some(typ) =>
          bug("type env binds unambiguous name %s to non-arrow type %s".format(unambigName, typ))
        case None => node
      }
    }

    case _ => throw new Error(errorMsg("not yet implemented: ", node.getClass))
  }

  /**
   * A subscripted assignment a[i, j] := v, which the desugaring before the
   * checker writes as the call a._[_]:=((v, i, j))
   * (AssignmentAndSubscriptDesugarer), passes its subscripts as one tuple
   * index, the call a._[_]:=((v, (i, j))), where the call does not check as
   * written: a declaration that takes one index takes the subscripts' tuple, as
   * the read a[i, j] passes the tuple (i, j) to it, and one that takes the
   * subscripts apart takes them as written. None where the call checks as
   * written, or does not check either way, whose errors the call as written
   * then reports.
   */
  private def subscriptAssignmentAtOneIndex(expr: Expr, expected: Option[Type]): Option[Expr] =
    expr match {
      case SMethodInvocation(info, obj, method: Op, sargs,
                             arg@STupleExpr(tinfo, v :: subs, None, Nil, inApp), overloading, schema)
          if subs.size > 1 && method.isEnclosing && method.getText.endsWith(":=") =>
        val tryChecker = STypeCheckerFactory.makeTryChecker(this)
        def checks(call: Expr) =
          try { getType(tryChecker.checkMethodInvocation(call, expected)).isDefined }
          catch { case _: StaticError => false }
        if (checks(expr)) None
        else {
          val index = EF.makeTupleExpr(NU.spanTwo(subs.head, subs.last), toJavaList(subs))
          val nested = SMethodInvocation(info, obj, method, sargs,
                                         STupleExpr(tinfo, List(v, index), None, Nil, inApp),
                                         overloading, schema)
          if (checks(nested)) Some(checkMethodInvocation(nested, expected)) else None
        }
      case _ => None
    }

  /**
   * A dotted call: its receiver checked, its candidates of the kind gathered (the methods of
   * a call x.m(a), the getters of a field read x.v, the setters of an assignment x.v := a,
   * each a call of a dotted method: field-access.tex:24-27, traits.tex "Method Declarations"),
   * judged with the argument, and the most specific one, with the call's type. None where an
   * error was signalled.
   */
  def checkDottedCall(expr: Expr, obj: Expr, name: IdOrOp, sargs: List[StaticArg], arg: Expr,
                      expected: Option[Type], kind: Int): Option[(Expr, AppCandidate, Type)] = {
    val checkedObj = defaultReceiver(checkExpr(obj),
      t => getCandidatesForMethod(t, name, sargs, expr, kind).exists(_.nonEmpty))
    val recvrType = getType(checkedObj).getOrElse(return None)
    val preCandidates = getCandidatesForMethod(recvrType, name, sargs, expr, kind).getOrElse(return None)
    if (preCandidates.isEmpty) {
      kind match {
        case DottedKind.Getter => signal(expr, "%s has no getter called %s".format(recvrType, name))
        case DottedKind.Setter => signal(expr, "%s has no setter called %s".format(recvrType, name))
        case _ => signal(new NoSuchMethod(expr, recvrType))
      }
      return None
    }
    implicit val errorFactory =
      new ApplicationErrorFactory(expr,
                                  Some(recvrType),
                                  preCandidates.length > 1)

    // Type check the application; the most specific candidate is the first.
    val (candidates, callType) =
      typedApplicationOfArg(preCandidates, arg, expected, false).getOrElse(return None)
    // A receiver that is a type assumption selects the declaration that
    // runs, whatever the arguments: a dotted call's receiver is no argument,
    // and the assumed type's declaration of the member is the one called.
    if (checkedObj.isInstanceOf[AsIfExpr] && candidates.head.fnl.exists(isAbstractMethod)) {
      signal(expr, "The type assumptions of this call select an abstract declaration of " +
                   NU.nameString(name) + ", which has no body to run.")
      return None
    }
    Some((checkedObj, candidates.head, callType))
  }

  /** Check a method invocation with its argument as written. */
  def checkMethodInvocation(expr: Expr, expected: Option[Type]): Expr = {
    val SMethodInvocation(SExprInfo(span, paren, _), obj, method, sargs, arg, _, _) = expr
    val (checkedObj, best, callType) =
      checkDottedCall(expr, obj, method, sargs, arg, expected, DottedKind.Method).getOrElse(return expr)

    // We know the args pattern match succeeds because all app candidates
    // generated for method invocations include only a single arg.
    val AppCandidate(bestArrow, bestSargs, List(bestArg), Some(bestOver), bestFnl) = best
    val newSargs = if (sargs.isEmpty) bestSargs.filter(!_.isLifted) else sargs

    if (bestFnl.isNone) {
       signal(expr, errorMsg("Method Invocation best Fnl is none"))
    }
    val modifiedSchema = Some(new FnNameInfo(bestFnl.get.asInstanceOf[DeclaredMethod].originalMethod, null).normalizedSchema(bestOver.getSchema.get));

    // Rewrite the new expression with its type and checked args.
    SMethodInvocation(SExprInfo(span, paren, Some(callType)),
                      checkedObj,
                      method,
                      newSargs,
                      bestArg,
                      Some(bestArrow),
                      modifiedSchema)
  }

  // ---------------------------------------------------------------------------
  // CHECKEXPR IMPLEMENTATION --------------------------------------------------

  def checkExprFunctionals(expr: Expr,
                           expected: Option[Type]): Expr = expr match {

    case SSubscriptExpr(SExprInfo(span, paren, _), obj, subs, Some(op), sargs) => {
      val checkedObj = checkExpr(obj)
      val recvrType = getType(checkedObj).getOrElse(return expr)
      val preCandidates = getCandidatesForMethod(recvrType, op, sargs, expr).getOrElse(return expr)
      if (preCandidates.isEmpty) {
        signal(new NoSuchMethod(expr, recvrType))
        return expr
      }
      implicit val errorFactory =
        new ApplicationErrorFactory(expr,
                                    Some(recvrType),
                                    preCandidates.length > 1)

      // Type check the application to get the checked candidates.
      val (candidates, callType) =
        typedApplication(preCandidates, subs, expected, None, false).getOrElse(return expr)

      // We only care about the most specific one.
      val AppCandidate(bestArrow, bestSargs, bestSubs, _, _), _ = candidates.head
      val newSargs = if (sargs.isEmpty) bestSargs.filter(!_.isLifted) else sargs

      // Rewrite the new expression with its type and checked args.
      SSubscriptExpr(SExprInfo(span, paren, Some(callType)),
                     checkedObj,
                     bestSubs,
                     Some(op),
                     newSargs)
    }

    case SMethodInvocation(_, _, _, _, _, _, _) =>
      subscriptAssignmentAtOneIndex(expr, expected).getOrElse(checkMethodInvocation(expr, expected))

    // A reference that this checker has typed, with the static arguments that it
    // inferred or that the call wrote, stands as it is when it is checked again, as
    // the operands of a loose juxtaposition are: its overloadings are those that its
    // first check gave it, and inferred static arguments are not read as written.
    case fn@SFunctionalRef(_, sargs, _, _, _, _, _, _, _) if !sargs.isEmpty && getType(fn).isDefined => fn

    case fn@SFunctionalRef(_, sargs, _, name, _, _, overloadings, _, _) => {
      // Error if this is a getter
      val thisEnv = getRealName(name, toListFromImmutable(current.ast.getImports)) match {
        case id@SIdOrOpOrAnonymousName(_, Some(api)) => getEnvFromApi(api)
        case _ => env
      }
      thisEnv.getMods(name) match {
        case Some(mods) =>
          if (mods.isGetter) {
            signal(expr,
                   errorMsg("Getter " + name + " must be called with the field reference syntax."))
            return expr
          }
        case _ =>
      }

      // Note that ExprDisambiguator inserts the explicit static args from a
      // FunctionalRef into each of its Overloadings.

      // Check all the overloadings and filter out any that have the wrong
      // number or kind of static parameters.
      var hadNoType = false
      def rewriteOverloading(o: Overloading): Option[Overloading] = {
        o match {
        case ov@SOverloading(_, _, _, Some(ty), _) if sargs.isEmpty => Some(ov)

        case SOverloading(info, name, origName, Some(ty), schema) =>
          // A generic functional method's lifted static params renamed apart
          // from the written args first, so that an arg named as one of them
          // stays the caller's. A function's or a method's arrow keeps its
          // size conditions, which each call decides; a constructor's are
          // decided where its object's type is used (TypeWellFormedChecker).
          staticInstantiation(sargs, renameStaticParamsApart(ty, sargs, _.isLifted),
                              checkBounds = true, keepConditions = !isConstructor(o)).map { t =>
            SOverloading(info, name, origName, Some(t.asInstanceOf[ArrowType]), schema)
          }

        case _ => hadNoType = true; None
      }}
      def checkOverloading(o: Overloading): Option[Overloading] = Some(check(o).asInstanceOf[Overloading])
      //def checkOverloading(o: Overloading): Overloading = check(o).asInstanceOf[Overloading]

      val justcheckedOverloadings = overloadings.flatMap(checkOverloading)
      val checkedOverloadings = justcheckedOverloadings.flatMap(rewriteOverloading)

      // If there are no overloadings, we cannot continue type checking. If any
      // of the overloadings failed to get a type
      if (checkedOverloadings.isEmpty) {
        if (!hadNoType) {
          // A written static argument that breaks its parameter's bound is
          // named with the bound, as in an ill-formed type.
          justcheckedOverloadings.iterator.flatMap {
            case SOverloading(_, _, _, Some(ty), _) => unmetWrittenStaticArgBound(sargs, ty)
            case _ => None
          }.nextOption() match {
            case Some((arg, bound)) =>
              signal(expr, "Ill-formed call of " + name + ":\n    The static argument " + arg +
                           " does not satisfy the corresponding bound " + bound + ".")
            case None =>
              signal(expr, errorMsg("Wrong number or kind of static arguments for function: ",
                                    name))
          }
        }
        return expr
      }

      // A reference whose static arguments are written decides its
      // declarations' size conditions at them where it is made, also where it
      // is passed as a value: one at which no declaration meets its conditions
      // is refused.
      if (!sargs.isEmpty) {
        val unmet = checkedOverloadings.map(unmetAtReference(_, sargs))
        if (unmet.forall(_.isDefined)) {
          signalUnmetReference(fn, unmet.head.get)
          return expr
        }
      }

      // Make the intersection type of all the overloadings, its arrows in the
      // order of their declarations (declaredBefore).
      val byPlace = checkedOverloadings.sortWith(declaredBefore)
      val overloadingTypes = byPlace.map(_.getType.unwrap)
      val intersectionType = NF.makeMaybeIntersectionType(toJavaList(overloadingTypes))
      // val intersectionType = analyzer.meet(overloadingTypes)
      
      // A reference to a generic function takes its static arguments from the
      // arrow type that receives it. Any other reference keeps its overloadings
      // in their order, which calls read, and takes its overloading type and
      // schema, which name a reference with written static arguments in the
      // code, in the order of declarations.
      instantiatedReference(fn, checkedOverloadings, expected).getOrElse(
        addType(addOverloadings(addOverloadings(fn, byPlace, false), checkedOverloadings, true),
                intersectionType))
    }

    case app @ S_RewriteFnApp(SExprInfo(span, paren, _), fn0, arg) => {
      val fn = typedWhereItStands(fn0, arg).getOrElse(fn0)
      val checkedFn = checkExpr(fn)
      val preCandidates = getCandidatesForFunction(checkedFn, expr).getOrElse(return expr)
      implicit val errorFactory =
        new ApplicationErrorFactory(expr,
                                    None,
                                    preCandidates.length > 1)

      // Type check the application.
      val (candidates, callType) =
        typedApplicationOfArg(preCandidates, arg, expected, true).getOrElse(return expr)

      // We know the arg pattern match succeeds because all app candidates
      // generated for functions include a single arg.
      // is method not None?
      val AppCandidate(bestArrow, bestSargs, List(bestArg),
                       opt_overloading, fnl) = candidates.head
      // Believe that fnl will be useless here, must do lookup instead below
      checkedFn match {
        case f: FunctionalRef if selectsAbstractByAssumption(getArgList(bestArg), opt_overloading) =>
          signal(expr, "The type assumptions of this call select an abstract declaration of " +
                       NU.nameString(f.getOriginalName) + ", which has no body to run.")
          return expr
        case _ =>
      }

      // Rewrite the applicand to include the arrow and unlifted static args
      // and update the application.
      val newFn = rewriteApplicand(checkedFn, candidates, false)
      val info = SExprInfo(span, paren, Some(callType))

      newFn match {
        // Detect FnApp that is really method application with implicit self,
        // and rewrite it to a MethodInvocation.  We do this *after* typechecking
        // to work around a certain amount of bogosity in the treatment of self
        // in object expressions [self refers to the intersection of supertypes,
        // and therefore doesn't include any locally-defined methods unless they
        // implement or override superclass methods].
        // TODO: is method overloading going to cause this pattern match to fail?
      case SFnRef(exprInfo@
              SExprInfo(span, paren,
                      Some(SArrowType(typeInfo, dom, rng, effect, io,
                              Some(mi@SMethodInfo(selfType, selfPos))))),
                              staticArgs, _, origName: Id,
                              names, iOverloadings, newOverloadings, overloadingType, overloadingSchema) if selfPos == -1 =>
        val selfRef = checkExpr(EF.makeVarRef(span, "self"))
        if (opt_overloading.isSome()) {
            val ov = opt_overloading.get.getUnambiguousName()
            val xxx = env.lookup(ov).get.fnIndices
            if (ProjectProperties.DEBUG_METHOD_TAGGING) 
               System.err.println(xxx);
            if (xxx.size != 1) {
                signal(expr, "Lookup for " + ov + " for method invocation failed");
            }
        } else {
            if (ProjectProperties.DEBUG_METHOD_TAGGING) 
                System.err.println("No overloading seen for " + expr)
            signal(expr, "No overloading for for method invocation ");
        }

        val declaredMethod = env.lookup(opt_overloading.get.getUnambiguousName()).get.fnIndices.head
        // Not happy about passing null for defaultApi, but don't think it is necessary for schema normalization
        val modifiedSchema = Some(new FnNameInfo(declaredMethod, null).normalizedSchema(overloadingSchema.get));
        
        val res : MethodInvocation =
          SMethodInvocation(info, selfRef, origName, staticArgs, bestArg,
                  overloadingType, modifiedSchema)
                  // System.err.println(span+": app of "+checkedFn+
                  //                    "\n  selfType="+selfType+
                  //                    "\n  self: "+getType(selfRef)+
                  //                    "\n  REWRITTEN TO: "+res.toStringReadable())
                  res
      case _ =>
          S_RewriteFnApp(info, newFn, bestArg)
      }
    }

    case app @ SOpExpr(SExprInfo(span, paren, _), op, args) => {
      val checkedOp = checkExpr(op).asInstanceOf[FunctionalRef]
      val preCandidates = getCandidatesForFunction(checkedOp, expr).getOrElse(return expr)
      val opName = checkedOp.getOriginalName.asInstanceOf[Op]
      implicit val errorFactory = new ApplicationErrorFactory(expr, None, preCandidates.length > 1)

      // Type check the application.
      val (candidates, callType) = typedApplication(preCandidates, args, expected, Some(opName), false).
                         getOrElse(return expr)
      val AppCandidate(bestArrow, bestSargs, bestArgs, bestOverloading, _) = candidates.head
      if (selectsAbstractByAssumption(bestArgs, bestOverloading)) {
        signal(expr, "The type assumptions of this call select an abstract declaration of " +
                     NU.nameString(opName) + ", which has no body to run.")
        return expr
      }

      // Rewrite the applicand to include the arrow and static args
      // and update the application.
      val newOp = rewriteApplicand(checkedOp, candidates, false).asInstanceOf[FunctionalRef]
      SOpExpr(SExprInfo(span, paren, Some(callType)), newOp, bestArgs)
    }

    case SFnExpr(SExprInfo(span, paren, _),
                 SFnHeader(a, b, c, d, e, f, tempParams, declaredRetType), body) => {
      // If expecting an arrow type, use its domain to infer param types.
      val (params, expectedRetType) = expected match {
        case Some(arrow:ArrowType) =>
          (addParamTypes(arrow.getDomain, tempParams).getOrElse(tempParams), Some(arrow.getRange))
        case _ => (tempParams, None)
      }

      val bodyType = declaredRetType.orElse(expectedRetType)

      // Make sure all params have a type.
      val domain = makeDomainType(params).getOrElse {
        signal(expr, "Could not determine all parameter types of function expression.")
        return expr
      }

      val checkedBody = bodyType match {
        // If there is a declared return type, use it.
        case Some(typ) =>
          this.extend(params).checkExpr(body,
                                         typ,
                                         errorString("Function body",
                                                     "declared return"))
        case None =>
          defaultNumeral(this.extend(params).checkExpr(body))
      }

      val range = declaredRetType.getOrElse(getType(checkedBody).getOrElse(return expr))
      val arrow = NF.makeArrowType(span, domain, range)
      val newHeader = SFnHeader(a, b, c, d, e, f, params, Some(range))
      SFnExpr(SExprInfo(span, paren, Some(arrow)), newHeader, checkedBody)
    }

    case SCaseExpr(SExprInfo(span, paren, _), param, compare, equalsOp, inOp,
                   clauses, elseClause) => {
      var newClauses =
          clauses.map(c => c match {
                      case SCaseClause(info, matchE, body, op) =>
                        SCaseClause(info, checkExpr(matchE),
                                    checkExpr(body).asInstanceOf[Block],
                                    op.map(checkExpr).asInstanceOf[Option[FunctionalRef]])})
      var checkedExprs =
          newClauses.flatMap(c => c match {
                             case SCaseClause(_,m,b,Some(o)) => List(m,b,o)
                             case SCaseClause(_,m,b,None) => List(m,b)})
      def handleExpr(e: Expr) = {
        val newE = checkExpr(e)
        checkedExprs ::= newE
        newE
      }
      val newParam = param.map(handleExpr)
      val newCompare = compare.map(handleExpr).asInstanceOf[Option[FunctionalRef]]
      val newEquals = handleExpr(equalsOp).asInstanceOf[FunctionalRef]
      val newIn = handleExpr(inOp).asInstanceOf[FunctionalRef]
      val newElse = elseClause.map(handleExpr).asInstanceOf[Option[Block]]
      // Check that subexpressions all typechecked properly
      if (!haveTypes(checkedExprs)) return expr
      var body_types: List[Type] = newClauses.map(c => getType(c.getBody).get)
      newParam match {
        // Handle regular (non-extremum) case expressions
        case Some(p) =>
          // During inference, we'll try to apply the given compare op
          // (if there is one) and otherwise try equals and in.
          def checkCaseClause(c: CaseClause): CaseClause = c match {
            case SCaseClause(info@SASTNodeInfo(span), matchE, block, _) =>
              val args = List(p, c.getMatchClause)
              def checkOp(op: FunctionalRef): FunctionalRef = {
                val preCandidates = getCandidatesForFunction(op, expr).getOrElse(return op)

                // Type check the application without reporting an error.
                implicit val errorFactory = DummyApplicationErrorFactory
                val checker = STypeCheckerFactory.makeDummyChecker(this)
                val candidates =
                  checker.checkApplication(preCandidates, args, Some(Types.BOOLEAN))
                         .getOrElse(return op)

                // Rewrite the applicand to include the arrow and static args
                // and update the application.
                rewriteApplicand(op, candidates, false).asInstanceOf[FunctionalRef]
              }
              newCompare match {
                // If compare is some, we use that operator
                case Some(op) => SCaseClause(info, matchE, block, Some(checkOp(op)))
                case None =>
                  // Check both = and IN operators
                  // we first want to do <: generator test.
                  // If both are sat, we use =, if only IN is sat, we use IN
                  def isContainsSubtype(t: Type): Boolean =
                    if (WellKnownNames.areCompilerLibraries())
                      isSubtype(t, Types.makeGeneratorZZ32Type(span))
                                // Types.makeGeneratorType(NF.make_InferenceVarType(span)))
                    else t match {
                      case tt: TraitType => (self.analyzer.ancestors(tt) + tt).exists(Types.isContainsType(_))
                      case _ => false
                    }
                  val isG_match = isContainsSubtype(getType(matchE).get)
                  val isG_cond = isContainsSubtype(getType(p).get)
                  val newOp = if (isG_match && !isG_cond) Some(checkOp(newIn))
                              else Some(checkOp(newEquals))
                  SCaseClause(info, matchE, block, newOp)
              }
          }
          newClauses = newClauses.map(checkCaseClause)
          newElse.foreach(body_types ::= getType(_).get)
        // Extremum expressions: case most < of ... end
        case None =>
          val match_types =
              newClauses.map(c => getType(c.getMatchClause).get)
          val unionTy = self.analyzer.join(match_types)
          val opName = newCompare.get.getOriginalName.asInstanceOf[Op]
          isSubtype(unionTy,
                    Types.makeTotalOperatorOrder(unionTy, opName), expr,
                    "In an extremum expression, the union of all candidate " +
                    "types must be a subtype of TotalOperatorOrder[\\union," +
                    "<,<=,>=,>," + opName + "\\] but it is not.  " +
                    "The union is " + unionTy + ".")
      }
      val newTy = self.analyzer.join(body_types)
      SCaseExpr(SExprInfo(span, paren, Some(newTy)), newParam, newCompare, newEquals,
                newIn, newClauses, newElse)
    }

    case _ => throw new Error(errorMsg("Not yet implemented: ", expr.getClass))
  }

}
