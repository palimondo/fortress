/*******************************************************************************
    Copyright 2009,2012, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

 ******************************************************************************/

package com.sun.fortress.scala_src.typechecker

import _root_.java.util.ArrayList
import _root_.java.util.{List => JavaList}
import _root_.java.util.{Set => JavaSet}
import edu.rice.cs.plt.tuple.{Option => JavaOption}
import edu.rice.cs.plt.tuple.{Pair => JavaPair}
import edu.rice.cs.plt.collect.IndexedRelation
import com.sun.fortress.compiler.GlobalEnvironment
import com.sun.fortress.compiler.NamingCzar
import com.sun.fortress.compiler.WellKnownNames
import com.sun.fortress.compiler.index.ApiIndex
import com.sun.fortress.compiler.index.CompilationUnitIndex
import com.sun.fortress.compiler.index.ComponentIndex
import com.sun.fortress.compiler.index.ObjectTraitIndex
import com.sun.fortress.compiler.index.ParametricOperator
import com.sun.fortress.compiler.index.ProperTraitIndex
import com.sun.fortress.compiler.index.TraitIndex
import com.sun.fortress.compiler.index.{Function => JavaFunction}
import com.sun.fortress.compiler.index.{Functional => JavaFunctional}
import com.sun.fortress.compiler.index.{FunctionalMethod => JavaFunctionalMethod}
import com.sun.fortress.compiler.index.{Method => JavaMethod}
import com.sun.fortress.compiler.index.{Variable => JavaVariable}
import com.sun.fortress.compiler.index.DeclaredFunction
import com.sun.fortress.compiler.typechecker.StaticTypeReplacer
import com.sun.fortress.exceptions.InterpreterBug
import com.sun.fortress.exceptions.InterpreterBug.bug
import com.sun.fortress.exceptions.StaticError
import com.sun.fortress.exceptions.TypeError
import com.sun.fortress.nodes._
import com.sun.fortress.nodes_util.MultiSpan
import com.sun.fortress.nodes_util.NodeFactory
import com.sun.fortress.nodes_util.{NodeFactory => NF}
import com.sun.fortress.nodes_util.{NodeUtil => NU}
import com.sun.fortress.nodes_util.Span
import com.sun.fortress.nodes_util.TypeInstances
import com.sun.fortress.parser_util.IdentifierUtil
import com.sun.fortress.repository.ProjectProperties
import com.sun.fortress.scala_src.overloading.OverloadingOracle
import com.sun.fortress.scala_src.overloading.Signature
import com.sun.fortress.scala_src.typechecker.Formula._
import com.sun.fortress.scala_src.types.TypeAnalyzer
import com.sun.fortress.scala_src.useful._
import com.sun.fortress.scala_src.useful.Lists._
import com.sun.fortress.scala_src.useful.Options._
import com.sun.fortress.scala_src.useful.STypesUtil._
import com.sun.fortress.scala_src.useful.Sets._
import com.sun.fortress.scala_src.nodes._

/** Declarations refused for what one of them returns. */
class ReturnTypeError(description: String, location: Span) extends TypeError(description, location)

/* Check the set of overloadings in this compilation unit:
 *
 * For every trait and object, check dotted methods and functional methods, taking inheritance into account
 * Check top-level functions, taking functional methods and top-level variables into account
 * Check local functions, taking local variables into account
 *
 * The following features are not (fully) checked yet:
 *     static parameters
 *     exclusion relationships
 *     varargs parameters
 *     keyword parameters
 */
