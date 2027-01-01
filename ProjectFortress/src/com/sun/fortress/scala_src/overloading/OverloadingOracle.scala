/*******************************************************************************
    Copyright 2009,2010, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

 ******************************************************************************/

package com.sun.fortress.scala_src.overloading

import _root_.java.util.{List => JavaList}
import com.sun.fortress.compiler.GlobalEnvironment
import com.sun.fortress.compiler.index._
import com.sun.fortress.compiler.typechecker.StaticTypeReplacer
import com.sun.fortress.compiler.Types.ANY
import com.sun.fortress.compiler.Types.BOTTOM
import com.sun.fortress.compiler.Types.OBJECT
import com.sun.fortress.exceptions.InterpreterBug.bug
import com.sun.fortress.nodes._
import com.sun.fortress.nodes_util.NodeFactory._
import com.sun.fortress.nodes_util.{NodeUtil => NU}
import com.sun.fortress.scala_src.nodes._
import com.sun.fortress.scala_src.typechecker.staticenv.KindEnv
import com.sun.fortress.scala_src.typechecker.Formula._
import com.sun.fortress.scala_src.typechecker.TraitTable
import com.sun.fortress.scala_src.typechecker.CFormula
import com.sun.fortress.scala_src.types.TypeAnalyzer
import com.sun.fortress.scala_src.types.TypeSchemaAnalyzer
import com.sun.fortress.scala_src.useful.ErrorLog
import com.sun.fortress.scala_src.useful.Lists._
import com.sun.fortress.scala_src.useful.Maps._
import com.sun.fortress.scala_src.useful.Options._
import com.sun.fortress.scala_src.useful.Sets._
import com.sun.fortress.scala_src.useful.SNodeUtil._
import com.sun.fortress.scala_src.useful.STypesUtil._
import com.sun.fortress.useful.NI

class OverloadingOracle(implicit ta: TypeAnalyzer) extends PartialOrdering[Functional] {
  
  val sa = new TypeSchemaAnalyzer()
  
  def extend(params: List[StaticParam], where: Option[WhereClause]) = new OverloadingOracle()(ta.extend(params, where))
  
  override def tryCompare(x: Functional, y: Functional): Option[Int] = {
    val xLEy = lteq(x,y)
    val yLEx = lteq(y,x)
    if (xLEy) Some(if (yLEx) 0 else -1)
    else if (yLEx) Some(1) else None
  }
  
  // Checks when f is more specific than g
  def lteq(f: Functional, g: Functional): Boolean = {
    (f, g) match {
      case (fm: FunctionalMethod, gm: FunctionalMethod) if fm.selfPosition == gm.selfPosition =>
        val fa = makeSpecialArrowFromFunctionalMethod(fm).get
        val ga = makeSpecialArrowFromFunctionalMethod(gm).get
        lteq(fa, ga)
      case (_,_) =>
        val fa = makeArrowFromFunctional(f, true).get
        val ga = makeArrowFromFunctional(g, true).get
        lteq(fa, ga)
    }
  }

  def lteq(fa: ArrowType, ga: ArrowType): Boolean = {
    val fd = sa.makeDomainWithSelfFromArrow(fa)
    val gd = sa.makeDomainWithSelfFromArrow(ga)
    sa.subtypeED(fd, gd)
  }

  /**
   * Whether a dispatch among f and g tries f before g, each as it takes the values one by one: f
   * is the more specific at some number of values that both take, or, where neither is at any, the
   * two take the same values at one and f takes fewer numbers of values, as a declaration beside
   * the expansion of one with a varargs parameter (overloading.tex, sections "Applicability for
   * Functionals with Varargs and Keyword Parameters" and "Overloading Resolution"). Where the two
   * have no order so at any number of values, f is before g too if it is the more specific there
   * as it takes them as one tuple: its turn for that one comes after its first. The other way
   * round is no order of the two, since g's turn for one tuple is after f's first wherever g
   * stands (beforeTogether), and among three it could close a circle.
   */
  def before(f: Functional, g: Functional): Boolean = {
    val fa = makeArrowFromFunctional(f, true).get
    val ga = makeArrowFromFunctional(g, true).get
    if (Signature.of(fa).varargs.isEmpty && Signature.of(ga).varargs.isEmpty) lteq(f, g) else before(fa, ga)
  }

