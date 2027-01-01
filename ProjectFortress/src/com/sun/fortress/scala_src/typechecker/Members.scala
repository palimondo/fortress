/*******************************************************************************
    Copyright 2009,2012, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

 ******************************************************************************/

package com.sun.fortress.scala_src.typechecker

import _root_.java.util.IdentityHashMap
import _root_.java.util.{List => JavaList}
import scala.collection.mutable.HashMap
import scala.collection.mutable.HashSet
import com.sun.fortress.compiler.index.{Unit => _, _}
import com.sun.fortress.compiler.typechecker.StaticTypeReplacer
import com.sun.fortress.nodes._
import com.sun.fortress.nodes_util.{NodeFactory => NF}
import com.sun.fortress.nodes_util.{NodeUtil => NU}
import com.sun.fortress.nodes_util.SizeConditions
import com.sun.fortress.nodes_util.Span
import com.sun.fortress.scala_src.nodes._
import com.sun.fortress.scala_src.overloading.Condition
import com.sun.fortress.scala_src.overloading.ExtendsCondition
import com.sun.fortress.scala_src.overloading.Signature
import com.sun.fortress.scala_src.overloading.SizeCondition
import com.sun.fortress.scala_src.overloading.UnreadCondition
import com.sun.fortress.scala_src.typechecker.staticenv.KindEnv
import com.sun.fortress.scala_src.types.TypeAnalyzer
import com.sun.fortress.scala_src.types.TypeSchemaAnalyzer
import com.sun.fortress.scala_src.useful.Lists._
import com.sun.fortress.scala_src.useful.Options._
import com.sun.fortress.scala_src.useful.Sets._
import com.sun.fortress.scala_src.useful.STypesUtil

/**
 * Which methods the trait or object tt has (Specification/basic/traits.tex, "Method
 * Declarations"): the one answer that the checks, the calls and the code generator read. It is
 * made once for a declared type, at the type's own static parameters and under its where clause
 * (Members.of). An object expression is an object of its own there, with the static parameters
 * and the where clauses around it (ObjectExpressions).
 *
 * A type provides the methods that it declares, and those that it inherits: that its immediate
 * supertypes provide, except one that a declaration of its own with the modifier override
 * overrides and one whose parameter types, the self parameter's apart, are those of a
 * declaration of its own. So a declaration can be replaced along one extends entry and provided
 * along another. It then stands behind the one that replaced it, which a lower type declares:
 * the two take the same arguments, and the lower type's is more specific by its receiver.
 *
 * What a conditional extends entry brings, a type has only where the entry's conditions hold, and
 * a declaration whose own where clause states a condition on the type's static parameters only where
 * that holds (basic/trait-parameters.tex, "Where Clauses"). So the answer is given in readings, each
 * under some of the conditions.
 */
class Members private (val tt: TraitType, private val index: TraitIndex, analyzer: TypeAnalyzer) {
  import Members._

  /* A type that tt extends, at any depth and whatever the conditions, or tt: owner, as tt has it,
   * its index, and what puts tt's static arguments for it in place of its static parameters. */
  private class Above(val owner: TraitType, val index: TraitIndex, val replacer: StaticTypeReplacer) {
    val key = keyOf(owner.getName)
    private val oprs = toListFromImmutable(index.staticParameters).exists(_.getKind.isInstanceOf[KindOp])
    /** f's name in tt: one that an operator parameter gives is the operator's that tt passes for it. */
    def name(f: Functional): IdOrOp =
      if (oprs && f.name.isInstanceOf[Op]) replacer.replaceIn(f.name).asInstanceOf[IdOrOp] else f.name
  }

  private val self = new Above(tt, index, noArgs)
  private val above: Map[String, Above] = {
    val supers = STypesUtil.allSupertraitsAndStaticArgs(index, analyzer)
    (self :: toSet(supers.keySet).toList.map { n =>
      val (ti, args) = supers.get(n)
      new Above(NF.makeTraitTypeForScala(n, args), ti, new StaticTypeReplacer(ti.staticParameters, args)) }).
      map(a => (a.key, a)).toMap
  }

  /** Every declaration that tt declares or a type that it extends, provided or not, by its name in tt. */
  private val gathered: Map[IdOrOp, List[Declaration]] =
    above.values.toList.flatMap(a => declared(a.index).map(f => (a.name(f), (f, a.replacer, a.owner)))).
      groupMap(_._1)(_._2)

