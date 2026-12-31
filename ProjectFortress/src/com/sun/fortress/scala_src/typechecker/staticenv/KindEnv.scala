/*******************************************************************************
    Copyright 2009,2011, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

 ******************************************************************************/

package com.sun.fortress.scala_src.typechecker.staticenv

import com.sun.fortress.compiler.Types
import com.sun.fortress.compiler.WellKnownNames
import com.sun.fortress.nodes._
import com.sun.fortress.nodes_util.{NodeFactory => NF}
import com.sun.fortress.scala_src.nodes._
import com.sun.fortress.scala_src.typechecker.Formula
import com.sun.fortress.scala_src.typechecker.TraitTable
import com.sun.fortress.scala_src.useful.Lists._
import com.sun.fortress.scala_src.useful.Options._
import com.sun.fortress.scala_src.useful.SNodeUtil
import com.sun.fortress.useful.NI

/**
 * Represents a list of variable name to static parameter bindings for some
 * context. All instances of this class should be created with `KindEnv.makeFresh`
 * or with the `extend` method.
 */
abstract sealed class KindEnv extends StaticEnv[StaticParam] {

  /** My type. */
  type Env = KindEnv

  /** My binding type. */
  type EnvBinding = KindBinding

  /** The environment that an extension of me extends: me, or the one whose reads I count (countedBy). */
  protected def extended: KindEnv = this

  /**
   * Me, each read of a binding or of the conditions counted as a read of the
   * trait table's context: what an analyzer over the table hands out, so
   * that a rule which reads the environment need not say so
   * (TypeAnalyzer.kept). An extension of it is not counted, until the
   * analyzer that takes it does so.
   */
  def countedBy(traits: TraitTable): KindEnv = new CountedKindEnv(extended, traits)

  /** Extend me with the immediate bindings of the given node. */
  def extend(node: Node): KindEnv =
    new NestedKindEnv(extended, KindEnv.extractNodeBindings(node))

  /** Extend me with the immediate bindings of the given nodes. */
  def extend[T <: Node](nodes: Iterable[T]): KindEnv =
    new NestedKindEnv(extended, nodes.flatMap(KindEnv.extractNodeBindings))

  /** Extend me with the immediate bindings of the given node. */
  def extend(node: Node, where: Option[WhereClause]): KindEnv = {
    val whereBindings = where.map(KindEnv.extractNodeBindings)
                             .getOrElse(Iterable.empty)
    val nodeBindings = KindEnv.extractNodeBindings(node)
    val declared = whereBindings ++ nodeBindings
    new NestedKindEnv(extended, declared ++ KindEnv.constraintBounds(extended, declared, where), KindEnv.sizeConditions(where))
  }

  /** Extend me with the immediate bindings of the given nodes. */
  def extend[T<:Node](nodes: Iterable[T], where: Option[WhereClause]): KindEnv = {
    val whereBindings = where.map(KindEnv.extractNodeBindings)
                             .getOrElse(Iterable.empty)
    val nodesBindings = nodes.flatMap(KindEnv.extractNodeBindings)
    val declared = whereBindings ++ nodesBindings
    new NestedKindEnv(extended, declared ++ KindEnv.constraintBounds(extended, declared, where), KindEnv.sizeConditions(where))
  }

  /**
   * The size conditions that hold here: those of the where clauses of the
   * declarations around, the hypotheses under which an open condition at a
   * call is shown.
   */
  def conditions: List[WhereConstraint] = Nil

  /**
   * Get the type of the given variable name, if it is bound. The resulting
   * type will only be defined if this name maps to a bool, int, or nat static
   * parameter.
   */
  def getType(x: Name): Option[Type] = lookup(x).flatMap(b =>
    b.sparam.getKind match {
      case _:KindBool => Some(Types.BOOLEAN)
      // A size used as a value is a ZZ32.
      case _:KindInt => Some(KindEnv.sizeValueType)
      // A numeral coercion's four numbers are exact integers, a ZZ where
      // nothing fixes a type; the checker converts each where a place fixes
      // a bounded number type (CoercionOracle.buildCoercion).
      case _:KindNat => Some(if (KindEnv.isExact(b.sparam)) KindEnv.exactValueType else KindEnv.sizeValueType)
      case _ => None
    })

  def staticParam(x: Name): Option[StaticParam] = lookup(x).map(_.sparam)

  /** Whether x is a where-clause variable here, not a declaration's own static parameter. */
  def isWhereVariable(x: Name): Boolean = lookup(x).exists(_.whereVariable)
}

/** The single empty kind environment. */
protected object EmptyKindEnv extends KindEnv with EmptyStaticEnv[StaticParam] {
  // A type opened from a value is found in every environment, as a size
  // opened from a value needs no binding.
  override def lookup(x: Name): Option[KindBinding] = KindEnv.lookupOpened(x)
}

