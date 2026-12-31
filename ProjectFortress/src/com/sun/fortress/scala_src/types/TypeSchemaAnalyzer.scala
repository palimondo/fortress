/*******************************************************************************
    Copyright 2010,2011, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

 ******************************************************************************/

package com.sun.fortress.scala_src.types

import com.sun.fortress.compiler.index._
import com.sun.fortress.compiler.typechecker.StaticTypeReplacer
import com.sun.fortress.compiler.Types.ANY
import com.sun.fortress.compiler.Types.BOTTOM
import com.sun.fortress.compiler.Types.OBJECT
import com.sun.fortress.exceptions.InterpreterBug.bug
import com.sun.fortress.nodes._
import com.sun.fortress.nodes_util.NodeFactory.typeSpan
import com.sun.fortress.nodes_util.{NodeFactory => NF}
import com.sun.fortress.nodes_util.{NodeUtil => NU}
import com.sun.fortress.repository.ProjectProperties
import com.sun.fortress.scala_src.nodes._
import com.sun.fortress.scala_src.typechecker._
import com.sun.fortress.scala_src.typechecker.Formula._
import com.sun.fortress.scala_src.typechecker.staticenv.KindEnv
import com.sun.fortress.scala_src.typechecker.TraitTable
import com.sun.fortress.scala_src.types.TypeAnalyzerUtil._
import com.sun.fortress.scala_src.useful.ErrorLog
import com.sun.fortress.scala_src.useful.Lists.toJavaList
import com.sun.fortress.scala_src.useful.Lists.toList
import com.sun.fortress.scala_src.useful.Maps._
import com.sun.fortress.scala_src.useful.Options._
import com.sun.fortress.scala_src.useful.Sets._
import com.sun.fortress.scala_src.useful.SNodeUtil._
import com.sun.fortress.scala_src.useful.STypesUtil._
import com.sun.fortress.syntax_abstractions.rats.RatsUtil.getFreshName
import com.sun.fortress.useful.NI

/* This class implements methods for dealing with type schema such as
 * subtyping, alpha renaming, checking for equality up to renaming and 
 * so forth.
 * 
 * The biggest weakness of this implementation is that we do
 * not syntactically distinguish types and type schema.
 * Therefore we cannot tell the difference betwen parameters that are
 * supposed to be universally and existentially quantified. If we were to
 * rewrite the front end fixing this would be a high priority. 
 */

class TypeSchemaAnalyzer(implicit val ta: TypeAnalyzer) {
  private final val cacheSchemaSubtypes = ProjectProperties.getBoolean("fortress.schema.subtype.cache", true)

  def makeDomainWithSelfFromArrow(a: ArrowType): Type = {
    if (a.getMethodInfo.isSome && (a.getMethodInfo.get.getSelfPosition == -1))
        insertStaticParams(NF.makeTupleType(toJavaList(List(a.getMethodInfo.get.getSelfType, a.getDomain))), getStaticParams(a))
    else insertStaticParams(a.getDomain, getStaticParams(a))
  }

  def makeDomainFromArrow(a: ArrowType): Type = {
    insertStaticParams(a.getDomain, getStaticParams(a))
  }

  def makeDomainFromArrow(a: ArrowType, isMethod: Boolean): Type = {
    val dom = a.getDomain
    if (isMethod) {
      if (dom.isInstanceOf[TupleType]) {
        val elts = dom.asInstanceOf[TupleType].getElements
        insertStaticParams(NF.makeTupleType(NU.getSpan(dom), elts.subList(1, elts.size)), getStaticParams(a))
      } else {
        insertStaticParams(NF.makeTupleType(NU.getSpan(dom), toJavaList(List[Type]())), getStaticParams(a))
      }
    } else {
      insertStaticParams(dom, getStaticParams(a))
    }
  }
  
  def makeRangeFromArrow(a: ArrowType): Type = {
    insertStaticParams(a.getRange, getStaticParams(a))
  }
  
  def makeParamFromDomain(t: Type, i:Int): Type = t match {
      case (u:TupleType) =>
          insertStaticParams(u.getElements.get(i), getStaticParams(t));
      case _ =>
          t
  }

  def subtypeUA(x: ArrowType, y: ArrowType): Boolean = {
     val rval = if (x == y)
           true
         else if (cacheSchemaSubtypes) ta.answered("subtypeUA", x, y)(subtypeUAInner(x, y))
         else subtypeUAInner(x,y)
     rval
  }

