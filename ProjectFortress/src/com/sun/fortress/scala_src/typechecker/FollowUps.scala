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
import com.sun.fortress.exceptions.ApplicationError
import com.sun.fortress.exceptions.StaticError
import com.sun.fortress.nodes._
import com.sun.fortress.nodes_util.{NodeUtil => NU}
import com.sun.fortress.nodes_util.MultiSpan
import com.sun.fortress.nodes_util.Span
import com.sun.fortress.scala_src.nodes._
import com.sun.fortress.scala_src.useful.ASTGenHelper.scalaify
import com.sun.fortress.scala_src.useful.Lists._
import com.sun.fortress.scala_src.useful.Options._
import com.sun.fortress.scala_src.useful.SExprUtil
import com.sun.fortress.scala_src.useful.STypesUtil
import com.sun.fortress.scala_src.useful.Sets._

/**
 * Which errors of a check the programmer is shown. A follow-up is an error that
 * an earlier one can have made, and that can go when that one is repaired.
 * Where it is not known whether an error is one, it is shown.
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
   * component is a follow-up where it uses a declaration that is refused there.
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
      case e => if (refused.usedBy(e)) None else Some(e)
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
 * The declarations that errors refuse, so far as other declarations read them.
 * One is refused as a whole where an error lies in its header. A function or
 * method is refused in what it returns alone where the error lies in its return
 * type, or, if that is not written, in the body that gives it; so is a variable
 * whose type is not written. An error in a contract refuses none.
 *
 * An api writes the api of each name that it takes from another, and a
 * component does once its names are bound; before that a component's name can
 * be any api's. So a declaration of an api is kept by its name with the api,
 * and in the check of a component by its name alone too.
 */
private class Refused(unit: CompilationUnit, env: GlobalEnvironment) {

  private val declarations: List[Declared] = Declared.in(unit)
  private lazy val apis: List[CompilationUnit] = toSet(env.apis.keySet).toList.map(env.api(_).ast)

  /* The places of the refused declarations, and of those that are refused in what they return or hold alone. */
  private var refused = Set[String]()
  private var untyped = Set[String]()

  /* The names of the refused functions and variables of the top level, and of the objects with a refused parameter; and
   * those of the refused members, each with the types that have it. */
  private var functions = Set[String]()
  private var members = Map[String, Set[String]]()

  /* The types that are refused, or whose header names one that is. */
  private var types = Set[String]()

  /* The types that declare a refused member. */
  private var owners = Set[String]()

  /** An error lies at p. One of a type check at a whole declaration is about its body. */
  def at(p: Span, typing: Boolean): scala.Unit =
    for (d <- declarationAt(p) if !d.inContract(p)) {
      if (d.inReturnType(p)) refuse(d, true)
      else if (!(d.inBody(p) || typing && d.isAt(p))) refuse(d, false)
      else if (d.typeIsFound) refuse(d, true)
    }

  /** The type of the declaration at p was not found. */
  def declaration(p: Span): scala.Unit = declarations.filter(_.isAt(p)).foreach(refuse(_, true))

  /* The innermost declaration around p, in the unit or in an api. */
  private def declarationAt(p: Span): Option[Declared] =
    (if (isOf(unit, p)) declarations else apis.filter(isOf(_, p)).flatMap(Declared.in(_))).filter(_.contains(p)).lastOption

  private def isOf(u: CompilationUnit, p: Span) = NU.getSpan(u).getFileName == p.getFileName

  private def refuse(d: Declared, inType: Boolean): scala.Unit =
    if (!refused(d.place) && !(inType && untyped(d.place))) {
      if (inType) untyped += d.place else refused += d.place
      if (d.isType) types ++= keys(d)
      else if (d.outer.isEmpty) { if (isSeen(d)) functions ++= keys(d) }
      else for (o <- d.owner) {
        owners ++= o.names
        for (n <- d.names) members += n -> (members.getOrElse(n, Set[String]()) ++ heirs(o).flatMap(keys(_)))
        if (d.isParameter) functions ++= keys(o)
      }
      for (o <- d.outer if o.typeIsFound && o.inBody(d.span)) refuse(o, true)
      spread()
    }

