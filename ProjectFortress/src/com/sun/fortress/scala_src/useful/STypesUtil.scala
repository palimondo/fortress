/*******************************************************************************
    Copyright 2009,2011, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

******************************************************************************/

package com.sun.fortress.scala_src.useful

import _root_.java.util.ArrayList
import _root_.java.util.{ List => JList }
import _root_.java.util.{ Map => JMap }
import scala.collection.{ Set => CSet }
import scala.collection.mutable.ArrayBuffer
import scala.collection.mutable.MultiMap
import scala.collection.mutable.HashMap
import scala.collection.mutable.HashSet
import scala.collection.mutable.{ Set => MSet }
import edu.rice.cs.plt.tuple.Pair
import edu.rice.cs.plt.collect.Relation
import edu.rice.cs.plt.collect.IndexedRelation
import com.sun.fortress.compiler.disambiguator.NameEnv
import com.sun.fortress.compiler.GlobalEnvironment
import com.sun.fortress.compiler.Types
import com.sun.fortress.compiler.Types.ANY
import com.sun.fortress.compiler.Types.BOTTOM
import com.sun.fortress.compiler.Types.OBJECT
import com.sun.fortress.compiler.index.{Unit => UnitI , _}
import com.sun.fortress.compiler.typechecker.StaticTypeReplacer
import com.sun.fortress.exceptions.InterpreterBug.bug
import com.sun.fortress.exceptions.TypeError
import com.sun.fortress.nodes._
import com.sun.fortress.nodes_util.{ ExprFactory => EF }
import com.sun.fortress.nodes_util.{ NodeFactory => NF }
import com.sun.fortress.nodes_util.{ NodeUtil => NU }
import com.sun.fortress.nodes_util.Span
import com.sun.fortress.nodes_util.SizeConditions
import _root_.edu.rice.cs.plt.tuple.{Option => JavaOption}
import com.sun.fortress.scala_src.overloading.OverloadingOracle
import com.sun.fortress.scala_src.nodes._
import com.sun.fortress.scala_src.typechecker.CoercionOracle
import com.sun.fortress.scala_src.typechecker.Formula._
import com.sun.fortress.scala_src.types.TypeAnalyzer
import com.sun.fortress.scala_src.types.TypeSchemaAnalyzer
import com.sun.fortress.scala_src.useful.Iterators._
import com.sun.fortress.scala_src.useful.Lists._
import com.sun.fortress.scala_src.useful.Options._
import com.sun.fortress.scala_src.useful.Sets._
import com.sun.fortress.scala_src.useful.SExprUtil._
import com.sun.fortress.useful.HasAt
import com.sun.fortress.useful.NI
import com.sun.fortress.scala_src.typechecker._
import com.sun.fortress.useful.Useful
import java.util.Collections;

object STypesUtil {

  /**
   * Whether f is declared before g: by its place (Span.comparePlaces), then by its printed form.  It reads no identity
   * hash.
   */
  def declaredBefore(f: Functional, g: Functional): Boolean = {
    val c = Span.comparePlaces(f.getSpan, g.getSpan)
    c < 0 || (c == 0 && f.toString.compareTo(g.toString) < 0)
  }

  /** declaredBefore of methods as a type provides them: a declaration that it has from two types goes by these types' printed forms. */
  def providedBefore(x: (Functional, StaticTypeReplacer, TraitType), y: (Functional, StaticTypeReplacer, TraitType)): Boolean =
    declaredBefore(x._1, y._1) || (!declaredBefore(y._1, x._1) && x._3.toString.compareTo(y._3.toString) < 0)

  final val debugInheritedMethods = false
  
  // Make sure we don't infinitely explore supertraits that are cyclic
  class HierarchyHistory {
    var explored = Set[Type]()
    def explore(t: Type): Boolean =
      if (explored(t))
        false
      else {
        explored += t
        true
      }
    def hasExplored(t: Type): Boolean = explored(t)
    def copy = {
      val h = new HierarchyHistory
      h.explored = this.explored
      h
    }
  }

  /** A function that when applied yields an option type. */
  type TypeThunk = Function0[Option[Type]]

  /** A function type that takes two types and returns a boolean. */
  type Subtype = (Type, Type) => Boolean

  /**
   * A function application candidate before any inference.
   *
   * @param arrow The arrow type of this candidate. Has been instantiated with
   *     explicit static args if any.
   * @param overloading Optional Overloading node for this candidate. Should
   *    exist for all candidates of overloaded functions.
   */
  case class PreAppCandidate(arrow: ArrowType, overloading: Option[Overloading], fnl:Option[Functional])

  /**
   * A function application candidate.
   *
   * @param arrow The arrow type of this candidate. Has been instantiated with
   *     explicit static args if any.
   * @param sargs The inferred static args for this candidate.
   * @param args The argument expression or expressions for this candidate.
   * @param overloading Optional Overloading node for this candidate. Should
   *     exist for all candidates of overloaded functions.
   */
  case class AppCandidate(arrow: ArrowType,
    sargs: List[StaticArg],
    args: List[Expr],
    overloading: Option[Overloading],
    fnl:Option[Functional]) {

    /**
     * Combine all the args in this candidate into a single, perhaps tuple arg
     * and insert this into the duplicated AppCandidate. Uses the given span for
     * the new arg.
     */
    def mergeArgs(loc: Span): AppCandidate = {
      val newArg = EF.makeArgumentExpr(loc, toJavaList(args))
      AppCandidate(arrow, sargs, List(newArg), overloading, fnl)
    }
  }

  def getStaticParameters(f: Functional, lifted: Boolean): JList[StaticParam] = f match {
      case f: HasSelfType if (lifted) => 
        toJavaList(toList(f.traitStaticParameters()) ++ toList(f.staticParameters()))
      case _ => f.staticParameters()
  }
  
  /** The size conditions of a where clause, as a where clause of their own; none where it has none. */
  def conditionsOf(w: JavaOption[WhereClause]): JavaOption[WhereClause] = toOption(w) match {
    case Some(SWhereClause(i, _, cs)) if cs.exists(SizeConditions.isCondition) =>
      some[WhereClause](SWhereClause(i, Nil, cs.filter(SizeConditions.isCondition)))
    case _ => none[WhereClause]
  }

  def makeArrowFromFunctional(f: Functional): Option[ArrowType] = f match {
    case _: FunctionalMethod => makeArrowFromFunctional(f, true)
    case _ => makeArrowFromFunctional(f, false)
  }
  
  def makeArrowWithoutSelfFromFunctional(f: Functional): Option[ArrowType] = f match {
    case _: FunctionalMethod => makeArrowFromFunctional(f, true, true, None)
    case _ => makeArrowFromFunctional(f, false, true, None)
  }
  
  def makeLiftedArrowWithoutSelfFromFunctional(f: Functional): Option[ArrowType] = f match {
    case _: FunctionalMethod => makeArrowFromFunctional(f, true, true, None)
    case _ => makeArrowFromFunctional(f, true, true, None)
  }

  // The "special" arrow includes the declaring trait/object so one can decide
  // which is more specific, taking inheritance into account.  A type inherits a
  // method at an instance of the declaring trait: the self type has its static
  // arguments, and the method's trait static parameters are the inheriting type's.
  def makeSpecialArrowFromFunctionalMethod(f: FunctionalMethod): Option[ArrowType] = {
    val args = toOption(f.selfType) match {
      case Some(s: TraitSelfType) => s.getNamed match {
        case t: TraitType if t.getName.getText == f.declaringTrait.getText => t.getArgs
        case _ => staticParamsToArgs(f.traitStaticParameters) }
      case _ => staticParamsToArgs(f.traitStaticParameters)
    }
    makeArrowFromFunctional(f, true, false,
                            Some(NF.makeTraitType(nameBySelfType(f.declaringTrait, toOption(f.selfType)), args)))
  }

  /**
   * The name of a trait or object, given by its declaration's header, with the api that the
   * declaration's self type names it by: in an api the header names the trait without the api,
   * and the self type names it with the api, so that a trait table over a component that
   * imports the api finds it.  The header's name where the self type names no trait of that
   * name in an api.
   */
  def nameBySelfType(header: Id, selfType: Option[SelfType]): Id = selfType match {
    case Some(s: TraitSelfType) => s.getNamed match {
      case t: TraitType if t.getName.getApiName.isSome && t.getName.getText == header.getText => t.getName
      case _ => header }
    case _ => header
  }
  
  /**
   *  Return the arrow type of the given Functional index.
   */
  def makeArrowFromFunctional(f: Functional, lifted: Boolean): Option[ArrowType] =
    makeArrowFromFunctional(f, lifted, false, None)

  def makeArrowFromFunctional(f: Functional, lifted: Boolean, omitSelf: Boolean, declarer: Option[TraitType]): Option[ArrowType] = f match {
    case f: DummyVariableFunction => Some(f.getArrowType())
    case _ =>
      val returnType = toOption(f.getReturnType).getOrElse(return None)
      val originalParams = toListFromImmutable(f.parameters)
      val keptParams = if (omitSelf)
                     f match { case fhst: HasSelfType =>
                                 if (fhst.selfPosition >= 0)
                                   (originalParams.take(fhst.selfPosition) ++
				    originalParams.drop(fhst.selfPosition + 1))
				 else originalParams }
                   else originalParams
      val params = keptParams.filterNot(p => NU.isVarargsParam(p)).map(p => NU.getParamType(p))
      val plainTypes = declarer match { case Some(x) => params :+ x; case None => params }
      // A varargs parameter is the domain's varargs type, after its plain types.
      val argType = keptParams.find(p => NU.isVarargsParam(p)) match {
        case Some(v) => NF.makeTupleType(NF.typeSpan, false, toJavaList(plainTypes), v.getVarargsType,
                                         toJavaList(List[KeywordType]()))
        case None => makeArgumentType(plainTypes)
      }
      val effect = NF.makeEffect(f.thrownTypes)
      // The arrow of a function or a method carries its declaration's size
      // conditions, decided at each call (Functionals.unmetCondition). A
      // constructor's carries its object's where clause without them: the
      // object's conditions are decided where its type is used, at numerals
      // (TypeWellFormedChecker), and where the type is made.
      val where = f match {
        case f: Constructor => toOption(f.where) match {
          case Some(SWhereClause(i, bs, cs)) if cs.exists(SizeConditions.isCondition) =>
            some[WhereClause](SWhereClause(i, bs, cs.filterNot(SizeConditions.isCondition)))
          case w => toJavaOption(w)
        }
        case d: DeclaredFunction => conditionsOf(d.ast.getHeader.getWhereClause)
        case d: DeclaredMethod => conditionsOf(d.ast.getHeader.getWhereClause)
        case d: FunctionalMethod => conditionsOf(d.ast.getHeader.getWhereClause)
        case _ => none[WhereClause]
      }
      val info = f match {
        case fhst: HasSelfType if fhst.selfType.isNone =>
          bug("No selfType on functional %s".format(f))
        case fhst: HasSelfType => 
          Some(SMethodInfo(fhst.selfType.get, fhst.selfPosition))
        case _ => None
      }
      val declWhere: Option[WhereClause] = f match {
        case d: DeclaredFunction => toOption(d.ast.getHeader.getWhereClause)
        case d: DeclaredMethod => toOption(d.ast.getHeader.getWhereClause)
        case d: FunctionalMethod => toOption(d.ast.getHeader.getWhereClause)
        case _ => None
      }
      // The where clause's own type, nat and int variables are static
      // parameters of the arrow after the declared ones, inferred at the call,
      // so that a constraint whose bound names one is met where some value of
      // it meets every constraint.
      val declared = toListFromImmutable(getStaticParameters(f, lifted))
      val whereVars: List[StaticParam] = declWhere match {
        case Some(SWhereClause(_, bs, _)) => bs.filter(b => !declared.exists(_.getName.getText == b.getName.getText)).collect {
          case b if b.getKind.isInstanceOf[KindType] =>
            NF.makeTypeParam(NU.getSpan(b), b.getName, b.getSupers, none[Type], false)
          case b if b.getKind.isInstanceOf[KindNat] || b.getKind.isInstanceOf[KindInt] =>
            NF.makeStaticParam(NU.getSpan(b), null, b.getName,
                               java.util.Collections.emptyList[BaseType],
                               java.util.Collections.emptyList[BaseType],
                               none[Type], false, b.getKind)
        }
        case _ => Nil
      }
      val sparamsJava = declWhere match {
        case Some(SWhereClause(_, _, cs)) if cs.exists(_.isInstanceOf[WhereExtends]) =>
          toJavaList((declared ++ whereVars).map(sp => {
            val extra = cs.collect { case SWhereExtends(_, n, supers) if n.getText == sp.getName.getText => supers }.flatten
            if (extra.isEmpty) sp
            else NF.makeStaticParam(sp, sp.getName.asInstanceOf[Id],
                                    toJavaList(toListFromImmutable(sp.getExtendsClause) ++ extra))
          }))
        case _ => getStaticParameters(f, lifted)
      }
      Some(NF.makeArrowType(NF.typeSpan,
                            false,
                            argType,
                            returnType,
                            effect,
                            sparamsJava,
                            where,
                            info))
  }

  /**
   * Make a single argument type from a list of types.
   */
  def makeArgumentType(ts: List[Type]): Type = ts match {
    case Nil => Types.VOID
    case t :: Nil => t
    case _ =>
      val span1 = NU.getSpan(ts.head)
      val span2 = NU.getSpan(ts.last)
      NF.makeTupleType(NU.spanTwo(span1, span2), toJavaList(ts))
  }

  /**
   * Make a domain type from a list of parameters, including varargs and
   * keyword types. Ported from `TypeEnv.domainFromParams`. Returns None if
   * not all parameters had types.
   */
  def makeDomainType(ps: List[Param]): Option[Type] = {
    val paramTypes = new ArrayList[Type](ps.length)
    val keywordTypes = new ArrayList[KeywordType](ps.length)
    var varargsType: Option[Type] = None
    val span = ps match {
      case Nil => NF.typeSpan
      case _ => NU.spanTwo(NU.getSpan(ps.head), NU.getSpan(ps.last))
    }

    // Extract out the appropriate parameter types.
    ps.foreach(p => p match {
      case SParam(_, _, _, _, _, Some(vaType)) => // Vararg
        varargsType = Some(vaType)
      case SParam(_, name, _, Some(idType), Some(expr), _) => // Keyword
        idType match {
          case p@SPattern(_, _, _) => bug("Pattern should be desugared away: " + p)
          case t@SType(_) =>
            keywordTypes.add(NF.makeKeywordType(name, t))
        }
      case SParam(_, _, _, Some(idType), _, _) => // Normal
        idType match {
          case p@SPattern(_, _, _) => bug("Pattern should be desugared away: " + p)
          case t@SType(_) => paramTypes.add(t)
        }
      case _ => return None
    })
    Some(NF.makeDomain(span,
      paramTypes,
      toJavaOption(varargsType),
      keywordTypes))
  }

  /**
   * Given a list of params missing some declared types, use the expected
   * domain to insert the appropriate types into those params.
   */
  def addParamTypes(expectedDomain: Type,
    oldParams: List[Param])(implicit analyzer: TypeAnalyzer): Option[List[Param]] = {

    // Get all the params with inference vars filled in.
    val params = oldParams.map {
      case SParam(info, name, mods, None, defaultExpr, None) =>
        SParam(info,
          name,
          mods,
          Some(NF.make_InferenceVarType(info.getSpan)),
          defaultExpr,
          None)
      case p => p
    }

    // Get the substitution resulting from params :> expectedDomain
    val paramsDomain = makeDomainType(params).get
    solve(analyzer.subtype(expectedDomain, paramsDomain)).map{ case (tSub, oSub, nSub) =>
      params.map{
        case SParam(info, name, mods, Some(idType), defaultExpr, None) =>
          idType match {
            case p@SPattern(_, _, _) => bug("Pattern should be desugared away: " + p)
            case t@SType(_) =>
              SParam(info,
                name,
                mods,
                Some(tSub(t)),
                defaultExpr,
                None)
          }
        case p => p
      }
    }
  }

  /**
   * Make a type for the given list of bindings. Returns None if not all
   * bindings had types.
   */
  def makeLhsType(ls: List[LValue]): Option[Type] = ls match {
    case Nil => Some(NF.makeMaybeTupleType(NF.typeSpan, toJavaList(Nil)))
    case _ =>
      Some(NF.makeMaybeTupleType(NU.spanTwo(NU.getSpan(ls.head), NU.getSpan(ls.last)),
        toJavaList(ls.map(lv => lv match {
          case SLValue(_, _, _, Some(typ), _) =>
            typ match {
              case p@SPattern(_, _, _) => bug("Pattern should be desugared away: " + p)
              case t@SType(_) => t
            }
          case _ => return None
        }))))
  }

  /**
   * Given a list of LValues and some RHS type, add in the appropriate types
   * for each LValue. Returns None if the RHS type does not correspond to the
   * LValues.
   */
  def addLhsTypes(ls: List[LValue], typ: Type): Option[List[LValue]] =
    typ match {
      case STupleType(_, elts, _, _) if elts.length == ls.length =>
        // Put each tuple element into corresponding LValue.
        Some((ls, elts).zipped.map((lv, typ) => {
          val SLValue(info, name, mods, _, mutable) = lv
          SLValue(info, name, mods, Some(typ), mutable)
        }))

      case _: TupleType => None

      case _: Type if ls.length == 1 =>
        Some(ls.map(lv => {
          val SLValue(info, name, mods, _, mutable) = lv
          SLValue(info, name, mods, Some(typ), mutable)
        }))

      case _ => None
    }