  def before(fa: ArrowType, ga: ArrowType): Boolean = {
    val (f, g) = (Signature.of(fa), Signature.of(ga))
    if (f.varargs.isEmpty && g.varargs.isEmpty) lteq(fa, ga)
    else {
      val answers = numbers(f, g).flatMap { n =>
        val pairs = for (x <- at(fa, f, n, false).iterator; y <- at(ga, g, n, false).iterator) yield (lteq(x, y), lteq(y, x))
        pairs.find(a => a._1 || a._2)
      }
      if (answers.isEmpty) f.takesTogether && moreSpecific(fa, f, true, ga, g, false)
      else if (answers.exists(a => a._1 != a._2)) answers.contains((true, false))
      else answers.contains((true, true)) &&
        (f.varargs.isEmpty || g.varargs.isDefined && f.plain.size > g.plain.size)
    }
  }

  /* The numbers of values at which two declarations, one with a varargs parameter, can differ in their order. */
  private def numbers(f: Signature, g: Signature): List[Int] =
    (0 to List(f, g).flatMap(s => s.plain.size :: Signature.expansionToOne(s.domain).map(Signature.valuesOf(_)).toList).max + 1).toList

  /* The declaration's arrows for n values at its turn in a dispatch: one with a varargs parameter has a turn of its own for all of them as one tuple. */
  private def at(a: ArrowType, s: Signature, n: Int, together: Boolean): List[ArrowType] =
    s.readings(n).filter(r => s.varargs.isEmpty || r.whole == together).
      map(r => makeArrowType(NU.getSpan(a), false, r.domain, a.getRange, a.getEffect,
                             a.getInfo.getStaticParams, a.getInfo.getWhereClause, a.getMethodInfo))

  /* Whether f is the more specific at some number of values, each at one of its turns. */
  private def moreSpecific(fa: ArrowType, f: Signature, fTogether: Boolean, ga: ArrowType, g: Signature, gTogether: Boolean): Boolean =
    numbers(f, g).exists(n => at(ga, g, n, gTogether).exists(y =>
      at(fa, f, n, fTogether).exists(x => lteq(x, y) && !lteq(y, x))))

  /**
   * Whether a dispatch tries f before g as g takes all the values as one tuple
   * (Signature.takesTogether): f is the more specific there at some number of values, as it takes
   * them one by one, or, where together holds, all as one tuple too. So g can come both before f
   * and after it: (x: Any, ys: ZZ32...) before (a: Any, b: Any) at a string and a ZZ32, and after
   * it at two strings.
   */
  def beforeTogether(f: Functional, together: Boolean, g: Functional): Boolean =
    beforeTogether(makeArrowFromFunctional(f, true).get, together, makeArrowFromFunctional(g, true).get)

  private def beforeTogether(fa: ArrowType, together: Boolean, ga: ArrowType): Boolean = {
    val (f, g) = (Signature.of(fa), Signature.of(ga))
    g.takesTogether && moreSpecific(fa, f, together, ga, g, true)
  }

  /** Whether a call that g takes can run f in its place: f comes before g in some way in which g takes values. */
  def replaces(fa: ArrowType, ga: ArrowType): Boolean = before(fa, ga) || beforeTogether(fa, false, ga)

  /** The same of two methods, by the types that declare them and by what each takes beside its receiver, a type schema. */
  def replaces(fSelf: Type, fd: Type, gSelf: Type, gd: Type): Boolean = {
    def arrow(self: Type, d: Type) =
      makeArrowType(NU.getSpan(d), false, clearStaticParams(d), ANY, makeEffect(NU.getSpan(d)),
                    toJavaList(getStaticParams(d)), none[WhereClause], some(SMethodInfo(self, -1)))
    replaces(arrow(fSelf, fd), arrow(gSelf, gd))
  }

  // An answer below a domain without static parameters needs no inference, so it is asked first.
  def equiv(fa: ArrowType, ga: ArrowType): Boolean =
    if (getStaticParams(ga).isEmpty) lteq(fa, ga) && lteq(ga, fa) else lteq(ga, fa) && lteq(fa, ga)

  // Checks the return type rule
  def satisfiesReturnTypeRule(f: Functional, g: Functional): Boolean = {
    val fa = makeArrowFromFunctional(f, true).get
    val ga = makeArrowFromFunctional(g, true).get
    satisfiesReturnTypeRule(fa, ga)
  }

  def satisfiesReturnTypeRule(x: ArrowType, y: ArrowType): Boolean =
    // The rule asks something of y's return type only where x's domain is below an instance of
    // y's: without static parameters, where x is the more specific, which lteq answers from its memo.
    if (getStaticParams(x).isEmpty && getStaticParams(y).isEmpty && !lteq(x, y)) true
    else ta.answered("returnTypeRule", x, y)(returnTypeRuleHolds(x, y))

