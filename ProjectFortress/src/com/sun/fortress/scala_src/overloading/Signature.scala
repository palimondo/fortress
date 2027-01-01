package com.sun.fortress.scala_src.overloading

import _root_.java.util.{List => JList}
import edu.rice.cs.plt.tuple.{Option => JavaOption}
import com.sun.fortress.compiler.Types
import com.sun.fortress.compiler.WellKnownNames
import com.sun.fortress.compiler.index._
import com.sun.fortress.compiler.typechecker.StaticTypeReplacer
import com.sun.fortress.nodes._
import com.sun.fortress.nodes_util.{NodeFactory => NF}
import com.sun.fortress.nodes_util.{NodeUtil => NU}
import com.sun.fortress.nodes_util.SizeConditions
import com.sun.fortress.nodes_util.Span
import com.sun.fortress.scala_src.nodes._
import com.sun.fortress.scala_src.types.TypeAnalyzer
import com.sun.fortress.scala_src.types.TypeAnalyzerUtil.disjunctFromTuple
import com.sun.fortress.scala_src.useful.Lists._
import com.sun.fortress.scala_src.useful.Options._
import com.sun.fortress.scala_src.useful.SNodeUtil.alphaRename

/**
 * What a declaration takes: how many values, of which types, for which static arguments,
 * under which condition; and what it returns. It is read here and nowhere else, from a
 * declaration of the index (Signature.of), or from the arrow type that a call holds of it.
 * It is immutable, throws nothing, and speaks in the types of the syntax tree, aliases
 * expanded, with self at its place at the type of the trait that declares it.
 *
 * "A functional has a single parameter, which may be a tuple" (basic/overloading.tex,
 * "Applicability to Named Functional Calls"): domain is that parameter's type, the varargs
 * kept in it, and readings(n) says how it takes n values.
 *
 * Java reads it through the methods with an empty parameter list.
 *
 * @param staticParams the static parameters in their order: the trait's, which are lifted
 *   (StaticParam.isLifted), the declaration's own, and its where clause's type, nat and int
 *   variables. Each of the last two has all its bounds in its one extends clause, those of the
 *   header and those of the where clause (P-151). A constraint on a trait's parameter is no
 *   bound: it is left in condition.
 * @param whereNames the names of those that are variables of the where clause. An arrow does
 *   not tell them from the declaration's own.
 * @param domain the type of the whole parameter list: () for none, the bare type of one, else
 *   a tuple type, with the varargs type and the keyword types in it.
 * @param onlyParameter whether that type is the one parameter's own, also where it is a tuple
 *   type or (). An arrow does not tell f(p: (A, B)) from f(a: A, b: B); its answer is false
 *   for both, and the two take their values alike.
 * @param self the type and the position of self: of a functional method among the parameters,
 *   and of a dotted one, which takes it apart from them, -1.
 * @param condition what is left of the condition once the bounds are taken out.
 * @param result the return type, none where it is not known yet.
 */