   def getOps(t: (StaticParam, StaticArg)): Option[(Op, Op)] = t match {
     case (SStaticParam(_, 0, o: Op, _, _, _, _,_: KindOp, _), SOpArg(_,_,io)) => Some((o,io))       // TODO: variance needs to be addressed
     case _ => None
   }
  
  /**
   * Convert a static parameter to the corresponding static arg. Ported from
   * `TypeEnv.staticParamsToArgs`.
   */
  def staticParamToArg(p: StaticParam): StaticArg = {
    val span = NU.getSpan(p)
    (p.getName, p.getKind) match {
      case (id: Id, _: KindBool) => NF.makeBoolArg(span, NF.makeBoolRef(span, id), p.isLifted)
      case (id: Id, _: KindDim) => NF.makeDimArg(span, NF.makeDimRef(span, id), p.isLifted)
      case (id: Id, _: KindInt) => NF.makeIntArg(span, NF.makeIntRef(span, id), p.isLifted)
      case (id: Id, _: KindNat) => NF.makeIntArg(span, NF.makeIntRef(span, id), p.isLifted)
      case (id: Id, _: KindType) => NF.makeTypeArg(span, NF.makeVarType(span, id), p.isLifted)
      case (id: Id, _: KindUnit) => NF.makeUnitArg(span, NF.makeUnitRef(span, false, id), p.isLifted)
      case (op: Op, _: KindOp) => NF.makeOpArg(span, op)
      case _ => bug("Unexpected static parameter kind")
    }
  }
  
  def staticParamToArgEnhanced(p: StaticParam, lsp: JList[StaticParam]): StaticArg = {
    val span = NU.getSpan(p)
    (p.getName, p.getKind) match {
      case (id: Id, _: KindBool) => NF.makeBoolArg(span, NF.makeBoolRef(span, id), p.isLifted)
      case (id: Id, _: KindDim) => NF.makeDimArg(span, NF.makeDimRef(span, id), p.isLifted)
      case (id: Id, _: KindInt) => NF.makeIntArg(span, NF.makeIntRef(span, id), p.isLifted)
      case (id: Id, _: KindNat) => NF.makeIntArg(span, NF.makeIntRef(span, id), p.isLifted)
      case (id: Id, _: KindType) =>
        NF.makeTypeArg(span, NF.makeVarType(span, id, lsp), p.isLifted)
      case (id: Id, _: KindUnit) => NF.makeUnitArg(span, NF.makeUnitRef(span, false, id), p.isLifted)
      case (op: Op, _: KindOp) => NF.makeOpArg(span, op)
      case _ => bug("Unexpected static parameter kind")
    }
  }

  /**
   * Convert  list of static parameters to corresponding list of static args.
   */
  def staticParamsToArgs(p: JList[StaticParam]): JList[StaticArg] =
    toJavaList(toListFromImmutable(p).map(staticParamToArg))

  def staticParamsToArgsEnhanced(p: JList[StaticParam]): JList[StaticArg] = {
    val l =  new java.util.ArrayList[StaticArg]
    for (sp <- p) {
        val ar = staticParamToArgEnhanced(sp,p)
        l.add(ar)
    }
    l
  }

  def declToTraitType(d: TraitObjectDecl): TraitType = {
    val tid = d.getHeader.getName.asInstanceOf[Id]
    val tparam = d.getHeader.getStaticParams
    NF.makeTraitType(tid, staticParamsToArgs(tparam))
  }

  def declToTraitTypeEnhanced(d: TraitObjectDecl): TraitType = {
    val tid = d.getHeader.getName.asInstanceOf[Id]
    val tparam = d.getHeader.getStaticParams
    NF.makeTraitType(tid, staticParamsToArgsEnhanced(tparam), tparam)
  }

  /**
   * Does the given type have any static parameters declared?
   */
  def hasStaticParams(typ: Type): Boolean = !typ.getInfo.getStaticParams.isEmpty

  /**
   * Does the given type have any static parameters declared? If `ignoreLifted`
   * is true, then ignore lifted static parameters.
   */
  def hasStaticParams(typ: Type, ignoreLifted: Boolean): Boolean = {
    val params = getStaticParams(typ)
    if (ignoreLifted) params.exists(!_.isLifted) else !params.isEmpty
  }

  /**
   *  Get all the static parameters out of the given type.
   */
  def getStaticParams(typ: Type): List[StaticParam] =
    toListFromImmutable(typ.getInfo.getStaticParams)

  def getWhere(typ: Type): Option[WhereClause] =
    toOption(typ.getInfo.getWhereClause)

  /**
   * The where clause that holds inside the function's declaration: its own,
   * and for a coercion that the desugarer lifted out of its trait or object
   * (CoercionLifter), which keeps the coercion's own clause alone, that of
   * the type too, as inside the type's methods: the type is well formed
   * wherever the coercion applies to it. The lifted coercion returns the
   * type's self type. Whether the coercion applies is decided by its own
   * clause alone (CoercionOracle.whereHolds): the type's holds, or is left to
   * the instance, where the type is used.
   */
  def whereInside(f: FnDecl)(implicit analyzer: TypeAnalyzer): Option[WhereClause] = {
    val own = toOption(f.getHeader.getWhereClause)
    val owner =
      if (!NU.isLiftedCoercion(f)) None
      else (toOption(f.getHeader.getReturnType) match {
        case Some(STraitSelfType(_, t: TraitType, _)) => Some(t.getName)
        case Some(t: TraitType) => Some(t.getName)
        case _ => None
      }).flatMap(name => toOption(analyzer.traits.typeCons(name))).flatMap {
        case ti: TraitIndex => toOption(NU.getWhereClause(ti.ast))
        case _ => None
      }
    (own, owner) match {
      case (Some(SWhereClause(info, bs, cs)), Some(SWhereClause(_, obs, ocs))) =>
        Some(SWhereClause(info, bs ++ obs, cs ++ ocs))
      case _ => own.orElse(owner)
    }
  }

  /** The analyzer inside the function's declaration, for the code generator. */
  def analyzerInside(f: FnDecl, analyzer: TypeAnalyzer): TypeAnalyzer =
    analyzer.extend(toListFromImmutable(f.getHeader.getStaticParams), whereInside(f)(analyzer))

  /**
   * The analyzer inside the trait or object of the header, for the code
   * generator: its members are read under its where clause and under the
   * conditions of its conditional extends entries, as the checker reads them.
   */
  def analyzerInside(h: TraitTypeHeader, analyzer: TypeAnalyzer): TypeAnalyzer =
    analyzer.extend(toListFromImmutable(h.getStaticParams),
                    staticenv.KindEnv.withExtendsConditions(toOption(h.getWhereClause),
                                                            toListFromImmutable(h.getExtendsClause)))

  /** The type schema with each static parameter that is in scope, its own declaration's, at the bounds that it has there. */
  def atBoundsInScope(t: Type)(implicit analyzer: TypeAnalyzer): Type = {
    val sparams = getStaticParams(t)
    val scoped = sparams.map(p => analyzer.env.staticParam(p.getName)
                                          .filter(b => NU.getSpan(b) == NU.getSpan(p)).getOrElse(p))
    if (scoped == sparams) t else insertStaticParams(clearStaticParams(t), scoped)
  }

  /**
   * Whether the overloading is an object's constructor, whose arrow carries
   * the object's where clause (STypeEnv): its unambiguous name is the
   * object's, with its api where it is imported; that of a function or a
   * functional method which shares the object's name is its own.
   */
  def isConstructor(o: Overloading)(implicit analyzer: TypeAnalyzer): Boolean = o.getUnambiguousName match {
    case id: Id => toOption(analyzer.traits.typeCons(id)).exists(_.isInstanceOf[ObjectTraitIndex])
    case _ => false
  }

  /** The object types that a reference uses: those that its constructors make, at their static arguments. */
  def constructedTypes(fn: FunctionalRef)(implicit analyzer: TypeAnalyzer): List[Type] =
    toListFromImmutable(fn.getNewOverloadings).flatMap(o => toOption(o.getType) match {
      case Some(a: ArrowType) if getStaticParams(a).isEmpty && isConstructor(o) => Some(a.getRange)
      case _ => None
    })

  /**
   * Return an identical type but with the given static params removed from it,
   * and its where clause dropped. With keepConditions, its where clause keeps
   * its comparisons of sizes, which the static instantiation of a call that
   * writes its static arguments then reads at them: the call decides its size
   * conditions on the instantiated arrow (Functionals.unmetCondition), as a
   * call that infers them does on the generic one.
   */
  def clearStaticParams(typ: Type, sparams: List[StaticParam], keepConditions: Boolean = false): Type = {

    // A walker that clears static params out of TypeInfos.
    object paramWalker extends Walker {
      override def walk(node: Any): Any = node match {
        case STypeInfo(a, b, existingSparams, where) =>
          STypeInfo(a, b, existingSparams filterNot (sparams.contains(_)),
                    if (keepConditions) sizeComparisons(where) else None)
        case _ => super.walk(node)
      }
    }
    paramWalker(typ).asInstanceOf[Type]
  }

  /** The comparisons of sizes of a where clause, as a where clause of their own; None where it has none. */
  private def sizeComparisons(w: Option[WhereClause]): Option[WhereClause] = w match {
    case Some(SWhereClause(i, _, cs)) if cs.exists(_.isInstanceOf[IntConstraint]) =>
      Some(SWhereClause(i, Nil, cs.filter(_.isInstanceOf[IntConstraint])))
    case _ => None
  }

  /** Returns an identical type but with no static params. */
  def clearStaticParams(typ: Type): Type =
    clearStaticParams(typ, getStaticParams(typ))

  /**
   * Insert static parameters into a type. If the type already has static
   * parameters, a bug is thrown.
   * 
   * ToDo: Handle where clauses
   */
  def insertStaticParams(typ: Type, sparams: List[StaticParam]): Type = {
    if (sparams.isEmpty && getStaticParams(typ).isEmpty) return typ
    var inserted = false
    // A walker that adds static params to the outermost type info
    object paramWalker extends Walker {
      override def walk(node: Any): Any = node match {
        case STypeInfo(a, b, Nil, c) =>
          inserted = true
          STypeInfo(a, b, sparams, c)
        case STypeInfo(_, _, _, _) =>
          bug("cannot overwrite static parameters")
        case _ => if (!inserted) super.walk(node) else node
      }
    }
    paramWalker(typ).asInstanceOf[Type]
  }

  def insertStaticParams(typ: Type, sparams_jl: java.util.List[StaticParam]): Type = {
    var inserted = false
    val sparams : List[StaticParam] = toListFromImmutable(sparams_jl);
    // A walker that adds static params to the outermost type info
    object paramWalker extends Walker {
      override def walk(node: Any): Any = node match {
        case STypeInfo(a, b, Nil, c) =>
          inserted = true
          STypeInfo(a, b, sparams, c)
        case STypeInfo(_, _, _, _) =>
          bug("cannot overwrite static parameters")
        case _ => if (!inserted) super.walk(node) else node
      }
    }
    paramWalker(typ).asInstanceOf[Type]
  }

  /**
   * Determine if the given type is an arrow or intersection of arrow types.
   * Any, which has no conjunct, is neither.
   */
  def isArrows(ty: Type): Boolean = {
    var valid = !conjuncts(ty).isEmpty
    object checkArrows extends Walker {
      override def walk(node: Any): Any = node match {
        case n: ArrowType => true
        case _ => false
      }
    }
    for (t <- conjuncts(ty)) {
      valid &= checkArrows(t).asInstanceOf[Boolean]
    }
    valid
  }

  /**
   * Determine if the type previously inferred by the type checker from the
   * given expression is an arrow or intersection of arrow types.
   */
  def isArrows(expr: Expr): Boolean =
    isFnExpr(expr) || isArrows(SExprUtil.getType(expr).get)

  /**
   * Determine if the given type could possibly be an arrow or multiple arrows.
   * It could possibly be an arrow if it is Any, or a type variable whose bound
   * is Any. Otherwise, it is multiple arrows if it is the intersection of arrows.
   */
  def possiblyArrows(ty: Type, sparams: List[StaticParam]): Boolean =
    ty match {
      case SVarType(_, typ, _) =>
        sparams.exists {
          case SStaticParam(_, _, sp, List(_: AnyType), _, _, _, _, _) => typ == sp
          case _ => false
        }
      case _ => conjuncts(ty).isEmpty || isArrows(ty)
    }

  /**
   * Returns the type of the static parameter's upper bound if it is a type parameter.
   */
  def staticParamBoundType(sparam: StaticParam): Option[Type] =
    sparam.getKind match {
      case _: KindType if sparam.getExtendsClause.isEmpty =>
        Some(Types.ANY)
      case _: KindType =>
        Some(NF.makeIntersectionType(sparam.getExtendsClause))
      case _ => None
    }
  
  /**
   * Returns the type of the static parameter's lower bound if it is a type parameter.
   */
  def staticParamLowerBoundType(sparam: StaticParam): Option[Type] =
    sparam.getKind match {
      case _: KindType if sparam.getDominatesClause.isEmpty =>
        Some(Types.ANY)
      case _: KindType =>
        Some(NF.makeIntersectionType(sparam.getDominatesClause))
      case _ => None
    }
    
  
    // Get an inference variable type out of a static arg.
    def staticArgType(sarg: StaticArg): Option[_InferenceVarType] = sarg match {
      case sarg: TypeArg => Some(sarg.getTypeArg.asInstanceOf[_InferenceVarType])
      case _ => None
    }

  /**
   * Given a static parameters, returns a static arg containing a fresh
   * inference variable.
   */
  def makeInferenceArg(sparam: StaticParam): StaticArg = sparam.getKind match {
    case _: KindType => 
      NF.makeTypeArg(NU.getSpan(sparam), NF.make_InferenceVarType(NU.getSpan(sparam)),
                     sparam.isLifted)
    case _: KindInt => makeSizeInferenceArg(sparam)
    case _: KindBool => unsupportedKindError(sparam, "bool")
    case _: KindDim => unsupportedKindError(sparam, "dim")
    case _: KindOp => NF.makeOpArg(NU.getSpan(sparam),
                      NF.make_InferenceVarOp(NU.getSpan(sparam)),
                      sparam.isLifted) // DRC- opArgs also lifted?
    case _: KindUnit => unsupportedKindError(sparam, "unit")
    case _: KindNat => makeSizeInferenceArg(sparam)
    case _ => bug("unexpected kind of static parameter")
  }

  private def makeSizeInferenceArg(sparam: StaticParam): StaticArg =
    NF.makeIntArg(NU.getSpan(sparam), NF.make_InferenceVarInt(NU.getSpan(sparam)),
                  sparam.isLifted)

  private def unsupportedKindError(sparam: StaticParam, kind: String): StaticArg =
    throw TypeError.make("Static argument inference for the " + kind + " static parameter " +
                         sparam.getName + " is not supported by the type checker.", sparam)

  /**
   * Returns a list of conjuncts of the given type. If given an intersection
   * type, this is the set of the constituents. If ANY, this is empty. If some
   * other type, this is the singleton set of that type.
   */
  def conjuncts(ty: Type): Set[Type] = ty match {
    case _: AnyType => Set.empty[Type]
    case SIntersectionType(_, elts) => Set(elts: _*).flatMap(conjuncts)
    case _ => Set(ty)
  }

  /**
   * Returns a list of disjuncts of the given type. If given a union
   * type, this is the set of the constituents. If BOTTOM, this is empty. If some
   * other type, this is the singleton set of that type.
   */
  def disjuncts(ty: Type): Set[Type] = ty match {
    case _: BottomType => Set.empty[Type]
    case SUnionType(_, elts) => Set(elts: _*).flatMap(disjuncts)
    case _ => Set(ty)
  }

  /**
   * Returns TypeConsIndex of "typ".
   */
  def getTypes(typ: Id, globalEnv: GlobalEnvironment,
    compilation_unit: CompilationUnitIndex): TypeConsIndex = typ match {
    case SId(info, Some(name), text) =>
      globalEnv.api(name).typeConses.get(SId(info, None, text))
    case _ => compilation_unit.typeConses.get(typ)
  }

  /** Return the [Scala-based] conditions for subtype <: supertype to hold. */
  def checkSubtype(subtype: Type, supertype: Type)(implicit analyzer: TypeAnalyzer): CFormula = {

    val constraint = analyzer.subtype(subtype, supertype)

    if (!constraint.isInstanceOf[CFormula]) {
      bug("Not a CFormula.")
    }
    constraint.asInstanceOf[CFormula]
  }

  /** Determine if subtype <: supertype. */
  def isSubtype(subtype: Type, supertype: Type)(implicit analyzer: TypeAnalyzer): Boolean =
    isTrue(checkSubtype(subtype, supertype))

