/*******************************************************************************
    Copyright 2009,2011, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

 ******************************************************************************/

package com.sun.fortress.scala_src.typechecker

import _root_.java.util.ArrayList
import scala.collection.Map
import scala.collection.Set
import scala.collection.mutable.HashMap
import scala.collection.mutable.HashSet
import scala.Iterator._
import edu.rice.cs.plt.collect.Relation
import com.sun.fortress.compiler.GlobalEnvironment
import com.sun.fortress.compiler.Types.BOTTOM
import com.sun.fortress.compiler.index.ComponentIndex
import com.sun.fortress.compiler.index.{DeclaredMethod => JavaDeclaredMethod}
import com.sun.fortress.compiler.index.FieldGetterOrSetterMethod
import com.sun.fortress.compiler.index.{Functional => JavaFunctional}
import com.sun.fortress.compiler.index.{FunctionalMethod => JavaFunctionalMethod}
import com.sun.fortress.compiler.index.HasSelfType
import com.sun.fortress.compiler.index.TraitIndex
import com.sun.fortress.compiler.index.ObjectTraitIndex
import com.sun.fortress.compiler.typechecker.StaticTypeReplacer
import com.sun.fortress.exceptions.StaticError
import com.sun.fortress.exceptions.TypeError
import com.sun.fortress.nodes._
import com.sun.fortress.nodes_util.{NodeUtil => NU}
import com.sun.fortress.nodes_util.{NodeFactory => NF}
import com.sun.fortress.nodes_util.Span
import com.sun.fortress.scala_src.nodes._
import com.sun.fortress.scala_src.overloading.OverloadingOracle
import com.sun.fortress.scala_src.typechecker.Formula._
import com.sun.fortress.scala_src.types.TypeAnalyzer
import com.sun.fortress.scala_src.types.TypeSchemaAnalyzer
import com.sun.fortress.scala_src.types.TypeAnalyzerUtil
import com.sun.fortress.scala_src.useful.ExpressionWalker
import com.sun.fortress.scala_src.useful.Iterators._
import com.sun.fortress.scala_src.useful.Lists._
import com.sun.fortress.scala_src.useful.Options._
import com.sun.fortress.scala_src.useful.Sets._
import com.sun.fortress.scala_src.useful.SNodeUtil._
import com.sun.fortress.scala_src.useful.STypesUtil._

/* All inherited abstract methods in object declarations and
 * object expressions should be defined,
 * with compatible signatures and modifiers.
 */