final class Signature private (val staticParams: List[StaticParam],
                               private val whereNames: Set[String],
                               val domain: Type,
                               private val onlyParameter: Boolean,
                               val self: Option[(Type, Int)],
                               val condition: List[Condition],
                               val result: Option[Type]) {

  /** The types of the parameters that are neither varargs nor keyword, self in its place. */
  lazy val plain: List[Type] =
    if (onlyParameter) List(domain)
    else domain match {
      case STupleType(_, es, _, _) => es
      case t => List(t)
    }

  /** The type of each value that the varargs parameter takes. */
  lazy val varargs: Option[Type] = domain match {
    case STupleType(_, _, v, _) if !onlyParameter => v
    case _ => None
  }

  /** The keyword parameters, each a name and a type. The slot is empty: none are built (P-198). */
  lazy val keywords: List[KeywordType] = domain match {
    case STupleType(_, _, _, ks) if !onlyParameter => ks
    case _ => Nil
  }

  /**
   * How it takes n values that are handed over side by side; none where it takes no n values.
   * They are the expansions of basic/overloading.tex, "Applicability for Functionals with
   * Varargs and Keyword Parameters". One parameter takes any number of values as one tuple, if
   * its type can hold a tuple. So a varargs declaration with at most one plain parameter has
   * two readings, one by one and, at its expansion to one parameter, all as one tuple. One by
   * one stands first: of two expansions that apply the more specific one is chosen ("Overloading
   * Resolution"), and (Any, Any) is below Any. At f(x: (Any, String), ys: Any...) neither is
   * below the other, and whoever calls has to see the tie.
   *
   * One value whose type is not known to be a tuple's, and that can be one when it runs, is
   * not counted: it is held against domain.
   */
  def readings(n: Int): List[Reading] = Signature.readings(domain, onlyParameter, n)

  /**
   * Whether it has a varargs parameter and takes, at its expansion to one parameter, values as
   * one tuple that it does not take one by one: (x: Any, ys: ZZ32...) two strings,
   * (x: Any, ys: Any...) the (), which is no value, and (xs: (String, ZZ32)...) a string and a
   * number, but (xs: Any...) none.
   */
  def takesTogether: Boolean = {
    def bounds(t: Type) = t match {
      case v: VarType => staticParams.find(_.getName.getText == v.getName.getText) match {
        case Some(p) => toListFromImmutable(p.getExtendsClause)
        case None => List(v)
      }
      case _ => List(t)
    }
    varargs.isDefined && Signature.expansionToOne(domain).exists(t =>
      bounds(t).forall(Signature.canHoldTuple(_)) && (plain.nonEmpty || !bounds(t).forall(_.isInstanceOf[AnyType])))
  }

  /**
   * The same declaration at static arguments, for some or all of its static parameters. Those
   * that are left are renamed apart from the names that the arguments mention. A bound of a
   * parameter that gets its argument is not kept; a condition is, with the arguments in it.
   */
  def at(params: List[StaticParam], args: List[StaticArg]): Signature = {
    val given = params.map(_.getName.getText).toSet
    val left = new Signature(staticParams.filterNot(p => given(p.getName.getText)), whereNames, domain,
                             onlyParameter, self, condition, result)
    val mentioned = Signature.mentioned(args)
    val at = new StaticTypeReplacer(toJavaList(params), toJavaList(args))
    left.renamed(Signature.freshNames(left.staticParams, n => mentioned(n.getText))).replaced(at)
  }

  /**
   * The same for a type that inherits it, or that has it, where the names taken are in scope:
   * each static parameter of the declaration's own, or variable of its where clause, whose name
   * is taken is renamed apart, so that an argument that is then put in place of a parameter of
   * the trait is not captured.
   */
  def apart(taken: IdOrOp => Boolean): Signature =
    renamed(Signature.freshNames(staticParams.filterNot(_.isLifted), taken))

  /** apart from the names in scope where types reads them. */
  def apartFrom(types: TypeAnalyzer): Signature = apart(types.env.contains(_))

  private def renamed(fresh: List[(IdOrOp, IdOrOp)]): Signature =
    if (fresh.isEmpty) this
    else new Signature(Signature.renamed(staticParams, fresh),
                  whereNames.map(n => fresh.find(_._1.getText == n).map(_._2.getText).getOrElse(n)),
                  alphaRename(fresh, domain).asInstanceOf[Type], onlyParameter,
                  self.map { case (t, i) => (alphaRename(fresh, t).asInstanceOf[Type], i) },
                  condition.map(_.map(alphaRename(fresh, _))),
                  result.map(alphaRename(fresh, _).asInstanceOf[Type]))

  /** With the replacer's static arguments in it: its own static parameters stay, and are to be apart from the names in them. */
  def replaced(replacer: StaticTypeReplacer): Signature = {
    val d = replacer.replaceIn(domain)
    new Signature(staticParams.map(p =>
                    if (p.getExtendsClause.isEmpty) p
                    else Signature.param(p, p.getName, toListFromImmutable(p.getExtendsClause).map(b =>
                      replacer.replaceIn(b)).collect { case b: BaseType => b })),
                  whereNames, d, onlyParameter || (!domain.isInstanceOf[TupleType] && d.isInstanceOf[TupleType]),
                  self.map { case (t, i) => (replacer.replaceIn(t), i) },
                  condition.map(_.at(replacer)),
                  result.map(replacer.replaceIn(_)))
  }

  /** The trait's static parameters. */
  def ofTrait: List[StaticParam] = staticParams.filter(_.isLifted)

  /** The declaration's own static parameters. */
  def own: List[StaticParam] = staticParams.filter(p => !p.isLifted && !isWhereVariable(p))

  /** The declaration's own static parameters and the variables of its where clause. */
  def ownAndVariables: List[StaticParam] = staticParams.filter(!_.isLifted)

  /** Whether the static parameter is a variable of the where clause. */
  def isWhereVariable(p: StaticParam): Boolean = !p.isLifted && whereNames(p.getName.getText)

  /** The bounds that the condition asks of the trait's static parameter p. */
  def asked(p: StaticParam): List[Type] = condition.collect {
    case c: ExtendsCondition if (c.tested match { case SVarType(_, n, _) => n.getText == p.getName.getText; case _ => false }) =>
      c.bound
  }

  /** The static parameter with the bounds that the condition asks of it beside its own. */
  def withAsked(p: StaticParam): StaticParam = asked(p) match {
    case Nil => p
    case bs => Signature.param(p, p.getName, toListFromImmutable(p.getExtendsClause) ++ bs.map(_.asInstanceOf[BaseType]))
  }

  /**
   * Of two methods, both dotted or both functional, whether this one takes each number of values
   * that the other takes. A dotted call passes its arguments as one tuple, which one parameter
   * may hold. A functional method's parameter type holds self in its place (basic/overloading.tex,
   * "Applicability to Named Functional Calls"), so beside self a pair is not two values: x: Any
   * holds no tuple of a: ZZ32, b: ZZ32. A varargs parameter stands for any number.
   */
  def takesAsMany(o: Signature): Boolean = self match {
    case Some((_, i)) if i >= 0 =>
      if (varargs.isDefined) o.plain.size >= plain.size
      else o.varargs.isEmpty && o.plain.size == plain.size
    case _ => true
  }

  /**
   * What a call hands over beside the receiver: the domain, with a functional method's self in
   * its place at Object. Its other parameters take their values beside self, so none of them
   * takes the tuple of all, and Object, which names no static parameter, holds none either.
   */
  def besideSelf: Type = self match {
    case Some((_, i)) if i >= 0 => Signature.domainOf(plain.updated(i, Types.OBJECT), varargs, keywords)
    case _ => domain
  }

  /** The domain without a functional method's self. By it two of them compare where they take as many values. */
  def domainWithoutSelf: Type = self match {
    case Some((_, i)) if i >= 0 => Signature.domainOf(plain.take(i) ++ plain.drop(i + 1), varargs, keywords)
    case _ => domain
  }

  // For Java.
  def staticParameters(): JList[StaticParam] = toJavaList(staticParams)
  def parameterTypes(): JList[Type] = toJavaList(plain)
  def varargsType(): JavaOption[Type] = toJavaOption(varargs)
  def keywordTypes(): JList[KeywordType] = toJavaList(keywords)
  def conditions(): JList[Condition] = toJavaList(condition)
  def resultType(): JavaOption[Type] = toJavaOption(result)
  /** The position of self among the parameters; -1 where none of them is self. */
  def selfPosition(): Int = self.map(_._2).getOrElse(-1)
  def readingsOf(n: Int): JList[Reading] = toJavaList(readings(n))
  def at(params: JList[StaticParam], args: JList[StaticArg]): Signature =
    at(toListFromImmutable(params), toListFromImmutable(args))
}