  /**
   * Replaces occurrences of static parameters with corresponding static
   * arguments in the given body type. By default, only the unlifted static
   * params will be instantiated. Use the `applyLifted` and `applyUnlifted`
   * named args to switch behavior at call site.
   *
   * @param args A list of static arguments to apply to the generic type body.
   * @param sparams A list of static parameters
   * @param body The generic type whose static parameters are to be replaced.
   * @param applyLifted If true, the static args should instantiate lifted
   *     static params. Should always be given as a named arg. Default is false.
   * @param applyUnlifted If true, the static args should instantiate unlifted
   *     static params. Should always be given as a named arg. Default is true.
   * @param checkBounds If true, the static args are those written at a call,
   *     and each type arg must meet its param's bounds (unmetStaticArgBound).
   *     Should always be given as a named arg. Default is false.
   * @param keepConditions If true, the result keeps the comparisons of sizes
   *     of body's where clause, read at the static args (clearStaticParams).
   *     Should always be given as a named arg. Default is false.
   * @return An option of a type identical to body but with every occurrence of
   *         one of its declared static parameters replaced by corresponding
   *         static args. If None, then the instantiation failed.
   *         
   * ToDo: Handle where clauses
   */
  def staticInstantiation(sargs: List[StaticArg],
    body: Type,
    applyLifted: Boolean = false,
    applyUnlifted: Boolean = true,
    checkBounds: Boolean = false,
    keepConditions: Boolean = false)(implicit analyzer: TypeAnalyzer): Option[Type] = {

    val sparams = getStaticParams(body)
    val sparamsAndSargs = sparams.filter { s =>
      (s.isLifted && applyLifted) || (!s.isLifted && applyUnlifted)
    } zip sargs
    
    // Need to add a check to ensure if aliased is true all the args have names
    if (sparamsAndSargs.size != sargs.size) return None
    if (!staticArgsMatchStaticParams(sparamsAndSargs)) return None
    if (checkBounds && unmetStaticArgBound(sparamsAndSargs, sparams).isDefined) return None

    // Clear the static params.

    val cleared = clearStaticParams(body,sparams.filter { s => (s.isLifted && applyLifted) || (!s.isLifted && applyUnlifted) },
                                    keepConditions)

    //    val cleared =
//    		if (applyUnlifted)
//    			clearStaticParams(body)
//    		else clearStaticParams(body,sparams.filter { s =>
//    			(s.isLifted && applyLifted) || (!s.isLifted && applyUnlifted) })

    // Get the replaced type
    Some(replaceStaticParams(cleared, sparamsAndSargs))
  }

  /**
   * Instantiates the lifted static params of body at liftedSargs and its
   * unlifted ones at unliftedSargs, each list as staticInstantiation applies
   * it, in one substitution: an arg of one list that names a static param of
   * the other stays that arg, as `e := r` does for a functional method's own
   * `e` beside its trait's `r`, which a second substitution would replace.
   * An empty list leaves its params as they are.  None where
   * staticInstantiation of a non-empty list would be None.
   */
  def staticInstantiationLiftedAndUnlifted(liftedSargs: List[StaticArg],
    unliftedSargs: List[StaticArg],
    body: Type)(implicit analyzer: TypeAnalyzer): Option[Type] = {
    val sparams = getStaticParams(body)
    def applied(lifted: Boolean, sargs: List[StaticArg]): Option[(List[StaticParam], List[(StaticParam, StaticArg)])] =
      if (sargs.isEmpty) Some((Nil, Nil))
      else {
        val ps = sparams.filter(_.isLifted == lifted)
        val pairs = ps zip sargs
        if (pairs.size != sargs.size || !staticArgsMatchStaticParams(pairs)) None else Some((ps, pairs))
      }
    for ((lps, lpairs) <- applied(true, liftedSargs); (ups, upairs) <- applied(false, unliftedSargs))
      yield replaceStaticParams(clearStaticParams(body, lps ++ ups), lpairs ++ upairs)
  }

  /* body with every occurrence of a static param of sparamsAndSargs as a variable
   * replaced by its arg, in one pass. */
  private def replaceStaticParams(body: Type, sparamsAndSargs: List[(StaticParam, StaticArg)]): Type = {

    // Create mapping from parameter names to static args.
    val paramMap = Map(sparamsAndSargs.map(pa => (pa._1.getName, pa._2)): _*)

    // Gets the actual value out of a static arg.
    def sargToVal(sarg: StaticArg): Node = sarg match {
      case sarg: TypeArg => sarg.getTypeArg
      case sarg: IntArg => sarg.getIntVal
      case sarg: BoolArg => sarg.getBoolArg
      case sarg: OpArg => sarg.getId
      case sarg: DimArg => sarg.getDimArg
      case sarg: UnitArg => sarg.getUnitArg
      case _ => bug("unexpected kind of static arg")
    }

    // Replaces all the occurrences of static params as variables with args.
    object staticReplacer extends Walker {
      override def walk(node: Any): Any = node match {
        case n: VarType => paramMap.get(n.getName).map(sargToVal).getOrElse(n)
        case n: OpArg => paramMap.get(n.getId).getOrElse(n)
        case n: IntRef => paramMap.get(n.getName).map(sargToVal).getOrElse(n)
        case n: BoolRef => paramMap.get(n.getName).map(sargToVal).getOrElse(n)
        case n: DimRef => paramMap.get(n.getName).map(sargToVal).getOrElse(n)
        case n: UnitRef => paramMap.get(n.getName).map(sargToVal).getOrElse(n)
        case _ => super.walk(node)
      }
    }

    staticReplacer(body).asInstanceOf[Type]
  }

    def staticInstantiationForApp(sargs: List[StaticArg],
    body: Type,
    applyLifted: Boolean = false,
    applyUnlifted: Boolean = true)(implicit analyzer: TypeAnalyzer): Option[Type] = {

    val sparams = getStaticParams(body)
    val sparamsAndSargs = sparams.filter { s =>
      (s.isLifted && applyLifted) || (!s.isLifted && applyUnlifted)
    } zip sargs

    // Need to add a check to ensure if aliased is true all the args have names
    if (sparamsAndSargs.size != sargs.size) return None
    if (!staticArgsMatchStaticParamsForApp(sparamsAndSargs)) return None

    // Create mapping from parameter names to static args.
    val paramMap = Map(sparamsAndSargs.map(pa => (pa._1.getName, pa._2)): _*)

    // Gets the actual value out of a static arg.
    def sargToVal(sarg: StaticArg): Node = sarg match {
      case sarg: TypeArg => sarg.getTypeArg
      case sarg: IntArg => sarg.getIntVal
      case sarg: BoolArg => sarg.getBoolArg
      case sarg: OpArg => sarg.getId
      case sarg: DimArg => sarg.getDimArg
      case sarg: UnitArg => sarg.getUnitArg
      case _ => bug("unexpected kind of static arg")
    }

    // Clear the static params; the args are written at a method call, whose
    // size conditions are decided at them (clearStaticParams).
    val cleared = clearStaticParams(body, sparams, keepConditions = true)

    // Replaces all the occurrences of static params as variables with args.
    object staticReplacer extends Walker {
      override def walk(node: Any): Any = node match {
        case n: VarType => paramMap.get(n.getName).map(sargToVal).getOrElse(n)
        case n: OpArg => paramMap.get(n.getId).getOrElse(n)
        case n: IntRef => paramMap.get(n.getName).map(sargToVal).getOrElse(n)
        case n: BoolRef => paramMap.get(n.getName).map(sargToVal).getOrElse(n)
        case n: DimRef => paramMap.get(n.getName).map(sargToVal).getOrElse(n)
        case n: UnitRef => paramMap.get(n.getName).map(sargToVal).getOrElse(n)
        case _ => super.walk(node)
      }
    }

    // Get the replaced type
    Some(staticReplacer(cleared).asInstanceOf[Type])
  }
  
  /**
   * Determines if the kinds of the given static args match those of the static
   * parameters. In the case of type arguments, the type is checked to be a
   * subtype of the corresponding type parameter's bounds.
   */
  def staticArgsMatchStaticParams(sparamsAndSargs: List[(StaticParam, StaticArg)])(implicit analyzer: TypeAnalyzer): Boolean = {

    // Match a single pair.
    def argMatchesParam(paramAndArg: (StaticParam, StaticArg)): Boolean = {
      val (param, arg) = paramAndArg
      (arg, param.getKind) match {
        case (_: TypeArg, _: KindType) => true
        case (_: IntArg, _: KindInt) => true
        case (_: BoolArg, _: KindBool) => true
        case (_: DimArg, _: KindDim) => true
        case (_: OpArg, _: KindOp) => true
        case (_: UnitArg, _: KindUnit) => true
        case (_: IntArg, _: KindNat) => true
        case (_, _) => false
      }
    }

    // Match every pair.
    sparamsAndSargs.forall(argMatchesParam)
  }

    def staticArgsMatchStaticParamsForApp(sparamsAndSargs: List[(StaticParam, StaticArg)])(implicit analyzer: TypeAnalyzer): Boolean = {

    // A bound may name the other static parameters, which take their
    // arguments in it.
    val replacer = new StaticTypeReplacer(toJavaList(sparamsAndSargs.map(_._1)),
                                          toJavaList(sparamsAndSargs.map(_._2)))

    // Match a single pair.
    def argMatchesParam(paramAndArg: (StaticParam, StaticArg)): Boolean = {
      val (param, arg) = paramAndArg
      (arg, param.getKind) match {
        case (_: TypeArg, _: KindType) => {
          val typ = arg.asInstanceOf[TypeArg].getTypeArg()
          val extendsOK = (true /: param.getExtendsClause()) ((ok, b) => ok && isSubtype(typ, replacer.replaceIn(b)))
          val dominatesOK = (true /: param.getDominatesClause()) ((ok, b) => ok && isSubtype(replacer.replaceIn(b), typ))
          extendsOK && dominatesOK
        }
        case (_: IntArg, _: KindInt) => true
        case (_: BoolArg, _: KindBool) => true
        case (_: DimArg, _: KindDim) => true
        case (_: OpArg, _: KindOp) => true
        case (_: UnitArg, _: KindUnit) => true
        case (_: IntArg, _: KindNat) => true
        case (_, _) => false
      }
    }

    // Match every pair.
    sparamsAndSargs.forall(argMatchesParam)
  }
  
  /**
   * The first type arg of sparamsAndSargs that is not a subtype of an upper
   * bound of its param or not a supertype of a lower bound, with that bound,
   * the paired params taking their args in the bounds, as
   * staticArgsMatchStaticParamsForApp checks a dotted call's written static
   * args; None where each meets its bounds. A function's where clause
   * constraint on its own param is one of the param's upper bounds in its
   * arrow. A bound that names a param of sparams with no arg here, a lifted
   * param or a where clause's variable, is left to the inference that fixes
   * that param.
   */
  def unmetStaticArgBound(sparamsAndSargs: List[(StaticParam, StaticArg)],
                          sparams: List[StaticParam])(implicit analyzer: TypeAnalyzer): Option[(StaticArg, Type)] = {
    val paired = sparamsAndSargs.map(_._1.getName.getText).toSet
    val unfixed = sparams.map(_.getName.getText).filterNot(paired).toSet
    def namesUnfixed(b: Type): Boolean = {
      var found = false
      object names extends Walker {
        override def walk(x: Any): Any = x match {
          case t: VarType => if (unfixed(t.getName.getText)) found = true; t
          case r: IntRef => if (unfixed(r.getName.getText)) found = true; r
          case r: BoolRef => if (unfixed(r.getName.getText)) found = true; r
          case r: DimRef => if (unfixed(r.getName.getText)) found = true; r
          case r: UnitRef => if (unfixed(r.getName.getText)) found = true; r
          case _ => super.walk(x)
        }
      }
      names(b)
      found
    }
    val replacer = new StaticTypeReplacer(toJavaList(sparamsAndSargs.map(_._1)),
                                          toJavaList(sparamsAndSargs.map(_._2)))
    sparamsAndSargs.iterator.flatMap {
      case (param, arg: TypeArg) if param.getKind.isInstanceOf[KindType] =>
        val typ = arg.getTypeArg
        val upper = toListFromImmutable(param.getExtendsClause).filterNot(namesUnfixed).map(replacer.replaceIn)
          .find(b => !isSubtype(typ, b))
        val lower = toListFromImmutable(param.getDominatesClause).filterNot(namesUnfixed).map(replacer.replaceIn)
          .find(b => !isSubtype(b, typ))
        upper.orElse(lower).map(b => (arg: StaticArg, b))
      case _ => None
    }.nextOption()
  }

  /**
   * Where sargs, written at a call, take body's unlifted static params by
   * number and kind as staticInstantiation pairs them, the first of them that
   * breaks a bound of its param, with that bound (unmetStaticArgBound); else
   * None.
   */
  def unmetWrittenStaticArgBound(sargs: List[StaticArg], body: Type)
                                (implicit analyzer: TypeAnalyzer): Option[(StaticArg, Type)] = {
    val sparams = getStaticParams(body)
    val sparamsAndSargs = sparams.filter(!_.isLifted) zip sargs
    if (sparamsAndSargs.size != sargs.size || !staticArgsMatchStaticParams(sparamsAndSargs)) None
    else unmetStaticArgBound(sparamsAndSargs, sparams)
  }

  /** Same as the other overloading but checks two explicit lists. */
  def staticArgsMatchStaticParams(sargs: List[StaticArg],
    sparams: List[StaticParam])(implicit analyzer: TypeAnalyzer): Boolean =
    (sargs.size == sparams.size) && staticArgsMatchStaticParams(sparams zip sargs)

  /** Does the type contain any nested inference variables? */
  def hasInferenceVars(typ: Type): Boolean = {
    // Walker that looks for inf vars.
    object infChecker extends Walker {
      var found = false
      override def walk(node: Any): Any = node match {
        case _: _InferenceVarType => found = true; node
        case _: _InferenceVarInt => found = true; node
        case _ => super.walk(node)
      }
    }
    infChecker(typ); infChecker.found
  }

  /** Is any size in these static args an unsolved inference variable? */
  def hasSizeInferenceVars(sargs: List[StaticArg]): Boolean =
    sargs.exists {
      case SIntArg(_, _, _: _InferenceVarInt) => true
      case _ => false
    }

  /** Does the type contain any nested occurrences of UnknownType? */
  def hasUnknownType(typ: Type): Boolean = {
    // Walker that looks for an unknown type.
    object unknownChecker extends Walker {
      var found = false
      override def walk(node: Any): Any = node match {
        case _: UnknownType => found = true; node
        case _ => super.walk(node)
      }
    }
    unknownChecker(typ); unknownChecker.found
  }

  /** Returns true iff the two static params have the same kind. */
  def equalKinds(sp1: StaticParam, sp2: StaticParam): Boolean =
    (sp1.getKind, sp2.getKind) match {
      case (_: KindType, _: KindType) => true
      case (_: KindInt, _: KindInt) => true
      case (_: KindBool, _: KindBool) => true
      case (_: KindDim, _: KindDim) => true
      case (_: KindOp, _: KindOp) => true
      case (_: KindUnit, _: KindUnit) => true
      case (_: KindNat, _: KindNat) => true
      case (_, _) => false
    }

  /**
   * Returns true iff the two lists of static params have the same length and
   * each corresponding pair has the same kind.
   */
  def equalKinds(sp1: List[StaticParam], sp2: List[StaticParam]): Boolean =
    sp1.length == sp2.length && (sp1, sp2).zipped.forall((x, y) => equalKinds(x, y))

  /**
   * Creates an iterator over the given domain type. If this is a tuple, it
   * first iterates over the plain types; if varargs are present, it then
   * iterates over them indefinitely. If this is any other type, it is the
   * singleton iterator.
   */
  def typeIterator(dom: Type): Iterator[Type] = dom match {
    case STupleType(_, elts, None, _) => elts.iterator
    case STupleType(_, elts, Some(varargs), _) =>
      elts.iterator ++ new Iterator[Type] {
        def hasNext = true
        def next() = varargs
      }
    case _ => Iterator.single(dom)
  }

  /**
   * Creates an iterator over the given domain type. If this is a tuple, it
   * first iterates over the plain types; if varargs are present, it then
   * iterates over them indefinitely. If this is any other type, including a
   * void type, it is the singleton iterator.
   */
  def typeIteratorVoid(dom: Type): Iterator[Type] = dom match {
    case STupleType(_, Nil, None, _) => Iterator.single(dom)
    case _ => typeIterator(dom)
  }

  /**
   * Zip the given iterator of elements with the type iterator for the given
   * domain type.
   */
  def zipWithDomain[T](elts: Iterator[T], dom: Type): Iterator[(T, Type)] = {
    val first = elts.next
    if (!elts.hasNext)
      Iterator.single((first, dom))
    else
      (Iterator.single(first) ++ elts) zip typeIterator(dom)
  }

  /** Same as the other zipWithDomain but uses lists. */
  def zipWithDomain[T](elts: List[T], dom: Type): List[(T, Type)] = elts match {
    case List(elt) => List((elt, dom))
    case _ => (elts.iterator zip typeIterator(dom)).toList
  }

  /**
   * Zip the given iterator of elements with the type iterator for the given
   * domain type, considering void as a single type.
   */
  def zipWithRhsType[T](elts: Iterator[T], dom: Type): Iterator[(T, Type)] =
    elts zip typeIteratorVoid(dom)

  /** Same as the other zipWithRhsType but uses lists. */
  def zipWithRhsType[T](elts: List[T], dom: Type): List[(T, Type)] =
    (zipWithRhsType(elts.iterator, dom)).toList

  /**
   * Determine if there are enough of the given elements to cover all
   * constituent types of the given type.
   */
  def enoughElementsForType[T](elts: List[T], typ: Type): Boolean =
    elts.size == 1 || (typ match {
      case STupleType(_, typs, None, _) => typs.size == elts.size   // no varargs, keywords ignored for now
      case STupleType(_, typs, Some(_), _) => false //typs.size <= elts.size    // varargs, but ignored for now (as are keywords)
      case _ => false
    })