  private def keys(d: Declared): List[String] =
    d.names.map(d.home + _) ++ (if (unit.isInstanceOf[Component]) d.names else Nil)

  /* Whether the unit can name d: it is its own, or of an api that it imports or exports. */
  private def isSeen(d: Declared): Boolean = isOf(unit, d.span) || named(d.home)
  private lazy val named: Set[String] =
    (toListFromImmutable(unit.getImports).flatMap {
       case i: ImportedNames => List(i.getApiName)
       case i: ImportApi => toListFromImmutable(i.getApis).map(_.getApiName)
     } ::: (unit match {
       case c: Component => toListFromImmutable(c.getExports)
       case _ => Nil
     })).map(_.getText + ".").toSet

  private lazy val allTypes: List[Declared] =
    declarations.filter(_.isType) :::
    apis.flatMap(Declared.in(_)).filter(_.isType)

  /* The type and those below it. */
  private def heirs(t: Declared): List[Declared] = {
    def below(found: List[Declared]): List[Declared] = {
      val names = found.flatMap(keys(_)).toSet
      val more = allTypes.filter(h => h.parents.exists(names) && !found.exists(_.place == h.place))
      if (more.isEmpty) found else below(found ::: more)
    }
    below(List(t))
  }

  /* What names a refused type in its header is as uncertain as the type, and so is the type of a declaration that is found
   * in a body whose value uses a refused declaration. */
  private def spread(): scala.Unit = {
    val more = allTypes.filter(t => !t.names.exists(n => types(t.home + n)) && t.namedInHeader.exists(types))
    if (more.nonEmpty) { types ++= more.flatMap(keys(_)); spread() }
    else declarations.filter(d => d.typeIsFound && !refused(d.place) && !untyped(d.place) && uses(d.namedInValue, d.around)).
           foreach(refuse(_, true))
  }

  /* Whether code with these names uses a refused declaration. A member is only known by its name, so it counts where a type
   * that has it is named around. */
  private def uses(code: Set[String], around: Set[String]): Boolean =
    code.exists(n => functions(n) || types(n) || members.getOrElse(n, Set[String]()).exists(around))

  private def reads(d: Declared): Boolean =
    refused(d.place) || (d.namedInHeader ++ d.names.map(d.home + _)).exists(types)

  /** What is left of an error that compares declarations without those that are refused. */
  def remaining(e: StaticError): Option[StaticError] = e match {
    case e: ExportError =>
      // An exported declaration, against the unit's of its name.
      e.without(d => { val exported = new Declared(d, None, "")
                       exported.names.exists(n => functions(n) || owners(n)) ||
                       (exported.names ++ exported.namedInHeader ++ exported.namedInParameters ++ exported.namedInReturnType).exists(types) })
    case _ =>
      val found = FollowUps.places(e).flatMap(declarationAt(_))
      // The members of one type meet whatever its header says, those of two types by what these extend.
      val owners = found.flatMap(_.owner)
      def ofReturnType(d: Declared) = e.isInstanceOf[ReturnTypeError] || FollowUps.places(e).exists(d.inReturnType(_))
      if (found.exists(reads) || owners.map(_.place).distinct.size > 1 && owners.exists(reads) ||
          found.exists(d => (untyped(d.place) || d.namedInReturnType.exists(types)) && ofReturnType(d))) None else Some(e)
  }

