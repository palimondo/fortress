/*******************************************************************************
    Copyright 2010 Sun Microsystems, Inc.,
    4150 Network Circle, Santa Clara, California 95054, U.S.A.
    All rights reserved.

    U.S. Government Rights - Commercial software.
    Government users are subject to the Sun Microsystems, Inc. standard
    license agreement and applicable provisions of the FAR and its supplements.

    Use is subject to license terms.

    This distribution may include materials developed by third parties.

    Sun, Sun Microsystems, the Sun logo and Java are trademarks or registered
    trademarks of Sun Microsystems, Inc. in the U.S. and other countries.
 ******************************************************************************/

package com.sun.fortress.scala_src.typechecker

import com.sun.fortress.nodes._

import com.sun.fortress.nodes_util.NodeFactory
import com.sun.fortress.nodes_util.NodeUtil
import com.sun.fortress.scala_src.nodes._
import com.sun.fortress.compiler.Types.ANY
import com.sun.fortress.compiler.Types.BOTTOM
import com.sun.fortress.compiler.Types.OBJECT
import com.sun.fortress.exceptions.InterpreterBug.bug
import com.sun.fortress.scala_src.types.TypeAnalyzer
import com.sun.fortress.scala_src.types.{TypeAnalyzerUtil => TAU}
import com.sun.fortress.scala_src.useful.PartialOrder
import com.sun.fortress.scala_src.useful.{STypesUtil => TU}

/* CFormulas express inequalities and negations of inequalities involving 
 * inference variables (so far we have type and arg variables)
 */
sealed trait CFormula{}
/* EFormulas express equalities involving inference variables
 */
sealed trait EFormula{}

// The vacuously true formula
case object True extends CFormula with EFormula {
  override def toString = "True"
}

// A contradiction
case object False extends CFormula with EFormula {
  override def toString = "False"
}

// A conjunction of primitive type, operator and size constraints (one for each inference variables).
case class And(ts: Map[_InferenceVarType, TPrimitive], os: Map[_InferenceVarOp, OPrimitive],
               ns: Map[_InferenceVarInt, NPrimitive] = Map[_InferenceVarInt, NPrimitive]()) extends CFormula {}

/* A primitive type constraint.
 * So far we have: lower bound, not lower bound, upper bound, not upper bound, excludes, does not exclude
 */
case class TPrimitive(pl: Set[Type], nl: Set[Type], pu: Set[Type], nu: Set[Type], pe: Set[Type], ne: Set[Type]){}

/* A primitive op constraint
 * So far we have equals and not equals
 */
case class OPrimitive(pe: Set[Op], ne: Set[Op])

/* A primitive size constraint, for nat and int static arguments
 * Equals and not equals, as for ops: there is no arithmetic on sizes
 */
case class NPrimitive(pe: Set[IntExpr], ne: Set[IntExpr])

// A disjunction of conjunctions
case class Or(conjuncts: Set[And]) extends CFormula {}

// A conjunction of equality constraints (represented as cliques)
case class Conjuncts(eq: Set[Set[Type]], ops: Set[Set[Op]],
                     nats: Set[Set[IntExpr]] = Set[Set[IntExpr]]()) extends EFormula {}

// A disjunction of conjunctions
case class Disjuncts(es: Set[Conjuncts]) extends EFormula {}

object Formula{

  private val tUnit = TPrimitive(Set(), Set(), Set(), Set(), Set(), Set())
  private val oUnit = OPrimitive(Set(),Set())
  private val nUnit = NPrimitive(Set(),Set())
  val oEmptySub = oSubstitution(Map()) 
  val tEmptySub = tSubstitution(Map())
  val nEmptySub = nSubstitution(Map())
  private def oEq(a: Op, b: Op) = a==b
  
  def tSubstitution(tmap: Map[_InferenceVarType, Type]): Type => Type = TU.liftSubstitution(tmap)
  def oSubstitution(omap: Map[_InferenceVarOp, Op]): Op => Op = TU.liftSubstitution(omap)
  def nSubstitution(nmap: Map[_InferenceVarInt, IntExpr]): IntExpr => IntExpr = TU.liftSubstitution(nmap)
  def insertOps(omap: Op => Op): Type => Type = TU.liftSubstitution[Op, Op, Type]{case x:Op => omap(x)}
  def insertNats(nmap: IntExpr => IntExpr): Type => Type =
    TU.liftSubstitution[IntExpr, _InferenceVarInt, Type]{case x:_InferenceVarInt => nmap(x)}

  /* A size with each operation whose operands are numerals computed: 2 3 is
   * 6, s0 s1 stays s0 s1.  The run time computes the same operations
   * (Naming.sizeOp); an operation it does not compute is kept as written.
   */
  def foldSize(e: IntExpr): IntExpr = e match {
    case b@SIntBinaryOp(info, paren, l, r, op) =>
      (foldSize(l), foldSize(r)) match {
        case (x: IntBase, y: IntBase) =>
          val v = com.sun.fortress.runtimeSystem.Naming.sizeOp(op.getText, x.getIntVal.getIntVal, y.getIntVal.getIntVal)
          if (v == null) SIntBinaryOp(info, paren, x, y, op)
          else NodeFactory.makeIntBase(NodeUtil.getSpan(b), paren,
                 com.sun.fortress.nodes_util.ExprFactory.makeIntLiteralExpr(NodeUtil.getSpan(b), v))
        case (x, y) => SIntBinaryOp(info, paren, x, y, op)
      }
    case _ => e
  }

  /* Two sizes are equal when their written forms are, once numerals are
   * folded: the same inference variable, the same static parameter, the same
   * number, or the same operation on equal sizes; s0 s1 is not s1 s0.  The
   * generated equals compares source positions, so it is not used.
   */
  def nEq(a: IntExpr, b: IntExpr): Boolean = sameSize(foldSize(a), foldSize(b))

  private def sameSize(a: IntExpr, b: IntExpr): Boolean = (a, b) match {
    case (x: _InferenceVarInt, y: _InferenceVarInt) => x.getId eq y.getId
    case (x: IntRef, y: IntRef) => x.getName.getText == y.getName.getText
    case (x: IntBase, y: IntBase) => x.getIntVal.getIntVal == y.getIntVal.getIntVal
    case (SIntBinaryOp(_, _, l1, r1, o1), SIntBinaryOp(_, _, l2, r2, o2)) =>
      o1.getText == o2.getText && sameSize(l1, l2) && sameSize(r1, r2)
    case _ => false
  }