  /** Get the nth constituent type of the given type. */
  def getTypeAt(typ: Type, index: Int): Option[Type] = {
    if (index < 0) return None
    val itr = typeIterator(typ).drop(index)
    if (itr.hasNext) Some(itr.next) else None
  }

  
  /**
   * Checks whether an arrow type is applicable to the given args. If so, then
   * the [possiblly instantiated] arrow type along with any inferred static
   * args are returned.
   */
  def inferStaticParams(fnType: ArrowType,
    argType: Type,
    context: Option[Type])(implicit analyzer: TypeAnalyzer): Option[(ArrowType, List[StaticArg])] = {

    // With no static parameter to infer, an argument type that is not the domain's fits nowhere.
    if (getStaticParams(fnType).forall(_.isLifted) && checkSubtype(argType, fnType.getDomain) == False) return None

    // Builds a constraint given the arrow with inference variables.
    def makeConstraint(infArrow: ArrowType, map: Map[Op, Op]): CFormula = {

      // argType <:? dom(infArrow) yields a constraint, C1
      val domainConstraint = checkSubtype(argType, infArrow.getDomain)

      // if context given, C := C1 AND range(infArrow) <:? context
      val rangeConstraint = context.map(t =>
        checkSubtype(infArrow.getRange, t)).getOrElse(True)
        
      and(domainConstraint, rangeConstraint)
    }

    // Do the inference.
    inferStaticParamsHelper(fnType, makeConstraint, false, true, true)
  }

  /**
   * Helper that performs the inference of static params in `typ`. Infers all
   * static params, lifted and unlifted, by default; behavior can be changed at
   * the call site by setting the `inferLifted` and `inferUnlifted` flags.
   * 
   * @param typ The type schema for which we want to infer an instantiation.
   * @param constraintMaker A function that, given a type with inference
   *     variables, returns the constraints to be satisfied for the
   *     instantiation.
   * @param inferLifted If true, lifted static parameters will be inferred. The
   *     default value is true.
   * @param inferUnlifted If true, unlifted static parameters will be inferred.
   *     The default value is false.
   * @param toBounds If true, the static arguments are those of a call: a type
   *     parameter that no lower bound fixes takes the intersection of its
   *     upper bounds, and never BottomType (Formula.solveToBounds). The
   *     default value is false.
   * @param renameApart If true, a static parameter left uninferred whose name
   *     an inferred static argument mentions is renamed apart before the
   *     arguments are put into the type, so that it does not capture the
   *     argument's name. The default value is false.
   * @return If successful, a pair of the instantiated type and the static args
   *     that instantiated it.
   */
  def inferStaticParamsHelper[T <: Type](typ: T,
      				   	 constraintMaker: (T, Map[Op, Op]) => CFormula,
					 inferLifted: Boolean = true,
					 inferUnlifted: Boolean = true,
					 toBounds: Boolean = false,
					 renameApart: Boolean = false)(implicit analyzer: TypeAnalyzer):
        Option[(T, List[StaticArg])] = {

    // Substitute inference variables for static parameters in typ.

    // 1. build substitution S = [T_i -> $T_i]
    // 2. instantiate fnType with S to get an arrow type with inf vars, infArrow
    val sparamsIni = getStaticParams(typ).filter { s =>
      (s.isLifted && inferLifted) || (!s.isLifted && inferUnlifted)
    }
    //Fix to avoid getting dominating variables
    val sparams: List[StaticParam] = sparamsIni.filter(_.getDominatesClause().isEmpty())
    val domparams: List[StaticParam] = sparamsIni.filterNot(_.getDominatesClause().isEmpty())
    
    val sargs = sparams.map(makeInferenceArg) ++ domparams.map(makeInferenceArg)
    
    val ops = Map((sparams.zip(sargs).flatMap(getOps)):_*)
    val infTyp = staticInstantiation(sargs,
      typ,
      applyLifted = inferLifted,
      applyUnlifted = inferUnlifted).
      getOrElse(return None).asInstanceOf[T]
//   println("Static params helper has infTyp " + infTyp)

    val constraint = constraintMaker(infTyp, ops)
//   println("Static params helper has constraint " + constraint)

    // 5. build bounds map B = [$T_i -> S(UB(T_i))]
    val infVars = sargs.flatMap(staticArgType)
    val sparamBounds = sparams.flatMap(staticParamBoundType).flatMap { t =>
      staticInstantiation(sargs,
        insertStaticParams(t, sparams),
        applyLifted = inferLifted,
        applyUnlifted = inferUnlifted)
    }.map(t => TPrimitive(Set(), Set(), Set(t), Set(  ), Set(), Set()))     // GLS 2/6/2012 Don't allow BottomType to be an upper bound (this could be loosened for some vars but not others)
    // GLS 2/6/2012 The real fix would be to prohibit BottomType as an upper bound only for vars that are in contravariant position in the signature.
    val upperBounds = And(Map(infVars.zip(sparamBounds): _*), Map())
//   println("Static params helper has bounds " + bounds)

   val sparamLowerBounds = domparams.flatMap(staticParamLowerBoundType).flatMap { t =>
      staticInstantiation(sargs,
        insertStaticParams(t, sparams),
        applyLifted = inferLifted,
        applyUnlifted = inferUnlifted)
    }.map(t => TPrimitive(Set(t), Set(), Set(), Set(), Set(), Set()))
    
    val lowerBounds = And(Map(infVars.zip(sparamLowerBounds): _*), Map())
    
    // 6. solve C to yield a substitution S' = [$T_i -> U_i]
    val bounded = and(constraint, and(upperBounds,lowerBounds))
    val (tSub, oSub, nSub) = (if (toBounds) solveToBounds(bounded) else solve(bounded)).getOrElse(return None)

    // 8. the static args [U_i]
    val resultArgs = sargs.map {
      case STypeArg(info, lifted, typ) =>  STypeArg(info, lifted, tSub(typ))
      case SOpArg(info, lifted, op) => SOpArg(info, lifted, oSub(op))
      case SIntArg(info, lifted, e) => SIntArg(info, lifted, nSub(e))
      case sarg => sarg
    }

    // 7. instantiate infArrow with [U_i] to get resultArrow, the static params
    // left uninferred renamed apart from the names that [U_i] mention first
    // where renameApart
    val apart = if (renameApart) renameStaticParamsApart(infTyp, resultArgs).asInstanceOf[T] else infTyp
    val prenorm = tSub(apart)
    val extendedAnalyzer = analyzer.extendJ(prenorm.getInfo().getStaticParams(),None)
    val resultTyp = resultAsWritten(prenorm, extendedAnalyzer.normalize(prenorm)).asInstanceOf[T]
//   println("Static params helper normalized " + prenorm + " to " + resultTyp);

    // return (resultArrow,StaticArgs([U_i]))
    Some((resultTyp, resultArgs))
  }

  /**
   * The normal form of a declaration's arrow type at its static args, with the
   * result as the declaration has it where that holds a union or an
   * intersection: the code generator names the JVM's method by it, and there the
   * type stands as it is declared, also where the args make it smaller. The type
   * of a call is the result reduced (DeclarationChoice).
   */
  private def resultAsWritten(declared: Type, normal: Type): Type = (declared, normal) match {
    case (a: ArrowType, SArrowType(i, d, _, e, io, m)) if holdsJoinOrMeet(a.getRange) => SArrowType(i, d, a.getRange, e, io, m)
    case _ => normal
  }

  /** A union, or an intersection that is not an overloaded function's type, which has an arrow for each declaration. */
  private def isJoinOrMeet(node: Any): Boolean = node match {
    case _: UnionType => true
    case i: IntersectionType => !toListFromImmutable(i.getElements).exists(_.isInstanceOf[ArrowType])
    case _ => false
  }

  /** Whether a union or an intersection stands in the type. */
  def holdsJoinOrMeet(typ: Type): Boolean = {
    object checker extends Walker {
      var found = false
      override def walk(node: Any): Any = if (isJoinOrMeet(node)) { found = true; node } else super.walk(node)
    }
    checker(typ); checker.found
  }

  /**
   * The type of a value at typ, the result of a declaration at its static args:
   * each union and intersection in it in its normal form. The result of
   * if b then x else "s" end, for x: T, is a String where T is.
   */
  def reduced(typ: Type)(implicit analyzer: TypeAnalyzer): Type = if (!holdsJoinOrMeet(typ)) typ else {
    object reducer extends Walker {
      override def walk(node: Any): Any = if (isJoinOrMeet(node)) analyzer.normalize(node.asInstanceOf[Type]) else super.walk(node)
    }
    reducer(typ).asInstanceOf[Type]
  }

  /**
   * typ with each of its own static params whose name a static arg of args
   * mentions renamed to a fresh name, at its binder and at each occurrence;
   * typ itself where args mention none. So args put into typ afterwards keep
   * their names: the receiver's static args of a call of a generic functional
   * method, put into the method's arrow that still binds the method's own
   * static params, as the receiver's argument e is put beside the method's own
   * e, and the static args written at its call, put into its arrow that still
   * binds its type's lifted params, as the written argument r is put beside the
   * type's own r. instantiateMethodApart renames a dotted method's own params
   * apart so. Only the params that renamed selects are renamed.
   */
  def renameStaticParamsApart(typ: Type, args: List[StaticArg],
                              renamed: StaticParam => Boolean = _ => true): Type = {
    val mentioned = MSet[String]()
    object collect extends Walker {
      override def walk(x: Any): Any = x match {
        case t: VarType => mentioned += t.getName.getText; t
        case r: IntRef => mentioned += r.getName.getText; r
        case r: BoolRef => mentioned += r.getName.getText; r
        case r: DimRef => mentioned += r.getName.getText; r
        case r: UnitRef => mentioned += r.getName.getText; r
        case _ => super.walk(x)
      }
    }
    args.foreach(collect(_))
    val sparams = getStaticParams(typ)
    val clash = sparams.filter(p => renamed(p) && p.getName.isInstanceOf[Id] && mentioned.contains(p.getName.getText))
    if (clash.isEmpty) return typ
    val taken = MSet[String]() ++ sparams.map(_.getName.getText) ++ mentioned
    val fresh: Map[String, Id] = Map(clash.map { p =>
      val n = p.getName.asInstanceOf[Id]
      val f = Iterator.from(1).map(i => NF.makeId(NU.getSpan(n), n.getText + "$" + i))
                      .find(f => !taken.contains(f.getText)).get
      taken += f.getText
      (n.getText, f) }: _*)
    // Each occurrence, in the type and in the params' bounds, then each binder.
    val renamedOccurrences = replaceStaticParams(typ,
      clash.map(p => (p, staticParamToArg(NF.makeStaticParam(p, fresh(p.getName.getText), p.getExtendsClause)))))
    object binders extends Walker {
      override def walk(x: Any): Any = x match {
        case STypeInfo(a, b, sps, w) =>
          STypeInfo(a, b, sps.map { p => fresh.get(p.getName.getText) match {
            case Some(f) if p.getName.isInstanceOf[Id] && p.getName.getApiName.isNone =>
              val SStaticParam(i, v, _, ext, dom, dim, abs, k, lifted) = p
              SStaticParam(i, v, f, ext, dom, dim, abs, k, lifted)
            case _ => p } }, w)
        case _ => super.walk(x)
      }
    }
    binders(renamedOccurrences).asInstanceOf[Type]
  }

  
  //TODO: Make op constraint
  def inferLiftedStaticParams(fnType: ArrowType, argType: Type,
      mOps: Option[(Op,Op)])(implicit analyzer: TypeAnalyzer): Option[(ArrowType, List[StaticArg])] = {

    val sparams = getStaticParams(fnType).filter(_.isLifted)
    if (sparams.isEmpty || fnType.getMethodInfo.isNone) return Some((fnType, Nil))
    val receiver = getTypeAt(argType, fnType.getMethodInfo.unwrap.getSelfPosition)

    // Builds a constraint given the arrow with inference variables.
    def makeConstraint(infArrow: ArrowType, map: Map[Op, Op]): CFormula = {
      // Get the type of the `self` arg and form selfArg <:? selfType
      val SMethodInfo(selfType, _) = infArrow.getMethodInfo.unwrap
      val tConstraint = receiver match {
        case Some(selfArgType) => checkSubtype(selfArgType, selfType)
        case None => False
      }
      val oConstraint = mOps match {
        case Some((op, ov_op)) => 
          analyzer.equivalent(op, map.getOrElse(analyzer.normalize(ov_op), ov_op))
        case None => True
      }
      and(tConstraint, oConstraint)
    }

    // Do the inference, the method's own static params renamed apart from the
    // receiver's static args: once for the calls whose receivers have one type.
    analyzer.kept[Option[(ArrowType, List[StaticArg])]](("lifted", fnType, receiver, mOps),
        _.forall { case (arrow, sargs) => analyzer.wellFormed(arrow :: sargs) }) {
      inferStaticParamsHelper(fnType, makeConstraint, true, false, true, renameApart = true)
    }
  }

  /**
   * Define an ordering relation on arrows with their instantiations. That is,
   * is candidate1 more specific than candidate2? A generic candidate may carry
   * its declared arrow, and is then compared on its declared domain: between
   * two candidates without coercion, by subtyping on declared domains; between
   * two with coercion, by that when it relates them one way, and otherwise by
   * the coercion chapter's order on their domains. The coercions the promotion
   * introduced into a promoted candidate are not counted.
   */
  def moreSpecificCandidate(candidate1: AppCandidate,
    candidate2: AppCandidate,
    declared1: Option[ArrowType] = None,
    declared2: Option[ArrowType] = None,
    promoted1: Boolean = false,
    promoted2: Boolean = false)(implicit coercions: CoercionOracle): Boolean = {

    val AppCandidate(SArrowType(_, domain1, range1, _, _, mi1), _, args1, _, _) = candidate1
    val AppCandidate(SArrowType(_, domain2, range2, _, _, mi2), _, args2, _, _) = candidate2

    // If these are dotted methods, add in the self type as an implicit first
    // parameter. The new domains will be a tuple of the form
    // `(selfType, domainType)`.
    val (newDomain1, newDomain2) = (mi1, mi2) match {
      case (Some(SMethodInfo(selfType1, -1)),
        Some(SMethodInfo(selfType2, -1))) =>
        (getDomainAndSelfType(candidate1.arrow),
          getDomainAndSelfType(candidate2.arrow))
      case _ => (domain1, domain2)
    }

    // Determine if a coercion occurred.
    // A numeral's conversion into its default type is no coercion here.
    val coercion1 = !promoted1 && args1.exists(com.sun.fortress.scala_src.typechecker.NumeralConversion.counts)
    val coercion2 = !promoted2 && args2.exists(com.sun.fortress.scala_src.typechecker.NumeralConversion.counts)
    lazy val d1 = declared1.getOrElse(candidate1.arrow)
    lazy val d2 = declared2.getOrElse(candidate2.arrow)

    // If one did not use coercions and the other did, the one without coercions
    // is more specific.
    (coercion1, coercion2) match {
      case (true, false) => false
      case (false, true) => true
      case (false, false) if declared1.isDefined || declared2.isDefined =>
        coercions.moreSpecificDeclared(d1, d2)
      case (true, true) if declared1.isDefined || declared2.isDefined =>
        if (coercions.moreSpecificDeclared(d1, d2)) true
        else if (coercions.moreSpecificDeclared(d2, d1)) false
        else coercions.moreSpecific(newDomain1, newDomain2)
      case _ => coercions.moreSpecific(newDomain1, newDomain2)
    }
  }

  /**
   * Determines if the given overloading is dynamically applicable.
   */
  def isDynamicallyApplicable(overloading: Overloading,
    bestArrow: ArrowType,
    unliftedSargs: List[StaticArg],
    liftedSargs: List[StaticArg])(implicit analyzer: TypeAnalyzer): Option[Overloading] = {

    val SOverloading(ovInfo, ovName, origName, Some(ovType), schema) = overloading
    var newOvType: ArrowType = ovType
    val bestArrowDomainAndSelfType = getDomainAndSelfType(bestArrow)

    // Instantiate the unlifted static params at the unlifted static args, and
    // the lifted ones at the lifted, inferred static args, in one substitution:
    // an unlifted arg may name a lifted param, as r names the trait's own r.
    if (!unliftedSargs.isEmpty || !liftedSargs.isEmpty)
      newOvType = staticInstantiationLiftedAndUnlifted(liftedSargs, unliftedSargs, newOvType)
        .getOrElse(return None).asInstanceOf[ArrowType]

    // If there are still some static params in it, then we can't infer them
    // so it's not applicable. If this is not a subtype of the best arrow, then
    // it cannot be picked at runtime.
    if (hasStaticParams(newOvType) ||
      !isSubtype(getDomainAndSelfType(newOvType),
        bestArrowDomainAndSelfType))
      return None

    Some(SOverloading(ovInfo, ovName, origName, Some(newOvType), schema))
  }

