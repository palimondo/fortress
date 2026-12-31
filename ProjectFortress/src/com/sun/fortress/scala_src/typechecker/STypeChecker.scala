/*******************************************************************************
    Copyright 2009,2010, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

 ******************************************************************************/

package com.sun.fortress.scala_src.typechecker

import _root_.java.util.{Map => JavaMap}
import _root_.java.util.{HashMap => JavaHashMap}
import _root_.java.util.{Set => JavaSet}

import edu.rice.cs.plt.collect.Relation
import com.sun.fortress.compiler.index.CompilationUnitIndex
import com.sun.fortress.compiler.index.Functional
import com.sun.fortress.compiler.index.Method
import com.sun.fortress.compiler.index.ProperTraitIndex
import com.sun.fortress.compiler.typechecker.TypeNormalizer
import com.sun.fortress.exceptions.InterpreterBug.bug
import com.sun.fortress.exceptions.StaticError
import com.sun.fortress.exceptions.StaticError.errorMsg
import com.sun.fortress.exceptions.TypeError
import com.sun.fortress.exceptions.ProgramError
import com.sun.fortress.exceptions.ProgramError.error
import com.sun.fortress.nodes._
import com.sun.fortress.nodes_util.NodeFactory
import com.sun.fortress.nodes_util.Modifiers
import com.sun.fortress.scala_src.nodes._
import com.sun.fortress.scala_src.typechecker.Formula._
import com.sun.fortress.scala_src.typechecker.impls._
import com.sun.fortress.scala_src.typechecker.staticenv.STypeEnv
import com.sun.fortress.scala_src.types.TypeAnalyzer
import com.sun.fortress.scala_src.useful.DummyErrorLog
import com.sun.fortress.scala_src.useful.ErrorLog
import com.sun.fortress.scala_src.useful.Lists._
import com.sun.fortress.scala_src.useful.Options._
import com.sun.fortress.scala_src.useful.Sets._
import com.sun.fortress.scala_src.useful.SExprUtil._
import com.sun.fortress.scala_src.useful.SNodeUtil._
import com.sun.fortress.scala_src.useful.TryErrorLog
import com.sun.fortress.useful.Debug
import com.sun.fortress.useful.HasAt
import com.sun.fortress.useful.Useful

import scala.collection.mutable.{Map => MMap}

/* Questions
 */
/* Invariants
 * 1. If a subexpression does not have any inferred type,
 *    type checking the subexpression failed.
 */
object STypeCheckerFactory {

  def make(current: CompilationUnitIndex,
           traits: TraitTable,
           env: STypeEnv)
           (implicit analyzer: TypeAnalyzer,
                     cycleChecker: CyclicReferenceChecker): STypeCheckerImpl =
    new STypeCheckerImpl(current, traits, env,
                         new JavaHashMap[Id, Option[JavaSet[Type]]](),
                         new ErrorLog)(analyzer, MMap.empty, cycleChecker)

  def make(current: CompilationUnitIndex,
           traits: TraitTable,
           env: STypeEnv,
           errors: ErrorLog)
          (implicit analyzer: TypeAnalyzer,
                    cycleChecker: CyclicReferenceChecker): STypeCheckerImpl =
    new STypeCheckerImpl(current, traits, env,
                         new JavaHashMap[Id, Option[JavaSet[Type]]](),
                         errors)(analyzer, MMap.empty, cycleChecker)

  def makeTryChecker(current: CompilationUnitIndex,
                     traits: TraitTable,
                     env: STypeEnv)
                    (implicit analyzer: TypeAnalyzer,
                     cycleChecker: CyclicReferenceChecker): TryChecker =
    new TryChecker(current, traits, env,
                   new JavaHashMap[Id, Option[JavaSet[Type]]](), new TryErrorLog)(analyzer, MMap.empty, cycleChecker)

  def makeTryChecker(checker: STypeChecker): TryChecker =
    new TryChecker(
      checker.current,
      checker.traits,
      checker.env,
      checker.labelExitTypes,
      new TryErrorLog)(checker.analyzer, checker.envCache, checker.cycleChecker)

  /**
   * Creates a type checker with a log of its own, which keeps each error that
   * it signals for whoever made it to read.
   */
  def makeNotingChecker(checker: STypeChecker): STypeCheckerImpl =
    new STypeCheckerImpl(
      checker.current,
      checker.traits,
      checker.env,
      checker.labelExitTypes,
      new ErrorLog)(checker.analyzer, checker.envCache, checker.cycleChecker)

  /**
   * Creates a type checker that does not throw or store errors. This is a bit
   * different from a TryChecker in that it silently doesn't report anything.
   */
  def makeDummyChecker(checker: STypeChecker): STypeCheckerImpl =
    new STypeCheckerImpl(
      checker.current,
      checker.traits,
      checker.env,
      checker.labelExitTypes,
      DummyErrorLog)(checker.analyzer, checker.envCache, checker.cycleChecker)

}