  // Subtyping on universal arrows
//   private def subtypeUAInner(s: ArrowType, t: ArrowType): Boolean = {
// //    println("subtypeUAInner:\n   " + s + "[" + getStaticParams(s) + "]\n   " + t + "[" + getStaticParams(t) + "]")
//     subUA(normalizeUA(alphaRenameTypeSchema(s, ta.env).asInstanceOf[ArrowType]),
//           normalizeUA(alphaRenameTypeSchema(t, ta.env).asInstanceOf[ArrowType]))
//   }

  private def subtypeUAInner(s: ArrowType, t: ArrowType): Boolean = {
//    println("subtypeUAInner:\n   " + s + "[" + getStaticParams(s) + "]\n   " + t + "[" + getStaticParams(t) + "]")
    subUA(normalizeUA(alphaRenameTypeSchema(s, ta.env).asInstanceOf[ArrowType]),
          normalizeUA(alphaRenameTypeSchema(t, ta.env).asInstanceOf[ArrowType]))
  }

  // Subtyping on universal arrows with distinct parameters  
  protected def subUA(s: ArrowType, t: ArrowType): Boolean = {
//    println("subUA:\n   " + s + "[" + getStaticParams(s) + "]\n   " + t + "[" + getStaticParams(t) + "]")
   (s, t) match {
    // t has static parameters
    case (s, t) if !t.getInfo.getStaticParams.isEmpty =>
      /* Extend the type analyzer with the static parameters
       * from t. Then strip t of it's type parameters to get t'
       * and call lteq(s,t') */
      val tsa = extend(getStaticParams(t), getWhere(t))
      val tt = clearStaticParams(t).asInstanceOf[ArrowType]      // replaceTypeParametersWithInferenceVariables(t).asInstanceOf[ArrowType]
      tsa.subUA(s, tt)
    // s has static parameters and t does not
    case (s, t) if !s.getInfo.getStaticParams.isEmpty =>
      /* Try and infer an instantiation sigma of s such that 
       * sigma(s) <: t */
      val nta = ta.extend(getStaticParams(s), getWhere(s))
      def constraintMaker(ss: Type, m: Map[Op, Op]) = {
//        println("constraintmaker:" + typeToString(ss) + " and " + typeToString(t))
        nta.subtype(ss, t)
      }
      val helperResult = inferStaticParamsHelper(s, constraintMaker, true, true)
//       println("Static params helper for subUA says: " + helperResult)
      !helperResult.isEmpty
    // neither has static parameters; use normal subtyping
    case (s, t) => ta.lteq(s, t)
  }}
  
  def subtypeED(x: Type, y: Type): Boolean = {
     val rval = if (x == y)
           true
         else if (cacheSchemaSubtypes) ta.answered("subtypeED", x, y)(subtypeEDInner(x, y))
         else subtypeEDInner(x,y)
     rval
  }

  // Subtyping for existential domains
  private def subtypeEDInner(s: Type, t: Type): Boolean =
    // Without static parameters the two are types, and this is subtyping.
    if (getStaticParams(s).isEmpty && getStaticParams(t).isEmpty && getWhere(s).isEmpty && getWhere(t).isEmpty) ta.lteq(s, t)
    else subtypeEDGeneric(s, t)

  private def subtypeEDGeneric(s: Type, t: Type): Boolean = {
    val arn1 = alphaRenameTypeSchema(s, ta.env)
    val arn2 = alphaRenameTypeSchema(t, ta.env)
    val tsa1 = this.extend(getStaticParams(arn1), getWhere(arn1))
    val tsa12 = tsa1.extend(getStaticParams(arn2), getWhere(arn2))
    tsa12.subED(tsa12.normalizeED(arn1), tsa12.normalizeED(arn2))
  }

  private def subED(s: Type, t: Type): Boolean = !subEDsolution(s, t).isEmpty