  private def returnTypeRuleHolds(x: ArrowType, y: ArrowType): Boolean =
    (alphaRenameTypeSchema(x, ta.extend(toList(x.getInfo.getStaticParams), None).env),
     alphaRenameTypeSchema(y, ta.extend(toList(y.getInfo.getStaticParams), None).env)) match {
      case (fa@SArrowType(STypeInfo(s1, p1, sp1, w1), d1, r1, e1, i1, m1), 
	    ga@SArrowType(STypeInfo(s2, p2, sp2, w2), d2, r2, e2, i2, m2)) =>
	val fd = sa.makeDomainWithSelfFromArrow(fa)
	val gd = sa.makeDomainWithSelfFromArrow(ga)
	sa.subEDsolution(fd, gd) match {
	  case Some((newgd, newargs)) =>
	    // A static parameter of g is replaced by its solution only where the
	    // domains force it to equal that solution; every other one, a size the
	    // domains leave unsolved among them, stays g's own static parameter,
	    // its bound read with the forced parameters' solutions, bound in the
	    // special arrow beside f's, so that the rule is checked for every
	    // instance of g and not for one solution.
	    val escaped = sp2.zip(newargs).collect {
	      case (p, SIntArg(_, _, v: _InferenceVarInt))
	        if p.getKind.isInstanceOf[KindNat] || p.getKind.isInstanceOf[KindInt] => (v, p)
	    }
	    val bindEscaped: Type => Type =
	      if (escaped.isEmpty) (t: Type) => t
	      else insertNats(nSubstitution(Map(escaped.map { case (v, p) =>
	             (v, staticParamToArg(p).asInstanceOf[IntArg].getIntVal) }: _*)))
	    val forced = sp2.zip(newargs).zip(forcedArgs(fd, gd, newargs))
	    val str = new StaticTypeReplacer(forced.collect { case ((p, _), true) => p },
	                                      forced.collect { case ((_, a), true) => a })
	    val unforced = forced.collect { case ((p, _), false) => str.replaceStaticParam(p) }
	    val (gd2, gr2) = (bindEscaped(str.replaceIn(d2)), bindEscaped(str.replaceIn(r2)))
	    val (kept, opened) = openedTuples(d1, gd2, gr2, sp1, unforced)
	    val nsp1 = sp1 ++ kept
	    // Build the special arrow that we use when checking the return type rule
	    val nta = ta.extend(nsp1, None)
	    val ntsa = new TypeSchemaAnalyzer()(nta)
	    // Only the instances of g whose domain meets f's in a type other than
	    // Bottom count.  Below an object type there is only the object, so where a
	    // kept type parameter of g is a whole parameter type and f's parameter
	    // type there is an object type, the two meet only at the instances where
	    // the parameter holds the object: there the parameter is read as its union
	    // with the object type, which ranges over just those instances.
	    val meeting = meetingInstances(d1, opened(gd2), kept)
	    val newr2 = meeting(opened(gr2))
	    val ra = ntsa.normalizeUA(SArrowType(STypeInfo(s1, p1, nsp1, None), nta.meet(d1,meeting(opened(gd2))), newr2, nta.mergeEffect(e1,e2), i1 && i2, None))
	    // Now test against that special arrow
	    val result = sa.subtypeUA(fa, ra)
	    if (!result) {
// 	      println("fa = " + typeToString(fa))
// 	      println("ga = " + typeToString(ga))
// 	      println("ra = " + typeToString(ra))
// 	      println("result = " + result + "\n")
	    }
	    result
	  case None => true
	}
    }

  // The parameter types of the two domains d1 and d2 side by side; where only one of them is
  // a tuple type, as the types of one parameter each.
  private def positions(d1: Type, d2: Type): List[(Type, Type)] = (d1, d2) match {
    case (STupleType(_, fs, None, Nil), STupleType(_, gs, None, Nil)) => if (fs.size == gs.size) fs.zip(gs) else Nil
    case (STupleType(_, _, Some(_), _), _) | (_, STupleType(_, _, Some(_), _)) => Nil
    case _ => List((d1, d2))
  }