class AbstractMethodChecker(component: ComponentIndex,
                            globalEnv: GlobalEnvironment)
    extends ExpressionWalker {
  implicit var typeAnalyzer = TypeAnalyzer.make(new TraitTable(component, globalEnv))
  var errors = List[StaticError]()
  val componentName = component.ast.getName
  private def error(loc: Span, msg: String) =
    errors = errors ::: List(TypeError.make(msg, loc))

  def check() = {
    // check object declarations
    for (tc <- component.typeConses.values) {
      tc match { case oi: ObjectTraitIndex => checkObjectDeclaration(oi.ast.asInstanceOf[ObjectDecl])
                 case _ =>
               }
    }
    // check object expressions
    walk(component.ast)
    errors
  }

  private def traceObjectDeclMethods(o: ObjectDecl, ms: Relation[IdOrOpOrAnonymousName, (JavaFunctional, StaticTypeReplacer, TraitType)]) = {
    println(ms.size + " method" + (if (ms.size == 1) "" else "s") + " for object " + o + ":" + o.getHeader.getStaticParams)
    for { (meth, _, tt) <- ms.secondSet } println(tt + ": " + meth)
  }

  private def checkObjectDeclaration(od: ObjectDecl) = {
    val tth = od.getHeader
    val fakeArgs = staticParamsToArgs(tth.getStaticParams)
    val tt = NF.makeTraitTypeForScala(tth.getName.asInstanceOf[Id], fakeArgs)
    val oldTypeAnalyzer = typeAnalyzer
    // Add static parameters of the enclosing trait or object
    typeAnalyzer = typeAnalyzer.extend(toList(tth.getStaticParams), None)
    // the methods the object provides, by the traits chapter's inheritance: an abstract
    // method that a declaration with the modifier override overrides is not inherited
    val methods = providedMethods(tt, allMethods(tt, typeAnalyzer), typeAnalyzer, d => d match {
      case (meth, str, _) => makeArrowWithoutSelfFromFunctional(meth).map(_ => str.replaceIn(domainApart(meth))) })
    // traceObjectDeclMethods(od, methods)
    val tsa = new TypeSchemaAnalyzer()(typeAnalyzer)
    // In the order of their declarations, as the errors and the notes below give them.
    val byPlace = methods.secondSet.toList.sortWith(providedBefore)
    val concreteMethods = byPlace.filter(x => x match { case (meth, _, tt) => 
      !isAbstractMethod(meth, tt)})
    // For each abstract method, check to see whether it is covered by one or more concrete definitions.
    for ((meth, str, tt) <- byPlace) {
      if (isAbstractMethod(meth, tt)) {
        val thisDomain = str.replaceIn(domainApart(meth))
	val relevantConcreteMethods = concreteMethods.filter(x => x match { case (meth2, _, _) =>
            (meth2.name == meth.name) && (meth.asInstanceOf[HasSelfType].selfPosition == meth2.asInstanceOf[HasSelfType].selfPosition)})
        val concreteMethodsAndDomains = relevantConcreteMethods.map(x => x match { case (meth2, str2, _) =>
            (meth2, str2.replaceIn(domainApart(meth2)))}).toList
        val moreSpecificConcreteMethodsAndDomains = concreteMethodsAndDomains.filter(x => x match { case (meth2, dom2) => tsa.subtypeED(dom2, thisDomain)})
        val domainList = moreSpecificConcreteMethodsAndDomains.map(x => x match { case (concMeth, domain) => domain }).toList
        val domainUnion = domainList.fold(BOTTOM)(tsa.joinED)
        if (!tsa.subtypeED(thisDomain, domainUnion) && !coveredByParts(thisDomain, domainList)) {
	  // Not Scala's println, which keeps the stream that System.out was at its first use in the JVM.
	  System.out.println("\nThis domain: " + thisDomain)
	  System.out.println("Concrete methods and domains: " + concreteMethodsAndDomains)
	  System.out.println("More specific concrete methods and domains: " + moreSpecificConcreteMethodsAndDomains)
	  System.out.println("Domain union of " + domainList + " is " + domainUnion)
	  // GLS 5/30/12 The following println produces a lousy message because the bounds of any method type parameters are not printed, and that matters.
  	  System.out.println("Domain " + thisDomain + " is not a subtype of " + domainUnion)
	  error(NU.getSpan(od),
		"The inherited abstract method " + meth.asInstanceOf[HasSelfType].ast + " from the trait " + tt +
		"\n    has no concrete implementation in the object " + tth.getName +
		" in component " + componentName + ".")
        }
      }
    }
    typeAnalyzer = oldTypeAnalyzer
  }

  // the bounds of walk's search for a cover (OverloadedFunction.OVERLAP_STEPS, OVERLAP_PARTS)
  private final val COVER_STEPS = 10000
  private final val COVER_PARTS = 4096

  /* Whether the covering domains, below the abstract method's domain, together cover it
   * through comprises clauses read at the level of values, as walk's Constructor.definedBelow
   * reads a cover: each position of the domain, a tuple without static parameters, is split
   * into parts through the comprises clauses of its type, a part split only while some
   * covering domain's type at that position does not hold it, and every combination of
   * parts across the positions must lie inside one covering domain. A search that meets a
   * cycle, or goes beyond walk's bounds on steps and on combinations, does not cover. */
  private def coveredByParts(domain: Type, covers: List[Type]): Boolean = {
    def elements(t: Type): Option[List[Type]] = t match {
      case tt: TupleType if !hasStaticParams(tt) && tt.getVarargs.isNone && tt.getKeywords.isEmpty =>
        Some(toListFromImmutable(tt.getElements))
      case _ => None
    }
    val dm = elements(domain) match { case Some(ds) => ds; case None => return false }
    val n = dm.size
    val cs = covers.map(c => elements(c) match {
      case Some(es) if es.size == n => es
      case _ => return false })
    if (cs.isEmpty) return false
    val steps = Array(COVER_STEPS)
    // parts whose union holds every value of t: t itself when it is below the type of every
    // covering domain at its position, or has no comprises clause; otherwise the parts of
    // each type its clause lists. None where the search meets a cycle or runs out of steps.
    def parts(t: Type, at: List[Type], path: List[Type]): Option[List[Type]] = {
      steps(0) -= 1
      if (steps(0) < 0) return None
      val clause = t match {
        case tt: TraitType if !at.forall(a => typeAnalyzer.lteq(t, a)) => typeAnalyzer.comprisedTypes(tt)
        case _ => None }
      clause match {
        case None => Some(List(t))
        case Some(listed) =>
          if (path.contains(t)) return None
          var res = List[Type]()
          for (c <- listed) parts(c, at, t :: path) match {
            case Some(sub) => res = res ::: sub
            case None => return None }
          Some(res)
      }
    }
    var combinations = 1L
    val ps = (0 until n).toList.map(i => {
      val pi = parts(dm(i), cs.map(_(i)), Nil) match { case Some(p) => p; case None => return false }
      combinations *= pi.size
      if (combinations > COVER_PARTS) return false
      pi })
    // every combination of parts, one from each position, inside one covering domain
    def inside(chosen: List[Type], c: List[Type]): Boolean =
      chosen.zip(c).forall(p => typeAnalyzer.lteq(p._1, p._2))
    def all(i: Int, chosen: List[Type]): Boolean =
      if (i == n) cs.exists(c => inside(chosen.reverse, c))
      else ps(i).forall(p => all(i + 1, p :: chosen))
    all(0, Nil)
  }

  /* The domain of an inherited method, without self, as a type schema over the method's
   * own static parameters, each whose name is a static parameter of the object being
   * checked renamed apart, so that the arguments the replacer puts in place of the
   * declaring trait's parameters are not captured, as the overloading checker's
   * ownStaticParamsApart does; the declaring trait's parameters are left to the replacer.
   * A constraint of the method's where clause on its own static parameter bounds it, as a
   * bound in its header does (P-151), as the overloading checker reads it. */
  private def domainApart(f: JavaFunctional): Type = {
    // TRIAL takes: self keeps its place, at one type for every declaration
    val a = f match {
      case m: JavaFunctionalMethod =>
        val SArrowType(i, d, r, e, io, mi) = makeArrowFromFunctional(f, true).get
        SArrowType(i, d match {
          case STupleType(ti, es, v, k) => STupleType(ti, es.updated(m.selfPosition, com.sun.fortress.compiler.Types.ANY), v, k)
          case _ => com.sun.fortress.compiler.Types.ANY }, r, e, io, mi)
      case _ => makeArrowWithoutSelfFromFunctional(f).get }
    val own = toListFromImmutable(OverloadingChecker.boundedStaticParameters(f, false))
    val env = typeAnalyzer.env
    val taken = own.map(_.getName.getText).toSet
    val clash = own.filter(p => env.contains(p.getName))
    if (clash.isEmpty) return insertStaticParams(a.getDomain, own)
    val subst: List[(IdOrOp, IdOrOp)] = clash.map { p =>
      val n = p.getName
      val fresh = Iterator.from(1).map(i => NF.makeId(NU.getSpan(n), n.getText + "$" + i))
                          .find(m => !env.contains(m) && !taken.contains(m.getText)).get
      (n, fresh) }
    // every own parameter's bounds are renamed, so that a bound naming a renamed parameter names it still
    val renamed = own.map(p => {
      def bounds = toJavaList(toListFromImmutable(p.getExtendsClause).map(b => alphaRename(subst, b).asInstanceOf[BaseType]))
      subst.find(_._1 == p.getName) match {
        case Some((_, m)) => NF.makeStaticParam(p, m.asInstanceOf[Id], bounds)
        case None => p.getName match {
          case n: Id if !p.getExtendsClause.isEmpty => NF.makeStaticParam(p, n, bounds)
          case _ => p }
      } })
    insertStaticParams(alphaRename(subst, a.getDomain).asInstanceOf[Type], renamed)
  }

  private def traceObjectExprMethods(o: ObjectExpr, ms: Relation[IdOrOpOrAnonymousName, (JavaFunctional, StaticTypeReplacer, TraitType)]) = {
    println(ms.size + " method" + (if (ms.size == 1) "" else "s") + " for object expression " + o)
    for { (meth, _, tt) <- ms.secondSet } println(tt + ": " + meth)
  }

  // This doesn't work, but the eventual plan is to lift all object expressions to become top-level objects with generated names.
  private def checkObjectExpression(oe: ObjectExpr) = {
    // An object expression does not have static parameters, so no need to make a new TypeAnalyzer.
    val tth = oe.getHeader
    val methods = allMethodsOfObjectExpr(oe, typeAnalyzer)
    // traceObjectExprMethods(oe, methods)
    // If any method inherited and not overridden is abstract,
    // then there was a failure to provide a concrete definition.
    for ((meth, _, tt) <- methods.secondSet) {
      if (isAbstractMethod(meth, tt)) {
// TODO: Unfortunately, this code does not work properly.  The typechecker needs for object expression types to have names.
//         error(NU.getSpan(oe),
//               "The inherited abstract method " + meth.asInstanceOf[HasSelfType].ast + " from the trait " + tt +
//               "\n    has no concrete implementation in the object expression in component " + componentName + ".")
      }
    }
  }

  override def walk(node:Any):Any = {
    node match {
      case o@SObjectExpr(SExprInfo(span, _, _),
                         STraitTypeHeader(_, _, name, _, _, _, extendsC, _, decls),
                         _) => {
        checkObjectExpression(o)
        val methods = inheritedMethods(extendsC, typeAnalyzer)
        val inheritedNames = toSet(methods.firstSet)
                        .map(_.asInstanceOf[IdOrOpOrAnonymousName])
        for {
          d <- decls;
          if d.isInstanceOf[FnDecl];
          val f = d.asInstanceOf[FnDecl];
          if NU.isFunctionalMethod(NU.getParams(f));
          if !inheritedNames.contains(NU.getName(f))
        } error(NU.getSpan(d),
                "Object expressions should not define any new functional methods.")
      }
      case _ => super.walk(node)
    }
    node
  }

  private def isAbstractMethod(meth: JavaFunctional, tt: TraitType): Boolean = {
    meth match {
      case f: JavaFunctionalMethod => isAbstractFnDecl(f.ast, tt)
      case m: JavaDeclaredMethod => isAbstractFnDecl(m.ast, tt)
      case gs: FieldGetterOrSetterMethod =>
	  if (gs.fnDecl.isSome)
	      isAbstractFnDecl(gs.fnDecl.unwrap, tt)
	  else
	      // A trait's field is an abstract getter, and setter, of which its own component
	      // can say whether it is defined, as for a method below.
	      gs.ast.getMods.isAbstract || (!gs.declarerIsObject && tt.getName.getApiName.isNone)
    }
  }

  private def isAbstractFnDecl(f: FnDecl, tt: TraitType): Boolean = {
    val SFnDecl(_,SFnHeader(_,mods,name,_,_,_,_,_),_,body,_) = f
    /* BUGFIX: http://java.net/jira/browse/PROJECTFORTRESS-3 -- it's the trait
     * that should have no associated API, NOT the method name. */
    mods.isAbstract || ((!body.isDefined) && tt.getName.getApiName.isNone)
  }

}