  /**
   * The overloadings that a call dispatches over: a call dispatches over every
   * visible declaration of its name that its argument types can reach, whichever
   * component declares it (P-181), as walk does.  To the applicable overloadings
   * of the candidates is added each other visible declaration of fn, a function
   * or a functional method, plain or generic, whose declared domain lies below
   * the chosen declaration's and does not exclude the chosen arrow's: which of
   * two declarations is more specific is read on their declared domains (P-46),
   * and the arguments' static type, as a type parameter of the enclosing
   * function, fixes only the instance.
   *
   * A declaration that the own method of another member runs (runs) is left
   * out, so that a call whose chosen declaration's own method runs them all
   * keeps its applicable overloadings, and its direct call.  It is not left out
   * where it lies below a member that does not run it and that the other is not
   * below: that member's arm would take its arguments first.  A written static
   * argument has already left out of fn each declaration that it does not
   * instantiate.  Not added: a declaration with a varargs parameter, and any
   * declaration at a call of a dotted method or where an applicable one has a
   * varargs parameter.
   */
  def reachedOverloadings(fn: FunctionalRef,
                          applicable: List[Overloading],
                          bestArrow: ArrowType)(implicit analyzer: TypeAnalyzer): List[Overloading] = {
    def varargs(ty: ArrowType) = ty.getDomain match {
      case t: TupleType => t.getVarargs.isSome
      case _ => false
    }
    // The place of self among a functional method's parameters; -1 for a dotted method.
    def selfPlace(ty: ArrowType) = toOption(ty.getMethodInfo).map(_.getSelfPosition)
    if (applicable.isEmpty || selfPlace(bestArrow) == Some(-1) ||
        applicable.exists { case SOverloading(_, _, _, Some(ty), _) => varargs(ty); case _ => false })
      return applicable
    def key(o: Overloading) = {
      val n = o.getUnambiguousName
      toOption(n.getApiName).map(_.getText).getOrElse("") + "." + n.getText
    }
    val oracle = new OverloadingOracle()(analyzer)

    // A visible declaration, with its declared arrow; its owner is the unit or an api.
    class Visible(val overloading: Overloading, val arrow: ArrowType) {
      val owner = toOption(overloading.getUnambiguousName.getApiName).map(_.getText)
      val self = selfPlace(arrow)
      private val compared = scala.collection.mutable.Map[Visible, Boolean]()
      def atOrBelow(m: Visible): Boolean = compared.getOrElseUpdate(m,
        if (hasStaticParams(arrow) || hasStaticParams(m.arrow)) oracle.lteq(arrow, m.arrow)
        else isSubtype(arrow.getDomain, m.arrow.getDomain))
      def mayMeet(ty: ArrowType) = {
        val sps = getStaticParams(arrow)
        val inScope = if (sps.isEmpty) analyzer else analyzer.extend(sps, getWhere(arrow))
        !inScope.definitelyExcludes(arrow.getDomain, ty.getDomain)
      }
      // The receiver's dispatch at this functional method's header runs d: a functional
      // method with self at the same place, without static parameters of its own.
      def receiverRuns(d: Visible) =
        self.isDefined && self == d.self && getStaticParams(d.arrow).forall(_.isLifted)
    }
    val chosen = new Visible(applicable.head,
                             toOption(applicable.head.getSchema).filter(hasStaticParams(_)).getOrElse(bestArrow))
    val held = applicable.map(key).toSet
    val others = toListFromImmutable(fn.getNewOverloadings).filterNot(o => held(key(o))).collect {
      case o@SOverloading(_, _, _, Some(ty), _) if !varargs(ty) && selfPlace(ty) != Some(-1) => new Visible(o, ty)
    }
    def reached(d: Visible) = d.atOrBelow(chosen) && d.mayMeet(bestArrow)
    // The common call, decided without comparing the others among themselves: the chosen
    // declaration's owner's dispatch method or its receiver's dispatch runs each of them,
    // and no functional method of its owner with self at another place comes between (no
    // plain function is more specific than a functional method, source-code.tex).
    val (own, foreign) = others.partition(_.owner == chosen.owner)
    val (received, apart) = foreign.partition(chosen.receiverRuns(_))
    if ((received.isEmpty || own.forall(d => d.self.isEmpty || d.self == chosen.self)) && !apart.exists(reached))
      return applicable
    val below = others.filter(reached)
    val all = chosen :: below
    // Whether m's own method, its owner's dispatch method at m's header, runs d where d is
    // the most specific one: it holds the owner's every declaration below m, and calls a
    // functional method of the owner through the receiver's dispatch.
    def runs(m: Visible, d: Visible) =
      m.owner == d.owner || m.receiverRuns(d) ||
      all.exists(n => n.owner == m.owner && n.receiverRuns(d) && d.atOrBelow(n) && ((m eq chosen) || n.atOrBelow(m)))
    val decided = scala.collection.mutable.Map[Visible, Boolean](chosen -> false)
    def leftOut(d: Visible): Boolean = decided.getOrElse(d, {
      val (running, others) = all.filterNot(_ eq d).partition(runs(_, d))
      val taking = others.filter(b => (b eq chosen) || d.atOrBelow(b))
      val answer = running.exists(m => ((m eq chosen) || d.atOrBelow(m) && !m.atOrBelow(d) && !leftOut(m)) &&
                                       taking.forall(m.atOrBelow(_)))
      decided(d) = answer
      answer
    })
    applicable ++ below.filterNot(leftOut).map(_.overloading)
  }

  /* An argument that is a type assumption, or a tuple of arguments that holds one. */
  private def assumesType(e: Expr): Boolean = e match {
    case _: AsIfExpr => true
    case t: TupleExpr => toListFromImmutable(t.getExprs).exists(_.isInstanceOf[AsIfExpr])
    case _ => false
  }

  /**
   * Given an applicand and all the application candidates, return the applicand
   * updated with the dynamically applicable overloadings, arrow type, and
   * static args.
   */
  def rewriteApplicand(fn: Expr,
            candidates: List[AppCandidate],
            skipOverloads: Boolean)(implicit analyzer: TypeAnalyzer): Expr = {

    // Pull out the info for the winning candidate.
    val sma@AppCandidate(bestArrow, bestSargs, _, bestOverloading, bestFnl) = candidates.head

    fn match {
      case fn: FunctionalRef =>

        // Get the unlifted static args.
        val (liftedSargs, unliftedSargs) = bestSargs.partition(_.isLifted)

        
        // Get the dynamically applicable overloadings. Any time this method is
        // called, the candidates would have been created with corresponding
        // Overloading nodes; so use those instead of the ones on fn.
        def applicable = if (skipOverloads) Nil else pruneMethodCandidates(candidates, sma).flatMap { c =>
          c.overloading.flatMap { o =>
            isDynamicallyApplicable(o, bestArrow, unliftedSargs, liftedSargs)
          }
        }
        // A call with a type assumption among its arguments keeps its applicable
        // overloadings: it dispatches at the assumed type.  A call whose chosen
        // declaration takes static arguments reaches the plain declarations below
        // it, as any other call does.
        val assumed = sma.args.exists(assumesType)
        def filtered = addOverloadings(fn, if (skipOverloads || assumed) applicable
                                           else reachedOverloadings(fn, applicable, bestArrow), skipOverloads)

        // They depend on the reference's declarations and on the candidates'
        // instances alone, so they are found once for the calls that are alike.
        val overloaded =
          if (skipOverloads) filtered
          else withOverloadingsOf(fn, analyzer.kept[FunctionalRef](
                 ("applicand", toListFromImmutable(fn.getNewOverloadings),
                  candidates.map(c => (c.arrow, c.sargs, c.overloading)), assumed),
                 ref => analyzer.wellFormed(constructedTypes(ref)))(filtered))

        // Add in the filtered overloadings, the inferred static args,
        // and the statically most applicable arrow to the fn.
        addType(addStaticArgs(overloaded, unliftedSargs), bestArrow)

      case _ if !bestSargs.isEmpty =>
        NI.nyi("No place to put inferred static args in application.")

      // Just add the arrow type if the applicand is not a FunctionalRef.
      case _ => addType(fn, bestArrow)
    }
  }


  /**
   * Given a TraitIndex or TraitObjectDecl, return a HashMap with one entry for every
   * distinct supertrait of the declared trait or object.  The entry maps the name (stem)
   * of the supertrait to a TraitIndex for that name (stem).
   */

  def allSupertraits(ti: TraitIndex, analyzer: TypeAnalyzer): java.util.HashMap[Id, TraitIndex] =
    allSupertraits(ti.ast, analyzer)

  def allSupertraits(tod: TraitObjectDecl, analyzer: TypeAnalyzer): java.util.HashMap[Id, TraitIndex] =
    mapOverAllSupertraits(tod, analyzer, (x, y) => x)

  /**
   * Given a TraitIndex or TraitObjectDecl, return a HashMap with one entry for every
   * distinct supertrait of the declared trait or object.  The entry maps the name (stem)
   * of the supertrait to a pair of a TraitIndex for that name (stem) and a list of specific
   * static arguments for that stem.
   */

  def allSupertraitsAndStaticArgs(ti: TraitIndex, analyzer: TypeAnalyzer): java.util.HashMap[Id, (TraitIndex, java.util.List[StaticArg])] =
    allSupertraitsAndStaticArgs(ti.ast, analyzer)

  def allSupertraitsAndStaticArgs(tod: TraitObjectDecl, analyzer: TypeAnalyzer): java.util.HashMap[Id, (TraitIndex, java.util.List[StaticArg])] =
    mapOverAllSupertraits(tod, analyzer, (x, y) => (x, y))

  /**
   * Given a TraitIndex or TraitObjectDecl, return a HashMap with one entry for every
   * distinct supertrait of the declared trait or object.  The entry maps the name (stem)
   * of the supertrait to the result of applying a supplied function mapfn to the TraitIndex
   * for that name (stem) and a list of specific static arguments for that stem.  This requires
   * taking a transitive closure of the immediate-supertrait relation and eliminating duplicates.
   */

  def mapOverAllSupertraits[T](tod: TraitObjectDecl,
                        analyzer: TypeAnalyzer,
                        mapfn: (TraitIndex, java.util.List[StaticArg]) => T):
        java.util.HashMap[Id, T] = {
    val history: HierarchyHistory = new HierarchyHistory()
    val allTraits = new java.util.HashMap[Id, T]
    var traitsToDo: List[TraitTypeWhere] = toListFromImmutable(tod.getHeader.getExtendsClause)
    while (!traitsToDo.isEmpty) {
      val doNow = traitsToDo
      traitsToDo = List()
      for (
        STraitTypeWhere(_, ty: TraitType, _) <- doNow;
        if history.explore(ty)
      ) {
        val STraitType(_, name, trait_args, _) = ty
        toOption(analyzer.traits.typeCons(name)) match {
          case Some(ti: TraitIndex) =>
            allTraits.put(name, mapfn(ti, trait_args))
            val paramsToArgs = new StaticTypeReplacer(ti.staticParameters(), trait_args)
            val instantiated_extends_types =
              toListFromImmutable(ti.extendsTypes).map(_.accept(paramsToArgs).asInstanceOf[TraitTypeWhere])
            traitsToDo ++= instantiated_extends_types
          case _ =>  // nothing to do
        }
      }
    }
    allTraits
  }

  /**
   * Given a TraitIndex or TraitObjectDecl, return a HashMap with one entry for every distinct
   * immediate supertrait of the declared trait or object.  The entry maps the name (stem)
   * of the supertrait to a TraitIndex for that name (stem).
   */

  def immediateSupertraits(tod: TraitObjectDecl, analyzer: TypeAnalyzer): java.util.HashMap[Id, TraitIndex] =
    mapOverAllImmediateSupertraits(tod, analyzer, (x, y) => x)

  /**
   * Given a TraitIndex or TraitObjectDecl, return a HashMap with one entry for every
   * distinct supertrait of the declared trait or object.  The entry maps the name (stem)
   * of the supertrait to a list of specific static arguments for that stem.
   */

  def immediateSupertraitsStaticArgs(tod: TraitObjectDecl, analyzer: TypeAnalyzer): java.util.HashMap[Id, java.util.List[StaticArg]] =
    mapOverAllImmediateSupertraits(tod, analyzer, (x, y) => y)

  /**
   * Given a TraitIndex or TraitObjectDecl, return a HashMap with one entry for every
   * distinct supertrait of the declared trait or object.  The entry maps the name (stem)
   * of the supertrait to pair containing a TraitIndex for that name (stem) and
   *  a list of specific static arguments for that stem.
   */

  def immediateSupertraitsAndStaticArgs(tod: TraitObjectDecl, analyzer: TypeAnalyzer): java.util.HashMap[Id, (TraitIndex, java.util.List[StaticArg])] =
    mapOverAllImmediateSupertraits(tod, analyzer, (x, y) => (x, y))
    
  /**
   * Given a TraitIndex or TraitObjectDecl, return a HashMap with one entry for every distinct
   * immediate supertrait of the declared trait or object.  The entry maps the name (stem)
   * of the supertrait to the result of applying a supplied function mapfn to the TraitIndex
   * for that name (stem) and a list of specific static arguments for that stem.  This requires
   * eliminating duplicates.
   */

  def mapOverAllImmediateSupertraits[T](tod: TraitObjectDecl,
                                        analyzer: TypeAnalyzer,
                                        mapfn: (TraitIndex, java.util.List[StaticArg]) => T):
        java.util.HashMap[Id, T] = {
    val history: HierarchyHistory = new HierarchyHistory()
    val immediateTraits = new java.util.HashMap[Id, T]
    var traitsToDo: List[TraitTypeWhere] = toListFromImmutable(tod.getHeader.getExtendsClause)
    for (
      STraitTypeWhere(_, ty: TraitType, _) <- traitsToDo;
      if history.explore(ty)
    ) {
      val STraitType(_, name, trait_args, _) = ty
      toOption(analyzer.traits.typeCons(name)) match {
	case Some(ti: TraitIndex) =>
	  immediateTraits.put(name, mapfn(ti, trait_args))
	case _ =>  // nothing to do
      }
    }
    immediateTraits
  }


  // Invariant: Parameter types of all the methods should exist,
  //            either given or inferred.
  // The methods relation is updated to include all methods
  // found in the inherited traits.  Why imperative update?
  // Because we want to ensure that traversals of multiple
  // traits don't re-traverse their common parents.  This is
  // the simplest way of accomplishing that goal.  Otherwise we
  // need to pass in a "previousMethods" Relation, and return
  // a "newMethods" relation, plumbing it through everywhere:
  // essentially a state monad, which is after all what imperative
  // update gives us for free.
  // It'd be nice to abbreviate the type of the Relation somehow.
  def inheritedMethods(extendedTraits: List[TraitTypeWhere],
                       methods: Relation[IdOrOpOrAnonymousName, (Functional, StaticTypeReplacer, TraitType)],
                       analyzer: TypeAnalyzer):
        Relation[IdOrOpOrAnonymousName, (Functional, StaticTypeReplacer, TraitType)] = 
    inheritedMethods(extendedTraits, methods, analyzer, false)
      
  def inheritedMethods(extendedTraits: List[TraitTypeWhere],
                       methods: Relation[IdOrOpOrAnonymousName, (Functional, StaticTypeReplacer, TraitType)],
                       analyzer: TypeAnalyzer,
                       skipFirstTraitMethods : Boolean):
        Relation[IdOrOpOrAnonymousName, (Functional, StaticTypeReplacer, TraitType)] = {
    if (debugInheritedMethods)
      System.err.println("inheritedMethods " + extendedTraits.map(_.getBaseType))
    val history: HierarchyHistory = new HierarchyHistory()
    val allMethods =
      ( new HashMap[IdOrOpOrAnonymousName, MSet[(Type, Int, List[StaticParam], Functional, StaticTypeReplacer, TraitType)]]
        with MultiMap[IdOrOpOrAnonymousName, (Type, Int, List[StaticParam], Functional, StaticTypeReplacer, TraitType)] )
    // Method name -> parameter types (not incl self), actual decl, type info, decl site
    for (pltPair <- toSet(methods)) {
      val methodName = pltPair.first
      val (f, r, tt) = pltPair.second
      val (paramTy, selfIndex, sparams) = paramTySchemaWithoutSelf(methodName, f, r)
      allMethods.addBinding(methodName, (paramTy, selfIndex, sparams, f, r, tt))
    }
    var traitsToDo: List[TraitTypeWhere] = extendedTraits
    var skip:Boolean = skipFirstTraitMethods
    while (!traitsToDo.isEmpty) {
      val doNow = traitsToDo
      traitsToDo = List()
      for (
        STraitTypeWhere(_, ty: TraitType, _) <- doNow;
        if history.explore(ty)
      ) {
        val STraitType(_, name, trait_args, _) = ty
        toOption(analyzer.traits.typeCons(name)) match {
          case Some(ti: TraitIndex) =>
            val tindex = ti.asInstanceOf[TraitIndex]
            // Instantiate methods with static args
            val paramsToArgs = new StaticTypeReplacer(ti.staticParameters,
              toJavaList(trait_args))
            if (!skip) {
              
            def oneMethod(methodName: IdOrOp, methodFunc: Functional) = {
              val methodName2 = methodName.accept(paramsToArgs);
              val (paramTy, selfIndex, sparams) =
                paramTySchemaWithoutSelf(methodName, methodFunc, paramsToArgs)
              val first_analyzer = analyzer.extend(sparams, None)
              var new_analyzer = first_analyzer
              if (!methodFunc.name().equals(methodName)) {
                // TODO: work around the fact that TraitIndex includes
                // two copies of the same Functional for exported functional
                // methods, one under the local methodName and the other
                // under the unambiguous methodName.  Really the latter ought to
                // have a methodFunc with a different name() and no body.
                // System.err.println("   oneMethod: "+ methodFunc+" named "+methodName);
              } else {
                if (debugInheritedMethods)
                    System.err.println("   oneMethod: "+ methodFunc+" named "+methodName);
                var isOverridden = false
                val newOverloadings =
                  new HashSet[(Type, Int, List[StaticParam], Functional, StaticTypeReplacer, TraitType)]()
                for (
                  overloadings <- allMethods.get(methodName);
                  tup@(paramTyX, selfIndexX, sps, f, s, tyX) <- overloadings
                ) {
                  // ty.methodName(paramTy) vs tyX.methodName(paramTyX)
                  // ty > tyX  paramTy <= paramTyX    existing tyX overrides new ty
                  // ty < tyX  paramTy >= paramTyX    ty overrides extant tyX
                  // otherwise no relation.
                  if (debugInheritedMethods)
                      System.err.println("    "+methodFunc+" comparing "+f)

                  new_analyzer = new_analyzer.extend(sps, None)
                  
                  val tyX_le_ty = new_analyzer.lteq(tyX, ty)
                  val ty_le_tyX = new_analyzer.lteq(ty, tyX)
                  
                  if (tyX_le_ty) {
                    if (! ty_le_tyX) {
                        /*
                         * old receiver is strictly more specific
                         */
                        if (!isOverridden) {
                            isOverridden = selfIndex == selfIndexX &&
                                           new_analyzer.lteq(paramTy, paramTyX)
                            if (debugInheritedMethods && isOverridden)
                                System.err.println("    "+methodFunc+" overridden by "+f)
                        }
                    }
                    if (debugInheritedMethods)
                         System.err.println("      overload " + f)
                    newOverloadings += tup // keep old overloading
                    
                  } else if (ty_le_tyX &&
                             selfIndex == selfIndexX &&
                             new_analyzer.lteq(paramTy, paramTyX)) {
                    /*
                     * New receiver is more specific
                     */
                    // new overrides old, so do not include old.
                    if (debugInheritedMethods)
                         System.err.println("      dropped " + f)
                  } else {
                    // no relation to old, keep old.
                    if (debugInheritedMethods)
                         System.err.println("      overload " + f)
                    newOverloadings += tup
                  }
                  new_analyzer = first_analyzer
                }
                if (!isOverridden) {
                  if (debugInheritedMethods)
                         System.err.println("      added.")
                  newOverloadings += ((paramTy, selfIndex, sparams, methodFunc, paramsToArgs, ty))
                }
                
                allMethods += ((methodName, newOverloadings))
                if (debugInheritedMethods)
                         System.err.println("     allMethods=" +allMethods)
               }
            }
            def onePair[T <: Functional](t: Pair[IdOrOpOrAnonymousName, T]) =
              t.first match {
                case id: IdOrOp => oneMethod(id, t.second)
                case _ => ()
              }
            ti.dottedMethods.foreach(onePair)
            ti.functionalMethods.foreach(onePair)
            ti.getters.entrySet.foreach((e: JMap.Entry[Id, FieldGetterMethod]) => oneMethod(e.getKey, e.getValue))
            ti.setters.entrySet.foreach((e: JMap.Entry[Id, FieldSetterMethod]) => oneMethod(e.getKey, e.getValue))
            }
            val instantiated_extends_types =
              toListFromImmutable(ti.extendsTypes).map(_.accept(paramsToArgs)
                .asInstanceOf[TraitTypeWhere])
            traitsToDo ++= instantiated_extends_types
          case _ =>
        }
        skip = false
      }
    }
    for (
      (methodName, overloadings) <- allMethods;
      (_, _, _, f, s, tt) <- overloadings
    ) {
      methods.add(methodName, (f, s, tt))
    }
    methods
  }