  // For the Return Type Rule: a type parameter U of g that is one whole parameter type of g's
  // domain d2, where f's domain d1 has a tuple type.  At arguments of types X and Y the least
  // of g's instances is that at U = (X, Y), and where g's return type r2 has U only covariantly,
  // a type below r2 there is below it at every other one.  So U is read as the tuple of fresh
  // type parameters, one below each element of f's tuple type: U in r[\U\](x: U): U beside
  // r[\A, B\](a: A, b: B): (A, B).  The answer is g's type parameters so read, those named
  // like one of others apart, and the reading of a type.
  private def openedTuples(d1: Type, d2: Type, r2: Type, others: List[StaticParam],
                           params: List[StaticParam]): (List[StaticParam], Type => Type) = {
    def covariantly(name: String)(t: Type): Boolean = t match {
      case _: VarType => true
      case STupleType(_, es, None, Nil) => es.forall(covariantly(name))
      case SArrowType(_, d, r, _, _, _) => !Signature.mentioned(d)(name) && covariantly(name)(r)
      case _ => !Signature.mentioned(t)(name)
    }
    val taken = (others ++ params).map(_.getName.getText).toSet
    val opened = params.filter(_.getKind.isInstanceOf[KindType]).flatMap { p =>
      val name = p.getName.getText
      positions(d1, d2).filter(x => Signature.mentioned(x._2)(name)) match {
        case List((STupleType(_, es, None, Nil), _: VarType))
            if es.size > 1 && es.forall(_.isInstanceOf[BaseType]) && covariantly(name)(r2) =>
          val names = Iterator.from(1).map(name + "$" + _).filterNot(taken).take(es.size).toList
          Some((p, names.zip(es).map { case (n, e) =>
            makeTypeParam(NU.getSpan(p), makeId(NU.getSpan(p), n), toJavaList(List(e.asInstanceOf[BaseType])), none[Type], false) }))
        case _ => None
      }
    }
    if (opened.isEmpty) return (params, (t: Type) => t)
    val str = new StaticTypeReplacer(opened.map(_._1), opened.map { case (p, us) =>
      makeTypeArg(NU.getSpan(p), makeTupleType(NU.getSpan(p), toJavaList(us.map(u => makeVarType(NU.getSpan(p), u.getName.asInstanceOf[Id]): Type))), p.isLifted): StaticArg })
    (params.filterNot(p => opened.exists(_._1 eq p)).map(str.replaceStaticParam(_)) ++ opened.flatMap(_._2),
     (t: Type) => str.replaceIn(t))
  }

  // For the Return Type Rule: the reading of g's kept type parameters at the instances
  // whose domain can meet f's domain d1.  A kept type parameter that is a whole parameter
  // type of g's domain d2, where d1 has an object type at that position, is replaced by
  // its union with that object type; every other type is left as it is.  A tuple type of
  // object types has one value too.
  private def meetingInstances(d1: Type, d2: Type, kept: List[StaticParam]): Type => Type = {
    def isObject(t: Type): Boolean = t match {
      case tt: TraitType => toOption(ta.traits.typeCons(tt.getName)).exists(_.isInstanceOf[ObjectTraitIndex])
      case STraitSelfType(_, named, _) => isObject(named)
      case STupleType(_, es, None, Nil) => es.forall(isObject)
      case _ => false
    }
    val typeParams = kept.filter(_.getKind.isInstanceOf[KindType])
    if (typeParams.isEmpty) return (t: Type) => t
    def leaves(p: (Type, Type)): List[(Type, Type)] = p match {
      case (_: TupleType, _: TupleType) => positions(p._1, p._2).flatMap(leaves)
      case _ => List(p)
    }
    val held: List[(StaticParam, List[Type])] = typeParams.flatMap { p =>
      val os = leaves((d1, d2)).collect { case (o, SVarType(_, id, _)) if id.getText == p.getName.asInstanceOf[Id].getText && isObject(o) => o }.distinct
      if (os.isEmpty) None else Some((p, os))
    }
    if (held.isEmpty) return (t: Type) => t
    val str = new StaticTypeReplacer(held.map(_._1),
                held.map { case (p, os) =>
                  val ts: List[Type] = makeVarType(NU.getSpan(p), p.getName.asInstanceOf[Id]) :: os
                  makeTypeArg(NU.getSpan(p), makeUnionType(NU.getSpan(p), false, toJavaList(ts)), p.isLifted): StaticArg })
    (t: Type) => str.replaceIn(t)
  }