/**
 * A kind environment with a parent and some explicit bindings.
 *
 * @param parent A kind environment that this one extends.
 * @param _bindings A collection of all the bindings in this environment.
 */
class NestedKindEnv (protected val parent: KindEnv,
                               _bindings: Iterable[KindBinding],
                               ownConditions: List[WhereConstraint] = Nil)
    extends KindEnv with NestedStaticEnv[StaticParam] {

  override val conditions: List[WhereConstraint] =
    if (ownConditions.isEmpty) parent.conditions else ownConditions ++ parent.conditions

  /** Internal representation of `bindings` is a map. */
  val bindings: Map[Name, KindBinding] =
    Map(_bindings.map(b => (b.name, b)).toSeq:_*)
}

/** The kind environment `scope`, its reads counted by the trait table `traits` (KindEnv.countedBy). */
private class CountedKindEnv(scope: KindEnv, traits: TraitTable) extends KindEnv {
  private def read: KindEnv = { traits.readContext(); scope }
  override protected def extended: KindEnv = scope
  override def lookup(x: Name): Option[KindBinding] = read.lookup(x)
  override def conditions: List[WhereConstraint] = read.conditions
  override def isEmpty: Boolean = read.isEmpty
  override def toString: String = scope.toString
}

/** Companion module for KindEnv; contains "static" members. */
object KindEnv extends StaticEnvCompanion[StaticParam] {
  /**
   * The nat static parameters of a declaration whose parameter has a numeral
   * type, as a coercion generic over a numeral's four numbers: used as values
   * they are exact integers (P-174), not ZZ32s.
   */
  private val exact = java.util.Collections.synchronizedSet(
    java.util.Collections.newSetFromMap(new java.util.IdentityHashMap[StaticParam, java.lang.Boolean]()))
  def markExact(sp: StaticParam): Unit = exact.add(sp)
  def isExact(sp: StaticParam): Boolean = exact.contains(sp)

  /** The type of an exact size used as a value: ZZ. */
  def exactValueType: Type =
    NF.makeTraitType(NF.makeId(NF.internalSpan,
                               if (WellKnownNames.areCompilerLibraries) WellKnownNames.fortressBuiltin
                               else WellKnownNames.fortressLibrary,
                               "ZZ"))


  /** My type. */
  type Env = KindEnv

  /**
   * The type of a nat or int static parameter used as a value: ZZ32, which
   * the compiler's prelude declares in its builtin api and the one library in
   * its library api.
   */
  def sizeValueType: Type =
    NF.makeTraitType(NF.makeId(NF.internalSpan,
                               if (WellKnownNames.areCompilerLibraries) WellKnownNames.fortressBuiltin
                               else WellKnownNames.fortressLibrary,
                               "ZZ32"))

  /** My binding type. */
  type EnvBinding = KindBinding

  /** Creates a fresh kind environment. */
  def makeFresh: KindEnv = EmptyKindEnv.extend(Nil)

  /** The size conditions of the where clause. */
  def sizeConditions(where: Option[WhereClause]): List[WhereConstraint] = where match {
    case Some(SWhereClause(_, _, cs)) => cs.filter(com.sun.fortress.nodes_util.SizeConditions.isCondition)
    case _ => Nil
  }

  /**
   * The bindings that the where clause's trait constraints give: each type
   * variable X named by a constraint X extends B, bound in the declared
   * bindings or outside them, rebound with B added to its bounds.
   */
  def constraintBounds(outer: KindEnv, declared: Iterable[KindBinding],
                       where: Option[WhereClause]): Iterable[KindBinding] = where match {
    case Some(SWhereClause(_, _, constraints)) =>
      val scope = new NestedKindEnv(outer, declared)
      val byName = constraints.collect { case SWhereExtends(_, name, supers) => (name, supers) }
      val names = byName.map(_._1).foldLeft(List[Id]())((acc, n) =>
        if (acc.exists(_.getText == n.getText)) acc else acc :+ n)
      names.flatMap(n => scope.lookup(n) match {
        case Some(KindBinding(bn, sp, isWhere)) if sp.getKind.isInstanceOf[KindType] =>
          val extra = byName.filter(_._1.getText == n.getText).flatMap(_._2).
            filterNot { case SVarType(_, id, _) => id.getText == n.getText ; case _ => false } // TRIAL takes
          val supers = toListFromImmutable(sp.getExtendsClause) ++ extra
          List(KindBinding(bn, NF.makeStaticParam(sp, sp.getName.asInstanceOf[Id], toJavaList(supers)), isWhere))
        case _ => Nil
      })
    case _ => Nil
  }