  /**
   * Whether the error uses a refused declaration: of a call, what is applied and what is given; of another expression, what
   * can be its value; else the code at its place, which for a whole trait or object is its header. The text has words of its
   * own: it names a type by any but its first, and a function or method where it writes the header out.
   */
  def usedBy(e: StaticError): Boolean = {
    val ps = FollowUps.places(e)
    val found = ps.flatMap(declarationAt(_))
    val staticParameters = found.flatMap(_.staticParameters)
    val code = ps.flatMap(p => declarations.find(d => d.isType && d.isAt(p)) match {
      case Some(t) => t.namedInHeader
      case None => Declared.namedAt(unit, p)
    }).toSet -- staticParameters
    val (applied, text) = e match {
      case e: ApplicationError => (e.applied.toSet, e.aboutCall)
      case _ => (Set[String](), e.description)
    }
    val words = text.trim.split("\\W+").drop(1).toSet -- staticParameters
    words.exists(types) || uses(applied, words) ||
      uses(code -- applied ++ Refused.HEADER.findAllIn(text), words ++ code ++ found.flatMap(_.around))
  }
}

private object Refused {
  /* A name before its static or value parameters. */
  private val HEADER = "[^\\s(\\[]+(?=\\(|\\[\\\\)".r
}

/**
 * A declaration with those around it, as other declarations read it: a function, a variable, a type, an object's parameter.
 * Its home is the api that declares it, with a dot, or "" for a component.
 */
private class Declared(node: ASTNode, val outer: Option[Declared], val home: String) {
  val span: Span = NU.getSpan(node)
  val place: String = span.toString

  val names: List[String] = node match {
    case f: FnDecl => List(f.getHeader.getName).collect { case n: IdOrOp => n.getText }
    case t: TraitObjectDecl => List(t.getHeader.getName).collect { case n: IdOrOp => n.getText }
    case v: VarDecl => toListFromImmutable(v.getLhs).map(_.getName.getText)
    case b: Binding => List(b.getName.getText)
    case _ => Nil
  }

  def isType: Boolean = node.isInstanceOf[TraitObjectDecl]
  def isParameter: Boolean = node.isInstanceOf[Param]

  /** The trait or object that the declaration is a member of. */
  def owner: Option[Declared] = outer.filter(_.isType)

  private val body: Option[Expr] = node match {
    case f: FnDecl => toOption(f.getBody)
    case v: VarDecl => toOption(v.getInit)
    case _ => None
  }

  private val contract: Option[Contract] = node match {
    case f: FnDecl => toOption(f.getHeader.getContract)
    case t: TraitObjectDecl => toOption(t.getHeader.getContract)
    case _ => None
  }

  private val returnType: Option[Type] = node match {
    case f: FnDecl => toOption(f.getHeader.getReturnType)
    case _ => None
  }

  /** Whether the declaration's type is not written, but that of its body. */
  val typeIsFound: Boolean = body.isDefined && (node match {
    case f: FnDecl => returnType.isEmpty
    case v: VarDecl => toListFromImmutable(v.getLhs).exists(_.getIdType.isNone)
    case _ => false
  })

  def isAt(p: Span): Boolean = p.toString == place
  /* The span of a parameter is that of its name. */
  def contains(p: Span): Boolean = Declared.within(p, span) || (node match {
    case b: Param => toOption(b.getIdType).exists(t => Declared.within(p, NU.getSpan(t)))
    case _ => false
  })
  def inBody(p: Span): Boolean = body.exists(b => Declared.within(p, NU.getSpan(b)))
  def inContract(p: Span): Boolean = contract.exists(c => Declared.within(p, NU.getSpan(c)))
  def inReturnType(p: Span): Boolean = returnType.exists(t => Declared.within(p, NU.getSpan(t)))

  /** The static parameters in its scope: what bears such a name here is no declared type. */
  lazy val staticParameters: Set[String] = outer.map(_.staticParameters).getOrElse(Set[String]()) ++ (node match {
    case g: Generic => toListFromImmutable(NU.getStaticParams(g)).map(_.getName).collect { case n: IdOrOp => n.getText }
    case _ => Nil
  })