  // At this point, the types should have been alpha-renamed if necessary so that type parameters do not conflict.
  def subEDsolution(s: Type, t: Type): Option[(Type, List[StaticArg])]  =  {
//    println("subED:\n   " + s + "[" + getStaticParams(s) + "]\n   " + t + "[" + getStaticParams(t) + "]")
    val result = (s,t) match {
    // t has static parameters
    case (s,t) if !s.getInfo.getStaticParams.isEmpty =>
      /* Extend the type analyzer with the static parameters
       * from s. Then strip s of it's type parameters to get s'
       * and call lteq(s',t) */
      val tsa = extend(getStaticParams(s), getWhere(s))
      val ss = clearStaticParams(s)
      tsa.subEDsolution(ss, t)
    // t has a boolean static parameter, for which there is no inference variable: its
    // argument is a boolean that s names, or any where t names the parameter nowhere
    case (s, t) if getStaticParams(t).exists(_.getKind.isInstanceOf[KindBool]) =>
      val i = getStaticParams(t).indexWhere(_.getKind.isInstanceOf[KindBool])
      val (before, p :: after) = getStaticParams(t).splitAt(i)
      booleansIn(s).view.map(b => {
        val arg = NF.makeBoolArg(NU.getSpan(p), b, p.isLifted)
        val at = new StaticTypeReplacer(toJavaList(List(p)), toJavaList(List[StaticArg](arg)))
        val rest = insertStaticParams(at.replaceIn(clearStaticParams(t)), (before ++ after).map(at.replaceStaticParam(_)))
        subEDsolution(s, rest).map { case (u, args) => (u, args.patch(i, List(arg), 0)) }
      }).find(_.isDefined).flatten
    // s has static parameters and t does not
    case (s, t) if !t.getInfo.getStaticParams.isEmpty =>
      /* Try and infer an instantiation sigma of t such that 
       * s <: sigma(t) */
      val nta = ta.extend(getStaticParams(t), getWhere(t))
      def constraintMaker(tt: Type, m: Map[Op, Op]) = nta.subtype(s, tt)
      val helperResult = inferStaticParamsHelper(t, constraintMaker, true, true)
//      println("Static params helper for subED says: " + helperResult)
      helperResult
    // neither has static parameters; use normal subtyping
    case (s,t) => if (ta.lteq(s, t)) Some((t, List[StaticArg]())) else None
  }
//  println("subED returns " + result)
  result }
  
  /** The boolean static arguments that t holds; true where it holds none. */
  private def booleansIn(t: Type): List[BoolExpr] = {
    val found = new scala.collection.mutable.LinkedHashSet[BoolExpr]()
    object booleans extends Walker {
      override def walk(node: Any): Any = node match {
        case SBoolArg(_, _, b) => found += b; node
        case _ => super.walk(node)
      }
    }
    booleans(t)
    if (found.isEmpty) List(NF.makeBoolBase(NU.getSpan(t), false, true)) else found.toList
  }

  def equivalentED(s: Type, t: Type) = {
    val sr = alphaRenameTypeSchema(s, ta.env)
    val tr = alphaRenameTypeSchema(t, ta.env)
//    println("equivalentED: s = " + typeToString(s) + ", t = " + typeToString(t) + ", sr = " + typeToString(sr) + ", tr = " + typeToString(tr))
    val newtsa = this.extend(getStaticParams(sr), getWhere(sr)).extend(getStaticParams(tr), getWhere(tr))
    newtsa.eqED(newtsa.normalizeED(sr), newtsa.normalizeED(tr))
  }
    
  private def eqED(s: Type, t: Type) = 
    subED(s, t) && subED(t, s)
  
  // Normalizes existential domains using exclusion as in the paper
  def normalizeED(e: Type, debug:Boolean = false): Type = {
    val tmp = reduceED(e, debug)
    if (debug)
      println(""+tmp)
    tmp.getOrElse(return e)._1
  }
  
  // Normalizes universal arrows using exclusion as in the paper
  def normalizeUA(u: ArrowType): ArrowType = {
//    println("normalizeUA: " + u + "[" + getStaticParams(u) + "]")
    val e = makeDomainFromArrow(u)
    val (ne, s) = reduceED(e).getOrElse(return u)
    val sp = getStaticParams(ne)
    val result = insertStaticParams(ta.extend(sp, None).normalize(s(clearStaticParams(u))), sp).asInstanceOf[ArrowType]
//    println("normalizeUA result: " + result + "[" + getStaticParams(result) + "]")
    result
  }
  