  /* Two sizes known to differ: two different numerals, or two different
   * static parameters.  A name or an operation beside a numeral or an
   * operation may be equal to it, as the specification's Q&A on overloaded
   * operators answers (n+1 beside 0); nEq says when it is.
   */
  def nDiffer(a: IntExpr, b: IntExpr): Boolean = (foldSize(a), foldSize(b)) match {
    case (x: IntBase, y: IntBase) => !sameSize(x, y)
    case (x: IntRef, y: IntRef) => !sameSize(x, y) && !isOpenedSize(x) && !isOpenedSize(y)
    case _ => false
  }

  /* A size opened from a value: comprises { N[\n\] } where [\nat n\] lists N
   * at every n, and a value of the trait passed where N[\m\] is expected binds
   * m to its own size, a name no program can write, equal only to itself and
   * not known to differ from any size (TypeAnalyzer.openWhereSizes).
   */
  private val openedSizeMark = "#"
  private val openedSizes = new java.util.concurrent.atomic.AtomicInteger()
  def openedSizeName(where: String): String = where + openedSizeMark + openedSizes.incrementAndGet
  // How many sizes have been opened so far: a computation that opens one is not repeated by a memo.
  def openedSizeCount: Int = openedSizes.get
  // KindEnv.startOpened and giveBackOpened alone, with the bounds of the names.
  private[typechecker] def countOpenedSizesFrom(count: Int): Unit = openedSizes.set(count)
  /* Whether x is a name that openedSizeName made, a size's or a type's. */
  def isOpenedName(x: Id): Boolean = x.getApiName.isNone && isOpenedName(x.getText)
  def isOpenedName(text: String): Boolean = text.contains(openedSizeMark)
  def isOpenedSize(e: IntExpr): Boolean = e match {
    case r: IntRef => isOpenedName(r.getName)
    case _ => false
  }

  // What a size variable can be bound to: a static parameter, a literal, or an
  // operation on such sizes, as i - 1; never a size with a variable in it
  def isNatTerm(e: IntExpr): Boolean = e match {
    case _: IntRef | _: IntBase => true
    case SIntBinaryOp(_, _, l, r, _) => isNatTerm(l) && isNatTerm(r)
    case _ => false
  }
  
  private def merge[S,T](a: Map[S, T], b: Map[S,T], bin: (T,T) => T, unit: T): Map[S, T] =
    Map((a.keySet ++ b.keySet).map(k => 
      (k, bin(a.getOrElse(k, unit), b.getOrElse(k, unit)))).toSeq:_*)
  
  private def tMerge(p: TPrimitive, q:TPrimitive): TPrimitive = {
    val TPrimitive(pl1, nl1, pu1, nu1, pe1, ne1) = p
    val TPrimitive(pl2, nl2, pu2, nu2, pe2, ne2) = q
    TPrimitive(pl1 ++ pl2, nl1 ++ nl2, pu1 ++ pu2, nu1 ++ nu2, pe1 ++ pe2, ne1 ++ ne2)
  }
  private def oMerge(p: OPrimitive, q: OPrimitive): OPrimitive = {
    val OPrimitive(a1, b1) = p
    val OPrimitive(a2, b2) = q
    OPrimitive(a1 ++ a2, b1 ++ b2)
  }
  private def nMerge(p: NPrimitive, q: NPrimitive): NPrimitive = {
    val NPrimitive(a1, b1) = p
    val NPrimitive(a2, b2) = q
    NPrimitive(a1 ++ a2, b1 ++ b2)
  }
  
  
  def and(cs: Iterable[CFormula])(implicit ta: TypeAnalyzer): CFormula =
    cs.foldLeft(True.asInstanceOf[CFormula])(and)
  
  def and(cs: Iterable[EFormula])(implicit ta: TypeAnalyzer): EFormula =
    cs.foldLeft(True.asInstanceOf[EFormula])(and)
  
  def and(c1: CFormula, c2: CFormula)(implicit ta: TypeAnalyzer): CFormula = (c1, c2) match {
    case (True, _) => reduce(c2)
    case (False, _) => False
    case (And(as, os, ms), And(bs, ps, qs)) =>
      reduce(And(merge(as, bs, tMerge, tUnit), merge(os, ps, oMerge, oUnit), merge(ms, qs, nMerge, nUnit)))
    case (Or(cs), Or(ds)) =>
      dis(for(c <- cs; d <- ds) yield and(c,d))
    case (c1: Or, c2: And) => and(c1, Or(Set(c2)))
    case _ => and(c2, c1)
  }
  
  def and(e1: EFormula, e2: EFormula)(implicit ta: TypeAnalyzer): EFormula = (e1, e2) match {
    case (True, _) => reduce(e2)
    case (False, _) => False
    case (Conjuncts(as, os, ms), Conjuncts(bs, ps, qs)) => reduce(Conjuncts(as ++ bs, os ++ ps, ms ++ qs))
    case (Disjuncts(e1), Disjuncts(e2)) => 
      dis(for(c <- e1; d <- e2) yield and(c,d))
    case (e1: Disjuncts, e2: Conjuncts) => and(e1, Disjuncts(Set(e2)))
    case _ => and(e2, e1)
  }
  
  def or(cs: Iterable[CFormula])(implicit ta: TypeAnalyzer): CFormula =
    cs.foldLeft(False.asInstanceOf[CFormula])(or)
    
  def or(cs: Iterable[EFormula])(implicit ta: TypeAnalyzer): EFormula =
    cs.foldLeft(False.asInstanceOf[EFormula])(or)
    
  def or(c1: CFormula, c2: CFormula)(implicit ta: TypeAnalyzer): CFormula = (c1, c2) match {
    case (True, _) => True
    case (False, _) => reduce(c2)
    case (Or(cs), Or(ds)) => reduce(Or(cs ++ ds))
    case (a: And, b: And) => reduce(Or(Set(a, b)))
    case (a: And, Or(cs)) => reduce(Or(cs ++ Set(a)))
    case _ => or(c2, c1)
  }
  
  def or(e1: EFormula, e2: EFormula)(implicit ta: TypeAnalyzer): EFormula = (e1, e2) match {
    case (True, _) => True
    case (False, _) => reduce(e2)
    case (Disjuncts(e1s), Disjuncts(e2s)) => reduce(Disjuncts(e1s ++ e2s))
    case (a: Conjuncts, b: Conjuncts) => reduce(Disjuncts(Set(a, b)))
    case (a: Conjuncts, Disjuncts(es)) => reduce(Disjuncts(es ++ Set(a)))
    case _ => or(e2, e1)
  }
  