  def inheritedMethods(extendedTraits: List[TraitTypeWhere],
                       analyzer: TypeAnalyzer):
        Relation[IdOrOpOrAnonymousName, (Functional, StaticTypeReplacer, TraitType)] = {
    val methods =
      new IndexedRelation[IdOrOpOrAnonymousName, (Functional, StaticTypeReplacer, TraitType)](false)
    inheritedMethods(extendedTraits, methods, analyzer)
  }

  def inheritedMethods(extendedTraits: JList[TraitTypeWhere],
                       analyzer: TypeAnalyzer):
        Relation[IdOrOpOrAnonymousName, (Functional, StaticTypeReplacer, TraitType)] =
    inheritedMethods(toListFromImmutable(extendedTraits),
      analyzer)

  /**
   * Returns a relation for the methods that are inherited 
   */
  def properlyInheritedMethods(tt: TraitType,
                               analyzer: TypeAnalyzer):
        Relation[IdOrOpOrAnonymousName, (Functional, StaticTypeReplacer, TraitType)] =
    gatherMethods(tt, analyzer, false)
    
  def properlyInheritedMethods(tt_id: Id,
                               analyzer: TypeAnalyzer):
        Relation[IdOrOpOrAnonymousName, (Functional, StaticTypeReplacer, TraitType)] =
    gatherMethods(tt_id, analyzer, false)
//   {
//     val methods =
//       new IndexedRelation[IdOrOpOrAnonymousName, (Functional, StaticTypeReplacer, TraitType)](false)
//     inheritedMethods(List(NF.makeTraitTypeWhere(tt)), methods, analyzer, true)
//   }


  def properlyInheritedMethodsNotIdenticallyCovered(tt_id: Id, analyzer: TypeAnalyzer):
         Relation[IdOrOpOrAnonymousName, (Functional, StaticTypeReplacer, TraitType)] = {
    removeIdenticallyCoveredMethods(properlyInheritedMethods(tt_id, analyzer), analyzer)
  }

  def allMethodsNotIdenticallyCovered(tt: TraitType, analyzer: TypeAnalyzer):
         Relation[IdOrOpOrAnonymousName, (Functional, StaticTypeReplacer, TraitType)] = {
    removeIdenticallyCoveredMethods(allMethods(tt, analyzer), analyzer)
  }

  private def removeIdenticallyCoveredMethods(methods: Relation[IdOrOpOrAnonymousName, (Functional, StaticTypeReplacer, TraitType)],
  	      				      analyzer: TypeAnalyzer):
        Relation[IdOrOpOrAnonymousName, (Functional, StaticTypeReplacer, TraitType)] = {
//    println("Removing identically covered methods: " + methods)
    val tsa = new TypeSchemaAnalyzer()(analyzer)
    val result = new IndexedRelation[IdOrOpOrAnonymousName, (Functional, StaticTypeReplacer, TraitType)](false)
    // For each method, check to see whether it is covered by another definition with identical domain.
    for ((meth, str, tt) <- methods.secondSet) {
      val thisDomain = fullyReplacedMethodDomain(meth, str, tsa)
      var include = true
      for ((meth2, str2, tt2) <- methods.secondSet) {
        if ((meth2.name == meth.name) &&
            (meth != meth2) &&
            (meth.asInstanceOf[HasSelfType].selfPosition == meth2.asInstanceOf[HasSelfType].selfPosition) &&
	    analyzer.lteq(tt2, tt) && !analyzer.lteq(tt, tt2)) {
          val thatDomain = fullyReplacedMethodDomain(meth2, str2, tsa)
          if (tsa.equivalentED(thisDomain, thatDomain)) include = false
        }
      }
      if (include) result.add(meth.name, (meth, str, tt))
    }
//    println("   with the result: " + result)
    result
  }

  def fullyReplacedMethodDomain(meth: Functional, str: StaticTypeReplacer, tsa: TypeSchemaAnalyzer): Type = {
    val dom = tsa.makeDomainFromArrow(makeLiftedArrowWithoutSelfFromFunctional(meth).get)
    insertStaticParams(clearStaticParams(dom), getStaticParameters(meth, true).map(sp => str.replaceStaticParam(sp)).toList)
  }


//   def allMethods(tt: TraitType, analyzer: TypeAnalyzer):
//         Relation[IdOrOpOrAnonymousName, (Functional, StaticTypeReplacer, TraitType)] =
//     inheritedMethods(List(NF.makeTraitTypeWhere(tt)), analyzer)

  def allMethods(tt: TraitType, analyzer: TypeAnalyzer):
         Relation[IdOrOpOrAnonymousName, (Functional, StaticTypeReplacer, TraitType)] =
    gatherMethods(tt, analyzer, true)

  def gatherMethods(tt: TraitType, analyzer: TypeAnalyzer, includeSelf: Boolean):
        Relation[IdOrOpOrAnonymousName, (Functional, StaticTypeReplacer, TraitType)] = {
          val tmp = gatherMethods(tt.getName, analyzer, includeSelf)
          val tt_args = tt.getArgs
          if ( tt_args.isEmpty ) {
            tmp
          } else {
            val ti = analyzer.traits.typeCons(tt.getName).unwrap
            val tt_params = ti.staticParameters
            val outer_str = new StaticTypeReplacer(tt_params, tt_args)
            // leave this for now to keep compilable.
            def relativizer(x:Pair[IdOrOpOrAnonymousName, (Functional, StaticTypeReplacer, TraitType)]):
               Pair[IdOrOpOrAnonymousName, (Functional, StaticTypeReplacer, TraitType)] = {
                val iooan = x.first()
                val (fl, str, tt) = x.second()
                new Pair(iooan, (fl, new StaticTypeReplacer(str, outer_str), outer_str.replaceIn(tt).asInstanceOf[TraitType]))
            }
            // It would be so nice if the Rice PLT tools came with bundled documentation, so I could figure out how to use them
            // tmp.applyToAll(relativizer)
            val result = new IndexedRelation[IdOrOpOrAnonymousName, (Functional, StaticTypeReplacer, TraitType)](false)
            for (bogus <- tmp) {
              result.add(relativizer(bogus))
            }
            result
          }
          
  }

  private def gatherMethods(tt_name: Id, analyzer: TypeAnalyzer, includeSelf: Boolean):
        Relation[IdOrOpOrAnonymousName, (Functional, StaticTypeReplacer, TraitType)] = {
    val result = new IndexedRelation[IdOrOpOrAnonymousName, (Functional, StaticTypeReplacer, TraitType)](false)
    toOption(analyzer.traits.typeCons(tt_name)) match {
      case Some(ti: TraitIndex) =>
        val traitsAndArgs = allSupertraitsAndStaticArgs(ti, analyzer)
        for (tname <- traitsAndArgs.keySet;
             (name, set) <- { val (ti, trait_args) = traitsAndArgs.get(tname); declaredMethods(tname, ti, Some(trait_args)) };
             data <- set)
          result.add(name, data)
        if (includeSelf) {
	  for ((name, set) <- declaredMethods(tt_name, ti, None);
               data <- set)
            result.add(name, data)
        }
      case _ =>
    }
    result
  }

  /**
   * Of the method declarations gathered for the trait or object tt (gatherMethods), those
   * it provides (Specification/basic/traits.tex, section "Method Declarations"): those it
   * declares, and those it inherits from its immediate supertypes, that is those they
   * provide, except one that a declaration of its own with the modifier override overrides
   * and one whose parameter types, the self parameter's apart, are those of a declaration
   * of its own. paramsOf gives a declaration's parameter types without self as tt has them,
   * a type schema over the method's own static parameters, or None where they cannot be
   * read; such a declaration excludes nothing and is excluded by nothing. A declaration
   * whose declaring type the walk over the extends clauses does not reach is kept.
   */
  def providedMethods(tt: TraitType,
                      methods: Relation[IdOrOpOrAnonymousName, (Functional, StaticTypeReplacer, TraitType)],
                      analyzer: TypeAnalyzer,
                      paramsOf: ((Functional, StaticTypeReplacer, TraitType)) => Option[Type]):
        Relation[IdOrOpOrAnonymousName, (Functional, StaticTypeReplacer, TraitType)] =
    providedAndOverridden(tt, methods, analyzer, paramsOf)._1

  /**
   * providedMethods, and beside it each declaration o of a type the walk reaches that keeps
   * that type from inheriting a declaration p, as (name, o, p, equal): equal when their
   * parameter types are the same, else o has the modifier override and p's are below o's,
   * and o is no setter beside a getter p.
   * What a type inherits through a conditional extends entry is read under the entry's
   * conditions, where they bound a static parameter of tt. self is tt's index where the
   * trait table does not know tt, as for an object expression (IndexBuilder.buildObjectExprIndex).
   */
  def providedAndOverridden(tt: TraitType,
                            methods: Relation[IdOrOpOrAnonymousName, (Functional, StaticTypeReplacer, TraitType)],
                            analyzer: TypeAnalyzer,
                            paramsOf: ((Functional, StaticTypeReplacer, TraitType)) => Option[Type],
                            self: Option[TraitIndex] = None):
        (Relation[IdOrOpOrAnonymousName, (Functional, StaticTypeReplacer, TraitType)],
         List[(IdOrOpOrAnonymousName, (Functional, StaticTypeReplacer, TraitType),
               (Functional, StaticTypeReplacer, TraitType), Boolean)]) = {
    type D = (Functional, StaticTypeReplacer, TraitType)
    val tsa = new TypeSchemaAnalyzer()(analyzer)
    def key(n: Id) = NU.nameString(n)
    def selfAt(f: Functional): Int = f match { case h: HasSelfType => h.selfPosition; case _ => -1 }
    def indexOf(n: Id): Option[TypeConsIndex] =
      if (self.isDefined && key(n) == key(tt.getName)) self else toOption(analyzer.traits.typeCons(n))
    // o, of one parameter, is a setter and p, of none, the getter of its name, which a setter does
    // not override (traits.tex, "Method Declarations"). The desugarer makes both declared methods,
    // which what they answer tells apart, as under walk (Constructor.setterBesideGetter): a setter
    // (), and a getter its field's value.
    def answersVoid(f: Functional) = toOption(f.getReturnType).exists(NU.isVoidType(_))
    def setterBesideGetter(o: Functional, p: Functional): Boolean =
      p.parameters.isEmpty && o.parameters.size == 1 &&
      (o.isInstanceOf[FieldSetterMethod] || (answersVoid(o) && !answersVoid(p)))
    // o, declared by a type, keeps that type from inheriting p, read by a: Some(equal), or None
    def excludes(o: D, p: D, a: TypeSchemaAnalyzer): Option[Boolean] =
      if (o._1.isInstanceOf[FunctionalMethod] != p._1.isInstanceOf[FunctionalMethod] ||
          selfAt(o._1) != selfAt(p._1) || !takesAsMany(o._1, p._1)) None
      else (paramsOf(o), paramsOf(p)) match {
        case (Some(od), Some(pd)) =>
          if (a.equivalentED(pd, od)) Some(true)
          else if (o._1.mods.isOverride && a.subtypeED(pd, od) && !setterBesideGetter(o._1, p._1)) Some(false)
          else None
        case _ => None }
    // each extends entry's type, and whether the entry is a conditional extension
    def supers(n: Id): List[(Id, Boolean)] = indexOf(n) match {
      case Some(ti: TraitIndex) =>
        toListFromImmutable(ti.extendsTypes).collect { case tw if tw.getBaseType.isInstanceOf[TraitType] =>
          (tw.getBaseType.asInstanceOf[TraitType].getName, analyzer.isConditional(tw)) }
      case _ => Nil }
    // A type inherits what a conditional extends entry brings only where the entry's
    // conditions hold, so that is read under them (TypeAnalyzer.conditionalParents), at the
    // instance at which tt reaches the type; a condition on a type variable that the
    // analyzer does not bind is not held, as conditionalParents leaves it unread.
    lazy val views: Map[String, TraitType] = indexOf(tt.getName) match {
      case Some(ti: TraitIndex) =>
        val toTT = new StaticTypeReplacer(ti.staticParameters, tt.getArgs)
        val sup = allSupertraitsAndStaticArgs(ti, analyzer)
        Map(key(tt.getName) -> tt) ++ toSet(sup.keySet).toList.map(n =>
          key(n) -> toTT.replaceIn(NF.makeTraitTypeForScala(n, sup.get(n)._2)).asInstanceOf[TraitType])
      case _ => Map(key(tt.getName) -> tt) }
    val held = new HashMap[(String, String), TypeSchemaAnalyzer]()
    def heldFor(n: Id, s: Id): TypeSchemaAnalyzer = held.getOrElseUpdate((key(n), key(s)), {
      val conds = views.get(key(n)).toList.flatMap(v => analyzer.conditionalParents(v)).collect {
        case (p: TraitType, cs) if key(p.getName) == key(s) => cs }.flatten.collect {
        case (x@SVarType(_, id, _), b) if analyzer.env.staticParam(id).isDefined =>
          new WhereExtends(NF.makeSpanInfo(NU.getSpan(x)), id, toJavaList(List(b))): WhereConstraint }
      if (conds.isEmpty) tsa
      else new TypeSchemaAnalyzer()(analyzer.extend(Nil, Some(NF.makeWhereClause(NU.getSpan(tt),
                                      toJavaList(List[WhereBinding]()), toJavaList(conds))))) })
    val result = new IndexedRelation[IdOrOpOrAnonymousName, D](false)
    var overridden = List[(IdOrOpOrAnonymousName, D, D, Boolean)]()
    for (name <- toSet(methods.firstSet)) {
      val all = toSet(methods.matchFirst(name))
      val byOwner = all.groupBy(d => key(d._3.getName))
      val memo = new HashMap[String, Set[D]]()
      def providedBy(n: Id, path: Set[String]): Set[D] = {
        val k = key(n)
        if (path.contains(k)) return Set()
        memo.getOrElse(k, {
          val own = byOwner.getOrElse(k, Set[D]())
          val bySuper = supers(n).map { case (s, conditional) =>
            (providedBy(s, path + k), if (conditional) heldFor(n, s) else tsa) }
          // p is inherited unless an own declaration keeps it out under each entry that brings it
          val inherited = bySuper.flatMap(_._1).toSet.filter { p =>
            val readings = if (bySuper.forall(_._2 eq tsa)) List(tsa)
                           else bySuper.collect { case (ps, a) if ps.contains(p) => a }.distinct
            val bys = readings.map(a => own.toList.flatMap(o => excludes(o, p, a).map(e => (o, e))))
            val by = if (bys.forall(!_.isEmpty)) bys.head else Nil
            for ((o, e) <- by ; if !overridden.exists(x => (x._2 eq o) && (x._3 eq p)))
              overridden = (name, o, p, e) :: overridden
            by.isEmpty }
          val r = own ++ inherited
          memo += (k -> r)
          r })
      }
      for (d <- providedBy(tt.getName, Set()) ++ all.filter(d => !memo.contains(key(d._3.getName))))
        result.add(name, d)
    }
    (result, overridden.reverse)
  }