  // The meet of two existential types
  def meetED(x: Type, y: Type, debug:Boolean = false): Type = {
    val ax = alphaRenameTypeSchema(x, ta.env)
    val ay = alphaRenameTypeSchema(y, ta.env)
    val xp = getStaticParams(ax)
    val yp = getStaticParams(ay)
    assert((xp intersect yp).isEmpty)
    
    // Create the ugly meet.
    val meet = insertStaticParams(makeIntersectionType(Set(clearStaticParams(ax), clearStaticParams(ay))),
                                  xp ++ yp)
    // Try to reduce this existential type.
    val result = normalizeED(meet, debug)
    if (debug)
       println("The \"ugly meet\" of " + x + " aka " + ax + " and " + y + " aka " + ay + " is " + typeToString(meet) + ", which normalizes to " + typeToString(result))
    result
  }
  
    // The meet of two existential types
  def joinED(x: Type, y: Type): Type = {
    val ax = alphaRenameTypeSchema(x, ta.env)
    val ay = alphaRenameTypeSchema(y, ta.env)
    val xp = getStaticParams(ax)
    val yp = getStaticParams(ay)
    assert((xp intersect yp).isEmpty)
    
    // Create the ugly join.
    val join = insertStaticParams(makeUnionType(Set(clearStaticParams(ax), clearStaticParams(ay))),
                                  xp ++ yp)
//     println("The \"ugly join\" of " + typeToString(x) + " aka " + typeToString(ax) + " and " + typeToString(y) + " aka " + typeToString(ay) + " is " + typeToString(join))
    // Try to reduce this existential type.
    val result = normalizeED(join)
//     println("The \"ugly join\" of " + x + " aka " + ax + " and " + y + " aka " + ay + " is " + join + ", which normalizes to " + result)
    result
  }
  
  /**
   * Checks if two types `s` and `t` are syntactically equivalent. If either
   * type has static parameters, then the `syntacticEqGeneric` method is called.
   * Otherwise, a simply equality check is performed on the types.
   */
  def syntacticEq(s: Type, t: Type): Boolean =
    if (!s.getInfo.getStaticParams.isEmpty() || !t.getInfo.getStaticParams.isEmpty())
      syntacticEqGeneric(s, t)
    else
      s == t
  
  /**
   * Checks if two type schema `s` and `t` are syntactically equivalent under
   * alpha renaming: `t`, its static params renamed to those of `s`, is `s` with
   * its static params, their bounds and its where clause, and the other way
   * round, so that a name which one of the two uses without binding it is not
   * read as the other's static param.
   */
  protected def syntacticEqGeneric(s: Type, t: Type): Boolean = {
    val s_sp = getStaticParams(s)
    val t_sp = getStaticParams(t)

    // Whether `x`, its static params `from` renamed to `to`, is `y`.
    def renamedIs(x: Type, from: List[StaticParam], to: List[StaticParam], y: Type) = {
      val renaming = from.map(_.getName).zip(to.map(_.getName)).filter { case (a, b) => a != b }
      (if (renaming.isEmpty) x else alphaRename(renaming, x)) == y
    }

    // A static param's equality does not read whether it is lifted from the declaring trait.
    equalKinds(s_sp, t_sp) && s_sp.map(_.isLifted) == t_sp.map(_.isLifted) &&
      renamedIs(t, t_sp, s_sp, s) && renamedIs(s, s_sp, t_sp, t)
  }
  
  /**
   * Remove any duplicates so that every type is syntactically different from
   * every other type.
   */
  def removeDuplicates(ts: List[Type]): List[Type] = ts match {
    case Nil | List(_) => ts
    case _ =>
      // Two syntactically equivalent types have one outline, so a type is compared only with
      // the kept types of its outline, not with every type before it.
      val kept = new scala.collection.mutable.HashMap[Int, List[Type]]()
      ts.filter { s =>
        val o = outline(s)
        val alike = kept.getOrElse(o, Nil)
        if (alike.exists(t => syntacticEq(t, s))) false
        else { kept(o) = alike :+ s ; true }
      }
  }

  /* A number that depends only on what syntacticEq compares and no renaming of static
   * parameters changes: the names of t's traits and the shape in which t holds them, with
   * every variable, every static argument other than a type and every other kind of type
   * read alike. */
  private def outline(t: Type): Int = {
    def all(ts: List[Type]) = ts.foldLeft(ts.size)((h, x) => 31 * h + outline(x))
    t match {
      case STraitType(_, n, args, _) =>
        args.foldLeft(n.getText.hashCode)((h, a) => 31 * h + (a match {
          case STypeArg(_, _, x) => outline(x)
          case _ => 1 }))
      case STupleType(_, es, vt, _) => 31 * all(es) + all(vt.toList)
      case SArrowType(_, d, r, _, _, _) => 37 * outline(d) + outline(r)
      case _ => 7
    }
  }
  