  def implies[T](as: Set[Set[T]], bs: Set[Set[T]], eq: (T, T)=>Boolean): Boolean = {
    bs.forall{b => as.exists(a => b.forall(x => a.exists(eq(x, _))))}
  }
  
  def impliesWithDebug(c1: CFormula, c2: CFormula, debug:Boolean=false)(implicit ta: TypeAnalyzer) =
    imp(reduce(c1), reduce(c2), debug)

  def implies(c1: CFormula, c2: CFormula)(implicit ta: TypeAnalyzer) =
    imp(reduce(c1), reduce(c2))

  private def imp(c1: CFormula, c2: CFormula, debug:Boolean=false)(implicit ta: TypeAnalyzer): Boolean = {
    if (debug)
      println("imp: c1 = " + c1 + ", c2 = " + c2)
    val result = (c1, c2) match {
  
    case (False, _) => true
    case (_, False) => false
    case (_, True) => true
    case (True, _) => false
    // Checks whether every constraint in c2 is in c1
    case (And(as, os, ms), And(bs, ps, qs)) => {
       val a1 = forall(as, bs, tImplies, tUnit)
       val a2 = forall(ps, os, oImplies, oUnit)
       val a3 = forall(ms, qs, nImplies, nUnit)
       if (debug)
         println("a1, a2, a3 = " + a1 + ", " + a2 + ", " + a3)
       a1 && a2 && a3
    }
    case (c1, Or(cs)) => cs.exists(imp(c1, _))
    case (Or(cs), c2) => cs.forall(imp(_, c2))
    }
    if (debug)
      println("imp: result = " + result)
    result
  }

  private def tImplies(p: TPrimitive, q: TPrimitive)(implicit ta: TypeAnalyzer): Boolean = {
    val TPrimitive(pl1, nl1, pu1, nu1, pe1, ne1) = p
    val TPrimitive(pl2, nl2, pu2, nu2, pe2, ne2) = q
    val pls = ta.lteq(ta.join(pl2), ta.join(pl1))
    val nls = nl2.forall(n2 => nl1.exists(ta.lteq(n2,_)) || pe1.exists(p1 => ta.definitelyExcludes(p1, n2)) || pu1.exists(p1 => isFalse(ta.subtype(n2, p1))))
    val pus = ta.lteq(ta.meet(pu1), ta.meet(pu2))
    val nus = nu2.forall(n2 => nu1.exists(ta.lteq(_,n2)) || pe1.exists(p1 => ta.definitelyExcludes(p1, n2)) || pl1.exists(p1 => isFalse(ta.subtype(p1, n2))))
//         // ToDo: Figure out whether using a recursive implies here will terminate
//         val pes = pe2.forall(e2 => pe1.exists(ta.lteq(e2, _)) || pu1.exists(t1 => imp(c1, ta.excludes(e2, t1))))
    // Actually, it won't.  So we need to make sure that c1 is also decomposed.  So we use a specialized imp called primImp.
    val pes = pe2.forall(e2 => pe1.exists(ta.lteq(e2, _)) || pu1.exists(t1 => primImp(p, ta.excludes(e2, t1))))
    val nes = ne2.forall(n2 => pu1.exists(ta.lteq(_, n2)) || pl1.exists(p1 => isFalse(ta.excludes(p1, n2))))
    pls && nls && pus && nus && pes && nes
 }

  private def primImp(p: TPrimitive, c2: CFormula)(implicit ta: TypeAnalyzer): Boolean = c2 match {
    case (False) => false
    case (True) => true
    case (And(bs, ps, qs)) => bs.values.forall(tImplies(p, _))
    case (Or(cs)) => cs.exists(primImp(p, _))
  }

 private def oImplies(p: OPrimitive, q: OPrimitive): Boolean = {
   val OPrimitive(p1s, n1s) = p
   val OPrimitive(p2s, n2s) = q
   p2s.forall(p2 => p1s.exists(_==p2)) && n2s.forall(n2 => n1s.exists(_==n2))
 }

 private def nImplies(p: NPrimitive, q: NPrimitive): Boolean = {
   val NPrimitive(p1s, n1s) = p
   val NPrimitive(p2s, n2s) = q
   p2s.forall(p2 => p1s.exists(nEq(_, p2))) && n2s.forall(n2 => n1s.exists(nEq(_, n2)))
 }

  private var stackLevel = 0

  private def forall[S, T](as: Map[S, T], bs: Map[S,T], pred: (T, T) => Boolean, unit: T): Boolean = {
    stackLevel += 1
    try {
      if (stackLevel == 10) bug("forall stack overflow")
      (as.keySet ++ bs.keySet).forall(k => pred(as.getOrElse(k, unit), bs.getOrElse(k, unit)))
    } finally stackLevel -= 1
  }
  
  def implies(e1: EFormula, e2: EFormula)(implicit ta: TypeAnalyzer) =
    imp(reduce(e1), reduce(e2))
    
  private def imp(e1: EFormula, e2: EFormula)(implicit ta: TypeAnalyzer): Boolean = (e1, e2) match {
    case (False, _) => true
    case (_, False) => false
    case (_, True) => true
    case (True, _) => false
    case (Conjuncts(as, os, ms), Conjuncts(bs, ps, qs)) =>
      implies(as, bs, ta.equiv) && implies(os, ps, oEq) && implies(ms, qs, nEq)
    case (_, Disjuncts(es)) => es.exists(imp(e1, _))
    case (Disjuncts(es), _) => es.forall(imp(_, e2))
  }
  
  def equivalent(c1: CFormula, c2: CFormula)(implicit ta: TypeAnalyzer): Boolean = {
    val rc1 = reduce(c1)
    val rc2 = reduce(c2)
    imp(rc1, rc2) && imp(rc2, rc1)
  }
  
  def equivalent(e1: EFormula, e2: EFormula)(implicit ta: TypeAnalyzer): Boolean = {
    val re1 = reduce(e1)
    val re2 = reduce(e2)
    imp(re1, re2) && imp(re2, re1)
  }
  
  def isFalse(c: CFormula)(implicit ta: TypeAnalyzer): Boolean = implies(c, False)
  