  def names: Iterable[IdOrOp] = gathered.keys
  def all: JavaList[Declaration] = toJavaList(gathered.values.flatten.toList)
  def all(name: IdOrOp): List[Declaration] = gathered.getOrElse(name, Nil)
  def isOwn(d: Declaration): Boolean = d._3 eq self.owner

  /* The conditions, at tt, of the conditional extends entries and of the declarations,
   * by their printed forms, less those that hold in tt in any case; and each type's extends entries,
   * by the type's name, each as the name of the type that it names and its conditions. */
  private val condition = new HashMap[String, Condition]()
  /* Those that hold at no instance: tt writes the types in them, and names no static parameter there. */
  private val never = new HashSet[String]()
  private val entries: Map[String, List[(String, Set[String])]] = above.map { case (k, a) =>
    (k, toListFromImmutable(a.index.extendsTypes).collect {
      case tw@STraitTypeWhere(_, p: TraitType, _) if above.contains(keyOf(p.getName)) =>
        (keyOf(p.getName), conditionsAt(a.replacer, for (SWhereExtends(_, x, bs) <- KindEnv.extendsConditions(tw) ; b <- bs) yield
                                                      new ExtendsCondition(NF.makeVarType(NU.getSpan(x), x), b))) }) }

  /* The conditions, `T extends U` or on sizes, that the where clause of each declaration states on
   * the static parameters of the type that declares it. tt has the declaration only where they hold
   * (basic/trait-parameters.tex, "Where Clauses"). One that names a static parameter or a variable
   * of the declaration is left to the call. */
  private val stated = new IdentityHashMap[Functional, Set[String]]()
  for ((f, replacer, _) <- gathered.values.flatten ; if Signature.whereClauseOf(f).isDefined ; s <- Signature.of(f)) {
    val own = s.staticParams.filterNot(_.isLifted).map(_.getName.getText)
    stated.put(f, conditionsAt(replacer, s.condition.filterNot(c => c.isInstanceOf[UnreadCondition] || own.exists(c.mentioned))))
  }
  private def conditionsOf(d: Declaration): Set[String] = Option(stated.get(d._1)).getOrElse(Set())

  /* The conditions by their printed forms, with the static arguments in place. */
  private def conditionsAt(at: StaticTypeReplacer, cs: List[Condition]): Set[String] =
    cs.map(_.at(at)).filterNot(holds(_, analyzer)).map { c =>
      val text = c.toString
      condition(text) = c
      if (c.mentioned.isEmpty) never += text
      text }.toSet

  /* Under which conditions tt extends each type of above: a set of them for each way that leads there. */
  private val paths: Map[String, Set[Set[String]]] = {
    val found = new HashMap[String, Set[Set[String]]]()
    def walk(k: String, under: Set[String]): Unit = {
      val known = found.getOrElse(k, Set())
      if (!known.exists(_.subsetOf(under))) {
        found(k) = known + under
        for ((s, cs) <- entries(k)) walk(s, under ++ cs) }
    }
    walk(self.key, Set())
    found.toMap
  }

  private def constraints(cs: Set[String]): List[WhereConstraint] =
    constraintsOf(cs.toList.sorted.map(condition), analyzer)

  /** The conditions, at tt, that d's where clause states on the static parameters of the type that declares it. */
  def conditionsStatedBy(d: Declaration): JavaList[WhereConstraint] = toJavaList(constraints(conditionsOf(d)))

  /** The conditions under which tt extends the type named n, of the ways that lead there the one with the fewest. */
  def conditionsTo(n: Id): JavaList[WhereConstraint] =
    toJavaList(paths.get(keyOf(n)).toList.flatMap(ps => constraints(ps.minBy(p => (p.size, p.toList.sorted.toString)))))

  /**
   * What tt has where the conditions of the set held hold, and those that follow from them;
   * analyzer reads types there.
   */
  final class Reading private[Members] (held: Set[String]) {
    val analyzer: TypeAnalyzer = knowing(held.toList.sorted.map(condition), Members.this.analyzer, NU.getSpan(tt))
    private val schemas = new TypeSchemaAnalyzer()(analyzer)
    def isWithin(r: Reading): Boolean = held.subsetOf(r.conditions)
    private[Members] def conditions: Set[String] = held