  /** Remove syntactically equivalent duplicates and take the intersection. */
  def duplicateFreeIntersection(ts: List[Type]): Type =
    NF.makeMaybeIntersectionType(toJavaList(removeDuplicates(ts)))
    
  
  def extend(params: List[StaticParam], where: Option[WhereClause]) =
    new TypeSchemaAnalyzer()(ta.extend(params, where))


  def replaceTypeParametersWithInferenceVariables(ty: Type): Type = {
    val spd = getStaticParams(ty)
    val e = insertStaticParams(ta.extend(spd, getWhere(ty)).normalize(clearStaticParams(ty)), spd)
    val sp = getStaticParams(e)
    val ia = sp.map(s => NF.make_InferenceVarType(NU.getSpan(s)))
    // a parameter named by an identifier is read as an inference variable; an opr
    // parameter names an operator, not a type, and stays itself, as in reduceED
    val temp = (sp, ia).zipped.flatMap{
      case (SStaticParam(info, _, n: Id, _, _, _, _, _, _), i) =>       // TODO: variance needs to be addressed
        Some((NF.makeVarType(info.getSpan, n), i))
      case _ => None
    }
    val vi: Type => Type = liftSubstitution(Map[VarType, Type](temp.toSeq:_*))
    vi(clearStaticParams(e))
  }

  //TODO: FIX OP Params
  /**
   * Reduce the existential type `exType` to another existential type. For
   * more details, see Section 5.3 of our paper and the "Existential
   * reduction" definition.
   */
  private def reduceED(ed: Type, debug:Boolean=false): Option[(Type, Type => Type)] = {
//    println("reduceED on " + typeToString(ed) + "[[" + getStaticParams(ed) + "]]")
    // Insert inference variables for type parameters
    val spd = getStaticParams(ed)
    val e = insertStaticParams(ta.extend(spd, None).normalize(clearStaticParams(ed)), spd)
    val sp = getStaticParams(e)
    val ia = sp.map(s => NF.make_InferenceVarType(NU.getSpan(s)))
    val temp = (ia, sp).zipped.flatMap{
      case (i, SStaticParam(info, _, n: Id, _, _, _, _, _, _)) =>       // TODO: variance needs to be addressed
        Some((i, NF.makeVarType(info.getSpan, n)))
      case _ => None
    }
    val iv: Type => Type = liftSubstitution(Map[_InferenceVarType, Type](temp.toSeq:_*))
    val vi: Type => Type = liftSubstitution(Map[VarType, Type](temp.map(x =>(x._2, x._1)).toSeq:_*))
    val ie = vi(clearStaticParams(e))
    // Check under what conditions ie is (possibly) not equivalent to Bottom
    // Note that the notEquivalent method in ta is neccessarily not equivalent and is not the same
    // Add bounds (even if we can't use them very well yet)
    val ubConjuncts = (ia, sp).zipped.flatMap{
      case (i, SStaticParam(_, _,  _, _, p, _, _, _:KindType, _)) =>      // TODO: variance needs to be addressed
        Some(upperBound(i, ta.meet(p.map(vi))))
      case _ => None
    }
    val ub = and(ubConjuncts)
    if (debug) {
       println("reduceED:")
       println("   e[sp] = " + e + "[" + sp + "]")
       println("   ia = " + ia)
       println("   ie = " + ie)
       println("   ubConjuncts = " + ubConjuncts)
       println("   ub = " + ub)
    }
    val ieNotBottom = negate(ta.equivalent(ie, BOTTOM))
    val c = and(ieNotBottom, ub)
    if (debug) {
       println("   ieNotBottom = " + ieNotBottom)
       println("    c = " + c)
    }
    val (nc, ts, os, ns) = unifyWithDebug(c, debug).getOrElse(return None)
    if (debug) {
       println("   nc = " + nc)
       println("   ts = " + ts)
       println("   os = " + os)
       println("   ns = " + ns)
    }
    val nub = cMap(ub, ts, os, ns)
    val nieNotBottom = cMap(ieNotBottom, ts, os, ns)
    if (debug) {
       println("   nub = " + nub)
       println("   nieNotBottom = " + nieNotBottom)
    }
//    if (implies(nub, nc)) {                   // GLS 2/10/12: broken
    if (impliesWithDebug(and(nub, nieNotBottom), nc, debug)) {   // GLS 2/10/12: alternatively, strip occurrences of BottomType out of nu slots of nc, leaving only upper bounds?
      // Need conjugate s by the map that sends static args to inference variables
      val sub = iv compose ts compose vi
      val nsp = boundsSubstitution(sub, sp).getOrElse{return None}
//       println("nsp = " + nsp)
      // Make a new existential type.
      val nty = insertStaticParams(ta.extend(nsp, None).normalize(sub(clearStaticParams(e))), nsp)
//       println("reduceED result: " + nty + "[" + getStaticParams(nty) + "]")
      Some((nty, sub))
    }
    else {
      if (debug)
       println("reduceED produces None")
      None
    }
  }