  def isFalse(e: EFormula)(implicit ta: TypeAnalyzer): Boolean = implies(e, False)
  
  def isTrue(c: CFormula)(implicit ta: TypeAnalyzer): Boolean = implies(True, c)
  
  def isTrue(e: EFormula)(implicit ta: TypeAnalyzer): Boolean = implies(True, e)
  
  private def removeDups[T](s: Set[T], eq: (T, T)=> Boolean) = 
    s.foldLeft(Set[T]()){(ns, i) =>
      if(ns.exists(eq(i, _)))
        ns
      else
        ns ++ Set(i)
    }
  
  private def maximalCFormulas(s: Set[CFormula])(implicit ta: TypeAnalyzer) = {
    val nds = removeDups(s, (a: CFormula, b: CFormula) => equivalent(a, b))
    nds.filterNot{c => nds.exists(d => implies(c, d) && !equivalent(c,d))}
  }

  /* A conjunction or a disjunction is reduced once in each analyzer: asked again, the
   * analyzer answers with its first reduction (TypeAnalyzer.reduced). */
  def reduce(c: CFormula)(implicit ta: TypeAnalyzer): CFormula = c match {
    case _: And | _: Or => ta.reduced(c)(reduceOnce(c))
    case _ => c
  }

  private def reduceOnce(c: CFormula)(implicit ta: TypeAnalyzer): CFormula =  c match {
    case And(ts, os, ns) =>
      def tSimplify(ip: (_InferenceVarType, TPrimitive)): Option[(_InferenceVarType, TPrimitive)] = ip match {
        // catch trivial contradictions 
        case (i, TPrimitive(pl,nl,pu,nu,pe,ne)) 
          if (nl.contains(i) || nu.contains(i) || pe.contains(i) || 
              nl.contains(BOTTOM)|| ne.contains(BOTTOM) || nu.contains(ANY)) =>
            None
        case (i, TPrimitive(pl,nl,pu,nu,pe,ne))
          if (pe.contains(ANY)) =>
            tSimplify(i, TPrimitive(pl, nl, Set(BOTTOM), nu, Set(), ne))
        case (i, TPrimitive(pl,nl,pu,nu,pe,ne)) =>
          Some((i, TPrimitive(maxTypes(pl.filter(_!=i)), minTypes(nl) ++ nl.filter(_==ANY), 
                                      minTypes(pu.filter(_!=i)) , maxTypes(nu) ++ nu.filter(_==BOTTOM), 
                                      maxTypes(pe), minTypes(ne) ++ ne.filter(_==ANY))))
      }
      // Comprises means there are more of these
      def tContradiction(ip: (_InferenceVarType, TPrimitive)) = {
        val TPrimitive(pl,nl,pu,nu,pe,ne) = ip._2
        if(isFalse(ta.subtype(ta.join(pl), ta.meet(pu))) ||
           nl.exists(n => pl.exists(ta.lteq(n, _))) ||
           nu.exists(n => pu.exists(ta.lteq(_, n))) ||
           pe.exists(e => pu.exists(ta.lteq(_,e))) ||
           pl.exists(l => pe.exists(e => isFalse(ta.excludes(l,e)))) ||
           ne.exists(n => pe.exists(ta.lteq(n, _))) ||
           ne.exists(n => pu.exists(ta.definitelyExcludes(n, _))))
          None
        else
          Some(ip)
      }
      def tRedundant(ip: (_InferenceVarType, TPrimitive)) = {
        val TPrimitive(pl,nl,pu,nu,pe,ne) = ip._2
        Some((ip._1, TPrimitive(pl,
                       nl.filterNot(n => pu.exists(p => isFalse(ta.subtype(n, p)))).
                          filterNot(n => pe.exists(ta.definitelyExcludes(n, _))),
                       pu,
                       nu.filterNot(n => pl.exists(p => isFalse(ta.subtype(p, n)))).
                          filterNot(n => pe.exists(ta.definitelyExcludes(n, _))),
                       pe.filterNot(p => pu.exists(ta.definitelyExcludes(p, _))),
                       ne.filterNot(n => pu.exists(ta.lteq(_, n))).
                          filterNot(n => pl.exists(p => isFalse(ta.excludes(p, n)))))))
      }
      def tTrivial(ip: (_InferenceVarType, TPrimitive)) = {
        val TPrimitive(pl,nl,pu,nu,pe,ne) = ip._2
        pl.isEmpty && nl.isEmpty && pu.isEmpty && nu.isEmpty && pe.isEmpty && ne.isEmpty
      }
      def oSimplify(ip: (_InferenceVarOp, OPrimitive)) = {
        val (i, OPrimitive(ps, ns)) = ip
        val sps = removeDups(ps - i, oEq)
        val sns = removeDups(ns, oEq)
        (i, OPrimitive(sps, sns))
      }
      def oContradiction(ip: (_InferenceVarOp, OPrimitive)) = {
        val (i, OPrimitive(ps, ns)) = ip
        if(ns.contains(i) || ps.exists(p => ns.contains(p)) || ps.filterNot(_.isInstanceOf[_InferenceVarOp]).size > 1)
          None
        else
          Some(ip)
      }
      def oTrivial(ip: (_InferenceVarOp, OPrimitive)) = {
        val (i, OPrimitive(ps, ns)) = ip
        ps.isEmpty && ns.isEmpty
      }
      def nSimplify(ip: (_InferenceVarInt, NPrimitive)) = {
        val (i, NPrimitive(ps, ns)) = ip
        (i, NPrimitive(removeDups(ps.filterNot(nEq(i, _)), nEq), removeDups(ns, nEq)))
      }
      // A size variable equal to two different sizes, or to a size with a variable in it, has no solution
      def nContradiction(ip: (_InferenceVarInt, NPrimitive)) = {
        val (i, NPrimitive(ps, ns)) = ip
        if(ns.exists(nEq(i, _)) || ps.exists(p => ns.exists(nEq(p, _))) ||
           ps.exists(p => !isNatTerm(p) && !p.isInstanceOf[_InferenceVarInt]) ||
           removeDups(ps.filterNot(_.isInstanceOf[_InferenceVarInt]), nEq).size > 1)
          None
        else
          Some(ip)
      }
      def nTrivial(ip: (_InferenceVarInt, NPrimitive)) = {
        val (i, NPrimitive(ps, ns)) = ip
        ps.isEmpty && ns.isEmpty
      }
      val nts = ts.map(tSimplify).map(_.flatMap(tContradiction)).map(_.flatMap(tRedundant)).map(_.getOrElse(return False)).filterNot(tTrivial)
      val nos = os.map(oSimplify).map(oContradiction).map(_.getOrElse(return False)).filterNot(oTrivial)
      val nns = ns.map(nSimplify).map(nContradiction).map(_.getOrElse(return False)).filterNot(nTrivial)
      if (nts.isEmpty && nos.isEmpty && nns.isEmpty)
        return True
      else
        And(Map(nts.toSeq: _*), Map(nos.toSeq: _*), Map(nns.toSeq: _*)) 
    case Or(cs) =>
      val rcs = cs.map(reduce(_))
      if(rcs.contains(True))
        True
      else {
        val ncs = maximalCFormulas(rcs)
        ncs.size match {
          case 0 => False
          case 1 => ncs.head
          case _ => Or(ncs.asInstanceOf[Set[And]])
        }
      }
    case _ => c
  }
  