/**
 * How a declaration takes n values.
 *
 * @param count n.
 * @param domain what the n values are held against: the tuple type of the types that are asked
 *   of them, the one type for one value, () for none; and where they are taken as one tuple,
 *   the type of the parameter that takes it.
 * @param whole whether all n go, as one tuple, into the one parameter.
 * @param elements whether they are the elements of the one parameter, whose type is a tuple type.
 *   If neither, each goes to a parameter of its own, or into the array of the varargs one.
 * @param varargsFrom the first value that goes into the array of the varargs parameter; n where
 *   none does.
 */
final class Reading private[overloading] (val count: Int, val domain: Type, val whole: Boolean,
                                          val elements: Boolean, val varargsFrom: Int) {

  /** The type that is asked of each value; of a whole tuple, the one type of all. */
  lazy val types: List[Type] =
    if (whole || count == 1) List(domain)
    else domain match {
      case STupleType(_, es, _, _) => es
      case t => List(t)
    }

  def typeList(): JList[Type] = toJavaList(types)
}

/**
 * What the values and the bounds of the static parameters leave open: a declaration takes a
 * call only where each of its conditions holds.
 */
sealed abstract class Condition {
  private[overloading] def map(f: Node => Node): Condition
  /** The condition with the replacer's static arguments in it. */
  def at(replacer: StaticTypeReplacer): Condition = map(_.accept(replacer).asInstanceOf[Node])
  /** The names of the static parameters and of the variables that it reads. */
  def mentioned: Set[String]
}

