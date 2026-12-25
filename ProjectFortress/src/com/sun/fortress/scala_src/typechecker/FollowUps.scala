/*******************************************************************************
    Copyright 2009,2010, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

 ******************************************************************************/

package com.sun.fortress.scala_src.typechecker

import _root_.java.util.{List => JavaList}
import com.sun.fortress.compiler.GlobalEnvironment
import com.sun.fortress.compiler.Types
import com.sun.fortress.exceptions.AmbiguousCall
import com.sun.fortress.exceptions.StaticError
import com.sun.fortress.nodes._
import com.sun.fortress.nodes_util.{NodeUtil => NU}
import com.sun.fortress.nodes_util.MultiSpan
import com.sun.fortress.nodes_util.Span
import com.sun.fortress.scala_src.nodes._
import com.sun.fortress.scala_src.useful.ASTGenHelper.scalaify
import com.sun.fortress.scala_src.useful.Lists._
import com.sun.fortress.scala_src.useful.Options._
import com.sun.fortress.scala_src.useful.STypesUtil
import com.sun.fortress.scala_src.useful.Sets._

/**
 * Which errors of a check the programmer is shown. A follow-up is an error that
 * an earlier one can have made, and that can go when that one is repaired.
 *
 * The overloading, the export and the variance check compare declarations: what
 * they say rests on the headers of the declarations at its place, and on those
 * of the types that these headers name, at any depth. It is a follow-up where
 * an earlier error refused one of them (Refused). The error of a call that
 * several declarations take is one where the overloading check refuses a pair
 * of them.
 */
object FollowUps {

  /**
   * The errors of a unit that are no follow-ups, each once.
   *
   * @param unit The unit before its type check, with the types that it writes.
   * @param checked The errors of the stages before the type check, and of the
   *                well-formedness check after it.
   * @param typed Those of the type check.
   * @param compared Those of the stages that compare declarations.
   * @param open The declarations that the type check left without a type.
   */
  def without(unit: CompilationUnit, env: GlobalEnvironment, checked: JavaList[StaticError],
              typed: JavaList[StaticError], compared: JavaList[StaticError],
              open: JavaList[Decl]): JavaList[StaticError] = {
    val types = toListFromImmutable(typed)
    val late =
      if (compared.isEmpty || checked.isEmpty && typed.isEmpty && open.isEmpty) toListFromImmutable(compared)
      else {
        val refused = new Refused(unit, env)
        for (e <- toListFromImmutable(checked); p <- places(e)) refused.at(p, false)
        for (e <- types; p <- places(e)) refused.at(p, true)
        for (d <- toListFromImmutable(open)) refused.declaration(NU.getSpan(d))
        toListFromImmutable(compared).flatMap(refused.remaining(_))
      }
    toJavaList((toListFromImmutable(checked) ::: types.filterNot(settledBy(late, _)) ::: late).distinctBy(_.toString))
  }

  /**
   * The errors of a component that do not follow from those of the apis that it
   * names. These have their own places in the apis, so that an error of the
   * component is a follow-up where its place or its text names a declaration
   * that is refused there.
   */
  def withoutThoseOf(ofApis: JavaList[StaticError], env: GlobalEnvironment, component: Component,
                     errors: JavaList[StaticError]): JavaList[StaticError] = {
    val refused = new Refused(component, env)
    val apis = toListFromImmutable(ofApis)
    for (e <- apis) places(e) match {
      case List(p) => refused.at(p, false)
      case _ =>
    }
    toJavaList(toListFromImmutable(errors).filterNot(settledBy(apis, _)).flatMap {
      case e: ExportError => refused.remaining(e)
      case e if places(e).size > 1 => refused.remaining(e)
      case e => if (refused.namedBy(e)) None else Some(e)
    })
  }

  /** The declarations that a call with no most specific one ties are refused as a set. */
  private def settledBy(refusals: List[StaticError], e: StaticError): Boolean = e match {
    case tie: AmbiguousCall =>
      val tied = toListFromImmutable(tie.declarations).map(_.toString)
      refusals.exists(r => { val ps = places(r); ps.size > 1 && ps.forall(p => tied.contains(p.toString)) })
    case _ => false
  }

  private[typechecker] def places(e: StaticError): List[Span] = toOption(e.location) match {
    case Some(m: MultiSpan) => m.spans
    case Some(s: Span) => List(s)
    case Some(n: ASTNode) => List(NU.getSpan(n))
    case _ => Nil
  }