    /* The names of the types that the type named k extends here. */
    private val lines: Map[String, List[String]] = entries.map { case (k, es) =>
      (k, es.collect { case (s, cs) if holdHere(cs) => s }) }
    private def holdHere(cs: Set[String]) = cs.forall(c => held(c) || holds(condition(c), analyzer))
    private val reached: Set[String] = {
      def walk(found: Set[String], k: String): Set[String] =
        if (found(k)) found else lines(k).foldLeft(found + k)(walk)
      walk(Set(), self.key)
    }
    /* The names of the types whose declaration of the name tt does not provide here, less those that
     * one of tt's own has replaced, which tt has along no entry. */
    private[Members] def lacked(name: IdOrOp): Set[String] = {
      val has = named(name)
      all(name).filterNot(d => has.provided.exists(_._1 eq d._1) ||
                               has.replaced.exists { case (o, p, _) => (p._1 eq d._1) && isOwn(o) }).
        map(d => keyOf(d._3.getName)).toSet
    }
    /* The extends entries of the types reached whose conditions do not hold here. */
    private[Members] lazy val shut: List[(String, Set[String])] =
      reached.toList.flatMap(entries(_)).filterNot(e => holdHere(e._2))
    /* The declarations of the name in the types reached whose own conditions do not hold here, with these. */
    private[Members] def withheld(name: IdOrOp): List[(Declaration, Set[String])] =
      all(name).filter(d => reached(keyOf(d._3.getName))).map(d => (d, conditionsOf(d))).filterNot(d => holdHere(d._2))

    private val answers = new HashMap[IdOrOp, Named]()
    /** What tt has of the name. */
    def named(name: IdOrOp): Named = answers.getOrElseUpdate(name, {
      val there = all(name).filter(d => holdHere(conditionsOf(d)))
      val byOwner = there.groupBy(d => keyOf(d._3.getName))
      // a type's own declarations do not replace each other
      if (byOwner.size < 2) new Named(there.filter(d => reached(keyOf(d._3.getName))), Nil)
      else {
        var replaced = List[(Declaration, Declaration, Boolean)]()
        val memo = new HashMap[String, List[Declaration]]()
        def providedBy(k: String, path: Set[String]): List[Declaration] =
          if (path(k)) Nil
          else memo.getOrElse(k, {
            val own = byOwner.getOrElse(k, Nil)
            val inherited = lines(k).flatMap(providedBy(_, path + k)).distinctBy(_._1).filter { p =>
              val by = own.flatMap(o => replaces(o, p).map(equal => (o, p, equal)))
              replaced = replaced ++ by
              by.isEmpty }
            memo(k) = own ++ inherited
            own ++ inherited })
        val provided = providedBy(self.key, Set())
        new Named(provided, replaced)
      }
    })

    /* Whether o, which a type declares, keeps that type from inheriting p: Some(true) where
     * their parameter types without self are the same, Some(false) where o has the modifier
     * override and p's lie below o's. A varargs declaration stands for one of each number of
     * parameters, so m(x: Any) has the same as m(x: Any, ys: Any...) at one value alone, though
     * it takes all that the other takes, and m(x: Any, ys: Any...) has those of
     * m(ps: (Any, Any)...) at two values alone. So for a varargs p, o has a varargs parameter
     * too, after as many others. A declaration whose parameter types cannot be read replaces
     * nothing, and nothing replaces it. */
    private def replaces(o: Declaration, p: Declaration): Option[Boolean] =
      if (!sameKind(o._1, p._1) || !takesAsMany(o, p)) None
      else (parameters(o), parameters(p)) match {
        case (Some(od), Some(pd)) =>
          def before(d: Declaration) = signature(d).filter(_.varargs.isDefined).map(_.plain.size)
          if (before(p).forall(n => before(o) == Some(n)) && schemas.equivalentED(pd, od)) Some(true)
          else if (o._1.mods.isOverride && schemas.subtypeED(pd, od) && !setterBesideGetter(o._1, p._1)) Some(false)
          else None
        case _ => None }

    /** The declarations that a call can run (Named.running), of every name. */
    def running: JavaList[Declaration] = toJavaList(names.toList.flatMap(named(_).running))