  // Which static parameters of the domain gd the relation fd <: gd forces equal to
  // their solutions in newargs: the constraint of that relation, with the bounds,
  // implies each such parameter's inference variable equal to its solution.  A size
  // left unsolved is not forced.
  private def forcedArgs(fd: Type, gd: Type, newargs: List[StaticArg]): List[Boolean] = {
    val ta1 = if (getStaticParams(fd).isEmpty) ta else ta.extend(getStaticParams(fd), getWhere(fd))
    val fd1 = if (getStaticParams(fd).isEmpty) fd else clearStaticParams(fd)
    val nta = ta1.extend(getStaticParams(gd), getWhere(gd))
    val sparams = getStaticParams(gd)
    val sargs = sparams.zip(newargs).map { case (p, a) => if (p.getKind.isInstanceOf[KindBool]) a else makeInferenceArg(p) }
    val infTyp = staticInstantiation(sargs, gd, true, true)(ta1).getOrElse(return sparams.map(_ => true))
    val c0 = nta.subtype(fd1, infTyp)
    val ubs: List[CFormula] = sparams.zip(sargs).flatMap { case (p, a) => (a, staticParamBoundType(p)) match {
      case (STypeArg(_, _, iv: _InferenceVarType), Some(b)) =>
        staticInstantiation(sargs, insertStaticParams(b, sparams), true, true)(ta1).map(bb => upperBound(iv, bb))
      case _ => None } }
    val c = and(c0, and(ubs)(ta1))(ta1)
    sargs.zip(newargs).map {
      case (STypeArg(_, _, iv: _InferenceVarType), STypeArg(_, _, sol)) =>
        implies(c, and(upperBound(iv, sol), lowerBound(iv, sol))(ta1))(ta1)
      case (_, SIntArg(_, _, v: _InferenceVarInt)) => false
      case _ => true
    }
  }

  // The positional rule: when x is more specific than y and the two declare as many
  // static parameters of their own, those are of the same kinds, position by position,
  // and x's return type is a subtype of y's when y's own static parameters are read as
  // x's, position by position, as a call that writes its static arguments hands them to
  // whichever declaration of that many parameters dispatch reaches.  The static parameters
  // of the type that declares y are read as they are at x's domain, for no call writes them.
  // Declarations with different numbers of static parameters are not handed each other's.
  // The caller checks that x is more specific than y.
  def satisfiesPositionalRule(x: ArrowType, y: ArrowType): Boolean = {
    def own(a: ArrowType) = toList(a.getInfo.getStaticParams).filter(!_.isLifted)
    val (xo, yo) = (own(x), own(y))
    if (xo.isEmpty || xo.size != yo.size) return true
    if (xo.zip(yo).exists { case (p, q) => p.getKind.getClass != q.getKind.getClass }) return false
    (alphaRenameTypeSchema(x, ta.extend(toList(x.getInfo.getStaticParams), None).env),
     alphaRenameTypeSchema(y, ta.extend(toList(y.getInfo.getStaticParams), None).env)) match {
      case (fa@SArrowType(STypeInfo(_, _, sp1, _), _, r1, _, _, _),
            ga@SArrowType(STypeInfo(_, _, sp2, _), _, r2, _, _, _)) =>
        // The renaming keeps the static parameters' order, and not which of them are lifted.
        def split(a: ArrowType, renamed: List[StaticParam]) = {
          val (lifted, own) = toList(a.getInfo.getStaticParams).zip(renamed).partition(_._1.isLifted)
          (lifted.map(_._2), own.map(_._2))
        }
        val own1 = split(x, sp1)._2
        val (lifted2, own2) = split(y, sp2)
        val atDomain: List[(StaticParam, StaticArg)] =
          if (lifted2.isEmpty) Nil
          else sa.subEDsolution(sa.makeDomainWithSelfFromArrow(fa), sa.makeDomainWithSelfFromArrow(ga)) match {
            case Some((_, args)) => sp2.zip(args).filter { case (p, a) => lifted2.contains(p) && !isUnsolved(a) }
            case None => Nil
          }
        val nta = ta.extend(sp1 ++ lifted2.filterNot(p => atDomain.exists(_._1 eq p)), None)
        val str = new StaticTypeReplacer(own2 ++ atDomain.map(_._1),
                                         own1.map(p => staticParamToArg(p)) ++ atDomain.map(_._2))
        isTrue(nta.subtype(r1, str.replaceIn(r2)))(nta)
    }
  }

  // A size that the relation of two domains leaves unsolved.
  private def isUnsolved(a: StaticArg): Boolean = a match {
    case SIntArg(_, _, _: _InferenceVarInt) => true
    case _ => false
  }

  // The Meet Rule's closed-trait case, for fa and ga without static parameters, whose
  // domains overlap and neither of which is below the other: the declarations hs, each
  // below both, together hold every value of the overlap.  The overlap is cut by the
  // comprises clauses of the closed traits in it, a trait read as the union of its
  // listed types; a part two of whose types exclude is empty; every other part must be
  // below the domain of one of hs.  What it cannot show is not covered: a part with no
  // closed trait left to cut, a cut that repeats a part on its own path, and a search
  // longer than coverageCuts cuts.  A local judgement of overload checking: its result
  // is never a subtyping fact.
  private val coverageCuts = 1000

