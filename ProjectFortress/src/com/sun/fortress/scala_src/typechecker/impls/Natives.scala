/*******************************************************************************
    Copyright 2010, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

 ******************************************************************************/

package com.sun.fortress.scala_src.typechecker.impls

import _root_.java.util.{List => JavaList}
import com.sun.fortress.compiler.NativeTypes
import com.sun.fortress.nodes._
import com.sun.fortress.nodes_util.{NodeFactory => NF}
import com.sun.fortress.nodes_util.{NodeUtil => NU}
import com.sun.fortress.scala_src.nodes._
import com.sun.fortress.scala_src.typechecker._
import com.sun.fortress.scala_src.useful.Lists._
import com.sun.fortress.scala_src.useful.Options._
import com.sun.fortress.scala_src.useful.STypesUtil._

/**
 * Provides the implementation of the check of a native operation: the body of
 * a function or method that a builtinPrimitive string binds to a Java method.
 *
 * This trait must be mixed in with an `STypeChecker with Common` instance
 * in order to provide the full type checker implementation.
 *
 * (The self-type annotation at the beginning declares that this trait must be
 * mixed into STypeChecker along with the Common helpers. This is what
 * allows this trait to implement abstract members of STypeChecker and to
 * access its protected members.)
 */
trait Natives { self: STypeChecker with Common =>

  /**
   * Picks the helper by the rule of NativeTypes, at the types of the arguments,
   * which are the declaration's parameters, and at its declared result type.
   */
  def checkExprNatives(expr: Expr, expected: Option[Type]): Expr = expr match {
    case o@SNativeOperation(SExprInfo(span, paren, _), text, args, _) =>
      val names = args.map(a => a.asInstanceOf[VarRef].getVarId)
      val given = names.map(n => normalize(getTypeFromName(n).getOrElse(return expr)))
      val unit = current.ast.getName
      val choice = NativeTypes.choose(text, new NativeTypes.Declaration {
        def arguments(): JavaList[String] = toJavaList(names.map(_.getText))
        def carries(r: NativeTypes.Row): Boolean = true
        def takes(i: Int, r: NativeTypes.Row): Boolean = r.names(given(i), unit)
        def gives(r: NativeTypes.Row): Boolean = expected match {
          case Some(_: VarType) if r.carriesAny => true
          case Some(t) => r.names(t, unit) || isSubtype(r.fortress, t)
          case None => true
        }
        def types(): String = {
          val domain = NF.makeMaybeTupleType(span, toJavaList(given))
          expected.map(t => NF.makeArrowType(span, domain, t)).getOrElse(domain).toString
        }
        def self(): String = given.head.toString
      })
      if (choice.refusal != null) {
        signal(expr, choice.refusal)
        return expr
      }
      val m = choice.method
      val helper = NF.makeNativeHelper(span, m.getDeclaringClass.getName, m.getName,
                                       org.objectweb.asm.Type.getMethodDescriptor(m),
                                       toJavaList(toListFromImmutable(choice.domain).map(_.fortress)),
                                       choice.range.fortress)
      // A Java type says nothing of a type variable or of static arguments: there the declaration does.
      val made = expected match {
        case Some(t: VarType) => t
        case Some(t@STraitType(_, _, _ :: _, _)) if choice.range.names(t, unit) => t
        case _ => choice.range.fortress
      }
      SNativeOperation(SExprInfo(span, paren, Some(made)), text, args.map(checkExpr), Some(helper))
  }
}
