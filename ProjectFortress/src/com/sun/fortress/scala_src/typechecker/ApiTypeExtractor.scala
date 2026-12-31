/*******************************************************************************
    Copyright 2009,2010, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

 ******************************************************************************/

package com.sun.fortress.scala_src.typechecker

import _root_.java.util.ArrayList
import com.sun.fortress.compiler.GlobalEnvironment
import com.sun.fortress.compiler.Types
import com.sun.fortress.compiler.disambiguator.TopLevelEnv
import com.sun.fortress.compiler.index.ApiIndex
import com.sun.fortress.compiler.index.ComponentIndex
import com.sun.fortress.compiler.index.FieldGetterOrSetterMethod
import com.sun.fortress.compiler.index.ObjectTraitIndex
import com.sun.fortress.compiler.index.TraitIndex
import com.sun.fortress.compiler.typechecker.StaticTypeReplacer
import com.sun.fortress.compiler.typechecker.TypeNormalizer
import com.sun.fortress.exceptions.StaticError
import com.sun.fortress.exceptions.TypeError
import com.sun.fortress.nodes._
import com.sun.fortress.nodes_util.NodeUtil
import com.sun.fortress.scala_src.nodes._
import com.sun.fortress.scala_src.useful._
import com.sun.fortress.scala_src.useful.Lists._
import com.sun.fortress.scala_src.useful.Options._
import com.sun.fortress.scala_src.useful.Sets._

/* Get types from exported APIs.
 * PropertyDecl is not yet handled.
 * Abstract function declarations coverage is not yet handled.
 * A varargs parameter writes its type, and is kept as written.
 * A method's parameter that neither it nor the api types takes its type from
 * the abstract declaration that the method implements.
 */