    /** Each declaration that tt does not provide, since one with the modifier override and wider
     *  parameter types has replaced it, behind that one (Named.replaced). */
    def overridden: JavaList[(Declaration, Declaration, Boolean)] =
      toJavaList(names.toList.flatMap { n =>
        named(n).replaced.filter { case (_, p, equal) => !equal && !named(n).provided.exists(_._1 eq p._1) } })

    private[Members] def states(d: Declaration): Boolean = holdHere(conditionsOf(d))
    private[Members] def reachesOwner(d: Declaration): Boolean = reached(keyOf(d._3.getName))
    private[Members] def reaches(i: TraitIndex): Boolean = above.values.exists(a => (a.index eq i) && reached(a.key))
    private[Members] def provides(f: Functional, i: TraitIndex): Boolean =
      above.values.exists(a => (a.index eq i) && named(a.name(f)).provided.exists(_._1 eq f))
    private[Members] def inPlaceOf(f: Functional, i: TraitIndex): List[Functional] =
      above.values.toList.filter(_.index eq i).flatMap(a => named(a.name(f)).inPlaceOf(f))
  }

  private val readingsMade = new HashMap[Set[String], Reading]()
  private def reading(held: Set[String]): Reading = readingsMade.getOrElseUpdate(held, new Reading(held))

  /* The names of the types from which extends entries lead to one of those named ks, and these. */
  private def leadingTo(ks: Set[String]): Set[String] = {
    val more = ks ++ entries.collect { case (k, es) if es.exists(e => ks(e._1)) => k }
    if (more.size == ks.size) ks else leadingTo(more)
  }

  private val readingsMadeOf = new HashMap[IdOrOp, List[Reading]]()
  /** The readings in which tt can have other methods of the name than in any before: the first is
   *  under no condition, and each other one takes in, beside those of one before it, the conditions of
   *  an extends entry that leads to a declaration of the name which tt does not have there, or of
   *  such a declaration. */
  def readingsOf(name: IdOrOp): List[Reading] = readingsMadeOf.getOrElseUpdate(name, {
    def grow(found: Set[Set[String]], last: Set[Set[String]]): Set[Set[String]] =
      if (last.isEmpty || condition.isEmpty) found
      else {
        val next = last.flatMap { held =>
          val leading = leadingTo(reading(held).lacked(name))
          reading(held).shut.collect { case (s, cs) if leading(s) => held ++ cs } ++
            reading(held).withheld(name).map(held ++ _._2) }.filterNot(_.exists(never)) -- found
        grow(found ++ next, next) }
    inOrder(grow(Set(Set()), Set(Set()))) })
  /** Those of every name. */
  lazy val readings: List[Reading] = inOrder(names.flatMap(readingsOf(_)).map(_.conditions).toSet)
  private def inOrder(rs: Set[Set[String]]) = rs.toList.sortBy(r => (r.size, r.toList.sorted.toString)).map(reading)

  /** Whether tt has the type that declares p, and p's own condition holds, at some instance where the
   *  condition that o's where clause states does not: there o neither replaces p nor overrides it. */
  def leaves(o: Declaration, p: Declaration): Boolean =
    !conditionsOf(o).isEmpty && readingsOf(above(keyOf(p._3.getName)).name(p._1)).exists(r => !r.states(o) && r.states(p) && r.reachesOwner(p))

  /** What tt has where every condition that can hold does: in the class that every instance shares. */
  lazy val inside: Reading = reading(condition.keySet.toSet -- never)

  /* What the instance of tt with the static arguments args has, as the analyzer at a use of it reads the conditions. */
  private def at(args: StaticTypeReplacer, use: TypeAnalyzer): Reading =
    reading(if (condition.isEmpty) Set()
            else condition.collect { case (text, c) if holds(c.at(args), use) => text }.toSet)

  /* The sets of conditions under which tt can have other methods of the name than it has at such a
   * use for all that is known there, the smallest first: each condition names a static parameter in
   * scope, so that it holds at some instances of the code around. */
  private def openAt(args: StaticTypeReplacer, use: TypeAnalyzer, name: IdOrOp): List[Set[String]] = {
    val here = at(args, use).conditions
    def open(text: String) = !condition(text).at(args).mentioned.isEmpty
    readingsOf(name).map(_.conditions -- here).filter(cs => !cs.isEmpty && cs.forall(open(_))) }