/**
 * A convenient type for an actual type checker instance for use in Java
 * code. This class mixes all the implementation into the abstract base class.
 */
class STypeCheckerImpl(current: CompilationUnitIndex,
                       traits: TraitTable,
                       env: STypeEnv,
                       labelExitTypes: JavaMap[Id, Option[JavaSet[Type]]],
                       errors: ErrorLog)
                      (implicit analyzer: TypeAnalyzer,
                                envCache: MMap[APIName, STypeEnv],
                                cycleChecker: CyclicReferenceChecker)
    extends STypeChecker(current, traits, env, labelExitTypes, errors)
    with Dispatch with Common
    with Decls with Functionals with Operators
    with Natives with Misc {

  override def constructor(current: CompilationUnitIndex,
                           traits: TraitTable,
                           env: STypeEnv,
                           labelExitTypes: JavaMap[Id, Option[JavaSet[Type]]],
                           errors: ErrorLog)
                          (implicit analyzer: TypeAnalyzer,
                                    envCache: MMap[APIName, STypeEnv],
                                    cycleChecker: CyclicReferenceChecker) =
  new STypeCheckerImpl(current, traits, env, labelExitTypes, errors)

}

/**
 * The abstract base class for a type checker. This class contains all the
 * basic functionality for use in type checking, including helper methods that
 * are widely used for many different cases. Use the `STypeCheckerImpl` class
 * instead for a fully implemented type checker.
 *
 * The actual type checking is defined abstractly; concrete subclasses or mixed-
 * in traits should provide the actual implementation of type checking each
 * case.
 *
 * Constructor parameters are marked `protected val` so that the implementing,
 * mixed-in traits can access the fields.
 */