  def coversOverlap(fa: ArrowType, ga: ArrowType, hs: List[ArrowType]): Boolean = {
    def ground(a: ArrowType) = getStaticParams(a).isEmpty
    if (hs.isEmpty || !ground(fa) || !ground(ga) || !hs.forall(ground)) return false
    def positions(d: Type): Option[List[Type]] = d match {
      case STupleType(_, es, None, Nil) => Some(es)
      case _: TupleType => None
      case t => Some(List(t))
    }
    type Part = List[List[Type]]
    def canon(cs: List[Type]): List[Type] = cs.distinct.sortBy(_.toString)
    def conj(cs: List[Type]): Type = makeMaybeIntersectionType(toJavaList(cs))
    def asType(p: Part): Type = p match {
      case List(cs) => conj(cs)
      case _ => makeTupleType(toJavaList(p.map(conj)))
    }
    def empty(p: Part) = p.exists(cs => cs.exists(a => cs.exists(b => !(a eq b) && ta.definitelyExcludes(a, b))))
    val hds = hs.map(sa.makeDomainWithSelfFromArrow)
    def covered(p: Part) = { val t = asType(p); hds.exists(h => ta.lteq(t, h)) }
    // A closed trait's listed types, its static arguments substituted; a functional
    // method's self type is read as its trait.
    def listed(t: Type): Option[List[Type]] = t match {
      case tt: TraitType => ta.typeCons(tt.getName) match {
        case ti: ProperTraitIndex if !ti.comprisesTypes.isEmpty && !NU.isComprisesEllipses(ti.ast) =>
          val cs = ta.comprisesClause(tt)
          if (cs.size != ti.comprisesTypes.size) None else Some(canon(cs.toList))
        case _ => None
      }
      case ts: TraitSelfType => listed(ts.getNamed)
      case _ => None
    }
    (positions(sa.makeDomainWithSelfFromArrow(fa)), positions(sa.makeDomainWithSelfFromArrow(ga))) match {
      case (Some(fs), Some(gs)) if fs.size == gs.size =>
        var cuts = 0
        var work: List[(Part, Set[Part])] = List((fs.zip(gs).map { case (a, b) => canon(List(a, b)) }, Set[Part]()))
        while (!work.isEmpty) {
          val (p, path) = work.head
          work = work.tail
          if (!empty(p) && !covered(p)) {
            val cut = p.indices.view.flatMap(i => p(i).view.flatMap(c => listed(c).map(ls => (i, c, ls)))).headOption
            cut match {
              case None => return false
              case Some((i, c, ls)) =>
                cuts += 1
                if (cuts > coverageCuts || path.contains(p)) return false
                work = ls.map(l => (p.updated(i, canon(p(i).filter(_ != c) :+ l)), path + p)) ++ work
            }
          }
        }
        true
      case _ => false
    }
  }

//   def satisfiesReturnTypeRule(x: ArrowType, y: ArrowType): Boolean =
//     (alphaRenameTypeSchema(x, ta.extend(toList(x.getInfo.getStaticParams), None).env),
//      alphaRenameTypeSchema(y, ta.extend(toList(y.getInfo.getStaticParams), None).env)) match {
//       case (fa@SArrowType(STypeInfo(s1, p1, sp1, w1), d1, r1, e1, i1, m1), 
// 	    ga@SArrowType(STypeInfo(s2, p2, sp2, w2), d2, r2, e2, i2, m2)) =>
// 	val fd = sa.makeDomainWithSelfFromArrow(fa)
// 	val gd = sa.makeDomainWithSelfFromArrow(ga)
// 	val solution = sa.subEDsolution(fd, gd)
// 	if (solution.isEmpty)
// 	  true
// 	else {
//           // Build the special arrow that we use when checking the return type rule
// 	  val spCombined = sp1 ++ sp2
// 	  val nta = ta.extend(spCombined, None)
// 	  val ntsa = new TypeSchemaAnalyzer()(nta)
// 	  val ra = ntsa.normalizeUA(SArrowType(STypeInfo(s1, p1, spCombined, None), nta.meet(d1,d2), r2, nta.mergeEffect(e1,e2), i1 && i2, None))
// 	  val result = sa.subtypeUA(fa, ra)
// 	  if (!result) {
// 	    println("fa = " + typeToString(fa))
// 	    println("ga = " + typeToString(ga))
// 	    println("ra = " + typeToString(ra))
// 	    println("result = " + result + "\n")
// 	  }
// 	  result
// 	}
//     }


// //   // The special arrow that we use when checking the return type rule
//   def returnUA(x: ArrowType, y: ArrowType) =
//     (alphaRenameTypeSchema(x, ta.extend(toList(x.getInfo.getStaticParams), None).env),
//      alphaRenameTypeSchema(y, ta.extend(toList(y.getInfo.getStaticParams), None).env)) match {
//       case (xa@SArrowType(STypeInfo(s1, p1, sp1, w1), d1, r1, e1, i1, m1), 
//             ya@SArrowType(STypeInfo(s2, p2, sp2, w2), d2, r2, e2, i2, m2)) =>
// //         println("returnUA: " + xa + "[" + sp1 + "] and " + ya + "[" + sp2 + "]")
// 	 val spCombined = sp1 ++ sp2
// 	 val nta = ta.extend(spCombined, None)
// 	 val ntsa = new TypeSchemaAnalyzer()(nta)
//          ntsa.normalizeUA(SArrowType(STypeInfo(s1, p1, spCombined, None), nta.meet(d1,d2), r2, nta.mergeEffect(e1,e2), i1 && i2, None))
//     }
  
//   def satisfiesReturnTypeRule(fa: ArrowType, ga: ArrowType): Boolean = {
//     if(!lteq(fa, ga))
//       true
//     else {
//       val ra = returnUA(fa, ga)
//       val result = sa.subtypeUA(fa, ra)
//       if (!result) {
// 	println("fa = " + typeToString(fa))
// 	println("ga = " + typeToString(ga))
// 	println("ra = " + typeToString(ra))
// 	println("result = " + result + "\n")
//       }
//       result
//     }
//   }


//   def satisfiesReturnTypeRule(fa: ArrowType, ga: ArrowType): Boolean = {
//     if(!lteq(fa, ga))
//       true
//     else {
//       val ra = sa.returnUA(fa, ga)
//       val result = sa.subtypeUA(fa, ra)
//       if (!result) {
// 	println("fa = " + typeToString(fa))
// 	println("ga = " + typeToString(ga))
// 	println("ra = " + typeToString(ra))
// 	println("result = " + result + "\n")
//       }
//       result
//     }
//   }
  