  /** The methods that the bodies of tt's members can name, apart from a condition: its dotted ones,
   *  and the dotted methods, getters and setters that it inherits. */
  def inScope: List[Method] = nameable(providedIn(reading(Set())))

  /** Of those, the ones that the body of a member with the where clause w cannot name, and those that it
   *  can name besides: what tt has where w holds. */
  def inScopeUnder(w: Option[WhereClause]): (List[Method], List[Method]) =
    if (w.isEmpty || condition.isEmpty) (Nil, Nil)
    else {
      val inBody = analyzer.extend(Nil, w)
      val anyway = providedIn(reading(Set()))
      val there = providedIn(reading(condition.collect { case (text, c) if holds(c, inBody) => text }.toSet))
      def without(ds: List[Declaration], others: List[Declaration]) = ds.filterNot(d => others.exists(_._1 eq d._1))
      (nameable(without(anyway, there)), nameable(without(there, anyway)))
    }

  private def providedIn(r: Reading): List[Declaration] = names.toList.flatMap(r.named(_).provided)
  private def nameable(ds: List[Declaration]): List[Method] = {
    val (own, inherited) = ds.partition(isOwn(_))
    inherited.collect { case (m: Method, _, owner) => STypesUtil.instantiateMethodApart(m, owner.getArgs) } ++
      own.collect { case (m: DeclaredMethod, _, _) => m }
  }

  /* What a declaration takes, or None where a parameter has no type. An own static parameter, or
   * variable of its where clause, whose name is one of tt's is renamed apart (Signature.apart),
   * so that an argument that the replacer puts in place is not captured. */
  private val signatures = new HashMap[Functional, Option[Signature]]()
  private def signature(d: Declaration): Option[Signature] = signatures.getOrElseUpdate(d._1,
    Signature.of(d._1, STypesUtil.whereClauseRead(d._1)).map(_.apartFrom(analyzer)))

  private val parameterTypes = new HashMap[Functional, Option[Type]]()
  /**
   * The parameter types of a declaration without self, as tt has them: a type schema over the
   * declaration's own static parameters and its where clause's variables, or None where a
   * parameter has no type. Two functional methods are to be compared by them only where one
   * takes as many values as the other (takesAsMany).
   */
  def parameters(d: Declaration): Option[Type] = parameterTypes.getOrElseUpdate(d._1,
    signature(d).map(s => d._2.replaceIn(STypesUtil.insertStaticParams(s.domainWithoutSelf, s.ownAndVariables))))

  /** What a call of the declaration hands over (Signature.besideSelf), as tt has it: a type schema as parameters gives one. */
  def besideSelf(d: Declaration): Option[Type] =
    signature(d).map(s => d._2.replaceIn(STypesUtil.insertStaticParams(s.besideSelf, s.ownAndVariables)))

  /** Whether o, of two methods of one kind, takes each number of values that p takes (Signature.takesAsMany). */
  def takesAsMany(o: Declaration, p: Declaration): Boolean =
    signature(o).exists(s => signature(p).exists(s.takesAsMany(_)))
}

object Members {
  /** A method declaration as a type has it: what puts the static arguments in place at which the type has the
   *  type that declares it, and that type at them, whose name tells its component or api. */
  type Declaration = (Functional, StaticTypeReplacer, TraitType)

  /**
   * What a type has of one name: the declarations that it provides, and each declaration that
   * another replaced in some type above it, or in it, as (the other, the one replaced, whether
   * their parameter types are the same).
   */
  final class Named(val provided: List[Declaration], val replaced: List[(Declaration, Declaration, Boolean)]) {
    /** Whether a declaration of a lower type takes the arguments of d in its place: one that the
     *  type provides, or that itself is behind such a one. */
    def isBehind(d: Declaration): Boolean = replaced.exists { case (o, p, equal) =>
      equal && (p._1 eq d._1) && (provided.exists(_._1 eq o._1) || isBehind(o)) }
    /** The declarations that replaced f, and those that replaced one of them. */
    def inPlaceOf(f: Functional): List[Functional] =
      replaced.collect { case (o, p, _) if p._1 eq f => o._1 }.flatMap(o => o :: inPlaceOf(o))
    /** The provided declarations that a call can run. */
    def running: List[Declaration] = provided.filterNot(isBehind)
  }

  private val noArgs = new StaticTypeReplacer(new java.util.LinkedList[StaticParam](), new java.util.LinkedList[StaticArg]())