  private def minTypes(s: Set[Type])(implicit ta: TypeAnalyzer) =
      TU.conjuncts(ta.meet(s))
      
  private def maxTypes(s: Set[Type])(implicit ta: TypeAnalyzer) =
      TU.disjuncts(ta.join(s))
  
  def reduce(e: EFormula)(implicit ta: TypeAnalyzer): EFormula = e match {
    case Conjuncts(as, os, ms) => 
      val ras = reduce(as, ta.equiv).map{x => removeDups(x, (a: Type, b: Type) => ta.equiv(a, b))}.
        filter{_.size > 1}
      val ros = reduce(os, (a: Op, b: Op) => a==b).map{
        x => removeDups(x, (a: Op, b: Op) => a==b)}.
        filter{_.size > 1}
      val rns = reduce(ms, nEq).map{x => removeDups(x, nEq)}.filter{_.size > 1}
      if(ras.isEmpty && ros.isEmpty && rns.isEmpty)
        True
      else if(isContradictory(ras, (s: Type, t: Type) => isFalse(ta.equivalent(s,t)))
              || isContradictory(ros, definitelyNotEqual)
              || isContradictory(rns, definitelyNotEqualNat))
        False
      else
        Conjuncts(ras, ros, rns)  
    case True => True
    case False => False
    case Disjuncts(es) => 
      val nes = es.map(reduce).filter{_.isInstanceOf[Conjuncts]}
      nes.size match {
        case 0 => False
        case 1 => nes.head
        case _ => Disjuncts(nes.asInstanceOf[Set[Conjuncts]])
      }
  }
  
  private def definitelyNotEqual(a: Op, b: Op): Boolean = (a, b) match {
    case (_: _InferenceVarOp, _) => false
    case (_, _:_InferenceVarOp) => false
    case _ => a!=b
  }

  private def definitelyNotEqualNat(a: IntExpr, b: IntExpr): Boolean = (a, b) match {
    case (_: _InferenceVarInt, _) => false
    case (_, _:_InferenceVarInt) => false
    case _ => nDiffer(a, b)
  }
  
  private def isContradictory[T](as: Set[Set[T]], neq: (T,T) => Boolean): Boolean =
    !as.isEmpty && as.forall{a =>  !a.isEmpty && a.tail.foldLeft((a.head, false)){case ((s, b), t) => (t, neq(s,t) || b)}._2}
  /*
   * Given a set of sets of Ts that are supposed to represent
   * equivalence classes, this method merges together any classes
   * that share a T to give a reduced set of sets of Ts.
   */
  
  private def reduce[T](es: Set[Set[T]], eq: (T,T)=>Boolean): Set[Set[T]] = {
    def binReduce(e1: Set[T], es: Set[Set[T]]): Set[Set[T]] = 
      if(es.isEmpty)
        Set(e1)
      else {
        // Since es is reduced there will be 0 or 1 matches
        val e2 = es.filter(e => e.exists(a => e1.exists(eq(_, a)))).headOption
        val nes = es.filterNot(e => e.exists(a => e1.exists(eq(_, a))))
        Set(e2.getOrElse(Set()) ++ e1) ++ nes
      }
    es.foldLeft(Set[Set[T]]()){(a, b) => binReduce(b, a)}
  }
  
  /*
   * Solves a constraint formula by first unifying away all the equality constraints
   * and then using Dan's simple algorithm from "Java Type Inference is Broken." Dan's
   * algorithm does not do very well when inference variables have bounds that contain
   * other inference variables such as those that arise from the self type idiom. At some
   * point it would be a good idea to replace this with a smarter algorithm.
   */
  
  def solve(c: CFormula)(implicit ta: TypeAnalyzer): Option[(Type => Type, Op => Op, IntExpr => IntExpr)] = 
    slv(reduce(c), false)

  /*
   * Solves a constraint formula on the static arguments of a call. A type
   * inference variable that no lower bound fixes takes the intersection of its
   * upper bounds, its declared bound and what the expected type requires, and
   * one the formula leaves unconstrained takes Any; none takes BottomType, and a
   * lower bound BottomType fixes nothing.
   */
  def solveToBounds(c: CFormula)(implicit ta: TypeAnalyzer): Option[(Type => Type, Op => Op, IntExpr => IntExpr)] =
    slv(reduce(c), true)
  