  /**
   * The component with a type at every declaration whose type its check did not
   * find, the bottom type, for the stages that compare declarations; and those
   * declarations.
   */
  def closed(component: Component): (Component, JavaList[Decl]) = {
    var open = List[Decl]()
    def isOpen(t: Option[TypeOrPattern]) = t match {
      case Some(t: Type) => STypesUtil.hasInferenceVars(t)
      case t => t.isEmpty
    }
    object closer extends Walker {
      override def walk(node: Any): Any = node match {
        case d @ SFnDecl(i, SFnHeader(sps, mods, name, where, throwsC, contract, params, t), un, body, imp) if isOpen(t) =>
          open = d.asInstanceOf[Decl] :: open
          super.walk(SFnDecl(i, SFnHeader(sps, mods, name, where, throwsC, contract, params, Some(Types.BOTTOM)), un, body, imp))
        case d @ SVarDecl(i, lhs, init) if lhs.exists(v => isOpen(toOption(v.getIdType))) =>
          open = d.asInstanceOf[Decl] :: open
          SVarDecl(i, lhs.map {
            case SLValue(vi, name, mods, t, mutable) if isOpen(t) => SLValue(vi, name, mods, Some(Types.BOTTOM), mutable)
            case v => v
          }, init)
        case _ => super.walk(node)
      }
    }
    (closer(component).asInstanceOf[Component], toJavaList(open))
  }
}

/**
 * The declarations that errors refuse, so far as other declarations read them:
 * one is refused where an error lies in its header, or where its type is not
 * written and an error lies in the body that gives it.
 */
private class Refused(unit: CompilationUnit, env: GlobalEnvironment) {

  private val declarations: List[Declared] = Declared.in(unit)
  private lazy val apis: List[CompilationUnit] = toSet(env.apis.keySet).toList.map(env.api(_).ast)

  /* The places of the refused declarations, their names, and the names of those at the top level. */
  private var refused = Set[String]()
  private var names = Set[String]()
  private var topLevel = Set[String]()

  /* The types that are refused, or whose header names one that is. */
  private var types = Set[String]()

  /* The types that have a refused member. */
  private var owners = Set[String]()

  /** An error lies at p. One of a type check at a whole declaration is about its body. */
  def at(p: Span, typing: Boolean): scala.Unit =
    for (d <- declarationAt(p) if !(d.inBody(p) || typing && d.isAt(p)) || d.typeIsFound) refuse(d)

  /** The declaration at p is refused. */
  def declaration(p: Span): scala.Unit = declarations.filter(_.isAt(p)).foreach(refuse)

  /* The innermost declaration around p, in the unit or in an api. */
  private def declarationAt(p: Span): Option[Declared] = {
    def isOf(u: CompilationUnit) = NU.getSpan(u).getFileName == p.getFileName
    (if (isOf(unit)) declarations else apis.filter(isOf).flatMap(Declared.in(_))).filter(_.contains(p)).lastOption
  }

  private def refuse(d: Declared): scala.Unit = if (!refused(d.place)) {
    refused += d.place
    names ++= d.names
    if (d.outer.isEmpty) topLevel ++= d.names
    if (d.isType) types ++= d.names
    owners ++= d.owner.toList.flatMap(_.names)
    for (o <- d.outer if o.typeIsFound && o.inBody(d.span)) refuse(o)
    spread()
  }

  /* What names a refused type in its header is as uncertain as the type, and so is a type that is found in a body which
   * names a refused declaration. */
  private lazy val allTypes: List[Declared] =
    declarations.filter(_.isType) :::
    apis.flatMap(Declared.in(_)).filter(_.isType)

  private def spread(): scala.Unit = {
    val more = allTypes.filter(t => !t.names.exists(types) && t.namedInHeader.exists(types)).flatMap(_.names)
    if (more.nonEmpty) { types ++= more; spread() }
    else declarations.filter(d => d.typeIsFound && !refused(d.place) && d.namedInBody.exists(n => names(n) || types(n))).foreach(refuse)
  }

  private def reads(d: Declared): Boolean =
    refused(d.place) || d.namedInHeader.exists(types) || d.names.exists(types) || d.owner.exists(_.names.exists(types))

  /** What is left of an error that compares declarations without those that are refused. */
  def remaining(e: StaticError): Option[StaticError] = e match {
    case e: ExportError =>
      e.without(d => { val api = new Declared(d, None)
                       api.names.exists(n => topLevel(n) || owners(n)) || reads(api) })
    case _ =>
      if (FollowUps.places(e).exists(declarationAt(_).exists(reads))) None else Some(e)
  }