  private def keyOf(n: Id): String = NU.nameString(n)

  /** The answer for the trait or object named n, or None where n names neither. */
  def of(n: Id, traits: TraitTable): Option[Members] = {
    val question = ("members", keyOf(n))
    traits.sharedAnswer(question) match {
      case null =>
        val made = toOption(traits.typeCons(n)).collect { case ti: TraitIndex =>
          new Members(NF.makeTraitType(NU.getSpan(n), true, n, STypesUtil.staticParamsToArgs(ti.staticParameters),
                                       java.util.Collections.emptyList[StaticParam]),
                      ti, TypeAnalyzer.make(traits).extend(toListFromImmutable(ti.staticParameters), toOption(NU.getWhereClause(ti.ast)))) }
        traits.shareAnswer(question, made)
        made
      case known => known.asInstanceOf[Option[Members]]
    }
  }

  /* The methods that a type declares, getters and setters among them. TraitIndex holds an
   * exported functional method under its unambiguous name too. */
  private def declared(ti: TraitIndex): List[Functional] =
    ti.getters.values.toArray(Array[Functional]()).toList ++ ti.setters.values.toArray(Array[Functional]()) ++
    (toSet(ti.dottedMethods).toList ++ toSet(ti.functionalMethods)).collect { case p if p.second.name == p.first => p.second }

  private def selfAt(f: Functional): Int = f match { case h: HasSelfType => h.selfPosition; case _ => -1 }

  /** Whether two methods are both functional, with self in one place, or both dotted. */
  def sameKind(f: Functional, g: Functional): Boolean =
    f.isInstanceOf[FunctionalMethod] == g.isInstanceOf[FunctionalMethod] && selfAt(f) == selfAt(g)

  /* o, of one parameter, is a setter and p, of none, the getter of its name, which a setter does
   * not override (traits.tex, "Method Declarations"). The desugarer makes both declared methods,
   * which what they answer tells apart, as under walk (Constructor.setterBesideGetter): a setter
   * (), and a getter its field's value. */
  private def setterBesideGetter(o: Functional, p: Functional): Boolean = {
    def answersVoid(f: Functional) = toOption(f.getReturnType).exists(NU.isVoidType(_))
    p.parameters.isEmpty && o.parameters.size == 1 &&
    (o.isInstanceOf[FieldSetterMethod] || (answersVoid(o) && !answersVoid(p)))
  }

  private def argsOf(t: TraitType, m: Members): StaticTypeReplacer =
    if (t.getArgs.isEmpty) noArgs else new StaticTypeReplacer(m.index.staticParameters, t.getArgs)

  /* What the type t has of a name, as analyzer reads it at a use of t, each declaration at t's static arguments. */
  private def at(t: TraitType, name: IdOrOp, analyzer: TypeAnalyzer, which: Named => List[Declaration]): List[Declaration] =
    of(t.getName, analyzer.traits).toList.flatMap { m =>
      val args = argsOf(t, m)
      val reading = m.at(args, analyzer)
      namesOf(t, m, args, name).flatMap(n => which(reading.named(n))).map(atArgs(t, args, _)) }

  /* The names in m, the members of t, that t's static arguments args make the name: an operator
   * parameter's is the operator that t passes for it. */
  private def namesOf(t: TraitType, m: Members, args: StaticTypeReplacer, name: IdOrOp): List[IdOrOp] =
    if (t.getArgs.stream.anyMatch(_.isInstanceOf[OpArg])) m.names.filter(n => args.replaceIn(n) == name).toList else List(name)

  private def atArgs(t: TraitType, args: StaticTypeReplacer, d: Declaration): Declaration =
    if (t.getArgs.isEmpty) d
    else d match { case (f, r, owner) =>
      (f, if (r eq noArgs) args else new StaticTypeReplacer(r, args), args.replaceIn(owner).asInstanceOf[TraitType]) }

  /** The declarations of the name that the type t provides. */
  def provided(t: TraitType, name: IdOrOp, analyzer: TypeAnalyzer): List[Declaration] = at(t, name, analyzer, _.provided)

  /** provided, for the code generator. */
  def providedOf(t: TraitType, name: IdOrOp, analyzer: TypeAnalyzer): JavaList[Declaration] = toJavaList(provided(t, name, analyzer))