  private def slv(c: CFormula, toBounds: Boolean)(implicit ta: TypeAnalyzer): Option[(Type => Type, Op => Op, IntExpr => IntExpr)] = c match {
    // False cannot be solved
    case False => None
    // True has the trivial solution
    case True => Some((if (toBounds) TU.topIvars else tEmptySub, oEmptySub, nEmptySub))
    // We solve an Or by solving one of its branches
    case Or(cs) => 
      for (e <- cs) {
        val se = slv(e, toBounds)
        if(se.isDefined)
          return se
      }
      None
    /* To solve an And:
     * 1) Factor the constraint formula into the conjunction of an equality constraint E
     * and additional constraints I
     * 2) Find the principal unifier U of E
     * 3) Apply U to I to get I'
     * TODO: We can solve more constraints if we iterate 1), 2) 3) until we hit a fixed point but we must be careful to ensure termination
     * 4) Solve I' to get a substitution S
     * 5) Return S composed with U
     */
    case _:And => 
      val (newCon, tUnifier, oUnifier, nUnifier) = unify(c).getOrElse(return None)
      newCon match {
        case True => Some((if (toBounds) TU.topIvars compose tUnifier else tUnifier, oUnifier, nUnifier))
        case False => None
        case nc0@And(ts, os, ns) =>
//	  println("nc: " + nc0)
          // Operators only have equality constraints so they should always be solved by unification
          assert(os.isEmpty)
          // So do sizes, but for the equalities that the unified types bring: with U = O the bound
          // of U extends X[\n\] is O extends X[\n\], which fixes n. They are unified in turn, each time
          // with fewer type variables. An equality left over without them has no solution, and a size
          // with only disequalities left is left unsolved
          if (ns.exists{case (_, NPrimitive(pe, _)) => !pe.isEmpty})
            return c match {
              case And(all, _, _) if ts.size < all.size =>
                slv(nc0, toBounds).map { case (t2, o2, n2) => (t2 compose tUnifier, o2 compose oUnifier, n2 compose nUnifier) }
              case _ => None
            }
          val nc = And(ts, os)
          def boundOnly(p: TPrimitive) =
            toBounds && p.pl.forall(l => TU.hasInferenceVars(l) || l.isInstanceOf[BottomType])
          val lowered = ts.filterNot(e => boundOnly(e._2)).map{
              case (k, p@TPrimitive(pl,nl,pu,nu,pe,ne)) => {
                var uni = ta.join(pl.filterNot(TU.hasInferenceVars))
                // Heuristic extension to Dan Smith's algorithm:
                // If there is a single lower bound and it is a trait type, 
                // try all of its ancestors, searching for one that satisfies
                // all upper bounds.
//		println("uni: " + uni)
//		println("pl: " + pl)
                if (pl.size == 1) {
                  pl.head match {
                    case tt:TraitType =>
                      for (a <- new PartialOrder[Type]((ta.ancestors(tt) ++ List(uni)).toList, (a,b) => isTrue(ta.subtype(b,a))).linear) {
		        val proposedMap = cMap(nc, TU.killIvars compose tSubstitution(Map((k,p)).map(_=>(k,a))))
//			println("For ancestor " + a + " proposed map is " + proposedMap)
                        if (isTrue(proposedMap)) {
                          uni = a 
                        }
                      }
                    case _ => 0
                  }
                }
//                println("slv: new (k->uni) = " + k + "->" + uni)
                (k, uni)
              }
            }.toMap
          // A variable that no lower bound fixes takes the meet of its upper bounds, each
          // at the solutions of the other variables it mentions once those are found, as a
          // bound that mentions another static parameter is taken at that parameter's
          // instance; a bound that still mentions a variable, the variable itself among
          // them, is left out.
          var solved: Map[_InferenceVarType, Type] = lowered
          var pending = ts.toList.filter(e => boundOnly(e._2))
          def waits(k: _InferenceVarType, p: TPrimitive) =
            p.pu.exists(u => TU.getInferenceVars(tSubstitution(solved)(u)).exists(v => v != k && pending.exists(_._1 == v)))
          var ready = pending.filterNot(e => waits(e._1, e._2))
          while (ready.nonEmpty || pending.nonEmpty) {
            val now = if (ready.nonEmpty) ready else pending
            val known = tSubstitution(solved)
            for ((k, p) <- now) {
              val upper = ta.meet(p.pu.map(known).filterNot(TU.hasInferenceVars))
              if (upper.isInstanceOf[BottomType]) return None
              solved = solved + (k -> upper)
            }
            pending = pending.filterNot(e => now.exists(_._1 == e._1))
            ready = pending.filterNot(e => waits(e._1, e._2))
          }
          val sub = (if (toBounds) TU.topIvars else TU.killIvars) compose tSubstitution(solved)
	  val newMap = cMap(nc, sub)
//	  println("newMap: " + newMap)
          if(isTrue(newMap))
            Some((sub compose tUnifier, oUnifier, nUnifier))
          else newMap match {
            // A size that only the type variables' bounds name, as a where-clause
            // variable in the bound of a function's type parameter, is fixed once
            // the type variables are: solve what their solutions leave, sizes alone.
            case And(rts, ros, rns) if rts.isEmpty && ros.isEmpty && !rns.isEmpty =>
              slv(newMap, toBounds).map { case (t2, o2, n2) =>
                (t2 compose sub compose tUnifier, o2 compose oUnifier, n2 compose nUnifier) }
            case _ =>
//               println("sub:" + sub + " on formula " + c)
               None
          }
        // Should never occur
        case _:Or => bug("Applied a substitution to an And and got an Or")
      }      
  }
  
  def unify(c: CFormula)(implicit ta: TypeAnalyzer): Option[(CFormula, Type => Type, Op => Op, IntExpr => IntExpr)] = {
      val eq = getEquality(c)
//      println("Unify " + c + " produces " + eq)
      un(eq).map{case (ts, os, ns) => (cMap(c, ts, os, ns), ts, os, ns)}
  }
  
  def unifyWithDebug(c: CFormula, debug:Boolean=false)(implicit ta: TypeAnalyzer): Option[(CFormula, Type => Type, Op => Op, IntExpr => IntExpr)] = {
      val eq = getEquality(c)
      if (debug)
          println("Unify " + c + " produces " + eq)
      un(eq).map{case (ts, os, ns) => (cMapWithDebug(c, ts, os, ns, debug), ts, os, ns)}
  }
  
  /*
   * This method factors all of the type equalities out of an inequality constraint
   * since they are better solved through unification than the algorithm in Dan Smith's
   * "Java Type Inference is Broken" paper.
   */
  
  private def getEquality(c: CFormula)(implicit ta: TypeAnalyzer): EFormula = reduce(c) match {
    case False => False
    case True => True
    case And(ts, os, ns) =>
      val teq = getCliques[Type, TPrimitive, _InferenceVarType](ts, 
          {case TPrimitive(pl,nl,pu,nu,pe,ne) => pl.filter(a => pu.exists(b => ta.equiv(a, b))) ++ pu.filter(a => pl.exists(b => ta.equiv(a, b)))})
      val oeq = getCliques[Op, OPrimitive, _InferenceVarOp](os,
          {case OPrimitive(ps, ns) => ps})
      val neq = getCliques[IntExpr, NPrimitive, _InferenceVarInt](ns,
          {case NPrimitive(ps, _) => ps})
      reduce(Conjuncts(teq, oeq, neq))
    case Or(cs) => 
      val eq = cs.map(getEquality)
      dis(eq)
  }
  