  /**
   * Whether the existential type `ed` has no instance but Bottom: the first premise
   * of reduceED, the constraint under which its body, each type parameter read as an
   * inference variable, is not equivalent to Bottom, is False, so no instantiation
   * makes it nontrivial.  An intersection of types that exclude has the extent of
   * Bottom (the paper that reduceED cites, Section 5.3); reduceED cannot unify False
   * and leaves such a type as it is, whose body its own type variables do not show
   * to be Bottom.
   */
  def emptyED(ed: Type): Boolean =
    !getStaticParams(ed).isEmpty &&
    isFalse(negate(ta.equivalent(replaceTypeParametersWithInferenceVariables(ed), BOTTOM)))

  /* t with each type parameter of sp that stands at the top of t (t itself, an element of
   * a tuple, a member of an intersection or union, the parts of a self type, read as the
   * intersection that removeSelf makes of it) replaced by the meet of its declared bounds.
   * Each instance of a parameter is below its bounds, so at every instance the result
   * holds t: where t is not Bottom, neither is the result. A parameter inside a static
   * argument is left as it is. The parameter itself is not kept beside its bounds: an
   * inference variable met with an F-bound that names it sends the constraint solver's
   * implication test (Formula.tImplies and primImp) into a recursion without end. */
  private def withBounds(t: Type, sp: List[StaticParam]): Type = {
    val bs: Map[String, List[Type]] = sp.flatMap {
      case SStaticParam(_, _, n: Id, exts, _, _, _, _: KindType, _) =>
        Some((n.getText, exts.filter(b => !b.isInstanceOf[AnyType]).map(_.asInstanceOf[Type])))
      case _ => None
    }.toMap
    def top(x: Type): Type = x match {
      case v@SVarType(_, n, _) => bs.get(n.getText) match {
        case Some(b) if !b.isEmpty => NF.makeMaybeIntersectionType(toJavaList(b))
        case _ => v
      }
      case STupleType(i, es, vt, ks) => STupleType(i, es.map(top), vt, ks)
      case SIntersectionType(i, es) => SIntersectionType(i, es.map(top))
      case SUnionType(i, es) => SUnionType(i, es.map(top))
      case s: TraitSelfType if !ta.selfComprised(s).isEmpty =>
        NF.makeIntersectionType(toJavaList(List(top(s.getNamed), top(NF.makeMaybeUnionType(toJavaList(ta.selfComprised(s).map(_.asInstanceOf[Type])))))))
      case STraitSelfType(_, named, _) => top(named)
      case _ => x
    }
    top(t)
  }