  /** Extract out the bindings in node. */
  protected def extractNodeBindings(node: Node) : Iterable[KindBinding] =
    node match {
      // Trivially add this param.
      case p:StaticParam => Iterable(KindBinding(p.getName, p))
      
      // Extract bindings from generic declaration.
      case g:Generic =>
        toListFromImmutable(g.getHeader.getStaticParams)
          .map(p => KindBinding(p.getName, p))
      
      // Extract where clause bindings.
      case SWhereClause(info, bindings, _) => bindings.map {
        
        // If a type binding, create a new TypeParam.
        case b:WhereBinding if b.getKind.isInstanceOf[KindType] =>
          val sp = NF.makeTypeParam(info.getSpan, b.getName, b.getSupers, none[Type], false)
          KindBinding(b.getName, sp, true)

        // A nat or int binding is a size, as a nat or int static parameter is.
        case b:WhereBinding if b.getKind.isInstanceOf[KindNat] || b.getKind.isInstanceOf[KindInt] =>
          val sp = NF.makeStaticParam(info.getSpan, null, b.getName,
                                      java.util.Collections.emptyList[BaseType],
                                      java.util.Collections.emptyList[BaseType],
                                      none[Type], false, b.getKind)
          KindBinding(b.getName, sp, true)

        // Other kinds not supported yet.
        case _ => NI.nyi("non-type where clause bindings")
      }

      case _ => Iterable.empty
    }

  /* The types opened from values (TypeAnalyzer.openWhereSizes), each a fresh
   * name (Formula.openedSizeName) bound as its where-clause binding bounds it
   * at the trait's static arguments. A name is registered once and never
   * rebound in a component's check and the making of its code, so an answer
   * that reads its bound depends on the name alone. */
  @volatile private var opened = new java.util.concurrent.ConcurrentHashMap[String, KindBinding]()

  /** What has been opened: the names' count, and the bounds of the types; and the count of the fresh names (SNodeUtil). */
  final class Opened private[KindEnv] (private[KindEnv] val names: Int,
                                       private[KindEnv] val bounds: java.util.concurrent.ConcurrentHashMap[String, KindBinding],
                                       private[KindEnv] val fresh: Int)

  /**
   * A component's check starts with nothing opened, since its class files hold
   * the names. A check of another component in the midst of the making of its
   * code gives back what it found.
   */
  def startOpened(): Unit = giveBackOpened(new Opened(0, new java.util.concurrent.ConcurrentHashMap[String, KindBinding](), SNodeUtil.freshNamesSoFar))
  def openedSoFar: Opened = new Opened(Formula.openedSizeCount, opened, SNodeUtil.freshNamesSoFar)
  def giveBackOpened(o: Opened): Unit = {
    Formula.countOpenedSizesFrom(o.names)
    SNodeUtil.countFreshNamesFrom(o.fresh)
    opened = o.bounds
  }

  def registerOpened(id: Id, sp: StaticParam): Unit = opened.put(id.getText, KindBinding(id, sp))

  def lookupOpened(x: Name): Option[KindBinding] = x match {
    case i: Id if Formula.isOpenedName(i) => Option(opened.get(i.getText))
    case _ => None
  }

  /* The conditions under which a declaration extends the type of its extends entry
   * tw: the trait constraints of tw's where clause, if the clause binds no variable
   * and holds trait constraints only; none for any other entry, which is extended
   * unconditionally, as before (TypeAnalyzer.isConditional). */
  def extendsConditions(tw: TraitTypeWhere): List[WhereExtends] = toOption(tw.getWhereClause) match {
    case Some(SWhereClause(_, Nil, cs)) if !cs.isEmpty && cs.forall(_.isInstanceOf[WhereExtends]) =>
      cs.map(_.asInstanceOf[WhereExtends])
    case _ => Nil
  }

  /* The where clause under which a declaration with the where clause where and the
   * extends clause extendsC is checked: where, with the conditions of its conditional
   * extends entries added, so that they hold while its members are checked and
   * constraintBounds reads them as bounds. */
  def withExtendsConditions(where: Option[WhereClause], extendsC: List[TraitTypeWhere]): Option[WhereClause] =
    extendsC.flatMap(extendsConditions) match {
      case Nil => where
      case conds => where match {
        case Some(SWhereClause(info, bs, cs)) => Some(SWhereClause(info, bs, cs ++ conds))
        case None => Some(NF.makeWhereClause(conds.head.getInfo.getSpan,
                                             toJavaList(List[WhereBinding]()),
                                             toJavaList(conds: List[WhereConstraint])))
      }
    }
}

/**
 * A binding for a kind environment contains name to static parameter pairs.
 *
 * @param name The variable name for the binding.
 * @param sparam The static parameter that this name is binding.
 * @param whereVariable Whether a where clause introduces the name.  Such a variable is no
 *   static parameter of the declaration: a template of the compiled code has no place for it.
 */
case class KindBinding(name: Name,
                       sparam: StaticParam,
                       whereVariable: Boolean = false)