class OverloadingChecker(compilation_unit: CompilationUnitIndex,
                         globalEnv: GlobalEnvironment) {
    var typeAnalyzer = TypeAnalyzer.make(new TraitTable(compilation_unit, globalEnv))
    val globalOracle = new OverloadingOracle()(typeAnalyzer)
    var errors = List[StaticError]()

    private final val cacheOverloadChecks = ProjectProperties.getBoolean("fortress.analyzer.overload.cache", true)

    private def getFunctionsFromCompilationUnit(index: CompilationUnitIndex,
                                                f: IdOrOpOrAnonymousName)
        : List[Declared] =
      getFunctions(index, f, compilation_unit.isInstanceOf[ComponentIndex])

    private def getFunctions(index: CompilationUnitIndex,
                             f: IdOrOpOrAnonymousName)
        : List[Declared] =
      getFunctions(index, f, false)

    private def getFunctions(index: CompilationUnitIndex,
                             f: IdOrOpOrAnonymousName,
                             onlyConcrete: Boolean)
        : List[Declared] = {
      val fndecls = toSet(index.functions.matchFirst(f)).asInstanceOf[Set[JavaFunctional]]
      val fns = toFunctionArrows(fndecls, onlyConcrete)
      if ( index.variables.keySet.contains(f) )
        index.variables.get(f) match {
          case SDeclaredVariable(lvalue)
               if lvalue.getIdType.unwrap.isInstanceOf[ArrowType] =>
            fns :+ asDeclared(lvalue.getIdType.unwrap.asInstanceOf[ArrowType])
          case _ => fns
        }
      else fns
    }

    private def getFunctionalMethods(index: CompilationUnitIndex, f: IdOrOpOrAnonymousName): List[Declared] = {
        val fndecls = toSet(index.functions.matchFirst(f)).asInstanceOf[Set[JavaFunctional]]
        val fndeclsfiltered = fndecls.filter(f => f.isInstanceOf[JavaFunctionalMethod])
        toFunctionArrows(fndeclsfiltered, false)
    }
    
    private def getDeclaredFunctions(index: CompilationUnitIndex, f: IdOrOpOrAnonymousName): List[Declared] = {
        val fndecls = toSet(index.functions.matchFirst(f)).asInstanceOf[Set[JavaFunctional]]
        val fndeclsfiltered = fndecls.filter(f => f.isInstanceOf[DeclaredFunction])
        toFunctionArrows(fndeclsfiltered, false)
    }    
    
    // The lists that the checks read hold the declarations in the order of their places, by which
    // a refusal names its pair where more than one would do: a set's own order is by identity
    // hashes, which depend on all that the JVM did.

    // in a component (onlyConcrete), the functions with a body and every functional method,
    // abstract ones included, as the Meet Rule for functions judges one beside a function;
    // but an abstract one implemented by a declaration of a subtype with the same parameter
    // types, as checkProvider reads them
    private def toFunctionArrows(set: Set[JavaFunctional], onlyConcrete: Boolean):
        List[Declared] = {
      val arrows = set.filter(s => isFunction(s) &&
                      (!onlyConcrete || isFunctionalMethod(s) || s.asInstanceOf[JavaFunctional].body.isSome))
         .toList.sortWith(declaredBefore).map(f => declared(f, boundedStaticParameters(f, true), t => t))
      def isAbstract(a: Declared) = a.functional.exists(f => isFunctionalMethod(f) && f.body.isNone)
      if (!onlyConcrete || !arrows.exists(isAbstract)) return arrows
      // an abstract one that a functional method of a trait or object extending its
      // declarer implements with the same parameter types: that type has replaced it
      def implements(c: JavaFunctional, a: JavaFunctional) = c match {
        case m: JavaFunctionalMethod => Members.of(m.declaringTrait, typeAnalyzer.traits).exists(
          _.inside.named(m.name).replaced.exists { case (o, p, equal) => equal && (o._1 eq c) && (p._1 eq a) })
        case _ => false }
      arrows.filterNot(a => isAbstract(a) && arrows.exists(c =>
        implements(c.functional.get, a.functional.get) && globalOracle.equiv(a.arrow, c.arrow)))
    }

    // for functional methods, as toMethodArrows reads dotted ones
    private def toFunctionalMethodArrows(set: Iterable[Members.Declaration]): List[Declared] =
      set.filter(p => p match { case (f, _, _) => isFunctionalMethod(f)})
         .toList.sortWith(providedBefore).map(p => p match { case (f, replacer, _) =>
              //TODO: Figure out whether I should get the lifted parameters or not. The original code DID.  I think the answer is NO. 2/21/2012
              val (sparams, apart) = ownStaticParamsApart(f)
              declared(f, sparams, t => replacer.replaceIn(apart(t)))})

    // for dotted methods
    // a getter or setter is a dotted method too (traits.tex, "Method Declarations"): its
    // receiver and, for a setter, its one parameter, as a declared method's are read
    private def toMethodArrows(set: Iterable[Members.Declaration]): List[Declared] =
      set.toList.sortWith(providedBefore).collect { case d@(f, replacer, _)
          if isDeclaredMethod(f) || ((isGetter(f) || isSetter(f)) && f.getReturnType.isSome) =>
        val (sparams, apart) = ownStaticParamsApart(f)
        declared(f, sparams, t => replacer.replaceIn(apart(t)), Some(d._3)) }

    /* A declaration as the overloading rules read it in the unit, trait or object being checked:
     * its arrow type, a dotted method's receiver before its parameters in the domain, and the
     * position of a functional method's self. A varargs parameter is read as one parameter of its
     * type; at reads it at another number of arguments. Two rules read the receiver, or self, at
     * another type than the others:
     * - the exclusion test, at the trait met with its self type, C[\X\] & X, where that comes from
     *   the trait's F-bound: every extender is of that type, since it must be a subtype of the
     *   static argument that it gives (P-157): forExclusion;
     * - the Return Type Rule, for a dotted method, at the plain type that declares it, as the
     *   checked type reaches it (traits.tex, "Method Declarations"): byReceiver. Two dotted
     *   methods whose arrows are equivalent and whose plain receivers are strictly ordered are no
     *   duplicates: the object inherits both, and the one declared lower is the more specific by
     *   its receiver, as where the traits have no self type (lowerByReceiver).
     * least is the least number of arguments that a varargs one takes, the receiver counted, and
     * each the declaration with the varargs type in its domain; none where a dotted method's one
     * parameter has a tuple type, whose elements are read as parameters (tupleParamSpread). */
    private final case class Declared(arrow: ArrowType, self: Option[Int], functional: Option[JavaFunctional],
                                      forExclusion: ArrowType, byReceiver: Option[ArrowType],
                                      least: Option[Int], each: Option[Declared]) {

      /* Its arrow types with other domains; none where there is none for arrow. */
      def withDomains(f: ArrowType => Option[Type]): Option[Declared] = {
        def change(a: ArrowType) = f(a).map(d =>
          NF.makeArrowType(NU.getSpan(a), d, a.getRange, a.getInfo.getStaticParams))
        change(arrow).map(a => copy(arrow = a, byReceiver = byReceiver.flatMap(change),
                                    forExclusion = if (forExclusion eq arrow) a else change(forExclusion).getOrElse(a)))
      }

      /* The number of its parameters. */
      lazy val size: Int = Signature.of(arrow).plain.size

      /* Each of its arguments given to a parameter of its own, as a call of n reads it
       * (overloading.tex, "Applicability for Functionals with Varargs and Keyword Parameters"). */
      def oneByOne(n: Int): Option[Declared] =
        withDomains(Signature.of(_).readings(n).find(!_.whole).map(_.domain))

      /* A varargs one at n arguments; one without a varargs parameter as it is. */
      def at(n: Int): Option[Declared] =
        if (least.forall(_ + 1 == n)) Some(this)
        else each.flatMap(_.oneByOne(n)).map(_.spread.copy(least = least, each = each))

      /* A dotted method's one parameter of a tuple type as its elements (tupleParamSpread). */
      def spread: Declared =
        if (byReceiver.isEmpty) this else withDomains(a => Some(tupleParamSpread(a.getDomain))).getOrElse(this)

      /* A varargs one at its expansion to one parameter, which takes the arguments of a call as
       * one tuple where that parameter's type holds it, the signature itself where it is that
       * expansion, for a dotted method with the tuple's elements in place of the parameter; none
       * for a functional method, which takes self beside the parameter. */
      def ofOneTuple(isMethod: Boolean): Option[Declared] =
        if (self.isDefined) None
        else if (least == Some(0) && Signature.canHoldTuple(arrow.getDomain) ||
                 isMethod && least == Some(1) && size > 2) Some(this)
        else each.flatMap(_.withDomains(a => {
          val s = Signature.of(a)
          (s.plain, isMethod) match {
            case (List(t), false) if Signature.canHoldTuple(t) => Some(t)
            case (receiver :: rest, true) if rest.size < 2 =>
              rest.headOption.orElse(s.varargs).filter(Signature.canHoldTuple(_)).map(t => Signature.domainOf(t match {
                case STupleType(_, es, None, Nil) if !es.isEmpty => receiver :: es
                case _ => List(receiver, t) }, None, Nil))
            case _ => None
          } }))

      /* As the Return Type Rule reads it. */
      def returned: Declared = copy(arrow = byReceiver.getOrElse(arrow))
    }

    /* A declaration of which only the arrow type is known. */
    private def asDeclared(a: ArrowType, self: Option[Int] = None, functional: Option[JavaFunctional] = None): Declared =
      Declared(a, self, functional, a, None, None, None)

    /* f as the rules read it: over the static parameters sparams, its types as place gives them,
     * and for a dotted method the type that declares it. */
    private def declared(f: JavaFunctional, sparams: JavaList[StaticParam], place: Type => Type,
                         declarer: Option[Type] = None): Declared = {
      def arrow(receiver: Option[Type], params: JavaList[Param]) =
        NF.makeArrowType(f.getSpan, place(domainOf(receiver, params)), place(f.getReturnType.unwrap), sparams)
      val receiver = declarer.map(_ => f.asInstanceOf[JavaMethod].selfType.unwrap)
      val plain = arrow(receiver.map(plainReceiver), f.parameters)
      val met = f match {
        // the declaration's own parameters keep the self type, which parameters() reads plain
        case m: JavaFunctionalMethod =>
          if (NU.getParams(m.ast).equals(m.parameters)) plain else arrow(None, NU.getParams(m.ast))
        case _ => if (receiver.forall(r => plainReceiver(r) eq r)) plain else arrow(receiver, f.parameters)
      }
      val self = f match { case m: JavaFunctionalMethod => Some(m.selfPosition); case _ => None }
      val each = Declared(plain, self, Some(f), met, None, None, None)
      val whole = declarer match {
        case None => each
        case Some(d) => each.copy(byReceiver = each.withDomains(a => { val s = Signature.of(a)
                                    Some(Signature.domainOf(d :: s.plain.drop(1), s.varargs, s.keywords)) }).map(_.arrow))
      }
      if (!toListFromImmutable(f.parameters).exists(NU.isVarargsParam(_))) whole.spread
      else // whole where a parameter has no type, which is refused
        whole.oneByOne(whole.size + 1).getOrElse(whole).spread.copy(least = Some(whole.size), each = Some(whole))
    }

    /* A dotted method's receiver as specificity, the Meet Rule and the Return Type Rule read it:
     * where the declaring trait's self type comes from its F-bound, its self-type parameter the
     * one type it lists, the plain trait type, as a functional method's self parameter is read
     * (FunctionalMethod.parameters); the exclusion test alone reads the trait met with that
     * parameter (P-157). */
    private def plainReceiver(self: Type): Type = self match {
      case s@STraitSelfType(_, named, List(SVarType(_, _, _))) =>
        new TraitSelfType(s.getInfo, named, java.util.Collections.emptyList[NamedType]())
      case _ => self
    }

    /* A dotted method's receiver and parameters, where its one parameter has a tuple type: the
     * receiver and the tuple's elements, as a method that takes them as its parameters has them,
     * since a dotted call passes its arguments as one tuple; the Meet Rule for dotted methods
     * then reads the two at one parameter type (overloading.tex, "Meet Rule"). A parameter of
     * type (), the tuple of no elements, leaves the receiver alone, as a method of no
     * parameters has it. */
    private def tupleParamSpread(dom: Type): Type = dom match {
      case STupleType(info, receiver :: STupleType(_, elems, None, Nil) :: Nil, None, Nil) if elems.size != 1 =>
        if (elems.isEmpty) receiver else STupleType(info, receiver :: elems, None, Nil)
      case _ => dom
    }

    private def lowerByReceiver(a: Declared, b: Declared, oracle: OverloadingOracle): Boolean =
      a.byReceiver.isDefined && b.byReceiver.isDefined && oracle.equiv(a.arrow, b.arrow) &&
      oracle.lteq(a.byReceiver.get, b.byReceiver.get) != oracle.lteq(b.byReceiver.get, a.byReceiver.get)

    /* A functional's static parameters, each of its own bounded also by its where clause's
     * constraints (OverloadingChecker.boundedStaticParameters, below). */
    private def boundedStaticParameters(f: JavaFunctional, lifted: Boolean): JavaList[StaticParam] =
      OverloadingChecker.boundedStaticParameters(f, lifted)

    /* An inherited method's own static parameters, each whose name is a static parameter
     * of the trait or object being checked renamed apart, so that the arguments the
     * replacer puts in place of the declaring trait's parameters are not captured. */
    private def ownStaticParamsApart(f: JavaFunctional): (JavaList[StaticParam], Type => Type) = {
      val own = toListFromImmutable(boundedStaticParameters(f, false))
      val fresh = Signature.freshNames(own, typeAnalyzer.env.contains(_))
      (toJavaList(Signature.renamed(own, fresh)),
       if (fresh.isEmpty) (t: Type) => t else (t: Type) => SNodeUtil.alphaRename(fresh, t).asInstanceOf[Type])
    }

    /* Whether the on-demand import i of the api index imports a functional or variable
     * whose name has the text name: once for the api, though several of its names have
     * that text, as a prefix and an infix operator do; and not where i's except clause
     * lists the name, or the type whose lifted coercion has it (source-code.tex, "Import
     * Statements"). */
    private def importsOnDemand(index: CompilationUnitIndex, i: ImportStar, name: String): Boolean =
      !toListFromImmutable(i.getExceptNames).map(_.asInstanceOf[IdOrOp].getText).
        exists(m => name == m || name == NamingCzar.LIFTED_COERCION_PREFIX + m) &&
      (toSet(index.functions.firstSet).exists(n => n.asInstanceOf[IdOrOp].getText.equals(name)) ||
       toSet(index.variables.keySet).exists(n => n.asInstanceOf[IdOrOp].getText.equals(name)))

    /* The apis of the library that the unit imports implicitly: each api of the default
     * library that no import of the unit names, that the unit does not export, and that is
     * not the unit itself, as the disambiguator reads them (TopLevelEnv); every component
     * implicitly imports the core apis (source-code.tex, "Export Statements"). */
    private lazy val implicitLibrary: List[ApiIndex] = {
      val named = toListFromImmutable(compilation_unit.ast.getImports).collect {
        case i: ImportedNames => i.getApiName.getText
      }
      val exported = compilation_unit match {
        case c: ComponentIndex => toSet(c.exports).map(_.getText)
        case _ => Set[String]()
      }
      val apis = toSet(globalEnv.apis.keySet).toList
      WellKnownNames.defaultLibrary.toList.filter(n => !named.contains(n) && !exported(n) &&
                                                       n != compilation_unit.name.getText).
        flatMap(n => apis.find(_.getText == n).map(a => globalEnv.lookup(a)))
    }

    /* The No Duplicates Rule between the unit's own declarations of a name and the
     * library's, which the unit imports implicitly: the declarations that a component
     * declares or imports must satisfy the overloading rules (source-code.tex, "Import
     * Statements"). */
    private def checkDuplicatesBesideLibrary(name: IdOrOpOrAnonymousName,
                                             own: List[Declared]): Unit =
      for ( lib <- implicitLibrary ; la <- getFunctions(lib, name).map(_.arrow) ;
            oa <- own.map(_.arrow) ; if globalOracle.equiv(oa, la) )
        error(mergeSpan(oa, la),
              "There are multiple declarations of " + name + " with the same parameter type: " +
              globalOracle.sa.makeDomainFromArrow(oa, false))

    /* Called by com.sun.fortress.compiler.StaticChecker.checkComponent
     *       and com.sun.fortress.compiler.StaticChecker.checkApi
     */
    def checkOverloading(): JavaList[StaticError] = {
        val fnsInComp = compilation_unit.functions
        val functions = fnsInComp.firstSet
        val ast = compilation_unit.ast
        val kindAndName = (compilation_unit match { case _:ComponentIndex => "component "; case _:ApiIndex => "API " }) + compilation_unit.name
        val importItems = toListFromImmutable(ast.getImports)
        val importStars = importItems.filter(_.isInstanceOf[ImportStar]).map(_.asInstanceOf[ImportStar])
        val importNames = importItems.filter(_.isInstanceOf[ImportNames]).map(_.asInstanceOf[ImportNames])

        // First check names of functions declared in this component.
        for ( f <- toSet(functions) ; if isCheckedName(f) ) {
          val name = f.asInstanceOf[IdOrOp].getText
          var set = getFunctionsFromCompilationUnit(compilation_unit, f)
          checkDuplicatesBesideLibrary(f, set)

          for ( i <- importNames ) {
            for ( n <- toListFromImmutable(i.getAliasedNames) ) {
              if ( n.getAlias.isSome &&
                   n.getAlias.unwrap.asInstanceOf[IdOrOp].getText.equals(name) ) {
                // get the JavaFunctionals from the api and add them to set
                set ++= getFunctions(globalEnv.lookup(i.getApiName), n.getName)
              } else if ( n.getAlias.isNone &&
                          n.getName.asInstanceOf[IdOrOp].getText.equals(name) ) {
                // get the JavaFunctionals from the api and add them to set
                set ++= getFunctions(globalEnv.lookup(i.getApiName), f)
              }
            }
          }
          
          for ( i <- importStars ) {
            val index = globalEnv.lookup(i.getApiName)
            // get the JavaFunctionals from the api and add them to set
            if ( importsOnDemand(index, i, name) ) set ++= getFunctions(index, f)
          }
          
          // debugging probe: TypeError.b3(name, f, set)
          checkFunctionOverloading(kindAndName, f, set, globalOracle)
          
          val dFunctions = getDeclaredFunctions(compilation_unit, f)

          var fMethods = getFunctionalMethods(compilation_unit, f)

          for ( i <- importNames ) {
            for ( n <- toListFromImmutable(i.getAliasedNames) ) {
              if ( n.getAlias.isSome &&
                   n.getAlias.unwrap.asInstanceOf[IdOrOp].getText.equals(name) ) {
                // get the JavaFunctionals from the api and add them to set
                fMethods ++= getFunctionalMethods(globalEnv.lookup(i.getApiName), n.getName)
              } else if ( n.getAlias.isNone &&
                          n.getName.asInstanceOf[IdOrOp].getText.equals(name) ) {
                // get the JavaFunctionals from the api and add them to set
                fMethods ++= getFunctionalMethods(globalEnv.lookup(i.getApiName), f)
              }
            }
          }
          
          for ( i <- importStars ) {
            val index = globalEnv.lookup(i.getApiName)
            // get the JavaFunctionals from the api and add them to set
            if ( importsOnDemand(index, i, name) ) fMethods ++= getFunctionalMethods(index, f)
          }          
          
          checkFancyRule(f, dFunctions, fMethods, globalOracle)
          
        }
        
        // Overloading checking for imported functionals that are not declared in this component
        for ( f <- importNames ) {
          for ( g <- toListFromImmutable(f.getAliasedNames);
                if (g.getAlias.isSome && ! toSet(functions).contains(g.getAlias.unwrap)) ||
                   ! toSet(functions).contains(g.getName) ) {
            val name = if (g.getAlias.isSome) g.getAlias.unwrap.asInstanceOf[IdOrOp].getText
                       else g.getName.asInstanceOf[IdOrOp].getText
            var set = getFunctions(globalEnv.lookup(f.getApiName), g.getName)
            for ( i <- importNames ; if ! f.getApiName.getText.equals(i.getApiName.getText)) {
              for ( n <- toListFromImmutable(i.getAliasedNames) ) {
                if ( n.getAlias.isSome &&
                     n.getAlias.unwrap.asInstanceOf[IdOrOp].getText.equals(name) ) {
                  // get the JavaFunctionals from the api and add them to set
                  set ++= getFunctions(globalEnv.lookup(i.getApiName), n.getName)
                } else if ( n.getAlias.isNone &&
                            n.getName.asInstanceOf[IdOrOp].getText.equals(name) ) {
                  // get the JavaFunctionals from the api and add them to set
                  set ++= getFunctions(globalEnv.lookup(i.getApiName), g.getName)
                }
              }
            }
            for ( i <- importStars ) {
              val index = globalEnv.lookup(i.getApiName)
              // get the JavaFunctionals from the api and add them to set
              if ( importsOnDemand(index, i, name) ) set ++= getFunctions(index, g.getName)
            }
            checkFunctionOverloading(kindAndName, g.getName, set, globalOracle)
          }
        }

        // Overloading checking for functionals that only on-demand imports bring,
        // a name that the unit neither declares nor imports by name: the
        // declarations of the name of each api that imports it on demand, as one
        // set, where two or more apis declare it (source-code.tex, "Import
        // Statements").
        val ownNames = toSet(functions).collect { case n: IdOrOp => n.getText }
        val byNameNames = importNames.flatMap(i => toListFromImmutable(i.getAliasedNames).map(n =>
          (if (n.getAlias.isSome) n.getAlias.unwrap else n.getName) match {
            case x: IdOrOp => x.getText
            case _ => ""
          })).toSet
        val onDemandApis = importStars.foldLeft(List[(ImportStar, ApiIndex)]())((as, i) =>
          if (as.exists(_._1.getApiName.getText == i.getApiName.getText)) as
          else as :+ ((i, globalEnv.lookup(i.getApiName))))
        val onDemandOnly = onDemandApis.flatMap { case (i, index) =>
          toSet(index.functions.firstSet).toList.collect {
            case n: IdOrOp if isCheckedName(n) && !ownNames(n.getText) && !byNameNames(n.getText) &&
                              importsOnDemand(index, i, n.getText) => (n.getText, index, n)
          }
        }
        for ((n, found) <- onDemandOnly.groupBy(_._3).toList.sortBy(g => (g._2.head._1, g._1.toString)) ;
             if found.map(_._2).distinct.size > 1) {
          val set = found.flatMap { case (_, index, _) => getFunctions(index, n) }
          checkFunctionOverloading(kindAndName, n, set, globalOracle)
        }

        // All inherited abstract methods in objects should have implementations.
        if ( compilation_unit.isInstanceOf[ComponentIndex] )
          errors = errors ::: new AbstractMethodChecker(compilation_unit.asInstanceOf[ComponentIndex],
                                                        typeAnalyzer).check()

        // Now check trait and object declarations.
        val typesInComp = compilation_unit.typeConses
        for ( t <- toSet(typesInComp.keySet) ; if NU.isTraitOrObject(typesInComp.get(t)) ) {
            val traitOrObject = typesInComp.get(t).asInstanceOf[TraitIndex]
            val traitKindAndName = traitOrObject match {
              case _: ObjectTraitIndex => ObjectExpressions.kindAndName(NU.getName(traitOrObject.ast))
              case _ => "trait " + NU.getName(traitOrObject.ast) }
            // Extend the type analyzer with the collected static parameters
            val oldTypeAnalyzer = typeAnalyzer
            // Add static parameters of the enclosing trait or object
            typeAnalyzer = typeAnalyzer.extend(toListFromImmutable(traitOrObject.staticParameters),
                                               None)
            staticParamsInScope = toListFromImmutable(traitOrObject.staticParameters)
            checkSetters(traitOrObject)
            checkFieldAccessors(traitOrObject)
            checkProvider(traitKindAndName, Members.of(t, typeAnalyzer.traits).get)
            typeAnalyzer = oldTypeAnalyzer
            staticParamsInScope = Nil
        }

        // what each instance of a type with opr parameters passes, and each opr-parameter
        // method beside the unit's operators (trait-parameters.tex, "Operator Parameters")
        checkOprInstances()
        checkOprParameterMethods(kindAndName)
        toJavaList(errors)
    }

    /* The parameter type of a setter of the trait, object or object expression ti must be
     * the same as the return type of a getter with the same name, if any.
     */
    private def checkSetters(ti: TraitIndex): Unit =
            for ( f <- toSet(ti.setters.keySet) ; if ! setterFitsGetter(ti, f) )
                returnTypeError(ti.getters.get(f).getSpan,
                      "The parameter type of a setter must be " +
                      "the same as\n    the return type of a getter " +
                      "with the same name, if any.")

    private def setterFitsGetter(ti: TraitIndex, f: Id): Boolean =
            ! ti.getters.keySet.contains(f) ||
            setterParameterType(ti, f).forall(t =>
                isTrue(typeAnalyzer.equivalent(t, ti.getters.get(f).getReturnType.unwrap))(typeAnalyzer))

    // Setter declarations are guaranteed to have a single parameter.
    private def setterParameterType(ti: TraitIndex, f: Id): Option[Type] =
            toOption(NU.optTypeOrPatternToType(ti.setters.get(f).parameters.get(0).getIdType))

    /* The type of a field that the trait, object or object expression ti declares must be a
     * subtype of the return type of an explicit getter of its name and a supertype of the
     * parameter type of an explicit setter (declarations.tex, "Reach and Scope of
     * Declarations"); an implicit one has the field's type. A setter that its getter's type
     * refuses is reported by checkSetters alone. The types are read as ti's members are
     * checked, under its where clause, and an accessor's under its own too.
     */
    private def checkFieldAccessors(ti: TraitIndex): Unit = {
            val decl = ti.ast.asInstanceOf[TraitObjectDecl]
            lazy val analyzer = typeAnalyzer.extend(Nil, toOption(NU.getWhereClause(decl)))
            val fields: List[Binding] =
              toOption(NU.getParams(decl)).map(toListFromImmutable(_)).getOrElse(Nil) ++
              toListFromImmutable(NU.getDecls(decl)).flatMap {
                case SVarDecl(_, lhs, _) => lhs
                case _ => Nil }
            for ( f <- fields ; fieldType <- toOption(NU.optTypeOrPatternToType(f.getIdType)) ) {
                val name = f.getName
                def fits(accessor: JavaFunctional, t: Type, s: Type) =
                  analyzer.extend(Nil, Signature.whereClauseOf(accessor)).lteq(t, s)
                def mustBe(what: String) =
                  "The type of the field " + name + ", " + fieldType + ", must be " + what + " with the same name, "
                for ( getter <- Option(ti.getters.get(name)) ; if getter.fnDecl.isSome ;
                      returnType <- toOption(getter.getReturnType) ; if ! fits(getter, fieldType, returnType) )
                    returnTypeError(getter.getSpan,
                          mustBe("a subtype of\n    the return type of a getter") + returnType + ".")
                for ( setter <- Option(ti.setters.get(name)) ; if setter.fnDecl.isSome && setterFitsGetter(ti, name) ;
                      paramType <- setterParameterType(ti, name) ; if ! fits(setter, paramType, fieldType) )
                    error(setter.getSpan,
                          mustBe("a supertype of\n    the parameter type of a setter") + paramType + ".")
            }
    }

    /* The overloading, return type and override checks of the methods that a trait, an object
     * or an object expression provides. What it inherits through a conditional extends entry it
     * provides only where the entry's conditions hold (trait-parameters.tex, "Where Clauses"). So
     * the declarations of a name are checked in each reading of the type's members, together with
     * what holds there. */
    private def checkProvider(kindAndName: String, members: Members): Unit = {
      val (outerAnalyzer, outerParams) = (typeAnalyzer, staticParamsInScope)
      // the pairs (o, p) of which o has replaced p, each checked once
      var overridden = List[(Members.Declaration, Members.Declaration, Boolean)]()
      for (reading <- members.readings) {
        val before = errors
        typeAnalyzer = reading.analyzer
        staticParamsInScope = outerParams.map(p => typeAnalyzer.env.staticParam(p.getName).getOrElse(p))
        val oracle = new OverloadingOracle()(typeAnalyzer)
        val names = members.names.toList.filter(f => isCheckedName(f) && members.readingsOf(f).contains(reading))
        for (f <- names) {
          val named = reading.named(f)
          // a reading is skipped where an earlier one, whose conditions it holds, provides the same declarations
          def same(r: members.Reading) = r.isWithin(reading) && r.named(f).provided.map(_._1).toSet == named.provided.map(_._1).toSet
          if (!members.readingsOf(f).takeWhile(_ ne reading).exists(same)) {
            val dottedMethods = named.provided.filter(x => x match { case (m, str, tt) => m.isInstanceOf[JavaMethod] &&
                                  m.asInstanceOf[JavaMethod].selfType.isSome })  // unsure why this second condition
            // getters, setters and the other dotted methods of the name, each kind as its own
            // set: the kinds never share a name in a valid program (traits.tex:555, :573)
            for (kindSet <- List(dottedMethods.filter(d => isGetter(d._1)),
                                 dottedMethods.filter(d => isSetter(d._1)),
                                 dottedMethods.filter(d => !isGetter(d._1) && !isSetter(d._1)))
                 if kindSet.nonEmpty)
              checkMethodOverloading(kindAndName, f, toMethodArrows(kindSet), oracle)
            // abstract ones included, but one behind another declaration, which implements it
            val functionalMethods = named.provided.filter(d => d._1.isInstanceOf[JavaFunction] &&
                                                               !(d._1.body.isNone && named.isBehind(d)))
            checkMethodOverloading(kindAndName, f, toFunctionalMethodArrows(functionalMethods), oracle)
          }
        }
        // a declaration and one it keeps from being inherited: their return types
        for (f <- names ; r@(o, p, equal) <- reading.named(f).replaced ;
             if !overridden.exists(x => (x._1 eq o) && (x._2 eq p) && x._3 == equal)) {
          overridden = r :: overridden
          checkOverridingReturnType(f, o, p, equal, oracle) }
        // a pair refused in an earlier reading is reported once
        if (!(reading eq members.readings.head)) {
          val seen = before.map(_.toString).toSet
          errors = before ++ errors.drop(before.size).filterNot(e => seen(e.toString))
        }
      }
      typeAnalyzer = outerAnalyzer
      staticParamsInScope = outerParams
      checkOverridesSomething(kindAndName, members, overridden)
    }

    /* Each instance of a trait or object with an opr static parameter that the unit makes: an
     * entry of the extends clause of a trait, an object or an object expression, and a reference
     * to a generic object's constructor with its static arguments. Each comes with its type's
     * index, its static arguments, its place, and the static parameters of the declarations
     * around it: an opr argument that names one of those fixes no operator. What an
     * instance passes for an opr parameter is read from here alone (passedOperators), by the
     * overloading of an opr-parameter method with the unit's operators and by the restrictions
     * on what an instance passes (trait-parameters.tex, "Operator Parameters"). The unit is not
     * walked where neither it nor an api of its environment declares such a type, the case of
     * every unit of the library. */
    private lazy val oprInstances: List[(TraitIndex, List[StaticArg], Span, List[StaticParam])] = {
      def declaresOprType(index: CompilationUnitIndex) =
        toSet(index.typeConses.keySet).exists(t => index.typeConses.get(t) match {
          case ti: TraitIndex => !oprParameterTexts(ti.staticParameters).isEmpty
          case _ => false })
      if (!declaresOprType(compilation_unit) &&
          !toSet(globalEnv.apis.keySet).exists(a => declaresOprType(globalEnv.lookup(a)))) Nil
      else oprInstancesWalked
    }

    /* The instances that the unit makes (TypeInstances, which walk's load check reads too) of a
     * trait or object with an opr static parameter, each place once. */
    private def oprInstancesWalked: List[(TraitIndex, List[StaticArg], Span, List[StaticParam])] = {
      val seen = scala.collection.mutable.Set[String]()
      toListFromImmutable(TypeInstances.of(compilation_unit.ast)).flatMap(i =>
        toOption(typeAnalyzer.traits.typeCons(i.name)) match {
          case Some(ti: TraitIndex) if !oprParameterTexts(ti.staticParameters).isEmpty &&
                                       ti.staticParameters.size == i.args.size &&
                                       seen.add(NU.nameString(i.name) + " " + i.at) =>
            List((ti, toListFromImmutable(i.args), i.at, toListFromImmutable(i.scope)))
          case _ => Nil })
    }

    private def oprParameterTexts(sparams: JavaList[StaticParam]): Set[String] =
      toListFromImmutable(sparams).filter(_.getKind.isInstanceOf[KindOp]).map(_.getName.getText).toSet

    /* What an instance of oprInstances passes for each opr parameter of its type: the
     * parameter's text, the operator's text, and whether the operator is one that the instance
     * fixes, not an opr parameter of a declaration around it. */
    private def passedOperators(instance: (TraitIndex, List[StaticArg], Span, List[StaticParam]))
                               : List[(String, String, Boolean)] = instance match {
      case (ti, args, _, scope) =>
        val around = oprParameterTexts(toJavaList(scope))
        toListFromImmutable(ti.staticParameters).zip(args).collect {
          case (p, SOpArg(_, _, op)) if p.getKind.isInstanceOf[KindOp] =>
            (p.getName.getText, op.getText, !around(op.getText)) }
    }

    /* What the trait or object ti provides (Members), where all its conditions hold. ti is named
     * as the unit's trait table finds it: by its own name where the unit declares it, else by its
     * name qualified with the api that declares it, as an instance names an imported api's trait. */
    private def membersOf(ti: TraitIndex): Members = {
      val own = NU.getName(ti.ast).asInstanceOf[Id]
      Members.of(if (toOption(typeAnalyzer.traits.typeCons(own)).exists(_ eq ti)) own
                 else toSet(globalEnv.apis.keySet).find(a => globalEnv.lookup(a).typeConses.get(own) eq ti) match {
                   case Some(api) => NF.makeId(api, own)
                   case None => own }, typeAnalyzer.traits).get
    }

    /* An operator method whose name is an opr parameter of its trait or object must satisfy the
     * overloading rules with every operator declaration of its unit (trait-parameters.tex,
     * "Operator Parameters"). Each such method is read at each instance of its type that the unit
     * makes (oprInstances), its type's static arguments in place: at the operator that the
     * instance passes for the parameter, or, where it passes an opr parameter of a declaration
     * around it, at each operator that the unit declares; where the unit makes no instance of the
     * type, over the type's static parameters at each operator that the unit declares. So read,
     * the method is checked with the unit's declarations of the operator, less those that the
     * method's own type declares or inherits, which the restrictions on what an instance passes
     * judge (checkOprInstances), and less the opr-parameter methods, whose names are parameters:
     * the refusals that the set gives with the method and not without it. */
    private def checkOprParameterMethods(kindAndName: String): Unit = {
      val declared = toSet(compilation_unit.functions.firstSet).toList.flatMap(n =>
        toSet(compilation_unit.functions.matchFirst(n)).toList.map(_.asInstanceOf[JavaFunctional]))
      val oprMethods = declared.collect { case m: ParametricOperator => m }
      if (oprMethods.isEmpty) return
      lazy val unitOperators = declared.filter(f => f.name.isInstanceOf[Op] && !f.isInstanceOf[ParametricOperator])
                                       .map(_.name.getText).distinct.sorted
      def key(f: JavaFunctional) = f.name.getText + " " + f.getSpan
      def lifted(p: StaticParam) = p match {
        case SStaticParam(i, v, x, e, d, dim, abs, k, _) => SStaticParam(i, v, x, e, d, dim, abs, k, true) }
      for (m <- oprMethods.sortWith(declaredBefore) ;
           owner <- toOption(typeAnalyzer.traits.typeCons(m.declaringTrait)).toList.collect { case ti: TraitIndex => ti }) {
        val param = toListFromImmutable(m.traitStaticParameters).find(p =>
                      p.getKind.isInstanceOf[KindOp] && p.getName.getText == m.name.getText).get
        val method = toFunctionArrows(Set[JavaFunctional](m), false).head
        val a = method.arrow
        val ownerParams = toListFromImmutable(owner.staticParameters)
        // the method at the static arguments args of an instance, the parameter's own given by op,
        // over the static parameters of the declarations around the instance and its own; or,
        // where there is no instance, over its type's static parameters too
        def at(op: Op, instance: Option[(List[StaticArg], List[StaticParam])]): Declared = {
          val opArg: StaticArg = NF.makeOpArg(NU.getSpan(a), op)
          val (sub, kept) = instance match {
            case Some((args, around)) =>
              val placed = ownerParams.zip(args).map { case (p, x) =>
                if (p.getName.getText == param.getName.getText) opArg else x }
              (new StaticTypeReplacer(toJavaList(ownerParams), toJavaList(placed)),
               around.map(lifted) ++ toListFromImmutable(a.getInfo.getStaticParams).filterNot(p =>
                 p.isLifted && ownerParams.exists(_.getName.getText == p.getName.getText)))
            case None =>
              (new StaticTypeReplacer(toJavaList(List(param)), toJavaList(List(opArg))),
               toListFromImmutable(a.getInfo.getStaticParams).filterNot(_.getName.getText == param.getName.getText))
          }
          val sparams = kept.map {
            case SStaticParam(i, v, x, e, d, dim, abs, k, l) =>
              SStaticParam(i, v, x, e.map(b => sub.replaceIn(b).asInstanceOf[BaseType]), d, dim, abs, k, l) }
          asDeclared(NF.makeArrowType(NU.getSpan(a), sub.replaceIn(a.getDomain), sub.replaceIn(a.getRange), toJavaList(sparams)),
                     method.self, method.functional)
        }
        val instances = oprInstances.filter(_._1 eq owner)
        val readings: List[(Option[(List[StaticArg], List[StaticParam])], List[String])] =
          if (instances.isEmpty) List((None, unitOperators))
          else instances.flatMap(i => passedOperators(i).filter(_._1 == param.getName.getText).map {
                 case (_, actual, fixed) => (Some((i._2, i._4)), if (fixed) List(actual) else unitOperators) })
        lazy val own = toListFromImmutable(membersOf(owner).all).map(d => key(d._1)).toSet
        for ((instance, names) <- readings ; n <- names) {
          val op = NF.makeOp(m.name.asInstanceOf[Op], n)
          val others = getFunctionsFromCompilationUnit(compilation_unit, op).filter(_.functional.forall(g =>
                         !g.isInstanceOf[ParametricOperator] && !own(key(g))))
          if (!others.isEmpty) {
            val before = errors
            checkFunctionOverloading(kindAndName, op, others, globalOracle)
            val without = errors.drop(before.size).map(_.toString).toSet ++ before.map(_.toString)
            errors = before
            checkFunctionOverloading(kindAndName, op, others :+ at(op, instance), globalOracle)
            errors = before ++ errors.drop(before.size).filterNot(e => without(e.toString))
          }
        }
      }
    }

    /* The two restrictions on the operators that an instance of a trait or object T with opr
     * parameters passes (trait-parameters.tex, "Operator Parameters"), at each instance that the
     * unit makes (oprInstances): 1) where T declares or inherits operator methods of one fixity
     * for two of its opr parameters, the operators passed for them differ; 2) where T declares or
     * inherits an operator method for an opr parameter and one of the same fixity for an operator
     * that is not an opr parameter, the operator passed for the parameter is not that operator.
     * An inherited method's name is the one T gives it (Members.names), and a
     * method's fixity is that of its operator name. */
    private def checkOprInstances(): Unit = {
      val methodsOf = scala.collection.mutable.Map[String, List[(String, Class[_])]]()
      for (instance@(ti, _, at, _) <- oprInstances) {
        val tn = NU.nameString(NU.getName(ti.ast))
        val ops = methodsOf.getOrElseUpdate(tn, membersOf(ti).names.toList.collect {
          case op: Op => (op.getText, op.getFixity.getClass: Class[_]) })
        val params = oprParameterTexts(ti.staticParameters)
        def fixities(n: String) = ops.filter(_._1 == n).map(_._2).toSet
        val passed = passedOperators(instance)
        for (((p, a, _), i) <- passed.zipWithIndex ; (q, b, _) <- passed.drop(i + 1) ;
             if a == b && !(fixities(p) & fixities(q)).isEmpty)
          error(at, "The opr parameters " + p + " and " + q + " of " + tn + " are both given " + a +
                    ", though " + tn + " declares or inherits operator methods of one fixity for both:" +
                    "\n    the operators passed for them must differ.")
        for ((p, a, _) <- passed ;
             if !params(a) && ops.exists { case (n, fx) => n == a && fixities(p).contains(fx) })
          error(at, "The opr parameter " + p + " of " + tn + " is given " + a + ", the name of an operator" +
                    " method of the same fixity that " + tn + " also declares or inherits:" +
                    "\n    an opr parameter must not be given such a name.")
      }
    }

    private def checkFancyRule(name: IdOrOpOrAnonymousName,
    	    		       dFunctions: List[Declared],
			       fMethods: List[Declared],
			       oracle: OverloadingOracle) = {
      // These variables are used to improve the error message
      var x: ArrowType = null 
      var y: ArrowType = null  
      if (!dFunctions.forall(f => fMethods.forall( m => if (!(oracle.lteq(f.arrow,m.arrow))) true else { x = f.arrow; y = m.arrow; false } )))
        error(x.getInfo().getSpan(),"Overload violation: the declaration of top-level function " + name + " on line " + 
             x.getInfo().getSpan() + " is more specific than the declaration of the functional method " + name + " on line " + 
             y.getInfo().getSpan())
    }
    
    /* Checks the validity of the overloaded method declarations. */
    private def checkMethodOverloading(containingKindAndName: String,
    	    			       name: IdOrOpOrAnonymousName,
                                       triples: List[Declared],
				       oracle: OverloadingOracle)
                                      : Unit =
      checkOverloading(containingKindAndName, name, triples, true, oracle)

    /* Checks the validity of the overloaded function declarations. */
    private def checkFunctionOverloading(containingKindAndName: String,
    	    			         name: IdOrOpOrAnonymousName,
                                         triples: List[Declared],
					 oracle: OverloadingOracle)
                                        : Unit =
      checkOverloading(containingKindAndName, name, triples, false, oracle)

    /* Checks the validity of the overloaded function declarations. */
    private def checkOverloading(containingKindAndName: String,
    	    			 name: IdOrOpOrAnonymousName,
                                 triples: List[Declared],
                                 isMethod: Boolean,
				 oracle: OverloadingOracle)
                                : Unit = 
        triples.size match {
                case 0 =>
                case 1 =>
                case _ => var signatures = List[Declared]()
                          for ( sig <- triples ) {
                                  val at = sig.arrow
                                  // two functional methods are duplicates wherever their self parameters stand
                        	  signatures.find(p => oracle.equiv(at, p.arrow) && (sig.self == p.self || (sig.self.isDefined && p.self.isDefined)) &&
                                                       !lowerByReceiver(sig, p, oracle)) match {
                                	case Some(p) => duplicateError(name, sig, p, isMethod)
                                	case None =>
                              }
                              // a dotted method's parameters are those after its receiver
                              val params = if (isMethod && sig.self.isEmpty) dropReceiver(at.getDomain) else at.getDomain
                              if ( checkBoundAny(params, toListFromImmutable(at.getInfo.getStaticParams)) ) {
                                		error(NU.getSpan(at), "A functional which takes a single parameter " +
                                				"of a parametric type bound by Any\n    cannot be overloaded.")
                              }
                                	signatures = sig :: signatures
                           }
                           var index = 1
                           // the pairs of signatures that the Return Type Rule refuses
                           var refusedByReturnType = List[(Declared, Declared)]()
                           for ( first <- signatures ) {
                               signatures.slice(index, signatures.length).foreach(second => {
                                       val (f1, s1, thirds) =
                                         if (first.least.isDefined || second.least.isDefined) (first, second, signatures)
                                         else atOneParameter(first, second, signatures, isMethod)
                                       val a1 = validOverloading(f1, s1, thirds, isMethod, oracle)
                                      /* if (false) {
                                           val a2 = validOverloading(first, second, signatures, isMethod, oracle)
                                           val a3 = validOverloading(first, second, signatures, isMethod, oracle)
                                           val a4 = validOverloading(first, second, signatures, isMethod, oracle)
                                           val a5 = validOverloading(first, second, signatures, isMethod, oracle)
                                           val a6 = validOverloading(first, second, signatures, isMethod, oracle)
                                           val a7 = validOverloading(first, second, signatures, isMethod, oracle)
                                           val a8 = validOverloading(first, second, signatures, isMethod, oracle)
                                           val a9 = validOverloading(first, second, signatures, isMethod, oracle)
                                           val a10 = validOverloading(first, second, signatures, isMethod, oracle)
                                           val a11 = validOverloading(first, second, signatures, isMethod, oracle)
                                           if (a1 != a2 || a2 != a3 || a3 != a4 ||
                                                   a4 != a5 || a5 != a6 || a6 != a7 ||
                                                   a7 != a8 || a8 != a9 || a9 != a10 ||
                                                   a10 != a11) {
                                               println("Inconsistent overloading validity results")
                                               for (i <- 1 to 100) {
                                                   val for_debugging = validOverloading(first, second, signatures, isMethod, oracle, true)
                                                   if (! for_debugging)
                                                       println("Subsequent failure at " + i)
                                                       else
                                                           println("----------")
                                               } 
                                           }
                                       }*/
                                       val before = errors
                                       if (! a1 ) {
                                	      invalidOverloadingError(containingKindAndName, name, first.arrow, second.arrow)
                                       } else if (lowerByReceiver(first, second, oracle)) {
                                	      returnTypeCheck(name, first.returned, second.returned, oracle)
                                	      returnTypeCheck(name, second.returned, first.returned, oracle)
                                       } else {
                                	      returnTypeCheck(name, f1, s1, oracle)
                                	      returnTypeCheck(name, s1, f1, oracle)
                                       } 
                                       if (a1 && !(errors eq before)) refusedByReturnType = (first, second) :: refusedByReturnType
                               }
                                 )
                                 index += 1
                           }
                           // A signature reads a varargs declaration at one varargs argument. A
                           // pair with a varargs declaration meets at each number of arguments that
                           // both take, at least the varargs one's plain ones: a declaration without
                           // varargs at its own number, a varargs one at each, so the pair is read at
                           // each such number as the expansions have it, beside a varargs declaration
                           // as beside a plain one (overloading.tex, "Applicability for Functionals
                           // with Varargs and Keyword Parameters").
                           // past is one more than the most elements that a signature of the set or the
                           // one tuple of a varargs declaration (ofOneTuple) has, and the numbers up to
                           // it stand for every number. No declaration without varargs and no one tuple
                           // has as many elements, so a declaration takes that many arguments one by one
                           // or by one type that holds tuples of any size, as Any. One by one, both the
                           // last argument at past and the one before it go to the varargs parameter, so
                           // a larger number only repeats the last place of each declaration. Where the
                           // varargs types of two are tuples, the one tuple of either meets the other at
                           // its own number of elements, which is below past.
                           val past = (signatures ++ signatures.flatMap(_.ofOneTuple(isMethod))).map(_.size).max + 1
                           for ((v, i) <- signatures.zipWithIndex; p <- signatures.drop(i + 1);
                                n <- ((v.least, p.least) match {
                                        case (Some(l), Some(m)) => (math.max(l, m) to past).filter(n => n != l + 1 || n != m + 1)
                                        case (Some(l), None) => List(p.size).filter(n => n >= l && n != l + 1)
                                        case (None, Some(m)) => List(v.size).filter(n => n >= m && n != m + 1)
                                        case _ => Nil });
                                va <- v.at(n); pa <- p.at(n)) {
                             // the one declared lower is the more specific by its receiver, as above
                             lazy val lower = lowerByReceiver(va, pa, oracle)
                             if (oracle.equiv(va.arrow, pa.arrow) && (va.self == pa.self || (va.self.isDefined && pa.self.isDefined)) && !lower)
                               duplicateError(name, va, pa, isMethod)
                             // the Meet Rule's third can be a varargs declaration read at n (meetRule)
                             else if (!validOverloading(va, pa, signatures, isMethod, oracle))
                               invalidOverloadingError(containingKindAndName, name, va.arrow, pa.arrow)
                             // where the signatures are ordered, as a varargs type Any holds a tuple,
                             // the loop above reported the pair
                             else if (!refusedByReturnType.contains((v, p)) ||
                                      !oracle.lteq(p.arrow, v.arrow) && !oracle.lteq(v.arrow, p.arrow)) {
                               val (fa, ga) = if (lower) (va.returned, pa.returned) else (va, pa)
                               returnTypeCheck(name, fa, ga, oracle)
                               returnTypeCheck(name, ga, fa, oracle)
                             }
                           }
                           // Whether a rule refuses the pair, which is then reported.
                           def refused(va: Declared, p: Declared): Boolean = {
                             val before = errors
                             val (f1, s1, thirds) = atOneParameter(va, p, signatures, isMethod)
                             if (!validOverloading(f1, s1, thirds, isMethod, oracle))
                               invalidOverloadingError(containingKindAndName, name, va.arrow, p.arrow)
                             else {
                               returnTypeCheck(name, f1, s1, oracle)
                               returnTypeCheck(name, s1, f1, oracle)
                             }
                             !(errors eq before)
                           }
                           // A declaration whose one parameter takes a call's arguments as one
                           // tuple (takesOneTuple) meets a varargs one at every number of arguments
                           // that the varargs one takes, so the pair is read at each of those numbers,
                           // its expansion there as one tuple (atOneParameter); at one argument too
                           // where the varargs one is a dotted method that takes a tuple there, whose
                           // elements are read as parameters (spread), else the loop above reads that
                           // number. The first number that refuses the pair reports it.
                           for ((a, i) <- signatures.zipWithIndex; b <- signatures.drop(i + 1);
                                if a.least.isDefined != b.least.isDefined;
                                (v, p) = if (a.least.isDefined) (a, b) else (b, a);
                                if p.self.isEmpty && takesOneTuple(p, isMethod))
                             (v.least.get to past).flatMap(n =>
                               v.at(n).filter(va => n != p.size || isMethod && va.size != p.size)).exists(refused(_, p))
                           // A varargs declaration's expansion to one parameter takes a call's
                           // arguments as one tuple too (ofOneTuple), so it is read beside each other
                           // declaration at each number of arguments but one, which is read above.
                           // A signature that is that expansion is read above beside one without
                           // varargs. Where the varargs one has the other's parameters at that
                           // number, its receiver makes it the more specific there, and no call is left
                           // to the two.
                           for (v <- signatures; w <- v.ofOneTuple(isMethod); p <- signatures;
                                if !(p eq v) && (!(w eq v) || p.least.isDefined)) {
                             val single = if (isMethod) 2 else 1
                             val others = p.least match {
                               case Some(l) => (l to past).toList.flatMap(p.at(_))
                               case None => List(p)
                             }
                             def inPlaceOf(va: Declared, pa: Declared) = isMethod &&
                               (oracle.lteq(va.arrow, pa.arrow) || lowerByReceiver(va, pa, oracle)) &&
                               oracle.lteq(withoutSelf(pa.arrow, 0), withoutSelf(va.arrow, 0))
                             others.filter(pa => pa.size != single && !v.at(pa.size).exists(inPlaceOf(_, pa))).exists(pa =>
                               if (oracle.equiv(w.arrow, pa.arrow)) { duplicateError(name, w, pa, isMethod); true }
                               else refused(w, pa))
                           }
    }

    /* The declarations of a set as the Meet Rule offers them for a pair of n arguments: each
     * signature, and each varargs declaration's expansions at n, one by one, where its signature
     * has another number of parameters, and to one parameter that is a tuple of n (ofOneTuple). */
    private def declarationsAt(signatures: List[Declared], n: Int, isMethod: Boolean): List[Declared] =
      signatures ++ signatures.filter(_.least.exists(l => n >= l && n != l + 1)).flatMap(_.at(n)) ++
      signatures.flatMap(_.ofOneTuple(isMethod)).filter(_.size == n)

    private def duplicateError(name: IdOrOpOrAnonymousName, first: Declared, second: Declared, isMethod: Boolean): Unit = {
      // the domain of the pair's declaration written first, whatever the order of the set
      val Declared(shown, shownSp, _, _, _, _, _) =
        if (Span.comparePlaces(NU.getSpan(second.arrow), NU.getSpan(first.arrow)) < 0) second else first
      error(mergeSpan(first.arrow, second.arrow),
            "There are multiple declarations of " +
            name + " with the same parameter type: " + (shownSp match {
              // a functional method's domain without self, wherever it sits
              case Some(i) if isMethod => globalOracle.sa.makeDomainFromArrow(withoutSelf(shown, i), false)
              case _ => globalOracle.sa.makeDomainFromArrow(shown, isMethod) }))
    }

    private def invalidOverloadingError(containingKindAndName: String, name: IdOrOpOrAnonymousName,
                                        fa: ArrowType, ga: ArrowType): Unit = {
      val firstO = typeAndSpanToString(fa)
      val secondO = typeAndSpanToString(ga)
      val mismatch = if (firstO < secondO) firstO + "\n and " + secondO
                     else secondO + "\n and " + firstO
      error(mergeSpan(fa, ga),
            "Invalid overloading of " + name + " in " + containingKindAndName +
            ":\n     " + mismatch)
    }

    /* A functional which takes a single parameter of a parametric type
     * bound by Any cannot be overloaded.
     */
    private def checkBoundAny(param: Type, sparams: List[StaticParam]): Boolean =
      if (param.isInstanceOf[VarType]) {
        val tyName = param.asInstanceOf[VarType].getName.getText
        sparams.exists(sp =>
                       sp.getName.getText.equals(tyName) &&
                       toList(sp.getExtendsClause).exists(_.isInstanceOf[AnyType]))
      } else false

    /* A dotted call passes its arguments as one tuple (tupleParamSpread), so a dotted method
     * whose one parameter has a type parameter's type takes, at each instance where that type
     * is a tuple, the calls of a method whose parameters, or whose one tuple parameter, are the
     * tuple's elements. A declaration with static parameters is read over every instance that
     * its bounds admit (overloading.tex, "Declarations with Static Parameters"), so the pair is
     * read with the other's parameters as the one tuple that the type parameter holds, the empty
     * tuple () where it has none: no rule then tells the two apart by their count of parameters,
     * and they are judged as the type parameter beside any other one parameter type. A bound
     * that admits no such tuple excludes it, as the count did. A dotted method whose one
     * parameter has the type Any, which holds every tuple and (), takes every call of the other
     * too, so that pair is read so as well (overloading.tex, "Applicability to Dotted Method
     * Calls"; advanced/overloading.tex, "Subtype Rule"). The Return Type Rule reads the pair as
     * answered here, over the same instances, so that a type parameter that is returned is the
     * tuple there. The third element is what the Meet Rule offers for the pair: where the pair is
     * grouped, the declarations at the other's number of parameters (declarationsAt), grouped as
     * it is, so that one that declares the meet is found; else the signatures. Neither is a
     * varargs declaration's signature: such a declaration is given at an expansion of it (the
     * last loop of checkOverloading). */
    private def atOneParameter(first: Declared,
                               second: Declared,
                               signatures: List[Declared],
                               isMethod: Boolean)
                              : (Declared, Declared, List[Declared]) = {
      def grouped(s: Declared): Option[Declared] = s.withDomains(a => a.getDomain match {
        case STupleType(info, receiver :: elems, None, Nil) if elems.size > 1 =>
          Some(STupleType(info, List(receiver, NF.makeTupleType(NU.getSpan(a.getDomain), toJavaList(elems))), None, Nil))
        // no parameters: the receiver alone
        case receiver if !receiver.isInstanceOf[TupleType] =>
          Some(NF.makeTupleType(NU.getSpan(receiver), toJavaList(List(receiver, NF.makeVoidType(NU.getSpan(receiver))))))
        case _ => None
      })
      // at its own number of parameters alone
      def atOne(s: Declared) = grouped(s).getOrElse(s).copy(least = None, each = None)
      def thirdsFor(other: Declared) =
        if (grouped(other).isEmpty) signatures
        else declarationsAt(signatures, other.size, isMethod).map(atOne)
      if (!isMethod || first.self.isDefined || second.self.isDefined) (first, second, signatures)
      else if (takesOneTuple(first, isMethod)) (first, atOne(second), thirdsFor(second))
      else if (takesOneTuple(second, isMethod)) (atOne(first), second, thirdsFor(first))
      else (first, second, signatures)
    }

    /* A declaration whose one parameter's type may be or holds the tuple that a call passes, as
     * a type parameter, Any or the library's Index does, and which is no tuple type, whose
     * elements are parameters; a dotted method has its receiver first in its domain. */
    private def takesOneTuple(s: Declared, isMethod: Boolean): Boolean = {
      def holds(t: Type) = !t.isInstanceOf[TupleType] && Signature.canHoldTuple(t)
      (s.arrow.getDomain, isMethod) match {
        case (t, false) => holds(t)
        case (STupleType(_, List(_, t), None, Nil), true) => holds(t)
        case _ => false
      }
    }

    /* A pair's validity depends on its two signatures as instantiated where it is checked,
     * on the other signatures there, each with its varargs parameter's place, since the Meet
     * Rule reads a varargs declaration at its expansions (declarationsAt), on whether they are
     * dotted methods and on the static parameters in scope, so a valid answer is reused only
     * where all of these are equal. */
    private var staticParamsInScope: List[StaticParam] = Nil

    private val validOverloadingMemo = new scala.collection.mutable.HashMap[
        (ArrowType, Option[Int], ArrowType, Option[Int], Set[(ArrowType, Option[Int], Option[Int])], Boolean, List[StaticParam]), Boolean]()

    private def validOverloading(first: Declared,
				 second: Declared,
				 signatures: List[Declared],
				 isMethod: Boolean,
				 oa: OverloadingOracle,
				 debug:Boolean=false): Boolean = {
        if (cacheOverloadChecks && first.functional.isDefined && second.functional.isDefined) {
            val key = (first.arrow, first.self, second.arrow, second.self,
                       signatures.map(s => (s.arrow, s.self, s.least)).toSet, isMethod, staticParamsInScope)
            val cv = validOverloadingMemo.get(key)
            if (!cv.isEmpty && cv.get)
	        true
	    else {
                val result = validOverloadingInner(first, second, signatures, isMethod, oa, debug)
                if (result) validOverloadingMemo += (key -> result)
                result
            }
        } else validOverloadingInner(first, second, signatures, isMethod, oa, debug)
    }

    /* Checks the overloading rules: subtype / exclusion / meet */
    private def validOverloadingInner(first: Declared,
				      second: Declared,
				      signatures: List[Declared],
				      isMethod: Boolean,
				      oa: OverloadingOracle,
				      debug:Boolean=false): Boolean = {
      val (fa, ga) = (first.arrow, second.arrow)
      true
      
      // the one test that reads no type, first
      if (functionalMethodsAtOnePosition(first, second, isMethod)) { true }
      else if (oa.lteq(fa, ga)) { true }
      else if (oa.lteq(ga, fa)) { true }
      else if (meetRule(first, second, signatures, isMethod, oa, debug)) { true }
      else if (oa.excludes(first.forExclusion, second.forExclusion)) { true }
      else { coverageRule(first, second, signatures, isMethod, oa) }
    
      
  /*    
      println("Specificity\n")
      val b1 = oa.lteq(fa, ga)
      if (b1) true 
      val b2 = oa.lteq(ga, fa) 
      if (b2) return true
      println("Meet Rule\n")
      val b3 = meetRule(first, second, signatures, isMethod, oa, debug)
      if (b3) return true
      println("Exclusion\n")
      val b4 = oa.excludes(fa, ga) 
      println("Done")
      return b4
  */

      //if (b1) !b2 else ( b2 || b3 || b4 )  //JT: It looks like the duplicate rule IS enforced somewhere else
      //(b1 || b2 || b3 || b4)
    }

    /* The Meet Rule for Functional Methods: two functional methods with their self
     * parameters at one position are a valid overloading among the top-level functionals;
     * the meet the rule asks of a trait or object that provides both is checked for that
     * trait or object (checkOverloading's loop over them). */
    private def functionalMethodsAtOnePosition(first: Declared,
                                               second: Declared,
                                               isMethod: Boolean): Boolean =
      !isMethod && first.self.isDefined && first.self == second.self &&
      first.functional.exists(isFunctionalMethod) && second.functional.exists(isFunctionalMethod)

    private def meetRule(first: Declared,
    	                 second: Declared,
			 signatures: List[Declared],
			 isMethod: Boolean,
			 oa: OverloadingOracle,
			 debug : Boolean = false): Boolean = {
      val (fa, fsp) = (first.arrow, first.self)
      val (ga, gsp) = (second.arrow, second.self)
      val b1 = fsp == gsp
      // a varargs declaration offers its expansion at the pair's number of arguments
      val b2 = (fsp == gsp) &&
      declarationsAt(signatures, first.size, isMethod).exists(third => {
              val (ha, hsp) = (third.arrow, third.self)
              val a1 = (hsp == fsp) 
              val a2 = a1 && oa.lteq(ha, fa) 
              val a3 = a2 && oa.lteq(ha, ga) 
              val a4 = a3 && (if (isMethod && fsp.isDefined)
                                oa.isMeet(withoutSelf(ha, fsp.get), withoutSelf(fa, fsp.get), withoutSelf(ga, fsp.get), false, debug)
                              else oa.isMeet(ha, fa, ga, isMethod, debug))
     //         if (debug)
     //             println("" + ha + " " + a1 + a2 + a3 + a4)
                   
              a4})
      b2
    }

    // the self parameter of a functional method is compared as a dotted method's receiver is, wherever it sits
    private def withoutSelf(a: ArrowType, i: Int): ArrowType = {
      val d = a.getDomain match {
        case t: TupleType =>
          NF.makeTupleType(NU.getSpan(t), toJavaList(toListFromImmutable(t.getElements).zipWithIndex.filter(_._2 != i).map(_._1)))
        case t => NF.makeTupleType(NU.getSpan(t), toJavaList(List[Type]()))
      }
      NF.makeArrowType(NU.getSpan(a), d, a.getRange, a.getInfo.getStaticParams)
    }

    /* The Meet Rule's closed-trait case, for functions and functional methods: the
     * declarations whose domains are below both domains together hold every value of
     * their overlap, as the comprises clauses show (OverloadingOracle.coversOverlap).
     * For functional methods of a trait or object that provides them, the overlap is
     * read without the self parameter, as meetRule reads the meet. */
    private def coverageRule(first: Declared,
                             second: Declared,
                             signatures: List[Declared],
                             isMethod: Boolean,
                             oa: OverloadingOracle): Boolean = {
      val (fa, fsp) = (first.arrow, first.self)
      val (ga, gsp) = (second.arrow, second.self)
      if (fsp != gsp || (isMethod && fsp.isEmpty)) false
      else {
        val hs = declarationsAt(signatures, first.size, isMethod).collect {
          case Declared(ha, hsp, _, _, _, _, _) if hsp == fsp && !(ha eq fa) && !(ha eq ga) &&
                               oa.lteq(ha, fa) && oa.lteq(ha, ga) => ha }
        if (isMethod) {
          val i = fsp.get
          oa.coversOverlap(withoutSelf(fa, i), withoutSelf(ga, i), hs.map(withoutSelf(_, i)))
        }
        else oa.coversOverlap(fa, ga, hs)
      }
    }

    /* The return types of a declaration o and of a declaration p that it keeps the type
     * declaring it from inheriting (Members.Named.replaced). Where their parameter
     * types are the same, the two are checked as the pair of an overloading was, o being the
     * more specific, two getters among them, a dotted method's receiver read as the type that
     * declares it (Declared.returned) (overloading.tex, "Declarations with Static
     * Parameters", the Return Type Rule); where o has the modifier override and widens p's,
     * o's return type must be a subtype of p's (traits.tex, "Method Declarations"): with static
     * parameters, at every instance of p, and where both declare as many of their own, also
     * position by position. */
    private def checkOverridingReturnType(name: IdOrOpOrAnonymousName,
                                          o: (JavaFunctional, StaticTypeReplacer, TraitType),
                                          p: (JavaFunctional, StaticTypeReplacer, TraitType),
                                          equal: Boolean,
                                          oracle: OverloadingOracle): Unit = {
      def arrow(d: (JavaFunctional, StaticTypeReplacer, TraitType)) =
        if (isFunctionalMethod(d._1)) toFunctionalMethodArrows(List(d)).headOption
        else toMethodArrows(List(d)).headOption
      (arrow(o), arrow(p)) match {
        case (Some(od), Some(pd)) =>
          // a varargs o in the place of a p without varargs is read at p's number of parameters
          val (oa, pa) = ((if (equal && pd.least.isEmpty) od.at(pd.size).getOrElse(od) else od).returned, pd.returned)
          if (equal) {
            returnTypeCheck(name, oa, pa, oracle)
            returnTypeCheck(name, pa, oa, oracle)
          } else {
            def own(a: ArrowType) = toListFromImmutable(a.getInfo.getStaticParams).filter(!_.isLifted)
            // the self parameter, or a dotted method's receiver, apart
            val at = oa.self.getOrElse(0)
            val holds =
              if (own(oa.arrow).isEmpty && own(pa.arrow).isEmpty)
                isTrue(typeAnalyzer.subtype(oa.arrow.getRange, pa.arrow.getRange))(typeAnalyzer)
              else oracle.sa.subtypeUA(withoutSelf(oa.arrow, at), withoutSelf(pa.arrow, at)) &&
                   oracle.satisfiesPositionalRule(oa.arrow, pa.arrow)
            if (!holds)
              returnTypeError(mergeSpan(oa.arrow, pa.arrow),
                    "For " + name + ",\nthe return type of the overriding declaration " + typeAndSpanToString(oa.arrow) +
                    " should be a subtype of the\n    return type of the declaration it overrides " + typeAndSpanToString(pa.arrow))
          }
        case _ =>
      }
    }

    /* Each declaration with the modifier override that the trait or object tt declares must
     * override some inherited declaration: one of its name and kind, with self at the same
     * position, whose parameter types without self are strictly below its own, the pairs that
     * a type's own declaration has replaced (Members.Named.replaced). It is a static error
     * if it overrides none, so also where the parameter types are equal (traits.tex, "Method
     * Declarations"). A declaration whose own parameter types, or those of an inherited
     * declaration of its name, kind and self position, have a missing type is not judged:
     * that type has its own error. */
    private def checkOverridesSomething(kindAndName: String, members: Members,
                                        overridden: List[(Members.Declaration, Members.Declaration, Boolean)]): Unit =
      for (d@(o, _, _) <- toListFromImmutable(members.all).sortWith(providedBefore) ;
           if o.mods.isOverride && members.isOwn(d) &&
              !overridden.exists(x => (x._1 eq d) && !x._3) &&
              members.parameters(d).isDefined &&
              !members.all(o.name).exists(p => !members.isOwn(p) && Members.sameKind(o, p._1) && members.parameters(p).isEmpty)) {
        val shown =
          (if (isFunctionalMethod(o)) toFunctionalMethodArrows(List(d)).headOption
           else toMethodArrows(Set(d)).headOption) match {
            case Some(a) => typeAndSpanToString(a.arrow)
            case None => o.toString }
        error(o.getSpan,
              "Invalid override of " + o.name + " in " + kindAndName + ":\n    " + shown +
              " has the modifier override and does not override any inherited declaration.")
      }

    private def returnTypeCheck(name: IdOrOpOrAnonymousName,
    	    			first: Declared,
                                second: Declared,
			        oa: OverloadingOracle) = {
      val (fa, fsp) = (first.arrow, first.self)
      val (ga, gsp) = (second.arrow, second.self)
//          println("Satisfies return type rule?\n   " + typeAndSpanToString(fa) + "\n   " + typeAndSpanToString(ga))
      if (!oa.satisfiesReturnTypeRule(fa, ga)) {
//        println("For " + name + ",\nthe return type of " + typeAndSpanToString(fa) + " should be a subtype of the\n    return type of " + typeAndSpanToString(ga))
        returnTypeError(mergeSpan(fa, ga),
	      "For " + name + ",\nthe return type of " + typeAndSpanToString(fa) + " should be a subtype of the\n    return type of " + typeAndSpanToString(ga))
      }
      else if (oa.lteq(fa, ga) && !oa.satisfiesPositionalRule(fa, ga))
        returnTypeError(mergeSpan(fa, ga),
              "For " + name + ",\nthe static parameters of " + typeAndSpanToString(fa) + " should correspond position by position\n    to those of " + typeAndSpanToString(ga) +
              ":\n    of the same kinds, with a return type that is a subtype of the other's under that correspondence.")
    }


    /* Drop the first element denoting the receiver type of the given type. */
    private def dropReceiver(param: Type) = param match {
      case STupleType(info, _::ty::Nil, None, Nil) => ty
      case STupleType(info, elements, varargs, keywords) =>
        STupleType(info, elements.takeRight(elements.size-1), varargs, keywords)
      case _ => NodeFactory.makeVoidType(NU.getSpan(param))
    }

    def isDeclaredName(f: IdOrOpOrAnonymousName) = f match {
        case SId(_,_,str) => IdentifierUtil.validId(str) ||
                             com.sun.fortress.compiler.NamingCzar.isLiftedCoercionName(str)
        case SOp(_,_,str,_,_) => NU.validOp(str)
        case _ => false
    }

    // the names whose declarations the overloading rules are checked for: every operator,
    // symbolic ones such as + and the subscripts as well as those named by a word of
    // capitals, each identifier that isDeclaredName admits, and each lifted coercion (overloading.tex,
    // "Principles of Overloading"); the export check reads it too, with isDeclarationName
    def isCheckedName(f: IdOrOpOrAnonymousName) = f match {
        case SOp(_,_,_,_,_) => true
        case _ => isDeclaredName(f)
    }

    def isDeclaredMethod(f: JavaFunctional) = f match {
        case SDeclaredMethod(_,_) => true
        case _ => false
    }

    def isGetter(f: JavaFunctional) = f match {
        case SFieldGetterMethod(_,_) => true
        case _ => false
    }

    def isSetter(f: JavaFunctional) = f match {
        case SFieldSetterMethod(_,_) => true
        case _ => false
    }

    def isFunction(f: JavaFunctional) = f match {
        case SDeclaredFunction(_) => true
        case SFunctionalMethod(_,_) => true
        case SConstructor(_,_,_,_,_) => true
        case _ => false
    }

    def isFunctionalMethod(f: JavaFunctional) = f match {
        case SFunctionalMethod(_,_) => true
        case _ => false
    }

    def isDeclaredVariable(v: JavaVariable) = v match {
        case SDeclaredVariable(_) => true
        case _ => false
    }

    private def mergeSpan(first: ArrowType, second: ArrowType): Span = mergeSpan(NU.getSpan(first), NU.getSpan(second))

    private def mergeSpan(first: Span, second: Span): Span = new MultiSpan(first, second)

    /* The domain of a declaration with these parameters, after the receiver of a dotted method. */
    private def domainOf(receiver: Option[Type], params: JavaList[Param]): Type = {
      val types = toListFromImmutable(params).map(p => (NU.isVarargsParam(p), paramToType(p)))
      if (types.forall(_._2.isDefined)) {
        val (varargs, plain) = types.partition(_._1)
        Signature.domainOf(receiver.toList ++ plain.map(_._2.get), varargs.headOption.flatMap(_._2), Nil)
      } else {
        val span = NU.spanAll(params)
        error(span,
              "Type checking couldn't infer the type of " + params)
        NodeFactory.makeVoidType(span)
      }
    }

    private def error(loc: Span, msg: String) =
        errors = errors ::: List(TypeError.make(msg, loc))

    private def returnTypeError(loc: Span, msg: String) =
        errors = errors ::: List(new ReturnTypeError(msg, loc))


    // The following is used by the ExportChecker.

    def coverOverloading(set: Set[JavaFunction]) = {
      var result = Set[JavaFunction]()
      for (f <- set ; if !coveredBy(f, set)) {
        result = result + f
      }
      result = result.filter {
        case SDeclaredFunction(_) => true
        case _ => false
      }
      result.map { case SDeclaredFunction(fd) => fd }
    }

    /*
     * Set may contain the object f; if so, ignore it.
     */
    private def coveredBy(f: JavaFunction, set: Set[JavaFunction]): Boolean = {
      var result = false
      for (g <- set ; if !result && f != g && coveredBy(f, g)) { result = true }
      result
    }

    /* Whether the signature of f is covered by the signature of g */
    /* (If signatures are identical, then NOT covered; this is necessary for error reporting of duplicate definitions. */
    private def coveredBy(f: JavaFunction, g: JavaFunction): Boolean =
      globalOracle.lteq(f, g) && !globalOracle.lteq(g, f) && globalOracle.satisfiesReturnTypeRule(f, g)

}

object OverloadingChecker {
  /* A functional's static parameters (getStaticParameters), each with all its bounds, those that
   * its where clause gives it too, and after them the variables of that clause, which are static
   * parameters to the rules, whatever name a declaration gives them (Signature). One of its
   * trait's has those bounds as well, since a type has the method only where the clause holds. */
  def boundedStaticParameters(f: JavaFunctional, lifted: Boolean): JavaList[StaticParam] =
    Signature.of(f, STypesUtil.whereClauseRead(f)) match {
      case Some(s) => toJavaList(if (lifted) s.ofTrait.map(s.withAsked(_)) ++ s.ownAndVariables else s.ownAndVariables)
      case None => getStaticParameters(f, lifted) // a parameter has no type: refused already
    }
}