/**
 * `T extends U` in the where clause of a method, on a static parameter of its trait. At static
 * arguments, tested is the argument.
 */
final class ExtendsCondition(val tested: Type, val bound: Type) extends Condition {
  private[overloading] def map(f: Node => Node) =
    new ExtendsCondition(f(tested).asInstanceOf[Type], f(bound).asInstanceOf[Type])
  def mentioned = Signature.mentioned(List(tested, bound))
  override def toString = tested + " extends " + bound
}

/** A comparison of sizes, an equation of them or a boolean condition, which SizeConditions decides. */
final class SizeCondition(val constraint: WhereConstraint) extends Condition {
  private[overloading] def map(f: Node => Node) = new SizeCondition(f(constraint).asInstanceOf[WhereConstraint])
  def mentioned = Signature.mentioned(List(constraint))
  override def toString = SizeConditions.show(constraint, java.util.Collections.emptyMap[String, java.math.BigInteger])
}

/**
 * A constraint, or a variable, of the where clause that is not built (P-151). Whoever has to
 * know whether the condition holds refuses the declaration.
 */
final class UnreadCondition(val node: Node) extends Condition {
  private[overloading] def map(f: Node => Node) = new UnreadCondition(f(node))
  def mentioned = Signature.mentioned(List(node))
}

object Signature {

  /**
   * How many values an argument of the type hands over: a tuple its elements, also where it is
   * held as one value or is one of several tuples of one size, and () none; else one, also where
   * the value can be a tuple when it runs.
   */
  def valuesOf(t: Type): Int = t match {
    case STupleType(_, es, None, _) => es.size
    case SUnionType(_, es) => es.map(valuesOf).distinct match {
      case List(n) => n
      case _ => 1
    }
    case _ => 1
  }

  /** How a declaration whose parameter list has that type takes n values (Signature.readings). */
  def readings(domain: Type, n: Int): List[Reading] = readings(domain, false, n)

  private def readings(domain: Type, onlyParameter: Boolean, n: Int): List[Reading] = {
    val oneByOne = domain match {
      case t: TupleType if (t.getVarargs.isSome && n >= t.getElements.size) || t.getElements.size == n =>
        List(new Reading(n, disjunctFromTuple(t, n), false, onlyParameter, if (t.getVarargs.isSome) t.getElements.size else n))
      case _: TupleType => Nil
      case t if n == 1 => List(new Reading(n, t, false, false, n))
      case _ => Nil
    }
    val one = domain match {
      case _ if n == 1 => None
      case _: TupleType => expansionToOne(domain)
      case t => Some(t)
    }
    oneByOne ++ one.filter(canHoldTuple(_, n)).map(new Reading(n, _, true, false, n))
  }

  /** The one type that a varargs declaration takes at its expansion to one parameter; none where it has none. */
  def expansionToOne(domain: Type): Option[Type] = domain match {
    case STupleType(_, Nil, Some(v), Nil) => Some(v)
    case STupleType(_, List(t), Some(_), Nil) => Some(t)
    case _ => None
  }

  /** What the declaration takes; none where a parameter has no type, of which the checker tells. */
  def of(f: Functional): Option[Signature] = f match {
    case v: DummyVariableFunction => Some(of(v.getArrowType))
    case _ => of(f, whereClauseOf(f))
  }