abstract class STypeChecker(val current: CompilationUnitIndex,
                            val traits: TraitTable,
                            val env: STypeEnv,
                            val labelExitTypes: JavaMap[Id, Option[JavaSet[Type]]],
                            val errors: ErrorLog)
                           (implicit val analyzer: TypeAnalyzer,
                                     val envCache: MMap[APIName, STypeEnv],
                                     val cycleChecker: CyclicReferenceChecker) {

  /** Oracle for determining coercions between types. */
  protected implicit val coercions = new CoercionOracle(traits, current, errors)

  // A negative constant at a program's own type: the type's own prefix minus,
  // checked on a stand-in of the type, applied to the coercion's result.
  coercions.negator = (c: Expr, u: Type) => {
    val span = com.sun.fortress.nodes_util.NodeUtil.getSpan(c)
    val dummy = makeDummyFor(u, span)
    val ref = com.sun.fortress.compiler.desugarer.IntegerLiteralFoldingVisitor.prefixMinusOf(current.ast.getName.getText, span)
    val op = if (ref == null) None
             else Some(new OpExpr(NodeFactory.makeExprInfo(span), ref, java.util.Collections.singletonList(dummy)))
    op.flatMap(o => STypeCheckerFactory.makeTryChecker(this).tryCheckExpr(o)).
      filter(x => getType(x).exists(t => isSubtype(t, u))).
      map { x =>
        object put extends Walker {
          override def walk(n: Any): Any = n match {
            case _: DummyExpr => c
            case _ => super.walk(n)
          }
        }
        put(x).asInstanceOf[Expr]
      }
  }

  // One of a numeral coercion's four numbers, as a value of its body: a
  // reference to an exact static parameter that no variable hides.
  coercions.isNumber = (e: Expr) => e match {
    case SVarRef(_, id, sargs, _) if sargs.isEmpty && id.getApiName.isNone && env.getType(id).isEmpty =>
      analyzer.env.staticParam(id).exists(staticenv.KindEnv.isExact)
    case _ => false
  }

  /**
   * This method simply creates a new instance of the class in which it is defined. We need this
   * so that subclasses will extend themselves properly. This MUST be overriden in every subclass of
   * STypeChecker.
   */
  def constructor(current: CompilationUnitIndex,
                  traits: TraitTable,
                  env: STypeEnv,
                  labelExitTypes: JavaMap[Id, Option[JavaSet[Type]]],                  errors: ErrorLog)
                 (implicit analyzer: TypeAnalyzer,
                           envCache: MMap[APIName, STypeEnv],
                           cycleChecker: CyclicReferenceChecker): STypeCheckerImpl

  def extend(newEnv: STypeEnv, newAnalyzer: TypeAnalyzer) =
    constructor(current, traits, newEnv, labelExitTypes, errors)(newAnalyzer, envCache, cycleChecker)

  def extend(bindings: List[Binding]) =
    constructor(current,
                traits,
                env.extend(bindings),
                labelExitTypes,
                errors)

  def extend(sparams: List[StaticParam], where: Option[WhereClause]) =
    constructor(current,
                traits,
                env,
                labelExitTypes,
                errors)(analyzer.extend(sparams, where), envCache, cycleChecker)

  def extend(sparams: List[StaticParam],
             params: Option[List[Param]],
             where: Option[WhereClause]) = {
    val newEnv = params match {
      case Some(ps) => env.extend(ps)
      case None => env
    }
    constructor(current,
                traits,
                newEnv,
                labelExitTypes,
                errors)(analyzer.extend(sparams, where), envCache, cycleChecker)
  }

  def extend(id: Id, typ: Type): STypeChecker =
    extend(List[LValue](NodeFactory.makeLValue(id, typ)))

  def extend(ids: List[Id], types: List[Type]): STypeChecker =
    extend(ids.zip(types).map((p:(Id, Type)) =>
        NodeFactory.makeLValue(p._1,p._2)))

  def extend(id_types: List[(Id, Type)]): STypeChecker =
    extend(id_types.map((p:(Id, Type)) =>
        NodeFactory.makeLValue(p._1,p._2)))

  def extend(decl: LocalVarDecl): STypeChecker =
    constructor(current,
                traits,
                env.extend(decl),
                labelExitTypes,
                errors)

  def extendWithFunctions[T <: Functional](methods: Relation[IdOrOpOrAnonymousName, T]) =
    constructor(current,
                traits,
                env.extendWithFunctions(methods),
                labelExitTypes,
                errors)

  def extendWithListOfFunctions[T <: Functional](fns:List[T]) =
    constructor(current,
                traits,
                env.extendWithListOfFunctions(fns),
                labelExitTypes,
                errors)

  /** The checker of a member of the type with these members, which has the where clause w. */
  def inMember(members: Members, w: Option[WhereClause]): STypeChecker = members.inScopeUnder(w) match {
    case (Nil, Nil) => this
    case (without, besides) =>
      constructor(current,
                  traits,
                  env.extendWithout(without.map(_.unambiguousName)).extendWithListOfFunctions(besides),
                  labelExitTypes,
                  errors)
  }

  def extendWithout(declSite: Node, names: Set[Id]) =
    constructor(current,
                traits,
                env.extendWithout(names),
                labelExitTypes,
                errors)

  def addSelf(self_type: Type) =
    extend(List[LValue](NodeFactory.makeLValue("self", self_type)))

  protected def signal(msg:String, hasAt:HasAt) =
    errors.signal(msg, hasAt)

  protected def signal(hasAt:HasAt, msg:String) =
    errors.signal(msg, hasAt)

  protected def signal(error: StaticError) =
    errors.signal(error)

  protected def syntaxError(hasAt:HasAt, msg:String) =
    error(hasAt, msg)

  protected def isValidErrorMessage(msg: String) = !msg.containsSlice("%s")

  /**
   *  Determine if subtype <: supertype. If false, then the given error message
   * is signaled for the given location.
   */
  protected def isSubtype(subtype: Type,
                          supertype: Type,
                          location: HasAt,
                          error: String): Boolean = {
    val judgement = isSubtype(subtype, supertype)
    if (! judgement) {
      if (isValidErrorMessage(error))
        signal(error, location)
      else
        signal(error.format(normalize(subtype), normalize(supertype)), location)
    }
    judgement
  }

  /**
   * Determine if subtype <: supertype.
   */
  protected def isSubtype(subtype: Type, supertype: Type): Boolean =
    isTrue(analyzer.subtype(subtype, supertype))

  /**
   * Return the conditions for subtype <: supertype to hold.
   */
  protected def checkSubtype(subtype: Type, supertype: Type): CFormula = {
    analyzer.subtype(subtype, supertype)
  }

  protected def equivalentTypes(t1: Type, t2: Type): Boolean =
    isTrue(analyzer.equivalent(t1, t2))

  protected def normalize(ty: Type): Type =
    TypeNormalizer.normalize(ty)

  /**
   * Get the TypeEnv that corresponds to this API.
   */
  protected def getEnvFromApi(api: APIName): STypeEnv =
    envCache.getOrElseUpdate(api, STypeEnv.make(traits.compilationUnit(api)))

  /**
   * Lookup the type of the given name in the proper type environment.
   */
  protected def getTypeFromName(name: Name): Option[Type] =
    getRealName(name, toListFromImmutable(current.ast.getImports)) match {
      case id@SIdOrOp(_, Some(api), _) =>
        getEnvFromApi(api).getType(id)
      case id:IdOrOp =>
        env.getType(id) match {
        case Some(ty) =>
          Some(ty)
        case None =>
          analyzer.env.getType(id)
      }
      case _ => None
    }

  /** The declarations that the name stands for, found as its type is (getTypeFromName). */
  protected def getFunctionalsFromName(name: Name): List[Functional] =
    (getRealName(name, toListFromImmutable(current.ast.getImports)) match {
      case id@SIdOrOp(_, Some(api), _) => getEnvFromApi(api).getFnIndices(id)
      case id: IdOrOp => env.getFnIndices(id)
      case _ => None
    }).getOrElse(Nil)

  /**
   * Is there a binding for the given name?
   */
  protected def nameHasBinding(name: Name): Boolean =
    getRealName(name, toListFromImmutable(current.ast.getImports)) match {
      case id@SIdOrOp(_, Some(api), _) => getEnvFromApi(api).contains(id)
      case id:IdOrOp => env.contains(id) || analyzer.env.contains(id)
      case _ => false
    }

  /**
   * Lookup the modifiers of the given name in the proper type environment.
   */
  protected def getModsFromName(name: Name): Option[Modifiers] =
    getRealName(name, toListFromImmutable(current.ast.getImports)) match {
      case id@SIdOrOp(_, Some(api), _) => getEnvFromApi(api).getMods(id)
      case id:IdOrOp => env.getMods(id)
      case _ => None
    }

  /**
   * Lookup whether the given name is declared mutable in the proper type
   * environment.
   */
  protected def isMutableName(name: Name): Boolean =
    getRealName(name, toListFromImmutable(current.ast.getImports)) match {
      case id@SIdOrOp(_, Some(api), _) => getEnvFromApi(api).isMutable(id)
      case id:IdOrOp => env.isMutable(id)
      case _ => false
    }

  /**
   * Lookup the functional indices for the given name in the proper type
   * environment.
   */
  protected def getFnIndicesFromName(name: Name): Option[List[Functional]] =
    getRealName(name, toListFromImmutable(current.ast.getImports)) match {
      case id@SIdOrOp(_, Some(api), _) => getEnvFromApi(api).getFnIndices(id)
      case id:IdOrOp => env.getFnIndices(id)
      case _ => None
    }

  def getErrors(): List[StaticError] = errors.errors

  /**
   * Signal an error if the given type is not a trait.
   */
  protected def assertTrait(t: BaseType,
                            msg: String,
                            error_loc: Node): Unit = t match {
    case tt:TraitSelfType => assertTrait(tt.getNamed, msg, error_loc)
    case tt:TraitType => toOption(traits.typeCons(tt.getName)) match {
      case Some(ti) if ti.isInstanceOf[ProperTraitIndex] =>
      case _ => signal(error_loc, msg)
    }
    case SAnyType(info) =>
    case _ => signal(error_loc, msg)
  }

  /**
   * Create an error message that will have type and expected type inserted.
   * There should be no string format operators in the message.
   */
  protected def errorString(message: String): String =
    message + " has type %s, but it must have %s type."

  /**
   * Create an error message that will have type and expected type inserted.
   * There should be no string format operators in either supplied message.
   */
  protected def errorString(first: String, second: String): String =
    first + " has type %s, but " + second + " type is %s."


  // ---------------------------------------------------------------------------
  // ABSTRACT DEFINITIONS ------------------------------------------------------

  /**
   * Type check the given node, returning the rewritten node. Either a subclass
   * or mixed-in trait should provide the implementation of type checking an
   * arbitrary node.
   */
  def check(node: Node): Node

  /**
   * Type check an expression, returning the rewritten node. This overloading
   * should only ever be called by the other two overloadings. That is, no cases
   * in the implementation should call this method itself. Either a subclass or
   * mixed-in trait should provide the implementation of type checking an
   * expression.
   *
   * @param expr The expression node to type check.
   * @param expected The expected type of this expression, if there is one.
   *                 This should only be explicitly used when doing type
   *                 inference.
   * @return The rewritten expression node.
   */
  def checkExpr(expr: Expr, expected: Option[Type]): Expr

  /**
   * A numeral where nothing fixes a type, at an untyped binding, takes its
   * default; so does each numeral of a tuple and the branches of a join
   * (Functionals).
   */
  def defaultNumeral(e: Expr): Expr

  /**
   * A numeral at a place of type p that holds it without conversion and does
   * not fix a type, as Any, Object or Number do, takes its default there,
   * where the default fits p too (Functionals).
   */
  def defaultAtUnfixed(e: Expr, p: Type): Expr

  /**
   * A numeral at a place of type p that declares no coercion from the
   * numeral's type: its default, where the default fits p (Functionals).
   */
  def defaultFits(e: Expr, p: Type): Option[Expr]

  /**
   * A join whose every result is a numeral, each converted at the type t:
   * numerals of different values have different types, so the join converts
   * branch by branch.
   */
  def numeralJoinInto(e: Expr, t: Type): Option[Expr]

  /**
   * A numeral written as a dotted receiver takes its default where the
   * default type has the member (Functionals).
   */
  def defaultReceiver(e: Expr, has: Type => Boolean): Expr

  // ---------------------------------------------------------------------------
  // CONCRETE DEFINITIONS ------------------------------------------------------

  /**
   * Type check the given node. External code must use this method for all type
   * checking.
   *
   * @param node The node to type check.
   * @return The resulting node, possibly containing new type information.
   */
  def typeCheck(node: Node): Node = check(node)

  /**
   * Check a declaration of the component, or a member of a type. An error of
   * the program that ends its check, as a parameter without a type, is
   * signalled as the others are, and the declaration stays as it was.
   */
  def checkDecl(d: Decl): Decl =
    try {
      check(d).asInstanceOf[Decl]
    }
    catch {
      case e: TypeError =>
        errors.signal(e)
        d
    }

  /** The declarations of the component that the check died on, each with what it threw, the last first. */
  var died: List[(Decl, Throwable)] = Nil

  /**
   * Check a declaration of the component by itself: what ends its check keeps
   * no other from its own. An error thrown stands for those found in the
   * declaration before it, as they can come of what it refuses. The
   * declaration then stays as it was.
   */
  protected def checkAlone(d: Decl): Decl = {
    val before = errors.errors
    try {
      checkDecl(d)
    }
    catch {
      case e: ProgramError if e.getLoc.isSome =>
        errors.errors = before
        errors.signal(e.getOriginalMessage, e.getLoc.unwrap)
        d
      case e @ (_: RuntimeException | _: Error) if Useful.canGoOnAfter(e) =>
        died = (d, e) :: died
        d
    }
  }

  /**
   * Type check an expression and guarantee that its type is substitutable for
   * the expected type. That is, the resulting type should be a subtype of or
   * coerced to the expected type. If this is not the case, signal an error
   * with the given message. This message should have two "%s" string format
   * operators in it; the first is replaced with the actual type and the second
   * with the expected type.
   *
   * @param expr The expression node to type check.
   * @param expected The expected type of this expression.
   * @param message The message for the error if the expression is well-typed
   *                but fails the expected type check. Must contain two %s
   *                format specifiers.
   * @return The rewritten node if the check succeeded. Otherwise, the original
   *         node.
   */
  def checkExpr(expr: Expr,
                expected: Type,
                message: String,
                location: HasAt): Expr =
    checkExpr(expr, expected, Some((message, location)))

  /**
   * Check the expression with the given expected type. Do not signal an error
   * on failure.
   */
  def checkExpr(expr: Expr,
                expected: Type): Expr =
    checkExpr(expr, expected, None)

  /**
   * Check the expression with the given expected type. If the error message and
   * location are present, then the appropriate error will be signaled.
   */
  protected def checkExpr(expr: Expr,
                          expected: Type,
                          msgAndLoc: Option[(String, HasAt)]): Expr = {
    val checkedExpr = checkExpr(expr, Some(expected))
    getType(checkedExpr) match {
      case Some(typ) if isSubtype(typ, expected) => defaultAtUnfixed(checkedExpr, expected)
      case Some(typ) =>
        // Try to build a coercion of checkedExpr to the expected type, or, for
        // a numeral at a type that declares none from its own, its default.
        numeralJoinInto(checkedExpr, expected).orElse(
        coercions.buildCoercion(checkedExpr, expected)).orElse(defaultFits(checkedExpr, expected)).orElse(
        foldedQuotientAt(expr, expected)).orElse(foldedNegativeAt(expr, expected)).getOrElse {
          msgAndLoc match {
            case Some((message, location)) =>
              NumeralConversion.outOfRangeAt(checkedExpr, expected).orElse(
                coercions.numeralRefusal(checkedExpr, expected).map((checkedExpr, _))) match {
                case Some((at, range)) => signal(at, range)
                case None =>
                  // Where the checker is debugged, a place to step into the check that refused
                  if (Debug.isOnFor(1, Debug.Type.CHECKER)) {
                    val someE = Some(expected)
                    val checkedExpr2 = checkExpr(expr, someE) // Repeat calculation for debugging
                    val checkedExpr3 = checkExpr(expr, someE) // Repeat calculation for debugging
                  }
                  signal(location, message.format(normalize(typ), normalize(expected)))
              }
            case None =>
          }
          expr
        }
      case None => expr
    }
  }

  /**
   * A quotient of two numerals that the fold leaves as written, n / d, at a
   * declared float type: each numeral converts into the type, where it is
   * exact there, and the type's own / rounds the exact quotient once, so
   * that a: RR64 = 7/2 is 3.5 (literals.tex, "Literals", the revision box).
   * A division by zero, which the fold leaves as written too, has no exact
   * value: it stays the call of / that it is.
   */
  def foldedQuotientAt(expr: Expr, expected: Type): Option[Expr] = literalOperands(expr) match {
    case q@SOpExpr(info, op, List(n, d)) if foldedConstant(q) &&
         List(n, d).forall(NumeralConversion.exactFloat(_, expected)) =>
      val tryChecker = STypeCheckerFactory.makeTryChecker(this)
      val operands = List(n, d).map(x => tryChecker.tryCheckExpr(x, Some(expected)))
      if (!operands.forall(_.exists(o => getType(o).exists(isSubtype(_, expected))))) roundedQuotientAt(expr, expected)
      else tryChecker.tryCheckExpr(SOpExpr(info, op, operands.map(_.get)), Some(expected)).
             filter(c => getType(c).exists(isSubtype(_, expected))).orElse(roundedQuotientAt(expr, expected))
    case _ => roundedQuotientAt(expr, expected)
  }

  /**
   * Whether the expression is a constant that the numeral fold wrote and that
   * placedAt places anew: a quotient of two numerals with a nonzero
   * denominator, n / d, or prefix minus on a numeral with a radix point,
   * -(0.5). Such a constant takes its default as a numeral does, QQ for a
   * quotient and RR64 with a radix point (literals.tex, "Literals").
   */
  def foldedConstant(expr: Expr): Boolean = literalOperands(expr) match {
    case SOpExpr(_, op, List(n, d)) if op.getOriginalName.getText == "/" =>
      List(n, d).forall(NumeralConversion.isNumeral) && !(d match {
        case i: IntLiteralExpr => i.getIntVal.signum == 0
        case f: FloatLiteralExpr => f.getIntPart.signum == 0
        case _ => false })
    case SOpExpr(_, op, List(arg)) if op.getOriginalName.getText == "-" => underMinus(arg).isDefined
    case _ => false
  }

  /** The numeral with a radix point under a folded negative constant's minus, as the fold wrote it. */
  private def underMinus(arg: Expr): Option[FloatLiteralExpr] = (arg match {
      case c: CoercionInvocation => c.getArg
      case x => x
    }) match {
      case f: FloatLiteralExpr if com.sun.fortress.nodes_util.NumeralNumbers.kindOf(f.getText) ==
                                  com.sun.fortress.nodes_util.NumeralNumbers.Kind.STATIC => Some(f)
      case _ => None
    }

  /**
   * A negative constant with a radix point that the fold writes as prefix
   * minus on its numeral, -(0.5) for 0.25 - 0.75, at a declared type of the
   * library's numbers: the numeral with its minus, as a written -0.5 is,
   * which converts where it stands (literals.tex, "Literals"). At a
   * program's own type it stays the folded constant that it is, which
   * reaches the type only through its coercion from the constant's default.
   */
  def foldedNegativeAt(expr: Expr, expected: Type): Option[Expr] = expr match {
    case SOpExpr(SExprInfo(span, paren, _), _, List(arg)) if foldedConstant(expr) &&
         NumeralConversion.libraryTarget(expected) => underMinus(arg) match {
        case Some(SFloatLiteralExpr(_, text, i, n, b, p)) =>
          val numeral = SFloatLiteralExpr(SExprInfo(span, paren, None), "-" + text.substring(1, text.length - 1), i, n, b, p)
          STypeCheckerFactory.makeTryChecker(this).tryCheckExpr(numeral, Some(expected)).
            filter(c => getType(c).exists(isSubtype(_, expected)))
        case _ => None
      }
    case _ => None
  }

  /**
   * A checked argument that its parameter type places anew, as a numeral is
   * placed where it stands: a folded quotient at a float type, a folded
   * negative constant at a type of the library's numbers, and an array
   * literal at an array type, whose numerals then convert into its element
   * type as at a typed binding (P-173). It ranks as a coercion, so that a
   * declaration that takes the argument as it is runs (inference.tex, "The
   * Static Arguments of a Call").
   */
  def placedAt(e: Expr, p: Type): Option[Expr] = {
    if (foldedConstant(e) && readsNumerals(e, p)) numeralsRead = true
    foldedQuotientAt(e, p).orElse(foldedNegativeAt(e, p)).orElse(arrayLiteralAt(e, p)).
      map(NumeralConversion.countsAsCoercion)
  }

  /**
   * Whether this checker placed a folded constant at a type where its numerals'
   * values decide the answer; anywhere else the constant is a value of its type.
   */
  private[typechecker] var numeralsRead = false

  /** Whether placing the folded constant e at p reads its numerals: a quotient's only a float type does. */
  private def readsNumerals(e: Expr, p: Type): Boolean = literalOperands(e) match {
    case SOpExpr(_, op, List(_, _)) if op.getOriginalName.getText == "/" => isFloat(p)
    case _ => true
  }

  /** Whether the type is one of the library's float types. */
  private def isFloat(t: Type): Boolean =
    NumeralConversion.numberTarget(t).exists(n => Set("RR64", "RR32")(n.getName.getText))

  /**
   * An array literal checked without an expected type, at an array type: the
   * literal checked again at that type, each numeral that its own check gave
   * its default taken as written.
   */
  private def arrayLiteralAt(e: Expr, p: Type): Option[Expr] = (e, p) match {
    case (a: ArrayElements, t: TraitType) if a.isOutermost && a.getStaticArgs.isEmpty &&
         t.getName.toString.startsWith(com.sun.fortress.nodes_util.NodeUtil.nameString(com.sun.fortress.compiler.Types.ARRAY_NAME)) =>
      object asWritten extends Walker {
        override def walk(node: Any): Any = node match {
          case c: CoercionInvocation if NumeralConversion.isNumeral(c.getArg) => c.getArg
          case _ => super.walk(node)
        }
      }
      STypeCheckerFactory.makeTryChecker(this).tryCheckExpr(asWritten(a).asInstanceOf[Expr], Some(p)).
        filter(c => getType(c).exists(isSubtype(_, p)))
    case _ => None
  }

  /**
   * The quotient with each operand that a checked call converted, as a
   * numeral into QQ's operand type, as the numeral that it converts.
   */
  private def literalOperands(expr: Expr): Expr = {
    def literal(e: Expr): Expr = e match {
      case c: CoercionInvocation if NumeralConversion.isNumeral(c.getArg) => c.getArg
      case _ => e
    }
    expr match {
      case SOpExpr(info, op, List(n, d)) if op.getOriginalName.getText == "/" => SOpExpr(info, op, List(literal(n), literal(d)))
      case _ => expr
    }
  }

  /**
   * A quotient of two numerals, n / d, at a declared float type whose
   * operands are not both exact in it: the exact quotient rounded once into
   * the type, written as the numeral of that value, which converts exactly
   * (literals.tex, "Literals", the revision box). The quotient is read at a
   * precision past every tie of the type, its last digit set where it is
   * inexact, so that the rounding of the decimal is the rounding of the
   * quotient. None where an operand is no numeral, d is 0, or the value
   * rounds to an infinity.
   */
  private def roundedQuotientAt(expr: Expr, expected: Type): Option[Expr] = {
    import _root_.java.math.{BigDecimal, BigInteger, MathContext, RoundingMode}
    def exact(e: Expr): Option[(BigInteger, BigInteger)] = e match {
      case i: IntLiteralExpr => Some((i.getIntVal, BigInteger.ONE))
      case f: FloatLiteralExpr =>
        val den = BigInteger.valueOf(f.getDenomBase).pow(f.getDenomPower)
        val num = f.getIntPart.multiply(den).add(f.getNumerator)
        val neg = com.sun.fortress.nodes_util.NumeralNumbers.kindOf(f.getText) ==
                  com.sun.fortress.nodes_util.NumeralNumbers.Kind.NEGATED
        Some((if (neg) num.negate else num, den))
      case _ => None
    }
    literalOperands(expr) match {
      case SOpExpr(info, op, List(n, d)) if op.getOriginalName.getText == "/" =>
        if (!isFloat(expected)) return None
        val name = NumeralConversion.numberTarget(expected).get.getName.getText
        val ((nn, nd), (dn, dd)) = (exact(n).getOrElse(return None), exact(d).getOrElse(return None))
        if (dn.signum == 0) return None
        val num = nn.multiply(dd)
        val den = nd.multiply(dn)
        val mc = new MathContext(1200, RoundingMode.DOWN)
        val q0 = new BigDecimal(num.abs).divide(new BigDecimal(den.abs), mc)
        val inexact = q0.multiply(new BigDecimal(den.abs)).compareTo(new BigDecimal(num.abs)) != 0
        val q = if (inexact) q0.add(new BigDecimal(BigInteger.ONE, q0.scale + 1)) else q0
        val v: BigDecimal =
          if (name == "RR64") { val x = q.doubleValue; if (x.isInfinite) return None; new BigDecimal(x) }
          else { val x = q.floatValue; if (x.isInfinite) return None; new BigDecimal(x.toDouble) }
        val plain = v.toPlainString
        val text = if (plain.contains(".")) plain else plain + ".0"
        val span = com.sun.fortress.nodes_util.NodeUtil.getSpan(expr)
        val f = com.sun.fortress.nodes_util.ExprFactory.makeFloatLiteralExpr(span, text)
        val numeral =
          if (num.signum * den.signum >= 0) f
          else new FloatLiteralExpr(f.getInfo, "-" + f.getText, f.getIntPart, f.getNumerator, f.getDenomBase, f.getDenomPower)
        STypeCheckerFactory.makeTryChecker(this).tryCheckExpr(numeral, Some(expected)).
          filter(c => getType(c).exists(isSubtype(_, expected)))
      case _ => None
    }
  }

  /**
   * This overloading uses the expression as the location in the error message.
   */
  def checkExpr(expr: Expr, expected: Type, message: String): Expr =
    checkExpr(expr, expected, message, expr)

  /**
   * Type check an expression, returning the rewritten node. This overloading
   * should be called whenever there is no expected type.
   *
   * @param expr The expression node to type check.
   * @return The rewritten expression node.
   */
  def checkExpr(expr: Expr): Expr = checkExpr(expr, None)

  /**
   * Check the given expr if it is checkable, yielding Left for the checked expr and Right for the
   * unchecked original expr.
   */
  def checkExprIfCheckable(expr: Expr): Either[Expr, FnExpr] = {
    if (isCheckable(expr)) {
      val checked = checkExpr(expr)
      Left(checked)
    } else {
      Right(expr.asInstanceOf[FnExpr])
    }
  }

}