  /**
   * Whether the code at the error's place, or its text, names a refused declaration. An error at a whole trait or object
   * is not about the code of its members. The text has words of its own: it names a type by any but its first, and a
   * function or method where it writes the header out.
   */
  def namedBy(e: StaticError): Boolean = {
    val code = FollowUps.places(e).flatMap(p => declarations.find(d => d.isType && d.isAt(p)) match {
      case Some(t) => t.namedInHeader
      case None => Declared.namesIn(unit, List(p))
    })
    val text = e.description.trim
    code.exists(n => names(n) || types(n)) || text.split("\\W+").drop(1).exists(types) ||
      Refused.HEADER.findAllIn(text).exists(names)
  }
}

private object Refused {
  /* A name before its static or value parameters. */
  private val HEADER = "[^\\s(\\[]+(?=\\(|\\[\\\\)".r
}

/** A declaration with those around it, as other declarations read it. */
private class Declared(node: ASTNode, val outer: Option[Declared]) {
  val span: Span = NU.getSpan(node)
  val place: String = span.toString

  val names: List[String] = node match {
    case f: FnDecl => List(f.getHeader.getName).collect { case n: IdOrOp => n.getText }
    case t: TraitObjectDecl => List(t.getHeader.getName).collect { case n: IdOrOp => n.getText }
    case v: VarDecl => toListFromImmutable(v.getLhs).map(_.getName.getText)
    case v: LValue => List(v.getName.getText)
    case _ => Nil
  }

  def isType: Boolean = node.isInstanceOf[TraitObjectDecl]

  /** The trait or object that the declaration is a member of. */
  def owner: Option[Declared] = outer.filter(_.isType)

  private val body: Option[Expr] = node match {
    case f: FnDecl => toOption(f.getBody)
    case v: VarDecl => toOption(v.getInit)
    case _ => None
  }

  /** Whether the declaration's type is not written, but that of its body. */
  val typeIsFound: Boolean = body.isDefined && (node match {
    case f: FnDecl => f.getHeader.getReturnType.isNone
    case v: VarDecl => toListFromImmutable(v.getLhs).exists(_.getIdType.isNone)
    case _ => false
  })

  def isAt(p: Span): Boolean = p.toString == place
  def contains(p: Span): Boolean = Declared.within(p, span)
  def inBody(p: Span): Boolean = body.exists(b => Declared.within(p, NU.getSpan(b)))

  lazy val namedInHeader: Set[String] = node match {
    case f: FnDecl => Declared.namesIn(f.getHeader)
    case t: TraitObjectDecl =>
      val h = t.getHeader
      val clauses = List[Any](h.getStaticParams, h.getWhereClause, h.getExtendsClause, h.getParams) ++ (t match {
        case t: TraitDecl => List[Any](t.getExcludesClause, t.getComprisesClause)
        case _ => Nil
      })
      clauses.map(c => Declared.namesIn(scalaify(c))).fold(Set[String]())(_ ++ _)
    case v: VarDecl => Declared.namesIn(toListFromImmutable(v.getLhs))
    case v: LValue => Declared.namesIn(v)
    case _ => Set()
  }

  lazy val namedInBody: Set[String] = body.map(Declared.namesIn(_)).getOrElse(Set())
}

private object Declared {

  /** The declarations of the unit, each after those around it. */
  def in(unit: CompilationUnit): List[Declared] = {
    var found = List[Declared]()
    object finder extends Walker {
      var outer: Option[Declared] = None
      override def walk(node: Any): Any = node match {
        case d @ (_: FnDecl | _: TraitObjectDecl | _: VarDecl) =>
          val around = outer
          val here = new Declared(d.asInstanceOf[ASTNode], around)
          found = here :: found
          outer = Some(here)
          super.walk(node)
          outer = around
          node
        case _ => super.walk(node)
      }
    }
    finder(unit)
    found.reverse
  }

  /** The names in the tree. */
  def namesIn(tree: Any): Set[String] = named(tree, _ => true)

  /** The names in the code that lies at one of the places. */
  def namesIn(tree: Any, places: List[Span]): Set[String] =
    named(tree, n => places.exists(within(NU.getSpan(n), _)))

  private def named(tree: Any, at: ASTNode => Boolean): Set[String] = {
    var found = Set[String]()
    object finder extends Walker {
      override def walk(node: Any): Any = {
        node match {
          case n: IdOrOp if at(n) => found += n.getText
          case _ =>
        }
        super.walk(node)
      }
    }
    finder(tree)
    found
  }

  def within(p: Span, around: Span): Boolean = {
    def compare(a: com.sun.fortress.nodes_util.SourceLoc, b: com.sun.fortress.nodes_util.SourceLoc) =
      if (a.getLine != b.getLine) a.getLine - b.getLine else a.column - b.column
    p.getFileName == around.getFileName &&
      compare(p.getBegin, around.getBegin) >= 0 && compare(p.getEnd, around.getEnd) <= 0
  }
}