class ApiTypeExtractor(component: ComponentIndex,
                       globalEnv: GlobalEnvironment) extends Walker {

  var exports = Map[APIName, ApiIndex]()
  var inTraitOrObject: Option[IdOrOpOrAnonymousName] = None
  // The types that the trait or object being walked extends.
  var inExtends: List[TraitType] = Nil

  def check() = {
    for ( api <- toSet(component.exports) ) {
      exports += ((api, globalEnv.api(api)))
    }
    walk(component.ast) match {
      case ast: Node if !ObjectExpressions.all(ast).isEmpty => InObjectExpressions.walk(ast)
      case ast => ast
    }
  }

  /* An object expression's members, walked as an object's. */
  private object InObjectExpressions extends Walker {
    override def walk(node: Any): Any = node match {
      case SObjectExpr(info, STraitTypeHeader(sparams, mods, name, where, throwsC, contract, extendsC, params, decls), self) =>
        inTraitOrObject = Some(name)
        inExtends = baseTypes(extendsC)
        val typed = ApiTypeExtractor.this.walk(decls)
        inTraitOrObject = None
        inExtends = Nil
        SObjectExpr(info, STraitTypeHeader(sparams, mods, name, where, throwsC, contract, extendsC, params,
                                           walk(typed).asInstanceOf[List[Decl]]), self)
      case _: Type | _: FunctionalRef => node
      case _ => super.walk(node)
    }
  }

  val errors = new ArrayList[StaticError]()
  def getErrors() = errors
  private def error(s:String, n:Node) = errors.add(TypeError.make(s,n))

  /* A type that an exported api gives, with the component's own types named as the
   * component's text names them (TopLevelEnv.apiQualifyIfComponentExports): an api and
   * one that it comprises give one type two names. */
  private object InOwnNames extends Walker {
    override def walk(node: Any): Any = node match {
      case id@SId(info, Some(_), text) =>
        val simple = SId(info, None, text)
        val own = if ( component.typeConses.containsKey(simple) )
                    TopLevelEnv.apiQualifyIfComponentExports(component, globalEnv, simple)
                  else id
        if ( ExportChecker.equalIds(own, id)(globalEnv) ) own else id
      case _ => super.walk(node)
    }
  }
  private def inOwnNames[T <: TypeOrPattern](t: T): T = InOwnNames.walk(t).asInstanceOf[T]

  private def isExported(o: TraitObjectDecl): Option[(APIName, Type)] = {
    val name = NodeUtil.getName(o)
    for ( api <- exports.keySet ) {
      val typeConses = exports.get(api).get.typeConses
      if ( typeConses.keySet.contains(name) &&
           NodeUtil.isObject(typeConses.get(name)) ) {
        val od = typeConses.get(name).ast.asInstanceOf[ObjectDecl]
        toOption(NodeUtil.getParams(od)) match {
          case Some(_) => return Some((api, inOwnNames(NodeUtil.getParamType(od).unwrap)))
          case _ =>
        }
      }
    }
    None
  }

  private def isExported(f: FnDecl, isMethod: Option[IdOrOpOrAnonymousName]): Option[(APIName, Type, Type)] = {
    def reportFnDecl(api: APIName, fd: FnDecl) = {
      Some((api, inOwnNames(NodeUtil.getParamType(fd)), inOwnNames(NodeUtil.getReturnType(fd).unwrap)))
    }
    /* A variable or a field of an arrow type, which f can stand for. */
    def reportLValue(api: APIName, lvalue: LValue) = lvalue.getIdType.unwrap match {
      case t: ArrowType =>
        val typeInAPI = inOwnNames(t)
        Some((api, typeInAPI.getDomain, typeInAPI.getRange))
      case _ => None
    }
    /* The type that the api's getter or setter reads or takes, an explicit one or a field's own. */
    def typeOf(accessor: FieldGetterOrSetterMethod) =
      inOwnNames(accessor.ast.getIdType.unwrap.asInstanceOf[Type])
    val name = NodeUtil.getName(f)
    // the api's declaration of the name that f satisfies: the one of f's own parameter
    // types, where exactly one has them
    def satisfied(fds: Set[FnDecl]): Option[FnDecl] =
      fds.filter(sameParamTypes(f, _)).toList match {
        case List(fd) => Some(fd)
        case _ => None
      }
    if ( isMethod.isDefined ) {
      val owner = isMethod.get
      for ( api <- exports.keySet ) {
        val typeConses = exports.get(api).get.typeConses
        if ( typeConses.keySet.contains(owner) &&
             NodeUtil.isTraitOrObject(typeConses.get(owner)) ) {
          val tindex = typeConses.get(owner).asInstanceOf[TraitIndex]
          val mods = NodeUtil.getMods(f)
          if ( mods.isGetter && tindex.getters.keySet.contains(name) )
            return Some((api, Types.VOID, typeOf(tindex.getters.get(name))))
          if ( mods.isSetter && tindex.setters.keySet.contains(name) )
            return Some((api, typeOf(tindex.setters.get(name)), Types.VOID))
          if ( tindex.dottedMethods.firstSet.contains(name) )
            satisfied(toSet(tindex.dottedMethods.matchFirst(name)).collect {
                        case SDeclaredMethod(fd,_) => fd }) match {
              case Some(fd) => return reportFnDecl(api, fd)
              case _ =>
            }
          if ( tindex.functionalMethods.firstSet.contains(name) )
            satisfied(toSet(tindex.functionalMethods.matchFirst(name)).collect {
                        case SFunctionalMethod(fd,_) => fd }) match {
              case Some(fd) => return reportFnDecl(api, fd)
              case _ =>
            }
          if ( NodeUtil.isObject(typeConses.get(owner)) &&
               typeConses.get(owner).asInstanceOf[ObjectTraitIndex].fields.keySet.contains(name) )
            typeConses.get(owner).asInstanceOf[ObjectTraitIndex].fields.get(name) match {
              case SDeclaredVariable(lvalue) => return reportLValue(api, lvalue)
              case _ =>
            }
        }
      }
    } else {
      for ( api <- exports.keySet ) {
        val functions = exports.get(api).get.functions
        val variables = exports.get(api).get.variables
        if ( functions.firstSet.contains(name) )
          satisfied(toSet(functions.matchFirst(name)).collect {
                      case SDeclaredFunction(fd) => fd }) match {
            case Some(fd) => return reportFnDecl(api, fd)
            case _ =>
          }
        // Check abstract function declarations of the form of variable declarations
        if ( variables.keySet.contains(name) )
          variables.get(name) match {
            case SDeclaredVariable(lvalue) => return reportLValue(api, lvalue)
            case _ =>
          }
      }
    }
    None
  }

  /* The api's parameter type gives the plain parameters' types, as its elements
   * where it is a tuple, and a varargs parameter's type apart, as the tuple's
   * varargs type or, for a lone varargs parameter, as the whole type
   * (NodeUtil.getParamType); a varargs parameter, the last, is kept as written. */
  private def forParams(params: List[Param], paramTypeInAPI: Type) = {
    val (plain, varargs) = params.partition(_.getVarargsType.isNone)
    (plain.length, varargs.length) match {
      case (0, _) => params
      case (1, 0) => List(forParam((params.head, paramTypeInAPI)))
      case _ =>
        plain.zip(toListFromImmutable(paramTypeInAPI.asInstanceOf[TupleType].getElements)).map(forParam) ++
          varargs
    }
  }

  private def forParam(pair:(Param, Type)) = pair._1 match {
    case SParam(info, name, mods, ty, exp, varargsTy) =>
      val newTy = ty match {
        case Some(_) => ty
        case None => Some(pair._2)
      }
      SParam(info, name, mods, newTy, exp, varargsTy)
    case p => p
  }

  private def forLValue(v: LValue, isField: Option[IdOrOpOrAnonymousName]): LValue = v match {
    case SLValue(info, name, mods, ty, mutable) =>
      if ( ty.isNone ) {
        if ( isField.isDefined ) {
          val owner = isField.get
          for ( api <- exports.keySet ) {
            val typeConses = exports.get(api).get.typeConses
            if ( typeConses.keySet.contains(owner) &&
                 NodeUtil.isObject(typeConses.get(owner)) ) {
              val tindex = typeConses.get(owner).asInstanceOf[ObjectTraitIndex]
              if ( tindex.fields.keySet.contains(name) )
                tindex.fields.get(name) match {
                  case SDeclaredVariable(lvalue) =>
                    return SLValue(info, name, mods, toOption(lvalue.getIdType).map(inOwnNames(_)), mutable)
                }
            }
          }
          v
        } else {
          for ( api <- exports.keySet ) {
            val variables = exports.get(api).get.variables
            if ( variables.keySet.contains(name) )
              variables.get(name) match {
                case SDeclaredVariable(vInAPI) =>
                  return SLValue(info, name, mods, toOption(vInAPI.getIdType).map(inOwnNames(_)), mutable)
              }
          }
          v
        }
      } else v
    case _ => v
  }

  private def paramWithoutType(p: Param) =
    p.getIdType.isNone && p.getVarargsType.isNone

  /* Whether a type of the component is a type of a declaration that it stands for, as
   * the export check compares them (ExportChecker.equalTypes). The component is as it is
   * written here, and an api is normalized, so both are: an array type is then the
   * library's trait in both (TypeNormalizer). */
  private def sameType(x: Type, y: Type): Boolean =
    ExportChecker.equalTypes(TypeNormalizer.normalize(x), TypeNormalizer.normalize(y))(globalEnv)

  /* Whether the component's declaration f has the parameter types of the api's fd:
   * as many parameters, and at each one f gives a type, the same type. */
  private def sameParamTypes(f: FnDecl, fd: FnDecl): Boolean = {
    def same(a: Option[_], b: Option[_]) = (a, b) match {
      case (None, None) => true
      case (Some(x: Type), Some(y: Type)) => sameType(x, y)
      case _ => false
    }
    val ps = toListFromImmutable(NodeUtil.getParams(f))
    val qs = toListFromImmutable(NodeUtil.getParams(fd))
    ps.length == qs.length &&
    ps.zip(qs).forall { case (p, q) =>
      paramWithoutType(p) ||
      (same(toOption(p.getIdType), toOption(q.getIdType)) &&
       same(toOption(p.getVarargsType), toOption(q.getVarargsType))) }
  }

  private def baseTypes(extendsC: List[TraitTypeWhere]): List[TraitType] =
    extendsC.flatMap(_.getBaseType match { case t: TraitType => List(t); case _ => Nil })

  // The index of the trait that t names: the component's own, or an api's.
  private def traitIndex(t: TraitType): Option[TraitIndex] = {
    val n = t.getName
    val tc = toOption(n.getApiName) match {
      case Some(api) if globalEnv.definesApi(api) =>
        globalEnv.api(api).typeConses.get(SId(n.getInfo, None, n.getText))
      case Some(_) => null
      case None => component.typeConses.get(n)
    }
    tc match { case ti: TraitIndex => Some(ti); case _ => None }
  }

  private def isSelf(p: Param) = p.getName.getText == "self"

  /* The parameter types of each abstract method named as f, of as many parameters
   * and without static parameters of its own, that a type of supers declares or
   * inherits, at the instance that supers gives, where each parameter other than
   * self that f types has its type (sameType). A method is abstract by
   * its modifier, or where it has no body outside an api. A supertype that an api's
   * trait names without its api is found only among the component's own types. */
  private def implemented(f: FnDecl, supers: List[TraitType], seen: Set[String]): List[List[Option[Type]]] =
    supers.flatMap { t =>
      val key = t.toString
      traitIndex(t) match {
        case Some(ti) if !seen(key) && ti.staticParameters.size == t.getArgs.size =>
          val replacer = new StaticTypeReplacer(ti.staticParameters, t.getArgs)
          val name = NodeUtil.getName(f)
          val fds = (toSet(ti.dottedMethods.matchFirst(name)).toList.map(_.ast) ++
                     toSet(ti.functionalMethods.matchFirst(name)).toList.map(_.ast)).collect {
                       case fd: FnDecl => fd }
          val ps = toListFromImmutable(NodeUtil.getParams(f))
          val own = fds.filter { fd =>
            (NodeUtil.getMods(fd).isAbstract ||
             (fd.getBody.isNone && !NodeUtil.getSpan(fd).getFileName.endsWith(".fsi"))) &&
            NodeUtil.getStaticParams(fd).isEmpty
          }.map(fd => toListFromImmutable(NodeUtil.getParams(fd)).map(q =>
            toOption(q.getIdType).collect { case ty: Type => replacer.replaceIn(ty) })).filter { qs =>
            qs.length == ps.length &&
            ps.zip(qs).forall {
              case (p, _) if paramWithoutType(p) || isSelf(p) => true
              case (p, Some(q)) => toOption(p.getIdType).exists {
                case pt: Type => sameType(pt, q)
                case _ => false
              }
              case _ => false
            }
          }
          val ups = baseTypes(toListFromImmutable(ti.extendsTypes)).map(b =>
            replacer.replaceIn(b).asInstanceOf[TraitType])
          own ++ implemented(f, ups, seen + key)
        case _ => Nil
      }
    }

  /* f, a method of the trait or object being walked, with each parameter that it
   * leaves untyped, other than self, typed as the one abstract declaration that it
   * implements types it; f as it is where no such declaration or several give
   * different types. */
  private def fromImplemented(f: FnDecl): FnDecl = f match {
    case SFnDecl(info, SFnHeader(sparams, mods, name, where, throwsC, contract, params, returnType),
                 unambiguousName, body, impName)
        if inTraitOrObject.isDefined && sparams.isEmpty &&
           params.exists(p => paramWithoutType(p) && !isSelf(p)) =>
      implemented(f, inExtends, Set()).groupBy(_.toString).values.map(_.head).toList match {
        case List(qs) =>
          val typed = params.zip(qs).map {
            case (p@SParam(pinfo, pname, pmods, None, exp, None), Some(q)) if !isSelf(p) =>
              SParam(pinfo, pname, pmods, Some(q), exp, None)
            case (p, _) => p
          }
          SFnDecl(info, SFnHeader(sparams, mods, name, where, throwsC, contract, typed, returnType),
                  unambiguousName, body, impName)
        case _ => f
      }
    case _ => f
  }

  override def walk(node:Any):Any = {
    node match {
      case t@STraitDecl(info,
                        STraitTypeHeader(sparams, mods, name, where,
                                         throwsC, contract, extendsC, params, decls),
                        self, excludes, comprises, ellipses) =>
        inTraitOrObject = Some(name)
        inExtends = baseTypes(extendsC)
        val newParams =
          if ( params.isSome && params.unwrap.exists(paramWithoutType) )
            isExported(t) match {
              // If this object o is exported by an API api
              case Some((api, paramTypeInAPI)) =>
                Some(forParams(params.unwrap, paramTypeInAPI))
              case _ => params
            }
          else params
        val newHeader = STraitTypeHeader(sparams, mods, name, where,
                                         throwsC, contract, extendsC, newParams,
                                         walk(decls).asInstanceOf[List[Decl]])
        inTraitOrObject = None
        inExtends = Nil
        STraitDecl(info, newHeader, self, excludes, comprises, ellipses)

      case o@SObjectDecl(info,
                         STraitTypeHeader(sparams, mods, name, where,
                                          throwsC, contract, extendsC, params, decls),
                         self) =>
        inTraitOrObject = Some(name)
        inExtends = baseTypes(extendsC)
        val newParams =
          if ( params.isSome && params.unwrap.exists(paramWithoutType) )
            isExported(o) match {
              // If this object o is exported by an API api
              case Some((api, paramTypeInAPI)) =>
                Some(forParams(params.unwrap, paramTypeInAPI))
              case _ => params
            }
          else params
        val newHeader = STraitTypeHeader(sparams, mods, name, where,
                                         throwsC, contract, extendsC, newParams,
                                         walk(decls).asInstanceOf[List[Decl]])
        inTraitOrObject = None
        inExtends = Nil
        SObjectDecl(info, newHeader, self)

      case f@SFnDecl(info,
                     SFnHeader(sparams, mods, name, where,
                               throwsC, contract, params, returnType),
                     unambiguousName, body, impName) =>
        if ( NodeUtil.getReturnType(f).isNone ||
             toListFromImmutable(NodeUtil.getParams(f)).exists(paramWithoutType) ) {
          isExported(f, inTraitOrObject) match {
            // If this function f is exported by an API api
            case Some((api, paramTypeInAPI, returnTypeInAPI)) =>
              val newReturnType = returnType match {
                case Some(_) => returnType
                // and f does not have a return type annotation,
                // get the type from the API api
                case _ => Some(returnTypeInAPI)
              }
              fromImplemented(SFnDecl(info,
                      SFnHeader(sparams, mods, name, where, throwsC, contract,
                                forParams(params, paramTypeInAPI), newReturnType),
                      unambiguousName, body, impName))
            case _ => fromImplemented(f)
          }
        } else f

      case v@SVarDecl(info, lhs, body) =>
        SVarDecl(info, lhs.map(forLValue(_, inTraitOrObject)), body)

      case _ => super.walk(node)
    }
  }
}