/**
 * A type checker that doesn't report its errors. Use the tryCheck() and
 * tryCheckExpr() methods instead of check() and checkExpr() to determine if
 * the check failed or not. As soon as any static error is generated, these
 * methods will return None. If they succeed, they return the node wrapped
 * in Some.
 */
class TryChecker(current: CompilationUnitIndex,
                 traits: TraitTable,
                 env: STypeEnv,
                 labelExitTypes: JavaMap[Id, Option[JavaSet[Type]]],
                 errors: ErrorLog)
                (implicit analyzer: TypeAnalyzer,
                          envCache: MMap[APIName, STypeEnv],
                          cycleChecker: CyclicReferenceChecker)
  extends STypeCheckerImpl(current, traits, env, labelExitTypes, errors) {

  override def constructor(current: CompilationUnitIndex,
                           traits: TraitTable,
                           env: STypeEnv,
                           labelExitTypes: JavaMap[Id, Option[JavaSet[Type]]],
                           errors: ErrorLog)
                          (implicit analyzer: TypeAnalyzer,
                                    envCache: MMap[APIName, STypeEnv],
                                    cycleChecker: CyclicReferenceChecker) =
    new TryChecker(current, traits, env, labelExitTypes, errors)

  /** Check the given node; return it if successful, None otherwise. */
  def tryCheck(node: Node): Option[Node] =
    try {
      Some(super.check(node))
    }
    catch {
      case e:StaticError => None
      case e:Throwable => throw e
    }

  /** Check the given expression; return it if successful, None otherwise. */
  def tryCheckExpr(expr: Expr): Option[Expr] =
    try {
      val checkedExpr = super.checkExpr(expr)
      if (getType(checkedExpr).isNone)
        bug("TryChecker returned an untyped expr: " + expr.toStringReadable)
      Some(checkedExpr)
    }
    catch {
      case e:StaticError => None
      case e:Throwable => throw e
    }

  /** Check the given expression; return it if successful, None otherwise. */
  def tryCheckExpr(expr: Expr, expected: Option[Type]): Option[Expr] =
    try {
      val checkedExpr = super.checkExpr(expr, expected)
      if (getType(checkedExpr).isNone)
        if (expected.isEmpty)
          bug("TryChecker returned an untyped expr: " + expr.toStringReadable)
        else
          bug("TryChecker returned an untyped expr: " + expr.toStringReadable + "\nPossible expected type was: " + expected.get.toStringReadable)
      Some(checkedExpr)
    }
    catch {
      case e:StaticError => None
      case e:Throwable => throw e
    }

  /**
   * Check the given expression with the given expected type; return it if
   * successful, None otherwise.
   */
  def tryCheckExpr(expr: Expr, typ: Type): Option[Expr] =
    try {
      val checkedExpr = super.checkExpr(expr, typ)
      if (getType(checkedExpr).isNone)
        bug("TryChecker returned an untyped expr: " + expr.toStringReadable + "\nExpected type was: " + typ.toStringReadable)
      Some(checkedExpr)
    }
    catch {
      case e:StaticError => None
      case e:Throwable => throw e
    }

  /** Return the error that made the TryChecker fail. */
  def getError: Option[StaticError] = errors.errors.headOption
}