  /** The same, read with that where clause in place of its own. */
  def of(f: Functional, where: Option[WhereClause]): Option[Signature] = {
    val params = toListFromImmutable(f.parameters)
    val types = params.map(typeOf)
    if (!types.forall(_.isDefined)) return None
    val (varargs, plain) = params.zip(types.map(_.get)).partition(p => NU.isVarargsParam(p._1))
    // a coercion gives its trait's static parameters among its own
    val (lifted, declared) = toListFromImmutable(f.staticParameters).partition(_.isLifted)
    val trait_ = lifted ++ (f match {
      case h: HasSelfType => toListFromImmutable(h.traitStaticParameters)
      case _ => Nil
    })
    val constraints = where.toList.flatMap(w => toListFromImmutable(w.getConstraints))
    val variables = where.toList.flatMap(w => toListFromImmutable(w.getBindings)).
      filter(b => !(trait_ ++ declared).exists(_.getName.getText == b.getName.getText))
    val read = variables.filter(isRead).map(variable)
    val own = (declared ++ read).map(bounded(_, constraints))
    val self = f match {
      case h: HasSelfType if h.selfType.isSome => Some((h.selfType.unwrap, h.selfPosition))
      case _ => None
    }
    Some(new Signature(trait_ ++ own, read.map(_.getName.getText).toSet,
                       domainOf(plain.map(_._2), varargs.headOption.map(_._2), Nil),
                       plain.size == 1 && varargs.isEmpty, self,
                       variables.filterNot(isRead).map(new UnreadCondition(_)) ++
                         constraints.flatMap(conditions(_, trait_ ++ own)),
                       toOption(f.getReturnType)))
  }

  /**
   * What the declaration takes of which a call holds this arrow type (Overloading), as
   * STypesUtil.makeArrowFromFunctional makes it. The arrow holds a constraint on a trait's
   * parameter twice, as a bound, by which the call infers, and in its where clause.
   */
  def of(arrow: ArrowType): Signature = {
    val where = toOption(arrow.getInfo.getWhereClause)
    val constraints = where.toList.flatMap(w => toListFromImmutable(w.getConstraints))
    val unread = where.toList.flatMap(w => toListFromImmutable(w.getBindings)).filterNot(isRead)
    val all = toListFromImmutable(arrow.getInfo.getStaticParams)
    val (trait_, own) = all.map(p => boundsOf(p, constraints) match {
      case Nil => p
      case bs => relifted(param(p, p.getName, toListFromImmutable(p.getExtendsClause).dropRight(bs.size)))
    }).partition(_.isLifted)
    new Signature(trait_ ++ own, Set(), arrow.getDomain, false,
                  toOption(arrow.getMethodInfo).map(m => (m.getSelfType, m.getSelfPosition)),
                  unread.map(new UnreadCondition(_)) ++ constraints.flatMap(conditions(_, trait_ ++ own)),
                  Some(arrow.getRange))
  }

  /** The declaration's where clause. */
  def whereClauseOf(f: Functional): Option[WhereClause] = f match {
    case c: Constructor => toOption(c.where)
    case d: DeclaredFunction => toOption(d.ast.getHeader.getWhereClause)
    case d: DeclaredMethod => toOption(d.ast.getHeader.getWhereClause)
    case d: FunctionalMethod => toOption(d.ast.getHeader.getWhereClause)
    case d: Coercion => toOption(d.ast.getHeader.getWhereClause)
    case g: FieldGetterOrSetterMethod => toOption(g.fnDecl).flatMap(d => toOption(d.getHeader.getWhereClause))
    case _ => None
  }

  /**
   * The one type of a parameter list (domain). Its span is that of the types of a list without
   * varargs, by which an error shows it.
   */
  def domainOf(plain: List[Type], varargs: Option[Type], keywords: List[KeywordType]): Type =
    if (varargs.isDefined || !keywords.isEmpty)
      NF.makeTupleType(NF.typeSpan, false, toJavaList(plain), toJavaOption(varargs), toJavaList(keywords))
    else plain match {
      case Nil => Types.VOID
      case List(t) => t
      case _ => NF.makeTupleType(NU.spanTwo(NU.getSpan(plain.head), NU.getSpan(plain.last)), toJavaList(plain))
    }

  /**
   * A static parameter with the bounds that the constraints `T extends U` give it, beside those
   * of its header: a constraint bounds a declaration's own static parameter and its where
   * clause's variables, as a bound in the header does (P-151). One that it has is not added again.
   */
  def bounded(p: StaticParam, constraints: List[WhereConstraint]): StaticParam =
    boundsOf(p, constraints).filterNot(toListFromImmutable(p.getExtendsClause).contains(_)) match {
    case Nil => p
    case bs => param(p, p.getName, toListFromImmutable(p.getExtendsClause) ++ bs)
  }