  /* Whether the existential ed has no instance but Bottom, read with its static parameters'
   * bounds. The constraint is reduceED's, the body off Bottom and the bounds, conjoined
   * with the body's off Bottom where each parameter at its top is read as its bounds
   * (withBounds), each parameter read as an inference variable; the second conjunct is
   * implied by the first, and adds the equalities that only the bounds show. The
   * existential is empty where that constraint is False, or where each disjunct of it
   * forces equalities (the unifier's, which that disjunct implies) under which the body,
   * its parameters merged with their bounds (boundsSubstitution), is below Bottom, or
   * forces equalities that no finite type meets (forcesCycle), which do not unify. A
   * disjunct whose equalities do not unify otherwise, or whose images break a bound, is
   * not read as empty. */
  private def emptyWithBounds(ed: Type): Boolean = {
    val spd = getStaticParams(ed)
    if (spd.isEmpty) return false
    val e = insertStaticParams(ta.extend(spd, None).normalize(clearStaticParams(ed)), spd)
    val sp = getStaticParams(e)
    val ia = sp.map(s => NF.make_InferenceVarType(NU.getSpan(s)))
    val temp = (ia, sp).zipped.flatMap{
      case (i, SStaticParam(info, _, n: Id, _, _, _, _, _, _)) =>
        Some((i, NF.makeVarType(info.getSpan, n)))
      case _ => None
    }
    val iv: Type => Type = liftSubstitution(Map[_InferenceVarType, Type](temp.toSeq:_*))
    val vi: Type => Type = liftSubstitution(Map[VarType, Type](temp.map(x =>(x._2, x._1)).toSeq:_*))
    val body = clearStaticParams(e)
    val ieB = vi(withBounds(body, sp))
    val ubConjuncts = (ia, sp).zipped.flatMap{
      case (i, SStaticParam(_, _,  _, _, p, _, _, _:KindType, _)) =>
        Some(upperBound(i, ta.meet(p.map(vi))))
      case _ => None
    }
    val c = and(List(negate(ta.equivalent(vi(body), BOTTOM)), negate(ta.equivalent(ieB, BOTTOM)), and(ubConjuncts)))
    isFalse(c) || {
      val ds: List[CFormula] = Formula.reduce(c) match {
        case Or(cs) => cs.toList
        case x => List(x)
      }
      ds.forall(d => unify(d) match {
        case None => forcesCycle(d)
        case Some((_, ts, _, _)) =>
          val sub = iv compose ts compose vi
          boundsSubstitution(sub, sp) match {
            case None => false
            case Some(nsp) =>
              val nta = ta.extend(nsp, None)
              noInstance(nsp, nta) || isTrue(nta.subtype(sub(body), BOTTOM))(nta)
          }
      })
    }
  }

  /* Whether a type parameter of sp, read in nta, has bounds that meet only at Bottom. Such
   * a parameter has no instance, since no static argument is Bottom, and neither has an
   * existential that binds it: Box[\T\] for a T bounded by two objects. */
  private def noInstance(sp: List[StaticParam], nta: TypeAnalyzer): Boolean = sp.exists {
    case SStaticParam(_, _, _, bds, _, _, _, _: KindType, _) if bds.size > 1 =>
      isTrue(nta.subtype(nta.meet(bds.map(_.asInstanceOf[Type])), BOTTOM))(nta)
    case _ => false
  }

  /* Whether the conjunction d makes an inference variable equal to a trait type that holds,
   * in a static argument, a variable equal to it, directly or through other such equalities,
   * as #x = #t = Vec[\#t,s\]. No finite type meets such equalities, so d has no solution;
   * the unifier, which makes no fixed-point types, gives d none. The equalities are the
   * unifier's (Formula.getEquality): a type that is both a lower and an upper bound of a
   * variable, the variables among them merged into one class. */
  private def forcesCycle(d: CFormula): Boolean = d match {
    case And(ts, _, _) =>
      def isVar(t: Type) = t.isInstanceOf[_InferenceVarType]
      val cliques: List[Set[Type]] = ts.toList.map { case (k, TPrimitive(pl, _, pu, _, _, _)) =>
        pl.filter(a => pu.exists(b => ta.equiv(a, b))) ++ pu.filter(a => pl.exists(b => ta.equiv(a, b))) + k }
      val classes = cliques.foldLeft(List[Set[Type]]()) { (cs, q) =>
        val (joined, rest) = cs.partition(c => c.exists(t => isVar(t) && q.contains(t)))
        (q ++ joined.flatten) :: rest }
      // The classes whose variables a trait type of class c holds in a static argument.
      def next(c: Set[Type]): List[Set[Type]] = {
        val held: Set[Type] = c.toList.flatMap {
          case STraitType(_, _, args, _) => args.flatMap {
            case STypeArg(_, _, a) => getInferenceVars(a).toList
            case _ => Nil }
          case _ => Nil }.toSet
        classes.filter(o => o.exists(t => isVar(t) && held.contains(t)))
      }
      def cyclic(c: Set[Type], path: List[Set[Type]]): Boolean =
        path.contains(c) || next(c).exists(o => cyclic(o, c :: path))
      classes.exists(c => cyclic(c, Nil))
    case _ => false
  }

  /* The meet of two existential domains, renamed apart and not reduced, is empty by
   * emptyWithBounds. Neither domain having static parameters, it is not. An answer is
   * reused for the same two domains in this analyzer, as subtypeED's is. */
  def meetEmptyWithBounds(x: Type, y: Type): Boolean =
    if (getStaticParams(x).isEmpty && getStaticParams(y).isEmpty) false
    else if (cacheSchemaSubtypes) ta.answered("meetEmptyWithBounds", x, y)(meetEmptyWithBoundsInner(x, y))
    else meetEmptyWithBoundsInner(x, y)