  // Checks when domain of f excludes domain of g
  def excludes(f: Functional, g: Functional): Boolean = {
    val fa = makeArrowFromFunctional(f, true).get
    val ga = makeArrowFromFunctional(g, true).get
    excludes(fa, ga)
  }

  def excludes(fa: ArrowType, ga: ArrowType): Boolean = {
    val fd = sa.makeDomainWithSelfFromArrow(fa)
    val gd = sa.makeDomainWithSelfFromArrow(ga)
    val md = sa.meetED(fd, gd)
    // or the meet, read with the static parameters' bounds, is empty
    sa.subtypeED(md, BOTTOM) || sa.emptyED(md) || sa.meetEmptyWithBounds(fd, gd)
  }
  
//   //Checks whether f is the meet of g and h
//   def isMeet(f: Functional, g: Functional, h: Functional): Boolean = {
//     val fa = makeArrowFromFunctional(f, true).get
//     val ga = makeArrowFromFunctional(g, true).get
//     val ha = makeArrowFromFunctional(h, true).get
//     isMeet(fa, ga, ha)
//   }
  
  //Checks whether f is the meet of g and h
  def isMeet(fa: ArrowType, ga: ArrowType, ha: ArrowType, isMethod: Boolean, debug:Boolean = false): Boolean = {
    val fd = sa.makeDomainFromArrow(fa, isMethod)
    val gd = sa.makeDomainFromArrow(ga, isMethod)
    val hd = sa.makeDomainFromArrow(ha, isMethod)
    val md = sa.meetED(gd, hd, debug)
//     println("isMeet: fd = " + typeToString(fd))
//     println("        gd = " + typeToString(gd))
//     println("        hd = " + typeToString(hd))
//     println("        md = " + typeToString(md))
    val result = sa.equivalentED(fd, md)
    if (debug) {
       println("isMeet: fd = " + typeToString(fd))
       println("        gd = " + typeToString(gd))
       println("        hd = " + typeToString(hd))
       println("        md = " + typeToString(md))
       println(result)
    }
//     println("    result = " + result)
    result
  }
  