  private def getCliques[S,T, U <: S](xs: Map[U, T], makeClique: T => Set[S]): Set[Set[S]] = {
    xs.map{case (a, b) => makeClique(b) ++ Set(a)}.toSet
  }
  
  private def dis(eq: Set[EFormula])(implicit ta: TypeAnalyzer): EFormula = {
    if (eq.exists(isTrue(_)))
      True
    else
      reduce(Disjuncts(eq.filter(_.isInstanceOf[Conjuncts]).asInstanceOf[Set[Conjuncts]]))
  }
  
  private def dis(cs: Set[CFormula])(implicit ta: TypeAnalyzer): CFormula = {
    if(cs.exists(isTrue(_)))
      True
    else
      reduce(Or(cs.filter(_.isInstanceOf[And]).asInstanceOf[Set[And]]))
  }
  
  /*
   * This method should take an equality formula and produce
   * the principal unifier.
   */
  
  
  def unify(e: EFormula)(implicit ta: TypeAnalyzer): Option[(Type => Type, Op => Op, IntExpr => IntExpr)] =
    un(reduce(e))
  
  private def un(e: EFormula)(implicit ta: TypeAnalyzer): Option[(Type => Type, Op => Op, IntExpr => IntExpr)] = { // println("un of " + e)
   e match {
    case False => None
    case True => Some((tEmptySub, oEmptySub, nEmptySub))
    case e@Conjuncts(teq, oeq, neq) =>
      // Makes sure we don't have to use fixed point types
      def tError(x: (Set[_InferenceVarType], Set[Type])) = x match {
        case (a, b) => b.flatMap(TU.getInferenceVars).exists(a.contains(_))
      }
      // Takes a set of more than one inference variable and creates a substitution to unify them
      def tMake(x: Set[_InferenceVarType]) = tSubstitution({ val result = Map(x.tail.map((x.head, _)).toSeq:_*); // println("tMake subst = " + result);
                                                             result })
      val (mTSub, tSplit, tVars, tReg) = makeSub(teq, tError, tMake).getOrElse(return None)
      // No errors possible
      def oError(x: (Set[_InferenceVarOp], Set[Op])) = false
      def oMake(x: Set[_InferenceVarOp]) = oSubstitution(Map(x.tail.map((x.head, _)).toSeq:_*)) 
      val (mOSub, oSplit, oVars, oReg) = makeSub(oeq, oError, oMake).getOrElse(return None)
      // No errors possible for sizes either
      def nError(x: (Set[_InferenceVarInt], Set[IntExpr])) = false
      def nMake(x: Set[_InferenceVarInt]) = nSubstitution(Map(x.tail.map((x.head, _)).toSeq:_*))
      val (mNSub, nSplit, nVars, nReg) = makeSub(neq, nError, nMake).getOrElse(return None)
      // Combine op and type substitutions
      val mTOSub = (mTSub, mOSub) match {
        case (Some(tSub), Some(oSub)) => Some((insertOps(oSub) compose tSub, oSub))
        case (Some(tSub), None) => Some((tSub, oEmptySub))
        case (None, Some(oSub)) => Some((insertOps(oSub), oSub))
        case (None, None) => None
      }
      // and the size substitution with those
      val mTONSub = (mTOSub, mNSub) match {
        case (Some((tSub, oSub)), Some(nSub)) => Some((insertNats(nSub) compose tSub, oSub, nSub))
        case (Some((tSub, oSub)), None) => Some((tSub, oSub, nEmptySub))
        case (None, Some(nSub)) => Some((insertNats(nSub), oEmptySub, nSub))
        case (None, None) => None
      }
      mTONSub match{
        case Some((tSub, oSub, nSub)) =>
	  val eResult = eMap(e, tSub, oSub, nSub)
//	  println("un recursion 1: eMap produces " + eResult)
          // If there were any inference variables to be unified, then recurse
          un(eResult).map{case (t, o, n) => (t compose tSub, o compose oSub, n compose nSub)}
        case None=>
	  /* Gets all equivalence classes with more than two non inference variable types and computes the 
	   * constraints under which they are equivalent.
	   */
	  val tNewCons = tReg.filter{_.size > 1}.map{e => e.tail.foldLeft((e.head, True.asInstanceOf[EFormula]))
	    {case ((s, c), t) => (t, and(c, getEquality(ta.equivalent(s, t))))}._2}
	  if(!tNewCons.isEmpty) {
	    // If there were any new constraints, then recurse
	    val tNewCon = and(tNewCons)
	    val tOrig = Conjuncts(tSplit.map{case (iv, niv) => iv ++ Set(niv.head)}, oeq, neq)
	    un(and(tNewCon, tOrig))
	  } else {
	    /* Now each equivalence class must consist of one inference variable 
	     * and one non inference variable. Unify them.
	     */
	    // A size class holds at most one size, with no variable in it (isNatTerm)
	    if (nSplit.exists{case (_, ns) => removeDups(ns, nEq).size > 1 || ns.exists(!isNatTerm(_))})
	      return None
	    val tSub = tSubstitution(Map(tSplit.map{case (iv, ts) => (iv.head, ts.head)}.toSeq:_*))
	    val oSub = oSubstitution(Map(oSplit.map{case (iv, ts) => (iv.head, ts.head)}.toSeq:_*))
	    val nSub = nSubstitution(Map(nSplit.filter{case (iv, ns) => !iv.isEmpty && !ns.isEmpty}.
	                                        map{case (iv, ns) => (iv.head, ns.head)}.toSeq:_*))
	    Some((insertNats(nSub) compose insertOps(oSub) compose tSub, oSub, nSub))
          }
      }
    case Disjuncts(es) =>
      for(e <- es) {
        val solved = un(e)
        if(solved.isDefined) return solved
      }
      None
  } }
  
  // Have to use a manifest due to erasure
  private def makeSub[T, U <: T](xss: Set[Set[T]], error: ((Set[U], Set[T])) => Boolean , makeS: Set[U] => (T => T))(implicit m: scala.reflect.Manifest[U]): Option[(Option[T => T], Set[(Set[U], Set[T])], Set[Set[U]], Set[Set[T]])] = {
    val split = xss.map{_.partition(m.erasure.isInstance(_))}.asInstanceOf[Set[(Set[U], Set[T])]]
    if(split.exists(error))
      None
    else {
      val (us, ts) = split.unzip
      Some(us.filter{_.size > 1}.map(makeS).reduceRightOption((a, b) => a compose b), split, us, ts)
    }
  }
  
