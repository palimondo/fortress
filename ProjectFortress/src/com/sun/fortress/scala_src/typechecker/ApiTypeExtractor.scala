/*******************************************************************************
    Copyright 2009,2010, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

 ******************************************************************************/

package com.sun.fortress.scala_src.typechecker

import _root_.java.util.ArrayList
import com.sun.fortress.compiler.GlobalEnvironment
import com.sun.fortress.compiler.index.ApiIndex
import com.sun.fortress.compiler.index.ComponentIndex
import com.sun.fortress.compiler.index.ObjectTraitIndex
import com.sun.fortress.compiler.index.TraitIndex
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
 */
class ApiTypeExtractor(component: ComponentIndex,
                       globalEnv: GlobalEnvironment) extends Walker {

  var exports = Map[APIName, ApiIndex]()
  var inTraitOrObject: Option[IdOrOpOrAnonymousName] = None

  def check() = {
    for ( api <- toSet(component.exports) ) {
      exports += ((api, globalEnv.api(api)))
    }
    walk(component.ast)
  }

  val errors = new ArrayList[StaticError]()
  def getErrors() = errors
  private def error(s:String, n:Node) = errors.add(TypeError.make(s,n))

  private def isExported(o: TraitObjectDecl): Option[(APIName, Type)] = {
    val name = NodeUtil.getName(o)
    for ( api <- exports.keySet ) {
      val typeConses = exports.get(api).get.typeConses
      if ( typeConses.keySet.contains(name) &&
           NodeUtil.isObject(typeConses.get(name)) ) {
        val od = typeConses.get(name).ast.asInstanceOf[ObjectDecl]
        toOption(NodeUtil.getParams(od)) match {
          case Some(_) => return Some((api, NodeUtil.getParamType(od).unwrap))
          case _ =>
        }
      }
    }
    None
  }

  private def isExported(f: FnDecl, isMethod: Option[IdOrOpOrAnonymousName]): Option[(APIName, Type, Type)] = {
    def reportFnDecl(api: APIName, fd: FnDecl) = {
      Some((api, NodeUtil.getParamType(fd), NodeUtil.getReturnType(fd).unwrap))
    }
    def reportLValue(api: APIName, lvalue: LValue) = {
      val typeInAPI = lvalue.getIdType.unwrap.asInstanceOf[ArrowType]
      Some((api, typeInAPI.getDomain, typeInAPI.getRange))
    }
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
          if ( tindex.getters.keySet.contains(name) ) {
            return reportFnDecl(api, tindex.getters.get(name).fnDecl.get)
          }
          if ( tindex.setters.keySet.contains(name) ) {
            return reportFnDecl(api, tindex.setters.get(name).fnDecl.get)
          }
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
                    return SLValue(info, name, mods, lvalue.getIdType, mutable)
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
                  return SLValue(info, name, mods, vInAPI.getIdType, mutable)
              }
          }
          v
        }
      } else v
    case _ => v
  }

  private def paramWithoutType(p: Param) =
    p.getIdType.isNone && p.getVarargsType.isNone

  /* Whether the component's declaration f has the parameter types of the api's fd:
   * as many parameters, and at each one f gives a type, the same type, as the
   * export check compares them (ExportChecker.equalTypes). */
  private def sameParamTypes(f: FnDecl, fd: FnDecl): Boolean = {
    def same(a: Option[_], b: Option[_]) = (a, b) match {
      case (None, None) => true
      case (Some(x: Type), Some(y: Type)) => ExportChecker.equalTypes(x, y)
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

  override def walk(node:Any):Any = {
    node match {
      case t@STraitDecl(info,
                        STraitTypeHeader(sparams, mods, name, where,
                                         throwsC, contract, extendsC, params, decls),
                        self, excludes, comprises, ellipses) =>
        inTraitOrObject = Some(name)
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
        STraitDecl(info, newHeader, self, excludes, comprises, ellipses)

      case o@SObjectDecl(info,
                         STraitTypeHeader(sparams, mods, name, where,
                                          throwsC, contract, extendsC, params, decls),
                         self) =>
        inTraitOrObject = Some(name)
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
              SFnDecl(info,
                      SFnHeader(sparams, mods, name, where, throwsC, contract,
                                forParams(params, paramTypeInAPI), newReturnType),
                      unambiguousName, body, impName)
            case _ => f
          }
        } else f

      case v@SVarDecl(info, lhs, body) =>
        SVarDecl(info, lhs.map(forLValue(_, inTraitOrObject)), body)

      case _ => super.walk(node)
    }
  }
}