  private def meetEmptyWithBoundsInner(x: Type, y: Type): Boolean = {
    val ax = alphaRenameTypeSchema(x, ta.env)
    val ay = alphaRenameTypeSchema(y, ta.env)
    emptyWithBounds(insertStaticParams(makeIntersectionType(Set(clearStaticParams(ax), clearStaticParams(ay))),
                                       getStaticParams(ax) ++ getStaticParams(ay)))
  }

  /**
   * Map phi onto the given static params to produce a new set of static
   * params. For more details, see the "Bounds substitution" definition
   * on pg. 10 of our paper.
   */
  
  //TODO: FIX THIS FOR OPS
  protected def boundsSubstitution(phi: Type => Type,
                                   sparams: List[StaticParam])
                                   : Option[List[StaticParam]] = {
    import scala.collection.mutable.HashMap
    
    // Create a mapping from type variables in the static params to IMAGES OF their
    // corresponding bounds.
    val varsMap = new HashMap[VarType, List[Type]]
    for (SStaticParam(info, _, x:Id, exts, _, _, _, _:KindType, _) <- sparams)      // TODO: variance needs to be addressed
      varsMap(NF.makeVarType(info.getSpan, x)) = exts.map(phi)
    
//    println("boundsSubstitution on " + sparams)
    // Get the unique vars in the image under phi.
    val imageVars = varsMap.keys.map(phi).filter(_.isInstanceOf[VarType])
                           .toList.distinct.map(_.asInstanceOf[VarType])
//    println("  imageVars = " + imageVars)
    
    // Transfer bounds from the image vars onto the preimage vars to produce
    // a new set of static params.
    val imageSparams = imageVars map { y =>
      
      // For each x that maps to y under phi, collect the image of its bound.
      val ybds = (for ((x, xbds) <- varsMap ; if phi(x) == y) yield xbds)
                   .toList.flatten.map(_.asInstanceOf[BaseType])
      
      // Create the static param for Y <: YBDS.
      NF.makeTypeParam(NU.getSpan(y), y.getName, toJavaList(ybds), none[Type], false)
    }
//    println("  imageSparams = " + imageSparams)
    
    // The bounds are kept as the list they are, each already a BaseType, without
    // Any and duplicates, and never met into one type: the meet of bounds one of
    // which is a trait with a comprises clause can be a union, which a bound
    // list cannot hold, and normalizing it expands that trait into its members.
    val rimageSparams = imageSparams.map{
      case SStaticParam(i, v, x, e, doms, d, a, k:KindType, l) =>
        val bds = removeDuplicates(e.filterNot(_.isInstanceOf[AnyType])).map(_.asInstanceOf[BaseType])
        SStaticParam(i, v, x, bds, doms, d, a, k, l)
      case x => x
    }
//    println("  rimageSparams = " + rimageSparams)
    val rimageTa = ta.extend(rimageSparams, None)
    // Verify that the image environment can prove that each variable's image
    // is a subtype of all its bounds' images, one bound at a time. An image
    // variable is a subtype of each bound it was given above without a proof.
    // Sizes have no bounds; a nat or int parameter is kept as it is, and so are a bool
    // parameter and an opr parameter, which names an operator and is read as no inference variable.
    val sizeSparams = sparams.filter(sp => sp.getKind.isInstanceOf[KindNat] || sp.getKind.isInstanceOf[KindInt] ||
                                           sp.getKind.isInstanceOf[KindOp] || sp.getKind.isInstanceOf[KindBool])
    def declared(y: Type, b: Type) = rimageSparams.exists {
      case SStaticParam(_, _, n, bds, _, _, _, _:KindType, _) =>
        y.isInstanceOf[VarType] && y.asInstanceOf[VarType].getName == n && bds.contains(b)
      case _ => false
    }
    if (varsMap.forall { case (x, xbds) =>
      xbds.forall(b => b.isInstanceOf[AnyType] || declared(phi(x), phi(b)) || rimageTa.lteq(phi(x), phi(b)))
    }) Some(rimageSparams ++ sizeSparams) // Success -- return the image's static params.
    else None             // Failure
  }
}