  /** Of these the ones that a call can run (Named.running). */
  def running(t: TraitType, name: IdOrOp, analyzer: TypeAnalyzer): JavaList[Declaration] =
    toJavaList(at(t, name, analyzer, _.running))

  /**
   * What running gives under conditions: first under none, and then under each set of conditions that
   * hold at some instances of the code around this use, since they name static parameters in scope,
   * and under which t can have other declarations of the name; the smallest sets first.  An
   * instance of the code has what stands with the last set of which each condition holds there.
   * With each set, analyzer as it reads types where the conditions hold.
   */
  def runningUnder(t: TraitType, name: IdOrOp, analyzer: TypeAnalyzer): JavaList[(JavaList[Condition], JavaList[Declaration], TypeAnalyzer)] =
    toJavaList(of(t.getName, analyzer.traits).toList.flatMap { m =>
      val args = argsOf(t, m)
      val ns = namesOf(t, m, args, name)
      val here = m.at(args, analyzer).conditions
      val at = new HashMap[String, Condition]()
      (Set[String]() :: ns.flatMap(m.openAt(args, analyzer, _)).distinct.sortBy(cs => (cs.size, cs.toList.sorted.toString))).map { cs =>
        val under = cs.toList.sorted.map(c => at.getOrElseUpdate(c, m.condition(c).at(args)))
        (toJavaList(under), toJavaList(ns.flatMap(m.reading(here ++ cs).named(_).running).map(atArgs(t, args, _))), knowing(under, analyzer, NU.getSpan(t))) } })

  /** Whether a call at the type t can run more than one declaration of the name with self at the
   *  place selfIndex, for all that analyzer knows or under such conditions (runningUnder). */
  def overloaded(t: TraitType, name: IdOrOp, selfIndex: Int, analyzer: TypeAnalyzer): Boolean =
    toListFromImmutable(runningUnder(t, name, analyzer)).exists(r => toListFromImmutable(r._2).count(d => selfAt(d._1) == selfIndex) > 1)

  /** What the declaration takes, as runningUnder gives it; its own static parameters are apart from those around the use. */
  def signatureOf(d: Declaration, analyzer: TypeAnalyzer): Signature =
    Signature.of(d._1, STypesUtil.whereClauseRead(d._1)).get.apartFrom(analyzer).replaced(d._2)

  /** The analyzer where such a declaration's own static parameters are in scope. */
  def withOwn(s: Signature, analyzer: TypeAnalyzer): TypeAnalyzer =
    if (s.ownAndVariables.isEmpty) analyzer else analyzer.extend(s.ownAndVariables, None)

  /** What a call of it hands over (Signature.besideSelf), as a type schema. */
  def schemaBesideSelf(s: Signature): Type = STypesUtil.insertStaticParams(s.besideSelf, s.ownAndVariables)

  /* The conditions as constraints of a where clause: those on sizes, and on a type variable that the analyzer binds. */
  private def constraintsOf(cs: List[Condition], analyzer: TypeAnalyzer): List[WhereConstraint] =
    cs.flatMap {
      case s: SizeCondition => Some(s.constraint)
      case e: ExtendsCondition => e.tested match {
        case x@SVarType(_, id, _) if analyzer.env.staticParam(id).isDefined =>
          Some(new WhereExtends(NF.makeSpanInfo(NU.getSpan(x)), id, toJavaList(List(e.bound.asInstanceOf[BaseType]))))
        case _ => None }
      case _ => None }

  /* The analyzer where the conditions hold. */
  private def knowing(cs: List[Condition], analyzer: TypeAnalyzer, at: Span): TypeAnalyzer = constraintsOf(cs, analyzer) match {
    case Nil => analyzer
    case ws => analyzer.extend(Nil, Some(NF.makeWhereClause(at, toJavaList(List[WhereBinding]()), toJavaList(ws)))) }

  /**
   * The dotted methods, getters and setters of the name that a value of type t has, each at the
   * static arguments at which t has it.
   */
  def dotted(t: Type, name: IdOrOp, analyzer: TypeAnalyzer): List[Method] =
    types(t, analyzer).flatMap(provided(_, name, analyzer)).distinctBy(d => (d._1, d._3)).collect {
      case (m: Method, _, owner) => STypesUtil.instantiateMethodApart(m, owner.getArgs) }