  /** The static parameters in their order, each of the declaration's own with the bounds that the where clause gives it too. For Java. */
  def bounded(ps: JList[StaticParam], where: JavaOption[WhereClause]): JList[StaticParam] =
    if (where.isNone || where.unwrap.getConstraints.isEmpty) ps
    else {
      val constraints = toListFromImmutable(where.unwrap.getConstraints)
      toJavaList(toListFromImmutable(ps).map(p => if (p.isLifted) p else bounded(p, constraints)))
    }

  /** The same of the static parameters that f gives. For Java. */
  def boundedParameters(f: Functional): JList[StaticParam] = bounded(f.staticParameters, toJavaOption(whereClauseOf(f)))

  /** Whether the where clause's variable is one that is built: of a type, a nat or an int. */
  def isRead(b: WhereBinding): Boolean = b.getKind match {
    case _: KindType | _: KindNat | _: KindInt => true
    case _ => false
  }

  /**
   * The variables of a function's or a method's where clause for which a call has static
   * arguments, after those of the declaration's own static parameters: they are inferred at the
   * call, so that a constraint whose bound names one is met where some value of it meets every
   * constraint. There are none where nothing can fix one: the clause has no constraint
   * `T extends U`, and the type of no parameter names one.
   */
  def variablesAtCall(where: Option[WhereClause], params: JList[Param]): List[StaticParam] = where match {
    case Some(SWhereClause(_, bs, cs)) =>
      val variables = bs.filter(isRead).map(variable)
      lazy val named = toListFromImmutable(params).flatMap(typeOf).map(mentioned).foldLeft(Set[String]())(_ ++ _)
      if (cs.exists(_.isInstanceOf[WhereExtends]) || variables.exists(v => named(v.getName.getText))) variables else Nil
    case None => Nil
  }

  /** The same, for Java. */
  def variablesAtCall(header: FnHeader): JList[StaticParam] =
    toJavaList(variablesAtCall(toOption(header.getWhereClause), header.getParams))

  /** The where clause's variable as a static parameter. */
  def variable(b: WhereBinding): StaticParam = variable(b, NU.getSpan(b))
  def variable(b: WhereBinding, span: Span): StaticParam =
    NF.makeStaticParam(span, null, b.getName,
                       if (b.getKind.isInstanceOf[KindType]) b.getSupers
                       else _root_.java.util.Collections.emptyList[BaseType],
                       _root_.java.util.Collections.emptyList[BaseType], none[Type], false, b.getKind)

  /**
   * What is left of the where clause of a declaration with these static parameters, for its
   * arrow type: the constraints and the variables that its condition holds.
   */
  def leftOf(where: Option[WhereClause], params: List[StaticParam]): Option[WhereClause] = where match {
    case Some(SWhereClause(i, bs, cs)) =>
      val (unread, left) = (bs.filterNot(isRead), cs.filter(c => !conditions(c, params).isEmpty))
      if (unread.isEmpty && left.isEmpty) None else Some(SWhereClause(i, unread, left))
    case None => None
  }

  /** The conditions that a constraint leaves: none for a bound, and for an alias, which TypeAliasExpander expands. */
  private def conditions(c: WhereConstraint, params: List[StaticParam]): List[Condition] = c match {
    case SWhereExtends(_, n, supers) => params.filter(_.getName.getText == n.getText) match {
      case Nil => List(new UnreadCondition(c))
      case ps if ps.exists(!_.isLifted) => Nil
      case _ => supers.map(new ExtendsCondition(NF.makeVarType(NU.getSpan(n), n), _))
    }
    case _: WhereTypeAlias => Nil
    case _ if SizeConditions.isCondition(c) => List(new SizeCondition(c))
    case _ => List(new UnreadCondition(c))
  }

  /**
   * The arrow at a receiver that has the declaration: without the bounds that its condition asks
   * of its trait's static parameters, which the receiver's static arguments meet.
   */
  def atReceiver(arrow: ArrowType): ArrowType =
    if (arrow.getInfo.getWhereClause.isNone) arrow
    else {
      val s = of(arrow)
      if (s.ofTrait.forall(s.asked(_).isEmpty)) arrow
      else {
        val SArrowType(STypeInfo(span, paren, _, where), dom, range, effect, io, method) = arrow
        SArrowType(STypeInfo(span, paren, s.staticParams, where), dom, range, effect, io, method)
      }
    }