  sealed trait COMPARISON_RESULT {}
  case object NO_RELATION extends COMPARISON_RESULT {}
  case object OVERLOADS extends COMPARISON_RESULT {}
  case object NARROWS extends COMPARISON_RESULT {}
  case object JUST_SHADOWS extends COMPARISON_RESULT {}
  
  def compare(f: Functional, g: Functional): COMPARISON_RESULT = (f, g) match {
    case (f: HasSelfType, g: HasSelfType) =>
      val (fPTSS, tFST, fSI) = paramTypeWithoutSelf(f)
      val fST = removeSelf(tFST)
      val (uGPTSS, uGST, gSI) = paramTypeWithoutSelf(g)
      if(fSI != gSI)
        return NO_RELATION
      val (fSPJ, gSPJ) = (f.staticParameters, g.staticParameters)
      val (fSPS, gSPS) = (toList(fSPJ), toList(gSPJ))
      val (fSA, gSA) = (staticParamsToArgs(fSPJ), staticParamsToArgs(gSPJ))
      val (fTA, gTA) = (ta.extend(gSPS, None), ta.extend(fSPS, None))
      if(!staticArgsMatchStaticParams(toList(fSA), gSPS)(fTA) || 
         !staticArgsMatchStaticParams(toList(gSA), fSPS)(gTA))
        return NO_RELATION
      val fSA_for_gSP = new StaticTypeReplacer(fSPJ, gSA)
      val (gPTSS, gST) = (fSA_for_gSP.replaceIn(uGPTSS), fSA_for_gSP.replaceIn(removeSelf(uGST)))
      val (fRT, gRT) = (f.getReturnType.unwrap, fSA_for_gSP.replaceIn(g.getReturnType.unwrap))
      val fST_strictlySub_gST = isTrue(fTA.subtype(fST, gST)) && !isTrue(fTA.subtype(gST,fST))
      val gDTSS_sub_fDTSS = isTrue(fTA.subtype(gPTSS, fPTSS))
      val fDTSS_sub_gDTSS = isTrue(fTA.subtype(fPTSS, gPTSS))
      val fRT_eq_gRT = isTrue(fTA.equivalent(fRT, gRT))
      (fST_strictlySub_gST, gDTSS_sub_fDTSS, fDTSS_sub_gDTSS, fRT_eq_gRT) match {
        case (false, _, _, _) => NO_RELATION
        case (true, true, false, _) => JUST_SHADOWS
        case (true, true, true, false) => NARROWS
        case (true, true, true, true) => OVERLOADS
      }
    case _ =>
      bug("Should only be used on methods and functional methods.")
  }
  
  def narrows(f: Functional, g: Functional) = compare(f, g) match {
    case NARROWS => true
    case _ => false
  }
  
  def shadows(f: Functional, g: Functional) = compare(f, g) match {
    case NO_RELATION => false
    case _ => true
  }
  
  def overloads(f: Functional, g: Functional) = compare(f, g) match {
    case OVERLOADS => true
    case _ => false
  }
  
  private def removeSelf(x: SelfType) = x match {
    case STraitSelfType(_, tt, _) => tt
    case _ => x
  }
  
  /* TODO: REMOVE THE FOLLOWING FUNCTIONS
   * They are currently being used by the code generator in a very undisciplined way
   */
  
  
  def getNoSelfDomainType(f: Functional): Type = {
    // might be better calling Signature.domainWithoutSelf
    val fa = makeArrowFromFunctional(f, true, true, None).get
    val fd = sa.makeDomainFromArrow(fa)
    fd
  }
  
  def getRangeType(f: Functional): Type = {
    val fa = makeArrowFromFunctional(f, true).get
    val fd = sa.makeRangeFromArrow(fa)
    // Watch out, do we need to strip self type?
    fd
  }
  
  // Convenience function when domains have been extracted from arrows
  // already.
  def lteq(fd: Type, gd: Type) = {
      sa.subtypeED(fd, gd)
  }
  
}

/**
 * The oracle by which the code generator compares the declarations of a name that a trait
 * or object holds, its own and those that it inherits. Each carries the type's static
 * parameters at their header's bounds. Inside the type, where its class dispatches among
 * them, its clauses add bounds (STypesUtil.analyzerInside), and it is read at these.
 */
class MemberOracle(implicit ta: TypeAnalyzer) extends OverloadingOracle()(ta) {
  override val sa: TypeSchemaAnalyzer = new TypeSchemaAnalyzer()(ta) {
    override def subtypeED(x: Type, y: Type): Boolean = super.subtypeED(atBoundsInScope(x)(ta), atBoundsInScope(y)(ta))
  }
}