  /**
   * Of two methods of one kind, o takes each number of arguments that p takes. A dotted call
   * passes its arguments as one tuple, which one parameter of o may hold. A functional method's
   * parameter type holds self in its place (overloading.tex, "Applicability to Named Functional
   * Calls"), so the types without self compare only where the parameters are as many: x: Any
   * beside self holds no tuple of a: ZZ32, b: ZZ32. A varargs parameter stands for any number.
   */
  private def takesAsMany(o: Functional, p: Functional): Boolean = {
    def varargs(f: Functional) = !f.parameters.isEmpty && NU.isVarargsParam(f.parameters.get(f.parameters.size - 1))
    if (!o.isInstanceOf[FunctionalMethod]) true
    else if (varargs(o)) p.parameters.size - (if (varargs(p)) 1 else 0) >= o.parameters.size - 1
    else !varargs(p) && o.parameters.size == p.parameters.size
  }

  /**
   * Each declaration p of the methods of the trait or object tt and of the types that it
   * extends (allMethods) that a declaration o with the modifier override keeps a type of
   * tt's walk from inheriting, p's parameter types without self strictly below o's, and
   * that tt does not provide, as (p's declaration, replacer and declaring type, and o's
   * declaration and declaring type): the checker's own table (providedAndOverridden), the
   * parameter types compared at the instance that the extends clauses give
   * (paramsWithoutSelfApart), not as schemas over each declaring trait's own static
   * parameters, whose bounds differ from trait to trait (Specification/basic/traits.tex,
   * section "Method Declarations"). The code generator's plan of tt's class (ClassPlan)
   * makes a call at p's signature run o.
   */
  def overriddenNotProvided(tt: TraitType, analyzer: TypeAnalyzer):
        JList[(Functional, StaticTypeReplacer, TraitType, Functional, TraitType)] = {
    val taken: Set[String] = toOption(analyzer.traits.typeCons(tt.getName)) match {
      case Some(ti: TraitIndex) => toListFromImmutable(ti.staticParameters).map(p => NU.nameString(p.getName)).toSet
      case _ => Set() }
    val methods = allMethods(tt, analyzer)
    // without an override among the gathered declarations, nothing is overridden
    if (!toSet(methods.secondSet).exists(_._1.mods.isOverride)) return new ArrayList()
    val (provided, overridden) =
      providedAndOverridden(tt, methods, analyzer, d => paramsWithoutSelfApart(d._1, d._2, taken))
    val kept = toSet(provided.secondSet).toList.map(_._1)
    toJavaList(for ((_, o, p, equal) <- overridden ; if !equal && !kept.exists(_ eq p._1))
                 yield (p._1, p._2, p._3, o._1, o._3))
  }

  /**
   * The parameter types of the method declaration f without self, as the type that the
   * replacer instantiates f's declaring trait for has them: a type schema over f's own
   * static parameters, or None where a parameter has no type. An own static parameter
   * whose name is in taken is renamed apart first, so that an argument which the replacer
   * puts in place of a parameter of the declaring trait is not captured.
   */
  def paramsWithoutSelfApart(f: Functional, replacer: StaticTypeReplacer, taken: Set[String]): Option[Type] = {
    val ps = toListFromImmutable(f.parameters)
    val kept = f match {
      case m: FunctionalMethod => ps.zipWithIndex.filter(_._2 != m.selfPosition).map(_._1)
      case _ => ps }
    paramsToType(kept, f.getSpan).map { t =>
      val own = toListFromImmutable(getStaticParameters(f, false))
      val ownNames = own.map(p => NU.nameString(p.getName)).toSet
      val clash = own.filter(p => taken.contains(NU.nameString(p.getName)))
      if (clash.isEmpty) replacer.replaceIn(insertStaticParams(t, getStaticParameters(f, false)))
      else {
        val subst: List[(IdOrOp, IdOrOp)] = clash.map { p =>
          val n = p.getName
          val fresh = Iterator.from(1).map(i => n.getText + "$" + i)
                              .find(m => !taken.contains(m) && !ownNames.contains(m)).get
          (n, NF.makeId(NU.getSpan(n), fresh)) }
        // every own parameter's bounds are renamed, so that a bound naming a renamed parameter names it still
        val renamed = own.map(p => {
          def bounds = toJavaList(toListFromImmutable(p.getExtendsClause).map(b =>
            SNodeUtil.alphaRename(subst, b).asInstanceOf[BaseType]))
          subst.find(_._1 == p.getName) match {
            case Some((_, m)) => NF.makeStaticParam(p, m.asInstanceOf[Id], bounds)
            case None => p.getName match {
              case n: Id if !p.getExtendsClause.isEmpty => NF.makeStaticParam(p, n, bounds)
              case _ => p }
          } })
        replacer.replaceIn(insertStaticParams(SNodeUtil.alphaRename(subst, t).asInstanceOf[Type], toJavaList(renamed)))
      }
    }
  }

   private val nullStaticTypeReplacer = new StaticTypeReplacer(new java.util.LinkedList[StaticParam](), new java.util.LinkedList[StaticArg]())

  /**
   * Returns a Scala HashMap that maps method names to sets of tuples
   * (Functional, StaticTypeReplacer, TraitType).
   */

  def declaredMethods(tname: Id, ti: TraitIndex, trait_args: Option[java.util.List[StaticArg]]):
        HashMap[IdOrOpOrAnonymousName, MSet[(Functional, StaticTypeReplacer, TraitType)]] = {
    val result = (new HashMap[IdOrOpOrAnonymousName, MSet[(Functional, StaticTypeReplacer, TraitType)]]
                  with MultiMap[IdOrOpOrAnonymousName, (Functional, StaticTypeReplacer, TraitType)])
    val (paramsToArgs, ty) = trait_args match {
       case Some(ta) => (new StaticTypeReplacer(ti.staticParameters, ta),
       	                 NF.makeTraitTypeForScala(tname, ta))
       case None => (nullStaticTypeReplacer,
                     NF.makeTraitType(NU.getSpan(tname), true, tname,
                                      staticParamsToArgs(ti.staticParameters), Collections.emptyList[StaticParam]))
    }

    def oneMethod(methodName: IdOrOp, methodFunc: Functional) = {
      if (!methodFunc.name().equals(methodName)) {
	// TODO: work around the fact that TraitIndex includes
	// two copies of the same Functional for exported functional
	// methods, one under the local methodName and the other
	// under the unambiguous methodName.  Really the latter ought to
	// have a methodFunc with a different name() and no body.
	// System.err.println("   oneMethod: "+ methodFunc+" named "+methodName);
      } else {
	result.addBinding(methodName, (methodFunc, paramsToArgs, ty))
      }
    }

    def onePair[T <: Functional](t: Pair[IdOrOpOrAnonymousName, T]) =
      t.first match {
	case id: IdOrOp => oneMethod(id, t.second)
	case _ => ()
      }

    def oneMapping(t: JMap.Entry[Id, Method]) = oneMethod(t.getKey, t.getValue)

    ti.dottedMethods.foreach(onePair)
    ti.functionalMethods.foreach(onePair)
    ti.getters.entrySet.foreach((e: JMap.Entry[Id, FieldGetterMethod]) => oneMethod(e.getKey, e.getValue))
    ti.setters.entrySet.foreach((e: JMap.Entry[Id, FieldSetterMethod]) => oneMethod(e.getKey, e.getValue))

    result
  }


  // TODO: This does not work properly because typechecker does not know a name for the type of an object expression.
  def allMethodsOfObjectExpr(oe: ObjectExpr, analyzer: TypeAnalyzer):
        Relation[IdOrOpOrAnonymousName, (Functional, StaticTypeReplacer, TraitType)] = {
    val methods =
      new IndexedRelation[IdOrOpOrAnonymousName, (Functional, StaticTypeReplacer, TraitType)](false)
    inheritedMethods(toList(oe.getHeader.getExtendsClause), methods, analyzer, false)
  }

  /**
   * The methods of an object expression, given by its index (IndexBuilder.buildObjectExprIndex),
   * as allMethods gathers a named trait's or object's: its own, under the index's name, and
   * those of every type that it extends, at the static arguments that its extends clauses give.
   */
  def allMethodsOfObjectExpr(oi: TraitIndex, analyzer: TypeAnalyzer):
        Relation[IdOrOpOrAnonymousName, (Functional, StaticTypeReplacer, TraitType)] = {
    val result = new IndexedRelation[IdOrOpOrAnonymousName, (Functional, StaticTypeReplacer, TraitType)](false)
    val traitsAndArgs = allSupertraitsAndStaticArgs(oi, analyzer)
    for (tname <- traitsAndArgs.keySet;
         (name, set) <- { val (ti, trait_args) = traitsAndArgs.get(tname); declaredMethods(tname, ti, Some(trait_args)) };
         data <- set)
      result.add(name, data)
    for ((name, set) <- declaredMethods(NU.getName(oi.ast), oi, None); data <- set)
      result.add(name, data)
    result
  }
 
  
  type FnAndSArgs = (Functional, Option[JList[StaticArg]])
  type GSDF = (Boolean, Boolean, Boolean, Boolean)
  type GetIndex = Id => Option[TypeConsIndex]
  type ErrorSignal = (String, HasAt) => Unit
  
  def uberInheritedMethods(b: BaseType)
        (implicit gi: GetIndex, h: HierarchyHistory, e: ErrorSignal, bs: GSDF): List[FnAndSArgs] = b match {
    case t@STraitType(_, id, _, _) => 
      gi(id) match {
        case Some(i: TraitIndex) =>
          uberInheritedMethods(i, Some(t.getArgs()))
        // An alias, which the disambiguator meets before the expansion: the type that it
        // stands for (types-vals-vars.tex, "Type Aliases"), once; the expansion refuses
        // an alias that stands for no trait type.
        case Some(a: TypeAliasIndex) =>
          com.sun.fortress.compiler.TypeAliasExpander.instance(a, t.getArgs) match {
            case s: BaseType if h.explore(a.`type`) => uberInheritedMethods(s)
            case _ => List()
          }
        case None =>
          e("The name" + id + " does not appear in the trait table.", id)
          List()
    }
    case a: AnyType => List()
    case _ =>
      // Only other possibility is a VarType.
      e("Type variable " + b + " must not appear " +
          "in the extends clause of a trait or object declaration.", b)
      List()
  }
  
  def uberInheritedMethods(tw: TraitTypeWhere)
        (implicit gi: GetIndex, h: HierarchyHistory, e: ErrorSignal, bs: GSDF): List[FnAndSArgs] = tw match {
    case STraitTypeWhere(_, t, _) if h.explore(t) => uberInheritedMethods(t)
    case _ => List()
  }
  
  def uberInheritedMethods(t: TraitIndex, a: Option[JList[StaticArg]])
        (implicit gi: GetIndex, h: HierarchyHistory, e: ErrorSignal, bs: GSDF): List[FnAndSArgs] = {
    def sub(x: TraitTypeWhere) = a match {
      case Some(as) => 
        val inner = new StaticTypeReplacer(t.staticParameters, as)
        x.accept(inner).asInstanceOf[TraitTypeWhere]
      case None => x
    }
    val eMethods = t.extendsTypes.flatMap{x => uberInheritedMethods(sub(x))}.toList
    val (g, s, d, f) = bs
    val get = if (g) t.getters().values().toList else List()
    val set = if (s) t.setters().values().toList else List()
    val dot = if (d) t.dottedMethods().secondSet().toList else List()
    val fun = if (f) t.functionalMethods().secondSet().toList else List()
    eMethods ++ (get ++ set ++ dot ++ fun).map((_, a))
  }

  def commonInheritedMethods(ws: Iterable[TraitTypeWhere], tt: TraitTable): List[Method] = {
    implicit val gi = (i: Id) => toOption(tt.typeCons(i))
    implicit val h = new HierarchyHistory
    implicit val e = (a: String, b: HasAt) => ()
    implicit val bs = (true, true, true, false)
    val fnsAndArgs = ws.toList.flatMap{uberInheritedMethods(_)}
    fnsAndArgs.map{
      case (m: Method, Some(as)) => instantiateMethodApart(m, as)
      case (m, None)  => bug(m + "is not a method or did not have static args.")
    }
  }

  // ---- TRIAL of the probe members: one answer to "which methods does this type have" ----

  /** The declarations of one name that the trait or object tn provides, by identity, read at
   *  its own static parameters (providedAndOverridden), and kept with the trait table. */
  private def providedDeclarations(tn: Id, name: IdOrOp, analyzer: TypeAnalyzer): java.util.Set[Functional] = {
    val question = ("provided", NU.nameString(tn), name.getText)
    analyzer.traits.sharedAnswer(question) match {
      case null =>
        val result = Collections.newSetFromMap(new java.util.IdentityHashMap[Functional, java.lang.Boolean]())
        toOption(analyzer.traits.typeCons(tn)) match {
          case Some(ti: TraitIndex) =>
            val params = toListFromImmutable(ti.staticParameters)
            val inside = TypeAnalyzer.make(analyzer.traits).extend(params, toOption(ti.ast.getHeader.getWhereClause))
            val tt = NF.makeTraitTypeForScala(tn, staticParamsToArgs(ti.staticParameters))
            val taken = params.map(p => NU.nameString(p.getName)).toSet
            val named = new IndexedRelation[IdOrOpOrAnonymousName, (Functional, StaticTypeReplacer, TraitType)](false)
            for (d <- toSet(allMethods(tt, inside).matchFirst(name))) named.add(name, d)
            for (d <- toSet(providedAndOverridden(tt, named, inside,
                              d => paramsWithoutSelfApart(d._1, d._2, taken))._1.secondSet)) result.add(d._1)
          case _ =>
        }
        analyzer.traits.shareAnswer(question, result)
        result
      case kept => kept.asInstanceOf[java.util.Set[Functional]]
    }
  }

  /** The named types whose members a value of type t has. */
  def memberTypes(t: Type, analyzer: TypeAnalyzer, seen: Set[String] = Set()): Set[TraitType] =
    memberTypesInOrder(t, analyzer, seen).toSet

  /** The same in the order in which t names them. */
  private def memberTypesInOrder(t: Type, analyzer: TypeAnalyzer, seen: Set[String]): List[TraitType] = t match {
    case s: TraitSelfType => analyzer.selfComprised(s) match {
      case Nil => memberTypesInOrder(s.getNamed, analyzer, seen)
      case listed => memberTypesInOrder(s.getNamed, analyzer, seen) ++
                     memberTypesInOrder(NF.makeMaybeUnionType(toJavaList(listed)), analyzer, seen)
    }
    case SObjectExprType(_, extended) => extended.flatMap(memberTypesInOrder(_, analyzer, seen))
    case t: TraitType => List(t)
    case i: IntersectionType => toListFromImmutable(i.getElements).flatMap(memberTypesInOrder(_, analyzer, seen))
    case SVarType(_, n, _) if !seen(NU.nameString(n)) => toOption(analyzer.env.staticParam(n)) match {
      case Some(p) => toListFromImmutable(p.getExtendsClause).flatMap(memberTypesInOrder(_, analyzer, seen + NU.nameString(n)))
      case None => Nil
    }
    case SUnionType(_, ts) =>
      val above = memberTypesInOrder(ts.head, analyzer, seen).flatMap(a =>
                    (analyzer.ancestors(a).collect { case b: TraitType => b } + a).toList).
                    filter(a => ts.forall(analyzer.lteq(_, a)))
      above.filter(a => !above.exists(b => !(b eq a) && analyzer.lteq(b, a) && !analyzer.lteq(a, b)))
    case _ => Nil
  }

  /** memberTypes for the code generator, in the order in which t names them. */
  def memberTypesJ(t: Type, analyzer: TypeAnalyzer): JList[TraitType] =
    toJavaList(memberTypesInOrder(t, analyzer, Set()).distinct)

  /** Whether the trait or object tn provides f, for the comparison with ClassPlan. */
  def providesDeclaration(tn: Id, f: Functional, analyzer: TypeAnalyzer): Boolean = f.name match {
    case n: IdOrOp => providedDeclarations(tn, n, analyzer).contains(f)
    case _ => false }

  /** The dotted methods, getters and setters of one name that a value of type t has. */
  def membersNamed(t: Type, name: IdOrOp, analyzer: TypeAnalyzer): Set[Method] =
    memberTypes(t, analyzer).flatMap { tt =>
      val provided = providedDeclarations(tt.getName, name, analyzer)
      (analyzer.ancestors(tt).collect { case a: TraitType => a } + tt).flatMap { a =>
        toOption(analyzer.traits.typeCons(a.getName)) match {
          case Some(ti: TraitIndex) =>
            (ti.getters.values.toList ++ ti.setters.values.toList ++ toSet(ti.dottedMethods.secondSet).toList).
              collect { case m: Method if m.name == name && provided.contains(m) => instantiateMethodApart(m, a.getArgs) }
          case _ => Nil
        }
      }
    }

  /** Whether a value of type t has the functional method f, which owner declares: true too where t is not below owner. */
  def hasFunctional(t: Type, f: Functional, owner: Id, name: IdOrOp, analyzer: TypeAnalyzer): Boolean = {
    def index(n: Id): Option[AnyRef] = toOption(analyzer.traits.typeCons(n))
    val declarer = index(owner)
    def isDeclarer(t: BaseType) = t match {
      case a: TraitType => index(a.getName).exists(i => declarer.exists(_ eq i))
      case _ => false }
    val below = memberTypes(t, analyzer).filter(tt => !isDeclarer(tt) && analyzer.ancestors(tt).exists(isDeclarer))
    below.isEmpty || below.exists(tt => providedDeclarations(tt.getName, name, analyzer).contains(f))
  }