  private def boundsOf(p: StaticParam, constraints: List[WhereConstraint]): List[BaseType] = constraints.collect {
    case SWhereExtends(_, n, supers) if n.getText == p.getName.getText => supers }.flatten

  private def typeOf(p: Param): Option[Type] = toOption(p.getIdType) match {
    case Some(t: Type) => Some(t)
    case _ => toOption(p.getVarargsType)
  }

  private def param(p: StaticParam, name: IdOrOp, bounds: List[BaseType]): StaticParam =
    new StaticParam(p.getInfo, p.getVariance, name, toJavaList(bounds), p.getDominatesClause, p.getDimParam,
                    p.isAbsorbsParam, p.getKind, p.isLifted)

  private def relifted(p: StaticParam): StaticParam =
    new StaticParam(p.getInfo, p.getVariance, p.getName, p.getExtendsClause, p.getDominatesClause, p.getDimParam,
                    p.isAbsorbsParam, p.getKind, true)

  /** Whether some tuple of n values, () for none, can be of the type. A type parameter's bound may still refuse it. */
  private def canHoldTuple(t: Type, n: Int): Boolean = canHoldTuple(t, Some(n))

  /** Whether some value of the type can be a tuple, or (). */
  def canHoldTuple(t: Type): Boolean = canHoldTuple(t, None)

  private def canHoldTuple(t: Type, n: Option[Int]): Boolean = t match {
    case STupleType(_, es, varargs, _) => n.forall(k => if (varargs.isDefined) k >= es.size else k == es.size)
    case SIntersectionType(_, es) => es.forall(canHoldTuple(_, n))
    case SUnionType(_, es) => es.exists(canHoldTuple(_, n))
    // the library's Index holds the tuples of indices (P-156)
    case STraitType(_, name, _, _) => n.forall(_ > 0) && name.getText == WellKnownNames.indexTypeName
    case _: AnyType | _: TypeVariable | _: UnknownType => true
    case _ => false
  }

  /** The names of the static parameters that the type mentions. */
  def mentioned(t: Type): Set[String] = mentioned(List(t))

  /** The names of the static parameters that the nodes mention, as static arguments. */
  def mentioned(nodes: List[Node]): Set[String] = {
    val names = scala.collection.mutable.Set[String]()
    object collect extends Walker {
      override def walk(x: Any): Any = x match {
        case t: VarType => names += t.getName.getText; t
        case r: IntRef => names += r.getName.getText; r
        case r: BoolRef => names += r.getName.getText; r
        case r: DimRef => names += r.getName.getText; r
        case r: UnitRef => names += r.getName.getText; r
        case o: OpArg => names += o.getId.getText; o
        case _ => super.walk(x)
      }
    }
    nodes.foreach(collect(_))
    names.toSet
  }

  /**
   * A fresh name for each of the static parameters whose name is taken, beside that name: the
   * name with "$1", or with the next number that neither another parameter nor taken has.
   */
  def freshNames(params: List[StaticParam], taken: IdOrOp => Boolean): List[(IdOrOp, IdOrOp)] = {
    val used = params.map(_.getName.getText).toSet
    params.map(_.getName).filter(taken).map(n =>
      (n, Iterator.from(1).map(i => n.getText + "$" + i).map(m => n match {
        case o: NamedOp => NF.makeOp(o, m)
        case _ => NF.makeId(NU.getSpan(n), m)
      }).find(m => !used(m.getText) && !taken(m)).get))
  }

  /** The static parameters under their fresh names, also in each other's bounds. */
  def renamed(params: List[StaticParam], fresh: List[(IdOrOp, IdOrOp)]): List[StaticParam] =
    if (fresh.isEmpty) params
    else params.map(p => {
      val bounds = toListFromImmutable(p.getExtendsClause).map(b => alphaRename(fresh, b).asInstanceOf[BaseType])
      fresh.find(_._1 == p.getName) match {
        case Some((_, f)) => param(p, f, bounds)
        case None => if (bounds.isEmpty) p else param(p, p.getName, bounds)
      }
    })
}