  private def named(parts: Any*): Set[String] = Declared.namedIn(home, parts: _*) -- staticParameters.map(home + _)

  /** The names in the header, without the contract and the return type, and without an object's parameters, which are declarations. */
  lazy val namedInHeader: Set[String] = node match {
    case f: FnDecl =>
      val h = f.getHeader
      named(h.getStaticParams, h.getWhereClause, h.getParams)
    case t: TraitObjectDecl =>
      val h = t.getHeader
      named(h.getStaticParams, h.getWhereClause, h.getExtendsClause) ++ (t match {
        case t: TraitDecl => named(t.getExcludesClause, t.getComprisesClause)
        case _ => Set()
      })
    case v: VarDecl => named(v.getLhs)
    case b: Binding => named(b)
    case _ => Set()
  }

  lazy val namedInParameters: Set[String] = node match {
    case t: TraitObjectDecl => named(t.getHeader.getParams)
    case _ => Set()
  }

  lazy val namedInReturnType: Set[String] = named(returnType)

  /** The names of the types that a trait or an object extends. */
  lazy val parents: Set[String] = node match {
    case t: TraitObjectDecl => named(t.getHeader.getExtendsClause)
    case _ => Set()
  }

  /** The names in what can be the value of the body. */
  lazy val namedInValue: Set[String] = body.map(b => named(SExprUtil.resultLeaves(b): _*)).getOrElse(Set[String]())

  /** The names in the declaration and that of the type that it is a member of. */
  lazy val around: Set[String] = named(node) ++ owner.toList.flatMap(_.names)
}

private object Declared {

  /** The declarations of the unit, each after those around it. */
  def in(unit: CompilationUnit): List[Declared] = {
    val home = unit match {
      case a: Api => a.getName.getText + "."
      case _ => ""
    }
    var found = List[Declared]()
    object finder extends Walker {
      var outer: Option[Declared] = None
      override def walk(node: Any): Any = node match {
        case d @ (_: FnDecl | _: TraitObjectDecl | _: VarDecl | _: Param) if !d.isInstanceOf[Param] || outer.exists(_.isType) =>
          val around = outer
          val here = new Declared(d.asInstanceOf[ASTNode], around, home)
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

  /** The names in the parts of a tree that an api or a component writes, each with its api where that is written, or else with home. */
  def namedIn(home: String, parts: Any*): Set[String] = named(home, parts, _ => true)

  /** The names of a component's code at the place: in the value of the expression there, else in all of it. */
  def namedAt(tree: Any, place: Span): Set[String] = {
    var there: Option[Expr] = None
    object finder extends Walker {
      override def walk(node: Any): Any = node match {
        case e: Expr if there.isEmpty && NU.getSpan(e).toString == place.toString => there = Some(e); node
        case _ => if (there.isEmpty) super.walk(node) else node
      }
    }
    finder(tree)
    there match {
      case Some(e) => namedIn("", SExprUtil.resultLeaves(e): _*)
      case None => named("", List(tree), n => within(NU.getSpan(n), place))
    }
  }

  private def named(home: String, parts: Seq[Any], at: ASTNode => Boolean): Set[String] = {
    var found = Set[String]()
    object finder extends Walker {
      override def walk(node: Any): Any = {
        node match {
          case n: IdOrOp if at(n) => found += toOption(n.getApiName).map(_.getText + ".").getOrElse(home) + n.getText
          case _ =>
        }
        super.walk(node)
      }
    }
    for (p <- parts) finder(scalaify(p))
    found
  }

  def within(p: Span, around: Span): Boolean = {
    def compare(a: com.sun.fortress.nodes_util.SourceLoc, b: com.sun.fortress.nodes_util.SourceLoc) =
      if (a.getLine != b.getLine) a.getLine - b.getLine else a.column - b.column
    p.getFileName == around.getFileName &&
      compare(p.getBegin, around.getBegin) >= 0 && compare(p.getEnd, around.getEnd) <= 0
  }
}