  def cMap(form: CFormula, tSub: Type => Type = tEmptySub, oSub: Op => Op = oEmptySub,
           nSub: IntExpr => IntExpr = nEmptySub)(implicit ta: TypeAnalyzer): CFormula = 
    cMapWithDebug(form, tSub, oSub, nSub, false)
    
  def cMapWithDebug(form: CFormula, tSub: Type => Type, oSub: Op => Op, nSub: IntExpr => IntExpr, debug:Boolean)(implicit ta: TypeAnalyzer): CFormula =
  {
    if (debug)
      println("cMap("+form+", "+tSub+", "+oSub+", "+nSub+")")
    form match {
    case And(ts, os, ns) =>
      val tForm = and(ts.map{
        case (k, TPrimitive(pl,nl,pu,nu,pe,ne)) =>
          val sk = tSub(k)
  	  if (debug)
  	    println("cMap substitutes " + sk + " for " + k)
	  val plf = ta.subtype(tSub(ta.join(pl)), sk)
	  val nlf = and(nl.map(t => ta.notSubtype(tSub(t),sk)))
	  val puf = ta.subtype(sk, tSub(ta.meet(pu)))
	  val nuf = and(nu.map(t => ta.notSubtype(sk, tSub(t))))
	  val pef = and(pe.map(t => ta.excludes(sk,tSub(t))))
	  val nef = and(ne.map(t => ta.notExcludes(sk, tSub(t))))
	  if (debug)
	    println("cMap produces AND(" + plf + "," + nlf + "," + puf + "," + nuf + "," + pef + "," + nef + ")")
          and(plf, and(nlf, and(puf, and(nuf, and(pef, nef)))))})
      val oForm = and(os.map{
        case (k, OPrimitive(po, no)) =>
          val sk = oSub(k)
          and(and(po.map(ta.equivalent(sk, _))), and(no.map(ta.notEquivalent(sk, _))))
      })
      val nForm = and(ns.map{
        case (k, NPrimitive(pn, nn)) =>
          val sk = nSub(k)
          and(and(pn.map(e => ta.equivalent(sk, nSub(e)))), and(nn.map(e => ta.notEquivalent(sk, nSub(e)))))
      })
      and(and(tForm, oForm), nForm)
    case Or(cs) => dis(cs.map(cMap(_, tSub, oSub, nSub)))
    case _ => form
  }
  }
  def eMap(form: EFormula, tSub: Type => Type = tEmptySub, oSub: Op => Op = oEmptySub,
           nSub: IntExpr => IntExpr = nEmptySub)(implicit ta: TypeAnalyzer): EFormula = form match {
    case Conjuncts(ts, os, ns) => reduce(Conjuncts(ts.map(_.map(tSub)), os.map(_.map(oSub)), ns.map(_.map(nSub))))
    case Disjuncts(es) => dis(es.map(eMap(_, tSub, oSub, nSub)))
    case _ => form
  }
  
  def negate(c: CFormula)(implicit ta: TypeAnalyzer): CFormula = neg(reduce(c))
  
  def neg(c: CFormula)(implicit ta: TypeAnalyzer): CFormula = c match {
    case True => False
    case False => True
    case Or(cs) => and(cs.map(negate))
    case And(ts, os, ns) =>
      def tNeg(ip: (_InferenceVarType, TPrimitive)): CFormula = ip match {
        case (i, TPrimitive(pl, nl, pu, nu, pe, ne)) =>
          or(or(pl.map(notLowerBound(i, _))), or(
             or(nl.map(lowerBound(i, _))), or(
             or(pu.map(notUpperBound(i, _))), or(
             or(nu.map(upperBound(i, _))), or(
             or(pe.map(notExclusion(i, _))),
             or(ne.map(exclusion(i, _))))))))
      }
      def oNeg(ip: (_InferenceVarOp, OPrimitive)): CFormula = ip match {
        case (i, OPrimitive(po, no)) =>
          or(or(po.map(oNotEquivalent(i, _))), or(no.map(oEquivalent(i, _))))
      }
      def nNeg(ip: (_InferenceVarInt, NPrimitive)): CFormula = ip match {
        case (i, NPrimitive(pn, nn)) =>
          or(or(pn.map(nNotEquivalent(i, _))), or(nn.map(nEquivalent(i, _))))
      }
      or(or(or(ts.map(tNeg)), or(os.map(oNeg))), or(ns.map(nNeg)))
  }
    
  def upperBound(i: _InferenceVarType, t: Type): CFormula =
    And(Map(i -> TPrimitive(Set(), Set(), Set(t), Set(), Set(), Set())), Map())
  
  def notUpperBound(i: _InferenceVarType, t: Type): CFormula = 
    And(Map(i -> TPrimitive(Set(), Set(), Set(), Set(t), Set(), Set())), Map())
  
  def lowerBound(i: _InferenceVarType, t: Type): CFormula =
    And(Map(i -> TPrimitive(Set(t), Set(), Set(), Set(), Set(), Set())), Map())
    
  def notLowerBound(i: _InferenceVarType, t: Type): CFormula =
    And(Map(i -> TPrimitive(Set(), Set(t), Set(), Set(), Set(), Set())), Map())
    
  def exclusion(i: _InferenceVarType, t: Type): CFormula = 
    And(Map(i -> TPrimitive(Set(), Set(), Set(), Set(), Set(t), Set())), Map())
  
  def notExclusion(i: _InferenceVarType, t: Type): CFormula = 
    And(Map(i -> TPrimitive(Set(), Set(), Set(), Set(), Set(), Set(t))), Map())
  
  def oNotEquivalent(i: _InferenceVarOp, o: Op): CFormula = 
    And(Map(), Map(i -> OPrimitive(Set(), Set(o))))
  
  def oEquivalent(i: _InferenceVarOp, o: Op): CFormula = 
    And(Map(), Map(i -> OPrimitive(Set(o), Set())))

  def nNotEquivalent(i: _InferenceVarInt, e: IntExpr): CFormula = 
    And(Map(), Map(), Map(i -> NPrimitive(Set(), Set(e))))
  
  def nEquivalent(i: _InferenceVarInt, e: IntExpr): CFormula = 
    And(Map(), Map(), Map(i -> NPrimitive(Set(e), Set())))

  def fromBoolean(x: Boolean) = if (x) True else False
  
}