  private def holds(c: Condition, analyzer: TypeAnalyzer): Boolean = c match {
    case e: ExtendsCondition => analyzer.holds(List((e.tested, e.bound.asInstanceOf[BaseType])))
    case s: SizeCondition => new SizeConditions.Sizes().standing(s.constraint, () => toJavaList(analyzer.env.conditions)) ==
                             SizeConditions.Standing.MET
    case _: UnreadCondition => false
  }

  /**
   * The condition, at t's static arguments, of the where clause of a dotted method, getter or
   * setter of the name, one that isAsked, which a value of type t does not have since the condition
   * does not hold.
   */
  def unmetCondition(t: Type, name: IdOrOp, isAsked: Method => Boolean, analyzer: TypeAnalyzer): Option[Condition] =
    (for (tt <- types(t, analyzer) ; m <- of(tt.getName, analyzer.traits).toList ; args = argsOf(tt, m) ;
          ((f: Method, _, _), cs) <- m.at(args, analyzer).withheld(name) ; if isAsked(f) ;
          c <- cs.toList.sorted.map(m.condition(_).at(args)) ; if !holds(c, analyzer)) yield c).headOption

  /**
   * Whether a call with a self of type t can name the functional method f of the trait or object
   * named owner: t has it, or no declaration that t has in its place is one that the call offers.
   * An importer that leaves out the method of a lower type calls that one by f. A type that is
   * not known to lie below owner says nothing against f.
   */
  def isNamed(t: Type, f: Functional, owner: Id, offers: Functional => Boolean, analyzer: TypeAnalyzer): Boolean =
    toOption(analyzer.traits.typeCons(owner)) match {
      case Some(declarer: TraitIndex) =>
        val below = types(t, analyzer).flatMap(tt => of(tt.getName, analyzer.traits).map(m => (m, m.at(argsOf(tt, m), analyzer)))).
                      filter { case (_, r) => r.reaches(declarer) }
        below.exists { case (m, r) => (m.index eq declarer) || r.provides(f, declarer) } ||
        !below.exists { case (_, r) => r.inPlaceOf(f, declarer).exists(offers) }
      case _ => true
    }

  /**
   * The declared types whose methods a value of type t has, none of them above another, in the
   * order in which t names them. An intersection has those of all its parts, a type variable
   * those of its bounds, and self its trait's and those that every type has which the trait
   * comprises (basic/traits.tex, "Method Declarations"; P-60). A union has those of the nearest
   * types above all its arms.
   */
  def types(t: Type, analyzer: TypeAnalyzer): List[TraitType] = types(t, analyzer, Set())

  /** types, for the code generator. */
  def typesOf(t: Type, analyzer: TypeAnalyzer): JavaList[TraitType] = toJavaList(types(t, analyzer))

  private def types(t: Type, analyzer: TypeAnalyzer, seen: Set[String]): List[TraitType] = t match {
    case s: TraitSelfType =>
      val listed = analyzer.selfComprised(s)
      val named = types(s.getNamed, analyzer, seen)
      if (listed.isEmpty) named
      else lowest(named ++ types(NF.makeMaybeUnionType(toJavaList(listed)), analyzer, seen), analyzer)
    case t: TraitType => List(t)
    case i: IntersectionType => lowest(toListFromImmutable(i.getElements).flatMap(types(_, analyzer, seen)), analyzer)
    case SVarType(_, n, _) if !seen(n.getText) =>
      lowest(analyzer.env.staticParam(n).toList.flatMap(p => toListFromImmutable(p.getExtendsClause)).
               flatMap(types(_, analyzer, seen + n.getText)), analyzer)
    case SUnionType(_, ts) =>
      lowest(types(ts.head, analyzer, seen).flatMap(a => a :: analyzer.ancestors(a).toList.collect { case b: TraitType => b }).
               filter(a => ts.forall(analyzer.lteq(_, a))), analyzer)
    case _ => Nil
  }

  private def lowest(ts: List[TraitType], analyzer: TypeAnalyzer): List[TraitType] = ts.distinct match {
    case ds if ds.size < 2 => ds
    case ds => ds.zipWithIndex.filterNot { case (a, i) => ds.zipWithIndex.exists { case (b, j) =>
                 i != j && analyzer.lteq(b, a) && (j < i || !analyzer.lteq(a, b)) } }.map(_._1)
  }
}
