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
import com.sun.fortress.compiler.Types.BOTTOM
import com.sun.fortress.compiler.index.ComponentIndex
import com.sun.fortress.compiler.index.{DeclaredMethod => JavaDeclaredMethod}
import com.sun.fortress.compiler.index.FieldGetterOrSetterMethod
import com.sun.fortress.compiler.index.{Functional => JavaFunctional}
import com.sun.fortress.compiler.index.{FunctionalMethod => JavaFunctionalMethod}
import com.sun.fortress.compiler.index.HasSelfType
import com.sun.fortress.compiler.index.TraitIndex
import com.sun.fortress.compiler.index.ObjectTraitIndex
import com.sun.fortress.exceptions.StaticError
import com.sun.fortress.exceptions.TypeError
import com.sun.fortress.nodes._
import com.sun.fortress.nodes_util.{NodeUtil => NU}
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
import com.sun.fortress.useful.Debug

/* All inherited abstract methods in object declarations and
 * object expressions should be defined,
 * with compatible signatures and modifiers.
 */
class AbstractMethodChecker(component: ComponentIndex,
                            unitAnalyzer: TypeAnalyzer)
    extends ExpressionWalker {
  implicit var typeAnalyzer = unitAnalyzer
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

  private def traceObjectDeclMethods(o: ObjectDecl, ms: List[Members.Declaration]) = {
    println(ms.size + " method" + (if (ms.size == 1) "" else "s") + " for object " + o + ":" + o.getHeader.getStaticParams)
    for { (meth, _, tt) <- ms } println(tt + ": " + meth)
  }

  private def checkObjectDeclaration(od: ObjectDecl) = {
    val oldTypeAnalyzer = typeAnalyzer
    val members = Members.of(NU.getName(od).asInstanceOf[Id], typeAnalyzer.traits).get
    var checked = Set[JavaFunctional]()
    // The methods that the object provides, also where the conditions of its conditional extends entries hold.
    for (reading <- members.readings) {
      typeAnalyzer = reading.analyzer
      val methods = for (n <- members.names.toList ; d <- reading.named(n).provided) yield (n, d)
      // traceObjectDeclMethods(od, methods.map(_._2))
      checkImplemented(od, members, methods, checked)
      checked ++= methods.map(_._2._1)
    }
    typeAnalyzer = oldTypeAnalyzer
  }

  /* Each abstract method among the methods, which the object provides, each with its name there,
   * that is not among those checked before must be covered by the object's concrete ones. */
  private def checkImplemented(od: ObjectDecl, members: Members, methods: List[(IdOrOp, Members.Declaration)],
                               checked: Set[JavaFunctional]) = {
    val tth = od.getHeader
    val tsa = new TypeSchemaAnalyzer()(typeAnalyzer)
    // In the order of their declarations, as the errors and the notes below give them.
    val byPlace = methods.filter(x => members.parameters(x._2).isDefined).sortWith((x, y) => providedBefore(x._2, y._2))
    val concreteMethods = byPlace.filter(x => x match { case (_, (meth, _, tt)) =>
      !isAbstractMethod(meth, tt)})
    // For each abstract method, check to see whether it is covered by one or more concrete definitions.
    for ((name, d@(meth, _, tt)) <- byPlace) {
      if (isAbstractMethod(meth, tt) && !checked(meth)) {
        val thisDomain = members.parameters(d).get
	val relevantConcreteMethods = concreteMethods.filter(x => x match { case (name2, (meth2, _, _)) =>
            (name2 == name) && (meth.asInstanceOf[HasSelfType].selfPosition == meth2.asInstanceOf[HasSelfType].selfPosition)})
        val concreteMethodsAndDomains = relevantConcreteMethods.map(x => (x._2._1, members.parameters(x._2).get))
        val moreSpecificConcreteMethodsAndDomains = concreteMethodsAndDomains.filter(x => x match { case (meth2, dom2) => tsa.subtypeED(dom2, thisDomain)})
        val domainList = moreSpecificConcreteMethodsAndDomains.map(x => x match { case (concMeth, domain) => domain }).toList
        val domainUnion = domainList.fold(BOTTOM)(tsa.joinED)
        if (!tsa.subtypeED(thisDomain, domainUnion) && !coveredByParts(thisDomain, domainList)) {
	  if (Debug.isOnFor(1, Debug.Type.CHECKER)) {
	    // Not Scala's println, which keeps the stream that System.out was at its first use in the JVM.
	    System.out.println("\nThis domain: " + thisDomain)
	    System.out.println("Concrete methods and domains: " + concreteMethodsAndDomains)
	    System.out.println("More specific concrete methods and domains: " + moreSpecificConcreteMethodsAndDomains)
	    System.out.println("Domain union of " + domainList + " is " + domainUnion)
	    // GLS 5/30/12 The following println produces a lousy message because the bounds of any method type parameters are not printed, and that matters.
  	    System.out.println("Domain " + thisDomain + " is not a subtype of " + domainUnion)
	  }
	  error(NU.getSpan(od),
		"The inherited abstract method " + meth.asInstanceOf[HasSelfType].ast + " from the trait " + tt +
		"\n    has no concrete implementation in the object " + tth.getName +
		" in component " + componentName + ".")
        }
      }
    }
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

  private def traceObjectExprMethods(o: ObjectExpr, ms: List[Members.Declaration]) = {
    println(ms.size + " method" + (if (ms.size == 1) "" else "s") + " for object expression " + o)
    for { (meth, _, tt) <- ms } println(tt + ": " + meth)
  }

  // This doesn't work, but the eventual plan is to lift all object expressions to become top-level objects with generated names.
  private def checkObjectExpression(oe: ObjectExpr, members: Members) = {
    // An object expression does not have static parameters, so no need to make a new TypeAnalyzer.
    val tth = oe.getHeader
    val methods = toListFromImmutable(members.all)
    // traceObjectExprMethods(oe, methods)
    // If any method inherited and not overridden is abstract,
    // then there was a failure to provide a concrete definition.
    for ((meth, _, tt) <- methods) {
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
        val members = Members.ofExpression(IndexBuilder.buildObjectExprIndex(o), typeAnalyzer)
        checkObjectExpression(o, members)
        val inheritedNames: Set[IdOrOpOrAnonymousName] = members.names.filter(members.all(_).exists(!members.isOwn(_))).toSet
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