  /* An inherited method instantiated with its declaring trait's static arguments,
   * each of its own static parameters whose name the arguments mention renamed apart
   * first, so that the arguments are not captured, as the overloading checker's
   * ownStaticParamsApart does. */
  private def instantiateMethodApart(m: Method, as: JList[StaticArg]): Method = {
    val noParams = toJavaList(List[StaticParam]())
    val args = toListFromImmutable(as)
    // The names of the static parameters that the arguments mention.
    val mentioned = scala.collection.mutable.Set[String]()
    object collect extends Walker {
      override def walk(x: Any): Any = x match {
        case t: VarType => mentioned += t.getName.getText; t
        case r: IntRef => mentioned += r.getName.getText; r
        case r: BoolRef => mentioned += r.getName.getText; r
        case r: DimRef => mentioned += r.getName.getText; r
        case r: UnitRef => mentioned += r.getName.getText; r
        case _ => super.walk(x)
      }
    }
    args.foreach(collect(_))
    val own = toListFromImmutable(m.staticParameters)
    val clash = own.filter(p => p.getName.isInstanceOf[Id] && mentioned.contains(p.getName.getText))
    if (clash.isEmpty) return m.instantiateTraitStaticParameters(noParams, as)
    val taken = own.map(_.getName.getText).toSet ++ mentioned
    val subst: List[(String, Id)] = clash.map { p =>
      val n = p.getName.asInstanceOf[Id]
      val fresh = Iterator.from(1).map(i => NF.makeId(NU.getSpan(n), n.getText + "$" + i))
                          .find(f => !taken.contains(f.getText)).get
      (n.getText, fresh) }
    val renamed = clash.zip(subst).map { case (p, (_, f)) => NF.makeStaticParam(p, f, p.getExtendsClause) }
    // The arguments replace the trait's parameters, and the new names the clashing
    // parameters, in the method's types and in its own parameters' declarations.
    val replacer =
      new StaticTypeReplacer(toJavaList(toListFromImmutable(m.traitStaticParameters) ++ clash),
                             toJavaList(args ++ renamed.map(staticParamToArg))) {
        override def forStaticParam(that: StaticParam): Node = {
          val updated = super.forStaticParam(that).asInstanceOf[StaticParam]
          subst.find(_._1 == that.getName.getText) match {
            case Some((_, f)) if that.getName.getApiName.isNone =>
              NF.makeStaticParam(updated, f, updated.getExtendsClause)
            case _ => updated
          }
        }
      }
    m.instantiateTraitStaticParameters(noParams, replacer)
  }
  
  def exprInheritedMethods(ws: Iterable[TraitTypeWhere], env: NameEnv)(implicit error: ErrorSignal): Set[FnDecl] = {
    implicit val gi = (i: Id) => Some(env.typeConsIndex(i))
    implicit val h = new HierarchyHistory
    implicit val bs = (false, false, true, false)
    val fnsAndArgs = ws.toList.flatMap{uberInheritedMethods(_)}
    fnsAndArgs.map{case (m: DeclaredMethod, a) => m.ast}.toSet
  }

  /* A member that a type provides, as name binding reads it: its name, the number of its
   * parameters (count) and their types where name binding knows them (types, else None),
   * self's not counted, whether it is a getter or setter (accessor), and the position of its
   * self parameter, -1 but for a functional method. */
  case class ProvidedMember(name: String, count: Int, types: Option[List[Type]],
                            accessor: Boolean, self: Int)

  /* The types of the parameters ps where name binding knows each: written, neither varargs
   * nor keyword, and naming only types that env holds as traits or objects (an alias, which
   * the expansion has not yet replaced, is not known) or static parameters; None if the
   * declaration has static parameters of its own, or if any one is not known. */
  def exprParamTypes(ps: List[Param], ownStaticParams: Boolean, env: NameEnv): Option[List[Type]] =
    if (ownStaticParams) None
    else {
      val ts = ps.map(p =>
        if (p.getVarargsType.isSome || p.getDefaultExpr.isSome) None
        else toOption(NU.optTypeOrPatternToType(p.getIdType)).filter(knownToNameBinding(_, env)))
      if (ts.forall(_.isDefined)) Some(ts.map(_.get)) else None
    }

  def knownToNameBinding(t: Type, env: NameEnv): Boolean = {
    var known = true
    object names extends Walker {
      override def walk(x: Any): Any = x match {
        case STraitType(_, id, _, _) =>
          (try { env.typeConsIndex(id) } catch { case _: Exception => null }) match {
            case _: TraitIndex =>
            case _ => known = false
          }
          super.walk(x)
        case _ => super.walk(x)
      }
    }
    names(t)
    known
  }

  /* Whether the parameter lists of the members a and b are one, as name binding can tell:
   * their types where it knows both's, each pair the same type, else their number. */
  def sameParameters(a: ProvidedMember, b: ProvidedMember): Boolean =
    a.count == b.count && ((a.types, b.types) match {
      case (Some(x), Some(y)) => x.zip(y).forall { case (s, t) =>
        try { com.sun.fortress.nodes_util.NodeComparator.compare(s, t) == 0 }
        catch { case _: Exception => true } }
      case _ => true })

  /* Whether the member o, declared by a type, keeps the member p of a supertrait from being
   * inherited: one name, self at one position, and one parameter list. */
  def keepsOut(o: ProvidedMember, p: ProvidedMember): Boolean =
    o.name == p.name && o.self == p.self && sameParameters(o, p)

  /* The getters, setters, dotted methods and functional methods that each of the types ws
   * provides, in their order, each as a ProvidedMember: a trait's own, and those that its
   * supertraits provide, at the instance that its extends clause names, less each that an
   * own one keeps from being inherited (keepsOut; traits.tex, "Method Declarations",
   * "inherits"). */
  def exprProvidedMembers(ws: Iterable[TraitTypeWhere], env: NameEnv): List[Set[ProvidedMember]] = {
    val memo = new java.util.IdentityHashMap[TraitIndex, Set[ProvidedMember]]()
    def ofType(b: BaseType, visiting: Set[AnyRef]): Set[ProvidedMember] = b match {
      case t@STraitType(_, id, args, _) => env.typeConsIndex(id) match {
        case i: TraitIndex => atInstance(ofIndex(i, visiting), i, t.getArgs)
        // an alias: the type that it stands for, as uberInheritedMethods reads it
        case a: TypeAliasIndex if !visiting(a) =>
          com.sun.fortress.compiler.TypeAliasExpander.instance(a, t.getArgs) match {
            case s: BaseType => ofType(s, visiting + a)
            case _ => Set()
          }
        case _ => Set()
      }
      case _ => Set()
    }
    // the members of the trait i, read over its static parameters, at the arguments args
    def atInstance(ms: Set[ProvidedMember], i: TraitIndex, args: JList[StaticArg]): Set[ProvidedMember] = {
      val ps = i.staticParameters
      if (ps.isEmpty) ms
      else if (ps.size != args.size) ms.map(_.copy(types = None))
      else {
        val r = new StaticTypeReplacer(ps, args)
        ms.map(m => m.copy(types = m.types.map(_.map(r.replaceIn(_)))))
      }
    }
    def member(f: Functional, accessor: Boolean): ProvidedMember = {
      val self = f match { case h: HasSelfType => h.selfPosition; case _ => -1 }
      val ps = toListFromImmutable(f.parameters).zipWithIndex.filter(_._2 != self).map(_._1)
      ProvidedMember(f.name.getText, ps.size, exprParamTypes(ps, !f.staticParameters.isEmpty, env),
                     accessor, self)
    }
    def ofIndex(t: TraitIndex, visiting: Set[AnyRef]): Set[ProvidedMember] =
      if (visiting(t)) Set()
      else if (memo.containsKey(t)) memo.get(t)
      else {
        val own = t.getters.values.toSet.map((m: FieldGetterMethod) => member(m, true)) ++
                  t.setters.values.toSet.map((m: FieldSetterMethod) => member(m, true)) ++
                  toSet(t.dottedMethods.secondSet).map((m: DeclaredMethod) => member(m, false)) ++
                  toSet(t.functionalMethods.secondSet).map((m: FunctionalMethod) => member(m, false))
        val inherited = t.extendsTypes.toList.flatMap(w => ofType(w.getBaseType, visiting + t))
        val provided = own ++ inherited.filter(p => !own.exists(o => keepsOut(o, p)))
        memo.put(t, provided)
        provided
      }
    ws.toList.map(w => ofType(w.getBaseType, Set()))
  }
  
  def oldInheritedMethods(ws: Iterable[TraitTypeWhere])(implicit ta: TypeAnalyzer): Map[IdOrOpOrAnonymousName, FnAndSArgs] = {
    implicit val gi = (i: Id) => Some(ta.typeCons(i))
    implicit val h = new HierarchyHistory
    implicit val e = (a: String, b: HasAt) => ()
    implicit val bs = (true, true, true, true)
    val fnsAndArgs = ws.toList.flatMap{uberInheritedMethods(_)}
    val idToFns = fnsAndArgs.groupBy{case (a, b) => a.name}
    val oracle = new OverloadingOracle()
    
    null
  }
  
  // TODO: Remove this
  private def paramTySchemaWithoutSelf(name: IdOrOpOrAnonymousName, func: Functional,
    paramsToArgs: StaticTypeReplacer) = {
    val span = NU.getSpan(name)
    val params = toListFromImmutable(func.parameters)
    val sparams = toListFromImmutable(func.staticParameters)
    val (paramsSansSelf, sp) =
      func match {
        case st: HasSelfType if st.selfPosition >= 0 =>
          val stp = st.selfPosition
          (params.take(stp) ++ params.drop(stp + 1), stp)
        case _ => (params, -1)
      }
    paramsToType(paramsSansSelf, span) match {
      case Some(t) => (paramsToArgs.replaceIn(t), sp, sparams)
      case _ => (NF.makeVoidType(span), sp, sparams)
    }
  }
  
  def paramTypeWithoutSelf(func: Functional with HasSelfType) = {
    val stp = func.selfPosition
    val params = toListFromImmutable(func.parameters)
    val span = NU.getSpan(func.name)
    val paramsSansSelf =
      if (stp >= 0)
        params.take(stp) ++ params.drop(stp + 1)
      else
        params
    val paramTypeSansSelf = paramsToType(paramsSansSelf, span).get
    (paramTypeSansSelf, func.selfType.unwrap, stp)
  }

  /* Returns the type of the given list of parameters. */
  def paramsToType(params: List[Param], span: Span): Option[Type] =
    params.size match {
      case 0 => Some(NF.makeVoidType(span))
      case 1 => paramToType(params.head)
      case _ =>
        val elems = params.map(paramToType)
        if (elems.forall(_.isDefined))
          Some(NF.makeTupleType(NU.spanAll(toJavaList(params)),
            toJavaList(elems.map(_.get))))
        else None
    }

  /* Returns the type of the given parameter. */
  def paramToType(param: Param): Option[Type] =
    toOption(param.getIdType) match {
      case Some(ty) =>
        ty match {
          case p@SPattern(_, _, _) => bug("Pattern should be desugared away: " + p)
          case t@SType(_) => Some(t)
        }
      case _ =>
        toOption(param.getVarargsType) match {
          case Some(ty) => Some(ty)
          case _ => None
        }
    }

  /**
   * Given an ObjectExpr, returns the Type of the expression.
   * @return
   */
  def getObjectExprType(obj: ObjectExpr): SelfType = {
    var extends_types =
      toListFromImmutable(NU.getExtendsClause(obj)).map(_.getBaseType)
    if (extends_types.isEmpty) extends_types = List(Types.OBJECT)
    NF.makeObjectExprType(toJavaList(extends_types))
  }

  /**
   * Simply provides a convenient extractor pattern for getting the self type
   * and self position out of an AppCandidate.
   */
  object AppCandidateMethodInfo {
    def unapply(c: AppCandidate): Option[(Type, Int)] = c match {
      case AppCandidate(SArrowType(_, _, _, _, _, Some(SMethodInfo(t, p))), _, _, _, _) =>
        Some((t, p))
      case _ => None
    }
  }

  /**
   * Prunes any candidates of overlapping functional and dotted methods. We
   * prune a candidate method if there is an applicable candidate whose self
   * parameter / receiver is a supertype, and the remaining parameters are
   * non-disjoint. The statically most applicable candidate should never be
   * pruned.
   */
  def pruneMethodCandidates(candidates: List[AppCandidate],
    sma: AppCandidate)(implicit analyzer: TypeAnalyzer): List[AppCandidate] = {
    // Partition the candidates by self position.
    val candidateBuckets = new HashMap[Int, ArrayBuffer[AppCandidate]]
    for (c@AppCandidateMethodInfo(_, pos) <- candidates) {
      candidateBuckets.getOrElseUpdate(pos, new ArrayBuffer) += c
    }

    // Now prune each bucket.
    val pruned = new HashSet[AppCandidate]
    for (bucket <- candidateBuckets.valuesIterator) {

      // Loop over distinct, unpruned candidate pairs.
      for {
        c1@AppCandidateMethodInfo(st1, _) <- bucket
        c2@AppCandidateMethodInfo(st2, _) <- bucket
        if (c1 ne c2) && !pruned(c1) && !pruned(c2)
      } {

        // If c2 is not the statically most applicable candidate, and c2's self
        // type is a strict subtype of c1's self type, and if c1
        // and c2 domains aren't disjoint, then they overlap -- prune c2.
        if ((c2 ne sma)
          && !isTrue(analyzer.equivalent(st1, st2))
          && isTrue(analyzer.subtype(st2, st1))
          && !analyzer.definitelyExcludes(c1.arrow.getDomain, c2.arrow.getDomain)) {
          pruned += c2
        }
      }
    }

    // Remove the pruned candidates.
    candidates.filterNot(c => pruned.contains(c))
  }

  /**
   * If this arrow type has a self type in the dotted method position, then
   * return the pair `(st, dom)`, where `st` is the self type and `dom` is the
   * domain. Otherwise, just return the domain.
   */
  def getDomainAndSelfType(t: ArrowType): Type =
    toOption(t.getMethodInfo) match {
      case Some(SMethodInfo(st, -1)) =>
        STupleType(t.getDomain.getInfo, List(st, t.getDomain), None, Nil)
      case _ => t.getDomain
    }

  /**
   * Return a set of all the VarTypes found within the given type.
   */
  def getVarTypes(t: Type): Set[VarType] = {
    val varTypes = new HashSet[VarType]

    // Add all VarTypes to the set.
    object varTypeFinder extends Walker {
      override def walk(node: Any) = node match {
        case x: VarType => varTypes += x; x
        case _ => super.walk(node)
      }
    }
    varTypeFinder(t)

    // Return the VarTypes as an immutable set.
    varTypes.toSet
  }

  /**
   * Return a set of all the inference vars found within the given type.
   */
  def getInferenceVars(t: Type): Set[_InferenceVarType] = {
    val infVars = new HashSet[_InferenceVarType]

    // Add all inference vars to the set.
    object infVarFinder extends Walker {
      override def walk(node: Any) = node match {
        case x: _InferenceVarType => infVars += x; x
        case _ => super.walk(node)
      }
    }
    infVarFinder(t)

    // Return the inference vars as an immutable set.
    infVars.toSet
  }

  /**
   * Given a partial function from type variables to types, return a new
   * function that will recursively apply the former to each VarType or
   * _InferenceVarType in the domain. Effectively, a substitution of the form
   * {T -> U} will be lifted to recursively replace any occurrence of T with U
   * inside another type, where T and U can be either VarTypes or
   * _InferenceVarTypes.
   *
   * The implicit Manifest object allows us to know the runtime representation
   * of T, the type of the type variable on which `subst` is defined. From it
   * we can get the Class object for T and check if a given type is an
   * instance of that, and if so, we then check whether `subst` is defined at
   * that type. Note that for any statically known class type, its Manifest
   * exists and will be implicitly passed at the call site.
   */
  def liftSubstitution[T, U, V](subst: PartialFunction[U, T])(implicit m: scala.reflect.Manifest[U]): V => V = {

    // Get the runtime Class object for T so that we can be sure whether subst
    // is defined on it or not.
    val tClass = m.erasure

    // Create a walker that replace any occurrence of the parameter found
    // within an AST.
    object replacer extends Walker {
      override def walk(node: Any): Any = node match {
        case x: U if tClass.isInstance(x) && subst.isDefinedAt(x) => subst(x)
        case _ => super.walk(node)
      }
    }

    // Create the resulting closure that simply applies the walker.
    (t: V) => replacer(t).asInstanceOf[V]
  }

  def killIvars: Type => Type = liftSubstitution(new PartialFunction[_InferenceVarType, Type] {
    def apply(y: _InferenceVarType) = BOTTOM
    def isDefinedAt(y: _InferenceVarType) = true
  })

  /** Binds every type inference variable left open to Any, the top. */
  def topIvars: Type => Type = liftSubstitution(new PartialFunction[_InferenceVarType, Type] {
    def apply(y: _InferenceVarType) = ANY
    def isDefinedAt(y: _InferenceVarType) = true
  })

  /**
   * Refuses the given ast, with the place of each, where it holds AST nodes
   * that should be removed after type checking (TreeCheck):
   *     AmbiguousMultifixOpExpr
   *     ArrayType
   *     Juxt
   *     MathItem
   *     MathPrimary
   *     MatrixType
   *     _InferenceVarType
   */
  def assertAfterTypeChecking(ast: Node): Boolean = {
    com.sun.fortress.compiler.TreeCheck.refuseLeftNodes(ast)
    false
  }

  val leftOxfordBracket = "[\\"
  val rightOxfordBracket = "\\]"

  def typeToString(t: Type): String = {
    if (t.getInfo.getStaticParams.isEmpty)
      return t.toString
    val sparams = getStaticParams(t)
    sparams.mkString(leftOxfordBracket, ", ", rightOxfordBracket) + t.toString
  }

  def typeAndSpanToString(t: Type): String = typeToString(t) + " @ " + NU.getSpan(t) 
}
