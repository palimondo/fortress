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
import edu.rice.cs.plt.collect.Relation
import edu.rice.cs.plt.tuple.{Option => JavaOption}
import edu.rice.cs.plt.tuple.{Pair => JavaPair}
import edu.rice.cs.plt.collect.Relation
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
import com.sun.fortress.compiler.index.TypeConsIndex
import com.sun.fortress.compiler.index.{Function => JavaFunction}
import com.sun.fortress.compiler.index.{Functional => JavaFunctional}
import com.sun.fortress.compiler.index.{FunctionalMethod => JavaFunctionalMethod}
import com.sun.fortress.compiler.index.{Method => JavaMethod}
import com.sun.fortress.compiler.index.{Variable => JavaVariable}
import com.sun.fortress.compiler.index.{HasSelfType => JavaHasSelfType}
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
import com.sun.fortress.scala_src.typechecker.staticenv.KindEnv
import com.sun.fortress.scala_src.types.TypeAnalyzer
import com.sun.fortress.scala_src.useful._
import com.sun.fortress.scala_src.useful.Lists._
import com.sun.fortress.scala_src.useful.Options._
import com.sun.fortress.scala_src.useful.STypesUtil._
import com.sun.fortress.scala_src.useful.SNodeUtil.alphaRename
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
        : List[(ArrowType,Option[Int],Option[JavaFunctional])] =
      getFunctions(index, f, compilation_unit.isInstanceOf[ComponentIndex])

    private def getFunctions(index: CompilationUnitIndex,
                             f: IdOrOpOrAnonymousName)
        : List[(ArrowType,Option[Int],Option[JavaFunctional])] =
      getFunctions(index, f, false)

    private def getFunctions(index: CompilationUnitIndex,
                             f: IdOrOpOrAnonymousName,
                             onlyConcrete: Boolean)
        : List[(ArrowType,Option[Int],Option[JavaFunctional])] = {
      val fndecls = toSet(index.functions.matchFirst(f)).asInstanceOf[Set[JavaFunctional]]
      val fns = toFunctionArrows(fndecls, onlyConcrete)
      if ( index.variables.keySet.contains(f) )
        index.variables.get(f) match {
          case SDeclaredVariable(lvalue)
               if lvalue.getIdType.unwrap.isInstanceOf[ArrowType] =>
            fns :+ ((lvalue.getIdType.unwrap.asInstanceOf[ArrowType], None, None))
          case _ => fns
        }
      else fns
    }

    private def getFunctionalMethods(index: CompilationUnitIndex, f: IdOrOpOrAnonymousName): List[(ArrowType,Option[Int],Option[JavaFunctional])] = {
        val fndecls = toSet(index.functions.matchFirst(f)).asInstanceOf[Set[JavaFunctional]]
        val fndeclsfiltered = fndecls.filter(f => f.isInstanceOf[JavaFunctionalMethod])
        toFunctionArrows(fndeclsfiltered, false)
    }
    
    private def getDeclaredFunctions(index: CompilationUnitIndex, f: IdOrOpOrAnonymousName): List[(ArrowType,Option[Int],Option[JavaFunctional])] = {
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
    // types, as toFunctionalMethodArrows reads them
    private def toFunctionArrows(set: Set[JavaFunctional], onlyConcrete: Boolean):
        List[(ArrowType,Option[Int],Option[JavaFunctional])] = {
      val arrows = set.filter(s => isFunction(s) &&
                      (!onlyConcrete || isFunctionalMethod(s) || s.asInstanceOf[JavaFunctional].body.isSome))
         .toList.sortWith(declaredBefore).map(f => (selfTyped(NF.makeArrowType(f.getSpan,
				     paramsToType(f.parameters, f.getSpan),
				     f.getReturnType.unwrap,
				     boundedStaticParameters(f, true)), f,
				     (ps: JavaList[Param]) => NF.makeArrowType(f.getSpan, paramsToType(ps, f.getSpan),
				       f.getReturnType.unwrap, boundedStaticParameters(f, true))),
		           if (isFunctionalMethod(f))
			     Some(f.asInstanceOf[JavaFunctionalMethod].selfPosition)
			   else None,
			   Some(f)))
      def isAbstract(a: (ArrowType,Option[Int],Option[JavaFunctional])) =
        a._3.exists(f => isFunctionalMethod(f) && f.body.isNone)
      if (!onlyConcrete || !arrows.exists(isAbstract)) return arrows
      // each functional method's declaring trait or object, and the traits that it extends
      // at any depth, read on the declarations themselves, with no instance of their
      // static parameters
      def declarer(f: JavaFunctional): Option[TypeConsIndex] =
        toOption(typeAnalyzer.traits.typeCons(f.asInstanceOf[JavaFunctionalMethod].declaringTrait))
      def above(d: TypeConsIndex): List[TypeConsIndex] = d match {
        case di: TraitIndex =>
          typeAnalyzer.extend(toListFromImmutable(di.staticParameters), None)
                      .ancestors(STypesUtil.declToTraitType(di.ast)).toList.flatMap {
            case at: TraitType => toOption(typeAnalyzer.traits.typeCons(at.getName)).toList
            case _ => Nil }
        case _ => Nil }
      val declared = arrows.map(a => {
        val d = a._3.filter(isFunctionalMethod).flatMap(declarer)
        (a, d, d.map(above).getOrElse(Nil)) })
      // an abstract one that a functional method of a trait or object extending its
      // declarer implements with the same parameter types
      def implemented(a: (ArrowType,Option[Int],Option[JavaFunctional]), ad: Option[TypeConsIndex]) =
        isAbstract(a) && ad.isDefined &&
        declared.exists { case (c, cd, cabove) =>
          !(c._1 eq a._1) && c._2 == a._2 && cd.isDefined && !(cd.get eq ad.get) &&
          cabove.exists(_ eq ad.get) && globalOracle.equiv(a._1, c._1) }
      declared.filter { case (a, ad, _) => !implemented(a, ad) }.map(_._1)
    }

    // for functional methods: every one the type provides, abstract ones included, as
    // toMethodArrows reads dotted ones; but an abstract one implemented by a declaration
    // of a subtype with the same parameter types
    private def toFunctionalMethodArrows(set: Set[(JavaFunctional, StaticTypeReplacer, TraitType)],
                                         oracle: OverloadingOracle):
        List[(ArrowType,Option[Int],Option[JavaFunctional])] = {
      val arrows = set.filter(p => p match { case (f, _, _) => isFunctionalMethod(f)})
         .toList.sortWith(providedBefore).map(p => p match { case (f, replacer, tt) =>
              //TODO: Figure out whether I should get the lifted parameters or not. The original code DID.  I think the answer is NO. 2/21/2012
              val (sparams, apart) = ownStaticParamsApart(f)
              ((selfTyped(NF.makeArrowType(f.getSpan,
                                replacer.replaceIn(apart(paramsToType(f.parameters, f.getSpan))),
                                replacer.replaceIn(apart(f.getReturnType.unwrap)),
				sparams), f,
                  (ps: JavaList[Param]) => NF.makeArrowType(f.getSpan,
                                replacer.replaceIn(apart(paramsToType(ps, f.getSpan))),
                                replacer.replaceIn(apart(f.getReturnType.unwrap)),
                                sparams)),
               Some(f.asInstanceOf[JavaFunctionalMethod].selfPosition),
	       Some(f)), tt)})
      def implemented(a: (ArrowType,Option[Int],Option[JavaFunctional]), tt: TraitType) =
        a._3.get.asInstanceOf[JavaFunction].body.isNone &&
        arrows.exists(p => p match { case (c, ctt) =>
          !(c._1 eq a._1) && c._2 == a._2 && typeAnalyzer.lteq(ctt, tt) && !typeAnalyzer.lteq(tt, ctt) &&
          oracle.equiv(a._1, c._1) })
      arrows.filter(p => !implemented(p._1, p._2)).map(_._1)
    }

    /* A declaration's parameter types without self, as the trait or object being checked
     * has them, over the method's own static parameters renamed apart (ownStaticParamsApart):
     * what STypesUtil.providedMethods compares. */
    private def paramsWithoutSelf(d: (JavaFunctional, StaticTypeReplacer, TraitType)): Option[Type] = d match {
      case (f, replacer, _) =>
        val ps = toListFromImmutable(f.parameters)
        val kept = f match {
          case m: JavaFunctionalMethod => ps.zipWithIndex.filter(_._2 != m.selfPosition).map(_._1)
          case _ => ps }
        STypesUtil.paramsToType(kept, f.getSpan).map { t =>
          val (sparams, apart) = ownStaticParamsApart(f)
          replacer.replaceIn(insertStaticParams(apart(t), sparams)) }
    }

    // for dotted methods
    // a getter or setter is a dotted method too (traits.tex, "Method Declarations"): its
    // receiver and, for a setter, its one parameter, as a declared method's are read
    private def toMethodArrows(set: Set[(JavaFunctional, StaticTypeReplacer, TraitType)])
                           : List[(ArrowType,Option[Int],Option[JavaFunctional])] =
      set.filter(p => p match { case (f, _, _) =>
                   isDeclaredMethod(f) || ((isGetter(f) || isSetter(f)) && f.getReturnType.isSome) })
         .toList.map(p => p match { case (f, replacer, _) =>
              val (sparams, apart) = ownStaticParamsApart(f)
              def arrow(receiver: Type) =
                NF.makeArrowType(f.getSpan,
	                         tupleParamSpread(replacer.replaceIn(apart(paramsToType(receiver, f.parameters, f.getSpan))), f),
                		 replacer.replaceIn(apart(f.getReturnType.unwrap)),
				 sparams)
              val self = f.asInstanceOf[JavaMethod].selfType.unwrap
              val plain = plainReceiver(self)
              val a = arrow(plain)
              if (!(plain eq self)) exclusionArrows.put(a, arrow(self))
              (a,
               None,
	       Some(f))})

    /* A dotted method's receiver as specificity, the Meet Rule and the Return Type Rule read it:
     * where the declaring trait's self type comes from its F-bound, its self-type parameter the
     * one type it lists, the plain trait type, as a functional method's self parameter is read
     * (FunctionalMethod.parameters); the exclusion test alone reads the trait met with that
     * parameter, through exclusionArrows (P-157). */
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
    private def tupleParamSpread(dom: Type, f: JavaFunctional): Type =
      if (f.parameters.size == 1) spread(dom) else dom

    private def spread(dom: Type): Type = dom match {
      case STupleType(info, receiver :: STupleType(_, elems, None, Nil) :: Nil, None, Nil) if elems.size != 1 =>
        if (elems.isEmpty) receiver else STupleType(info, receiver :: elems, None, Nil)
      case _ => dom
    }

    // a dotted method, getters and setters among them, as toMethodArrows reads it, but its
    // receiver the plain type that declares it, at the instance that the checked type reaches: the
    // Return Type Rule reads a self-typed or comprising trait's signature at the plain trait
    // type (traits.tex, "Method Declarations"), while the exclusion test keeps the self type
    private def declaredReceiverArrow(d: (JavaFunctional, StaticTypeReplacer, TraitType))
                                     : Option[(ArrowType,Option[Int],Option[JavaFunctional])] =
      toMethodArrows(Set(d)).headOption.map(withDeclaredReceiver(_, d))

    private def withDeclaredReceiver(m: (ArrowType,Option[Int],Option[JavaFunctional]),
                                     d: (JavaFunctional, StaticTypeReplacer, TraitType))
                                    : (ArrowType,Option[Int],Option[JavaFunctional]) = m match {
      case (a, sp, f) =>
        val dom = a.getDomain match {
          // no parameters, or one of type () (tupleParamSpread): the receiver alone
          case t if !t.isInstanceOf[TupleType] => receiverOf(d)
          case STupleType(info, _ :: rest, varargs, keywords) => STupleType(info, receiverOf(d) :: rest, varargs, keywords)
          case t => t
        }
        (NF.makeArrowType(d._1.getSpan, dom, a.getRange, a.getInfo.getStaticParams), sp, f)
    }

    /* The dotted methods that a trait or object provides, as toMethodArrows reads them, each
     * arrow's declaredReceiverArrow kept beside it, keyed by its identity. Two dotted methods
     * whose arrows are equivalent, their receivers read as their self types, and whose plain
     * receivers are strictly ordered, are no duplicates: the object inherits both, and the one
     * declared lower is the more specific by its receiver, as where the traits have no self
     * type (traits.tex, "Method Declarations"); their return types are read so too
     * (lowerByReceiver). */
    private val declaredArrows = new java.util.IdentityHashMap[ArrowType, (ArrowType,Option[Int],Option[JavaFunctional])]()
    private def toMethodArrowsWithReceivers(set: Set[(JavaFunctional, StaticTypeReplacer, TraitType)])
                                           : List[(ArrowType,Option[Int],Option[JavaFunctional])] =
      set.toList.sortWith(providedBefore).flatMap(d => toMethodArrows(Set(d)).headOption.map { m =>
        declaredArrows.put(m._1, withDeclaredReceiver(m, d))
        m })
    private def lowerByReceiver(a: ArrowType, b: ArrowType, oracle: OverloadingOracle): Boolean = {
      val (da, db) = (declaredArrows.get(a), declaredArrows.get(b))
      da != null && db != null && oracle.equiv(a, b) && oracle.lteq(da._1, db._1) != oracle.lteq(db._1, da._1)
    }

    // the object expression being checked, under the name of its index, which the trait table
    // does not know (IndexBuilder.buildObjectExprIndex)
    private var objectExprChecked: Option[TraitType] = None

    // the type that declares d, its receiver; for an object expression's own declaration, the
    // object expression's type, its methods' self type
    private def receiverOf(d: (JavaFunctional, StaticTypeReplacer, TraitType)): Type = d match {
      case (m: JavaMethod, _, owner) if m.selfType.isSome &&
           objectExprChecked.exists(t => NU.nameString(t.getName) == NU.nameString(owner.getName)) =>
        m.selfType.unwrap
      case _ => d._3
    }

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
       if (fresh.isEmpty) (t: Type) => t else (t: Type) => alphaRename(fresh, t).asInstanceOf[Type])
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
                                             own: List[(ArrowType,Option[Int],Option[JavaFunctional])]): Unit =
      for ( lib <- implicitLibrary ; (la, _, _) <- getFunctions(lib, name) ;
            (oa, _, _) <- own ; if globalOracle.equiv(oa, la) )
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
                                                        globalEnv).check()

        // Now check trait and object declarations.
        val typesInComp = compilation_unit.typeConses
        for ( t <- toSet(typesInComp.keySet) ; if NU.isTraitOrObject(typesInComp.get(t)) ) {
            val traitOrObject = typesInComp.get(t).asInstanceOf[TraitIndex]
            val traitKindAndName = (traitOrObject match { case _:ObjectTraitIndex => "object "; case _ => "trait " }) + NU.getName(traitOrObject.ast)
            // Extend the type analyzer with the collected static parameters
            val oldTypeAnalyzer = typeAnalyzer
            // Add static parameters of the enclosing trait or object
            typeAnalyzer = typeAnalyzer.extend(toListFromImmutable(traitOrObject.staticParameters),
                                               None)
            staticParamsInScope = toListFromImmutable(traitOrObject.staticParameters)
            val oracle = new OverloadingOracle()(typeAnalyzer)
            checkSetters(traitOrObject)
            checkFieldAccessors(traitOrObject, Nil)

            val tt = STypesUtil.declToTraitType(traitOrObject.ast)
	        // the methods the trait or object provides, by the traits chapter's inheritance
	        checkProvider(traitKindAndName, tt, allMethods(tt, typeAnalyzer), None, oracle)
            typeAnalyzer = oldTypeAnalyzer
            staticParamsInScope = Nil
        }

        // Each object expression of a component provides methods as a named object does, read
        // at the static parameters of the declarations that enclose it.
        if ( compilation_unit.isInstanceOf[ComponentIndex] )
          for ((oe, sparams, wheres) <- objectExpressions(compilation_unit.ast)) {
            val oldTypeAnalyzer = typeAnalyzer
            typeAnalyzer = typeAnalyzer.extend(sparams, None)
            staticParamsInScope = sparams
            val oi = IndexBuilder.buildObjectExprIndex(oe)
            checkSetters(oi)
            checkFieldAccessors(oi, wheres)
            val tt = STypesUtil.declToTraitType(oi.ast)
            objectExprChecked = Some(tt)
            checkProvider("object expression", tt, allMethodsOfObjectExpr(oi, typeAnalyzer), Some(oi),
                          new OverloadingOracle()(typeAnalyzer))
            objectExprChecked = None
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
     * checked, under its where clause and those around it (wheres, the outermost first).
     */
    private def checkFieldAccessors(ti: TraitIndex, wheres: List[WhereClause]): Unit = {
            val decl = ti.ast.asInstanceOf[TraitObjectDecl]
            lazy val analyzer = (wheres ++ memberWhere(decl)).foldLeft(typeAnalyzer)((a, w) =>
                                  a.extend(Nil, Some(w)))
            val fields: List[Binding] =
              toOption(NU.getParams(decl)).map(toListFromImmutable(_)).getOrElse(Nil) ++
              toListFromImmutable(NU.getDecls(decl)).flatMap {
                case SVarDecl(_, lhs, _) => lhs
                case _ => Nil }
            for ( f <- fields ; fieldType <- toOption(NU.optTypeOrPatternToType(f.getIdType)) ) {
                val name = f.getName
                def mustBe(what: String) =
                  "The type of the field " + name + ", " + fieldType + ", must be " + what + " with the same name, "
                for ( getter <- Option(ti.getters.get(name)) ; if getter.fnDecl.isSome ;
                      returnType <- toOption(getter.getReturnType) ; if ! analyzer.lteq(fieldType, returnType) )
                    returnTypeError(getter.getSpan,
                          mustBe("a subtype of\n    the return type of a getter") + returnType + ".")
                for ( setter <- Option(ti.setters.get(name)) ; if setter.fnDecl.isSome && setterFitsGetter(ti, name) ;
                      paramType <- setterParameterType(ti, name) ; if ! analyzer.lteq(paramType, fieldType) )
                    error(setter.getSpan,
                          mustBe("a supertype of\n    the parameter type of a setter") + paramType + ".")
            }
    }

    /* The overloading, return type and override checks of the methods that the trait or
     * object tt provides, of the gathered methods; self, tt's index where the trait table does
     * not know tt, as for an object expression. */
    private def checkProvider(kindAndName: String, tt: TraitType,
                              methods: Relation[IdOrOpOrAnonymousName, (JavaFunctional, StaticTypeReplacer, TraitType)],
                              self: Option[TraitIndex], oracle: OverloadingOracle): Unit = {
	        val (methodsR, overridden) = providedAndOverridden(tt, methods, typeAnalyzer, paramsWithoutSelf, self)

	        // A declaration that tt inherits through a conditional extends entry is provided only
	        // where the entry's conditions hold (trait-parameters.tex, "Where Clauses"). So the
	        // declarations of a name are checked in readings: for each set of conditions under
	        // which tt reaches a declarer, the declarations that tt provides there, checked
	        // together with the conditions holding, as providedAndOverridden reads an override.
	        // reached: each type that tt reaches, by name, with each set of conditions under which
	        // it does, a condition named by its text; a condition on a type variable that the
	        // analyzer does not bind is not held, as providedAndOverridden leaves it.
	        import com.sun.fortress.scala_src.types.TypeAnalyzerUtil.substitute
	        val condOf = scala.collection.mutable.Map[String, (Id, BaseType)]()
	        val reached = scala.collection.mutable.Map[String, Set[Set[String]]]()
	        def reach(t: TraitType, conds: Set[String]): Unit = {
	          val k = NU.nameString(t.getName)
	          val at = reached.getOrElse(k, Set[Set[String]]())
	          if (at.contains(conds)) return
	          reached(k) = at + conds
	          val index = if (self.isDefined && k == NU.nameString(tt.getName)) self
	                      else toOption(typeAnalyzer.traits.typeCons(t.getName))
	          index match {
	            case Some(ti: TraitIndex) =>
	              val params = toListFromImmutable(ti.staticParameters)
	              val args = toListFromImmutable(t.getArgs)
	              for (tw <- toListFromImmutable(ti.extendsTypes)) tw.getBaseType match {
	                case p: TraitType =>
	                  val cs = KindEnv.extendsConditions(tw).flatMap { case SWhereExtends(_, x, bs) =>
	                    substitute(args, params, NF.makeVarType(NU.getSpan(x), x)) match {
	                      case SVarType(_, id, _) if typeAnalyzer.env.staticParam(id).isDefined =>
	                        bs.map(b => { val bt = substitute(args, params, b).asInstanceOf[BaseType]
	                                      val c = id.getText + " extends " + bt
	                                      condOf(c) = (id, bt); c })
	                      case _ => Nil } }
	                  reach(substitute(args, params, p).asInstanceOf[TraitType], conds ++ cs)
	                case _ => }
	            case _ =>
	          }
	        }
	        reach(tt, Set())
	        def conditionsClause(conds: Set[String]): WhereClause =
	          NF.makeWhereClause(NU.getSpan(tt), toJavaList(List[WhereBinding]()),
	                             toJavaList(conds.toList.sorted.map(c => condOf(c) match { case (id, b) =>
	                               new WhereExtends(NF.makeSpanInfo(NU.getSpan(id)), id, toJavaList(List(b))): WhereConstraint })))
	        def present(d: (JavaFunctional, StaticTypeReplacer, TraitType), conds: Set[String]) =
	          reached.getOrElse(NU.nameString(d._3.getName), Set(Set[String]())).exists(_.subsetOf(conds))
	        val readings = reached.values.flatten.toSet.foldLeft(Set(Set[String]()))((rs, c) => rs ++ rs.map(_ ++ c))
	        for (f <- toSet(methodsR.firstSet) ; if isCheckedName(f) ) {
                  val all = toSet(methodsR.matchFirst(f))
                  // a reading is skipped where one whose conditions it holds provides the same declarations
                  val sets = readings.toList.sortBy(_.size).map(c => (c, all.filter(present(_, c)))).
                               foldLeft(List[(Set[String], Set[(JavaFunctional, StaticTypeReplacer, TraitType)])]())(
                                 (kept, r) => if (kept.exists(k => k._2 == r._2 && k._1.subsetOf(r._1))) kept else kept :+ r)
                  for ((conds, mset) <- sets) {
                    val before = errors
                    val outerAnalyzer = typeAnalyzer
                    val outerParams = staticParamsInScope
                    val o = if (conds.isEmpty) oracle else {
                      typeAnalyzer = typeAnalyzer.extend(Nil, Some(conditionsClause(conds)))
                      staticParamsInScope = staticParamsInScope.map(p => typeAnalyzer.env.staticParam(p.getName).getOrElse(p))
                      new OverloadingOracle()(typeAnalyzer) }
	              val dottedMethods = mset.filter(x => x match { case (m, str, tt) => m.isInstanceOf[JavaMethod] &&
	      	      		  		     	     	      m.asInstanceOf[JavaMethod].selfType.isSome })  // unsure why this second condition
	              // getters, setters and the other dotted methods of the name, each kind as its own
	              // set: the kinds never share a name in a valid program (traits.tex:555, :573)
	              for (kindSet <- List(dottedMethods.filter(d => isGetter(d._1)),
	                                   dottedMethods.filter(d => isSetter(d._1)),
	                                   dottedMethods.filter(d => !isGetter(d._1) && !isSetter(d._1)))
	                   if kindSet.nonEmpty)
	                checkMethodOverloading(kindAndName, f, toMethodArrowsWithReceivers(kindSet), o)
	              val functionalMethods = mset.filter(x => x match { case (m, str, tt) => m.isInstanceOf[JavaFunction]})
	              checkMethodOverloading(kindAndName, f, toFunctionalMethodArrows(functionalMethods, o), o)
                    typeAnalyzer = outerAnalyzer
                    staticParamsInScope = outerParams
                    // a pair refused in an earlier reading is reported once
                    if (!conds.isEmpty) {
                      val seen = before.map(_.toString).toSet
                      errors = before ++ errors.drop(before.size).filterNot(e => seen(e.toString))
                    }
                  }
	        }
	        // a declaration and one it keeps from being inherited: their return types
	        for ((f, o, p, equal) <- overridden ; if isCheckedName(f))
	          checkOverridingReturnType(f, o, p, equal, oracle)
	        checkOverridesSomething(kindAndName, tt, methods, overridden, oracle)
    }

    /* The where clause under which the members of a trait or object are checked. */
    private def memberWhere(d: TraitObjectDecl): Option[WhereClause] =
      KindEnv.withExtendsConditions(toOption(NU.getWhereClause(d)),
                                    toListFromImmutable(NU.getExtendsClause(d)))

    /* The object expressions of the unit, each with the static parameters of the trait, object
     * and function declarations that enclose it, as TypeHierarchyChecker's finders read them,
     * and with their where clauses, the outermost first. */
    private def objectExpressions(ast: Node): List[(ObjectExpr, List[StaticParam], List[WhereClause])] = {
      var found = List[(ObjectExpr, List[StaticParam], List[WhereClause])]()
      object finder extends ExpressionWalker {
        var scope = List[StaticParam]()
        var wheres = List[WhereClause]()
        private def within(sparams: JavaList[StaticParam], where: Option[WhereClause], node: Any): Any = {
          val outer = (scope, wheres)
          scope = scope ++ toListFromImmutable(sparams)
          wheres = wheres ++ where
          super.walk(node)
          scope = outer._1
          wheres = outer._2
          node
        }
        override def walk(node: Any): Any = node match {
          case d: TraitObjectDecl => within(NU.getStaticParams(d), memberWhere(d), node)
          case f: FnDecl => within(NU.getStaticParams(f), toOption(f.getHeader.getWhereClause), node)
          case o: ObjectExpr => found = (o, scope, wheres) :: found ; super.walk(node)
          case _ => super.walk(node)
        }
      }
      finder(ast)
      found.reverse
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

    /* The methods that the trait or object ti declares or inherits, as gatherMethods reads them
     * with ti's static parameters bound. ti is named as the unit's trait table finds it: by its
     * own name where the unit declares it, else by its name qualified with the api that declares
     * it, as an instance names an imported api's trait. */
    private def providedBy(ti: TraitIndex): List[(JavaFunctional, StaticTypeReplacer, TraitType)] = {
      val ta = typeAnalyzer.extend(toListFromImmutable(ti.staticParameters), None)
      val own = STypesUtil.declToTraitType(ti.ast)
      val tt = if (toOption(typeAnalyzer.traits.typeCons(own.getName)).exists(_ eq ti)) own
               else toSet(globalEnv.apis.keySet).find(a => globalEnv.lookup(a).typeConses.get(own.getName) eq ti) match {
                 case Some(api) => NF.makeTraitType(NF.makeId(api, own.getName), own.getArgs)
                 case None => own }
      toSet(allMethods(tt, ta).secondSet).toList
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
        val (a, sp, f) = toFunctionArrows(Set[JavaFunctional](m), false).head
        val ownerParams = toListFromImmutable(owner.staticParameters)
        // the method at the static arguments args of an instance, the parameter's own given by op,
        // over the static parameters of the declarations around the instance and its own; or,
        // where there is no instance, over its type's static parameters too
        def at(op: Op, instance: Option[(List[StaticArg], List[StaticParam])]): (ArrowType,Option[Int],Option[JavaFunctional]) = {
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
          (NF.makeArrowType(NU.getSpan(a), sub.replaceIn(a.getDomain), sub.replaceIn(a.getRange), toJavaList(sparams)), sp, f)
        }
        val instances = oprInstances.filter(_._1 eq owner)
        val readings: List[(Option[(List[StaticArg], List[StaticParam])], List[String])] =
          if (instances.isEmpty) List((None, unitOperators))
          else instances.flatMap(i => passedOperators(i).filter(_._1 == param.getName.getText).map {
                 case (_, actual, fixed) => (Some((i._2, i._4)), if (fixed) List(actual) else unitOperators) })
        lazy val own = providedBy(owner).map(d => key(d._1)).toSet
        for ((instance, names) <- readings ; n <- names) {
          val op = NF.makeOp(m.name.asInstanceOf[Op], n)
          val others = getFunctionsFromCompilationUnit(compilation_unit, op).filter(_._3.forall(g =>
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
     * An inherited method's name is the one T gives it (StaticTypeReplacer.replaceIn), and a
     * method's fixity is that of its operator name. */
    private def checkOprInstances(): Unit = {
      val methodsOf = scala.collection.mutable.Map[String, List[(String, Class[_])]]()
      for (instance@(ti, _, at, _) <- oprInstances) {
        val tn = NU.nameString(NU.getName(ti.ast))
        val ops = methodsOf.getOrElseUpdate(tn, providedBy(ti).flatMap {
          case (f, replacer, _) => replacer.replaceIn(f.name) match {
            case op: Op => List((op.getText, op.getFixity.getClass: Class[_]))
            case _ => Nil } }.distinct)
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
    	    		       dFunctions: List[(ArrowType,Option[Int],Option[JavaFunctional])],
			       fMethods: List[(ArrowType,Option[Int],Option[JavaFunctional])],
			       oracle: OverloadingOracle) = {
      // These variables are used to improve the error message
      var x: ArrowType = null 
      var y: ArrowType = null  
      if (!dFunctions.forall(f => fMethods.forall( m => if (!(oracle.lteq(f._1,m._1))) true else { x = f._1; y = m._1; false } )))
        error(x.getInfo().getSpan(),"Overload violation: the declaration of top-level function " + name + " on line " + 
             x.getInfo().getSpan() + " is more specific than the declaration of the functional method " + name + " on line " + 
             y.getInfo().getSpan())
    }
    
    /* Checks the validity of the overloaded method declarations. */
    private def checkMethodOverloading(containingKindAndName: String,
    	    			       name: IdOrOpOrAnonymousName,
                                       triples: List[(ArrowType,Option[Int],Option[JavaFunctional])],
				       oracle: OverloadingOracle)
                                      : Unit =
      checkOverloading(containingKindAndName, name, triples, true, oracle)

    /* Checks the validity of the overloaded function declarations. */
    private def checkFunctionOverloading(containingKindAndName: String,
    	    			         name: IdOrOpOrAnonymousName,
                                         triples: List[(ArrowType,Option[Int],Option[JavaFunctional])],
					 oracle: OverloadingOracle)
                                        : Unit =
      checkOverloading(containingKindAndName, name, triples, false, oracle)

    /* Checks the validity of the overloaded function declarations. */
    private def checkOverloading(containingKindAndName: String,
    	    			 name: IdOrOpOrAnonymousName,
                                 triples: List[(ArrowType,Option[Int],Option[JavaFunctional])],
                                 isMethod: Boolean,
				 oracle: OverloadingOracle)
                                : Unit = 
        triples.size match {
                case 0 =>
                case 1 =>
                case _ => var signatures = List[(ArrowType,Option[Int],Option[JavaFunctional])]()
                          for ( sig@(at, sp, fnal) <- triples ) {
                                  // two functional methods are duplicates wherever their self parameters stand
                        	  signatures.find(p => p match { case (at2, sp2, _) => oracle.equiv(at, at2) && (sp == sp2 || (sp.isDefined && sp2.isDefined)) &&
                                                                 !lowerByReceiver(at, at2, oracle) }) match {
                                	case Some((at2: ArrowType,sp2,_)) => duplicateError(name, at, sp, at2, sp2, isMethod)
                                	case None =>
                              }	
                              // a dotted method's parameters are those after its receiver
                              val params = if (isMethod && sp.isEmpty) dropReceiver(at.getDomain) else at.getDomain
                              if ( checkBoundAny(params, toListFromImmutable(at.getInfo.getStaticParams)) ) {
                                		error(NU.getSpan(at), "A functional which takes a single parameter " +
                                				"of a parametric type bound by Any\n    cannot be overloaded.")
                              }
                                	signatures = sig :: signatures
                           }
                           var index = 1
                           // the pairs of signatures that the Return Type Rule refuses
                           var refusedByReturnType = List[((ArrowType,Option[Int],Option[JavaFunctional]), (ArrowType,Option[Int],Option[JavaFunctional]))]()
                           for ( first <- signatures ) {
                               signatures.slice(index, signatures.length).foreach(second => {
                                       val (f1, s1, thirds, returnAtOne) =
                                         if (varargsArity(first, isMethod) > 0 || varargsArity(second, isMethod) > 0) (first, second, signatures, false)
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
                                	      invalidOverloadingError(containingKindAndName, name, first._1, second._1)
                                       } else if (lowerByReceiver(first._1, second._1, oracle)) {
                                	      returnTypeCheck(name, declaredArrows.get(first._1), declaredArrows.get(second._1), oracle)
                                	      returnTypeCheck(name, declaredArrows.get(second._1), declaredArrows.get(first._1), oracle)
                                       } else {
                                	      val (fr, sr) = if (returnAtOne) (f1, s1) else (first, second)
                                	      returnTypeCheck(name, fr, sr, oracle)
                                	      returnTypeCheck(name, sr, fr, oracle)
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
                           val past = (signatures ++ signatures.flatMap(ofOneTuple(_, isMethod))).map(s => arityOf(s._1)).max + 1
                           for ((v, i) <- signatures.zipWithIndex; p <- signatures.drop(i + 1);
                                dv = varargsArity(v, isMethod); dp = varargsArity(p, isMethod); if dv > 0 || dp > 0;
                                n <- (if (dv > 0 && dp > 0) (math.max(dv, dp) - 1 to past).filter(n => n != dv || n != dp)
                                      else if (dv > 0) List(arityOf(p._1)).filter(n => n >= dv - 1 && n != dv)
                                      else List(arityOf(v._1)).filter(n => n >= dp - 1 && n != dp));
                                va <- readAt(v, dv, n, isMethod); pa <- readAt(p, dp, n, isMethod)) {
                             // the one declared lower is the more specific by its receiver, as above
                             lazy val lower = lowerByReceiver(va._1, pa._1, oracle)
                             if (oracle.equiv(va._1, pa._1) && (va._2 == pa._2 || (va._2.isDefined && pa._2.isDefined)) && !lower)
                               duplicateError(name, va._1, va._2, pa._1, pa._2, isMethod)
                             // the Meet Rule's third can be a varargs declaration read at n (meetRule)
                             else if (!validOverloading(va, pa, signatures, isMethod, oracle))
                               invalidOverloadingError(containingKindAndName, name, va._1, pa._1)
                             // where the signatures are ordered, as a varargs type Any holds a tuple,
                             // the loop above reported the pair
                             else if (!refusedByReturnType.contains((v, p)) ||
                                      !oracle.lteq(p._1, v._1) && !oracle.lteq(v._1, p._1)) {
                               val (fa, ga) = if (lower) (declaredArrows.get(va._1), declaredArrows.get(pa._1)) else (va, pa)
                               returnTypeCheck(name, fa, ga, oracle)
                               returnTypeCheck(name, ga, fa, oracle)
                             }
                           }
                           // A declaration whose one parameter takes a call's arguments as one
                           // tuple (takesOneTuple) meets a varargs one at every number of arguments
                           // that the varargs one takes, so the pair is read at each of those numbers
                           // but one, which the loop above reads, its expansion there as one tuple
                           // (atOneParameter). The first number that refuses the pair reports it.
                           for ((a, i) <- signatures.zipWithIndex; b <- signatures.drop(i + 1);
                                da = varargsArity(a, isMethod); db = varargsArity(b, isMethod); if (da > 0) != (db > 0);
                                (v, d, p) = if (da > 0) (a, da, b) else (b, db, a);
                                if p._2.isEmpty && takesOneTuple(p, isMethod))
                             (d - 1 to past).filter(_ != arityOf(p._1)).flatMap(readAt(v, d, _, isMethod)).exists(va => {
                               val before = errors
                               val (f1, s1, thirds, returnAtOne) = atOneParameter(va, p, signatures, isMethod)
                               if (!validOverloading(f1, s1, thirds, isMethod, oracle))
                                 invalidOverloadingError(containingKindAndName, name, va._1, p._1)
                               else if (returnAtOne || !isMethod) {
                                 returnTypeCheck(name, f1, s1, oracle)
                                 returnTypeCheck(name, s1, f1, oracle)
                               }
                               !(errors eq before)
                             })
                           // A varargs declaration's expansion to one parameter takes a call's
                           // arguments as one tuple too (ofOneTuple), so it is read beside each other
                           // declaration at each number of arguments but one, which is read above.
                           // A signature that is that expansion is read above beside one without
                           // varargs too. Where the varargs one has the other's parameters at that
                           // number, its receiver makes it the more specific there, and no call is left
                           // to the two.
                           for (v <- signatures; w <- ofOneTuple(v, isMethod); p <- signatures;
                                if !(p eq v) && (!(w eq v) || varargsArity(p, isMethod) > 0)) {
                             val single = if (isMethod) 2 else 1
                             val dv = varargsArity(v, isMethod)
                             val dp = varargsArity(p, isMethod)
                             val others = if (dp > 0) (dp - 1 to past).toList.flatMap(readAt(p, dp, _, isMethod)) else List(p)
                             def inPlaceOf(va: ArrowType, pa: ArrowType) = isMethod &&
                               (oracle.lteq(va, pa) || lowerByReceiver(va, pa, oracle)) &&
                               oracle.lteq(withoutSelf(pa, 0), withoutSelf(va, 0))
                             others.filter(pa => { val n = arityOf(pa._1)
                                                   n != single && !(n >= dv - 1 && readAt(v, dv, n, isMethod).exists(va => inPlaceOf(va._1, pa._1))) }).exists(pa => {
                               val before = errors
                               if (oracle.equiv(w._1, pa._1))
                                 duplicateError(name, w._1, w._2, pa._1, pa._2, isMethod)
                               else {
                                 val (f1, s1, thirds, _) = atOneParameter(w, pa, signatures, isMethod)
                                 if (!validOverloading(f1, s1, thirds, isMethod, oracle))
                                   invalidOverloadingError(containingKindAndName, name, w._1, pa._1)
                                 else {
                                   returnTypeCheck(name, f1, s1, oracle)
                                   returnTypeCheck(name, s1, f1, oracle)
                                 }
                               }
                               !(errors eq before)
                             })
                           }
    }

    /* The number of elements of a signature's domain: of a tuple, its elements; of any other
     * type, one. */
    private def arityOf(a: ArrowType): Int = a.getDomain match {
      case STupleType(_, es, None, Nil) => es.size
      case _ => 1
    }

    /* A declaration as a call of n arguments reads it: one without a varargs parameter (d = 0),
     * or a varargs one at its signature's d elements, as its signature; a varargs one at another
     * number, as its expansion there, its arrows for the exclusion test and with its declaring
     * receiver (declaredArrows) expanded beside it. */
    private def readAt(s: (ArrowType,Option[Int],Option[JavaFunctional]), d: Int, n: Int, isMethod: Boolean)
                      : Option[(ArrowType,Option[Int],Option[JavaFunctional])] =
      if (d == 0 || n == d) Some(s)
      else expandedAt(s._1, d, n, isMethod && s._2.isEmpty).map { a =>
        val e = exclusionArrows.get(s._1)
        if (e != null) expandedAt(e, d, n, isMethod && s._2.isEmpty).foreach(exclusionArrows.put(a, _))
        val r = declaredArrows.get(s._1)
        if (r != null) expandedAt(r._1, d, n, isMethod && s._2.isEmpty).foreach(x => declaredArrows.put(a, (x, r._2, r._3)))
        (a, s._2, s._3)
      }

    /* A varargs declaration at its expansion to one parameter, which takes the arguments of a
     * call as one tuple where that parameter's type holds it, the signature itself where it is
     * that expansion; none for a functional method, which takes self beside the parameter. */
    private def ofOneTuple(s: (ArrowType,Option[Int],Option[JavaFunctional]), isMethod: Boolean)
                          : Option[(ArrowType,Option[Int],Option[JavaFunctional])] = {
      val d = varargsArity(s, isMethod)
      def one(a: ArrowType): Option[ArrowType] = ((a.getDomain, isMethod) match {
        case (STupleType(_, es, None, Nil), false) if d == 2 && es.size == d => Some(es.head).filter(Signature.canHoldTuple(_))
        case (STupleType(info, receiver :: t :: rest, None, Nil), true) if d == rest.size + 2 && rest.size < 2 && Signature.canHoldTuple(t) =>
          Some(STupleType(info, t match {
            case STupleType(_, es, None, Nil) if !es.isEmpty => receiver :: es
            case _ => List(receiver, t) }, None, Nil))
        case _ => None
      }).map(t => NF.makeArrowType(NU.getSpan(a), t, a.getRange, a.getInfo.getStaticParams))
      val isThat = (s._1.getDomain, isMethod) match {
        case (t, false) => d == 1 && Signature.canHoldTuple(t)
        // a parameter of a tuple type, whose elements stand in its place (tupleParamSpread)
        case (STupleType(_, es, None, Nil), true) => d == 2 && es.size > 2
        case _ => false
      }
      if (d == 0 || s._2.isDefined) None
      else if (isThat) Some(s)
      else one(s._1).map(a => {
        val e = exclusionArrows.get(s._1)
        if (e != null) one(e).foreach(exclusionArrows.put(a, _))
        val r = declaredArrows.get(s._1)
        if (r != null) one(r._1).foreach(x => declaredArrows.put(a, (x, r._2, r._3)))
        (a, s._2, s._3)
      })
    }

    /* The declarations of a set as the Meet Rule offers them for a pair of n arguments: each
     * signature, and each varargs declaration's expansions at n, one by one, where its signature
     * has another number of elements, and to one parameter that is a tuple of n (ofOneTuple). */
    private def declarationsAt(signatures: List[(ArrowType,Option[Int],Option[JavaFunctional])],
                               n: Int, isMethod: Boolean)
                              : List[(ArrowType,Option[Int],Option[JavaFunctional])] =
      signatures ++ signatures.flatMap(s => {
        val k = varargsArity(s, isMethod)
        if (k > 0 && n >= k - 1 && n != k) expandedAt(s._1, k, n, isMethod && s._2.isEmpty).map((_, s._2, s._3)) else None }) ++
      signatures.flatMap(ofOneTuple(_, isMethod)).filter(s => arityOf(s._1) == n)

    private def duplicateError(name: IdOrOpOrAnonymousName, at: ArrowType, sp: Option[Int],
                               at2: ArrowType, sp2: Option[Int], isMethod: Boolean): Unit = {
      // the domain of the pair's declaration written first, whatever the order of the set
      val (shown, shownSp) = if (Span.comparePlaces(NU.getSpan(at2), NU.getSpan(at)) < 0) (at2, sp2) else (at, sp)
      error(mergeSpan(at, at2),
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

    /* The number of elements of a varargs declaration's signature, its varargs parameter read
     * as one argument, a dotted method's receiver counted; 0 for a declaration without a varargs
     * parameter. */
    private def varargsArity(s: (ArrowType,Option[Int],Option[JavaFunctional]), isMethod: Boolean): Int =
      s._3 match {
        case Some(f) if !f.parameters.isEmpty && NU.isVarargsParam(f.parameters.get(f.parameters.size - 1)) =>
          f.parameters.size + (if (isMethod && s._2.isEmpty) 1 else 0)
        case _ => 0
      }

    /* A varargs declaration's signature of d elements read at n arguments: its plain parameter
     * types, then its varargs type n - d + 1 times. Where a dotted method's one parameter has a
     * tuple type, the signature has its elements (tupleParamSpread), and they are that type; where
     * n leaves a dotted method one parameter of a tuple type, its elements stand there likewise. */
    private def expandedAt(a: ArrowType, d: Int, n: Int, dotted: Boolean): Option[ArrowType] = {
      val es = a.getDomain match {
        case STupleType(_, es, None, Nil) if es.size == d => es
        case t if d == 1 => List(t)
        case STupleType(_, receiver :: es, None, Nil) if d == 2 && dotted => List(receiver, NF.makeTupleType(NU.getSpan(a.getDomain), toJavaList(es)))
        case _ => Nil
      }
      if (es.isEmpty) None
      else {
        val dom = NF.makeTupleTypeOrType(NU.getSpan(a.getDomain), toJavaList(es.init ++ List.fill(n - d + 1)(es.last)))
        Some(NF.makeArrowType(NU.getSpan(a), if (dotted) spread(dom) else dom, a.getRange, a.getInfo.getStaticParams))
      }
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
     * too, as one of the library's type Index takes a pair, so that pair is read so as well
     * (overloading.tex, "Applicability to Dotted Method Calls"; advanced/overloading.tex,
     * "Subtype Rule"); since these name no type parameter, the
     * Return Type Rule reads it as answered here too, which the fourth element says, where
     * beside a type parameter's type it reads the written pair. The third element is what the
     * Meet Rule offers for the pair: where the pair is grouped, the declarations at the other's
     * number of parameters (declarationsAt), grouped as it is, so that one that declares the
     * meet is found; else the signatures. Neither is a varargs declaration's signature: such a
     * declaration is given at an expansion of it (the last loop of checkOverloading). */
    private def atOneParameter(first: (ArrowType,Option[Int],Option[JavaFunctional]),
                               second: (ArrowType,Option[Int],Option[JavaFunctional]),
                               signatures: List[(ArrowType,Option[Int],Option[JavaFunctional])],
                               isMethod: Boolean)
                              : ((ArrowType,Option[Int],Option[JavaFunctional]),
                                 (ArrowType,Option[Int],Option[JavaFunctional]),
                                 List[(ArrowType,Option[Int],Option[JavaFunctional])],
                                 Boolean) = {
      def named(s: (ArrowType,Option[Int],Option[JavaFunctional])) = s._1.getDomain match {
        case STupleType(_, List(_, _: VarType), None, Nil) => false
        case _ => true
      }
      def grouped(a: ArrowType): Option[ArrowType] = a.getDomain match {
        case STupleType(info, receiver :: elems, None, Nil) if elems.size > 1 =>
          Some(NF.makeArrowType(NU.getSpan(a),
                                STupleType(info, List(receiver, NF.makeTupleType(NU.getSpan(a.getDomain), toJavaList(elems))), None, Nil),
                                a.getRange, a.getInfo.getStaticParams))
        // no parameters: the receiver alone
        case receiver if !receiver.isInstanceOf[TupleType] =>
          Some(NF.makeArrowType(NU.getSpan(a),
                                NF.makeTupleType(NU.getSpan(a.getDomain), toJavaList(List(receiver, NF.makeVoidType(NU.getSpan(a.getDomain))))),
                                a.getRange, a.getInfo.getStaticParams))
        case _ => None
      }
      def atOne(s: (ArrowType,Option[Int],Option[JavaFunctional])) = grouped(s._1) match {
        case Some(g) =>
          val e = exclusionArrows.get(s._1)
          if (e != null) grouped(e).foreach(exclusionArrows.put(g, _))
          (g, s._2, s._3)
        case None => s
      }
      def thirdsFor(other: (ArrowType,Option[Int],Option[JavaFunctional])) =
        if (grouped(other._1).isEmpty) signatures
        else declarationsAt(signatures, arityOf(other._1), isMethod).map(atOne)
      if (!isMethod || first._2.isDefined || second._2.isDefined) (first, second, signatures, false)
      else if (takesOneTuple(first, isMethod)) (first, atOne(second), thirdsFor(second), named(first))
      else if (takesOneTuple(second, isMethod)) (atOne(first), second, thirdsFor(first), named(second))
      else (first, second, signatures, false)
    }

    /* A declaration whose one parameter's type may be or holds the tuple that a call passes, as
     * a type parameter, Any or the library's Index does, and which is no tuple type, whose
     * elements are parameters; a dotted method has its receiver first in its domain. */
    private def takesOneTuple(s: (ArrowType,Option[Int],Option[JavaFunctional]), isMethod: Boolean): Boolean = {
      def holds(t: Type) = !t.isInstanceOf[TupleType] && Signature.canHoldTuple(t)
      (s._1.getDomain, isMethod) match {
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

    /* The exclusion test alone reads the self of a trait whose self type comes from its
     * F-bound as the trait met with that self type, C[\X\] & X, which every extender is,
     * since it must be a subtype of the static argument that it gives. For a functional
     * method of such a trait, parameters() keeps self at the plain trait type, which
     * specificity, the Meet Rule, the coverage rule and the Return Type Rule read; the
     * declaration's own parameters (FunctionalMethod.ast) keep its TraitSelfType. An arrow
     * made from those by the same steps as the plain arrow is kept beside it, keyed by the
     * plain arrow's identity, and validOverloadingInner's exclusion test reads it. */
    private val exclusionArrows = new java.util.IdentityHashMap[ArrowType, ArrowType]()
    private def selfTyped(a: ArrowType, f: JavaFunctional, mk: JavaList[Param] => ArrowType): ArrowType = {
      f match {
        case fm: JavaFunctionalMethod =>
          val own = NU.getParams(fm.ast)
          if (!own.equals(fm.parameters)) exclusionArrows.put(a, mk(own))
        case _ =>
      }
      a
    }
    private def forExclusion(a: ArrowType): ArrowType = {
      val e = exclusionArrows.get(a)
      if (e == null) a else e
    }
    private val validOverloadingMemo = new scala.collection.mutable.HashMap[
        (ArrowType, Option[Int], ArrowType, Option[Int], Set[(ArrowType, Option[Int], Int)], Boolean, List[StaticParam]), Boolean]()

    private def validOverloading(first: (ArrowType,Option[Int],Option[JavaFunctional]),
				 second: (ArrowType,Option[Int],Option[JavaFunctional]),
				 signatures: List[(ArrowType,Option[Int],Option[JavaFunctional])],
				 isMethod: Boolean,
				 oa: OverloadingOracle,
				 debug:Boolean=false): Boolean = {
        val fnal1 = first._3
        val fnal2 = second._3
        if (cacheOverloadChecks && !fnal1.isEmpty && !fnal2.isEmpty) {
            val key = (first._1, first._2, second._1, second._2,
                       signatures.map(s => (s._1, s._2, varargsArity(s, isMethod))).toSet, isMethod, staticParamsInScope)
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
    private def validOverloadingInner(first: (ArrowType,Option[Int],Option[JavaFunctional]),
				      second: (ArrowType,Option[Int],Option[JavaFunctional]),
				      signatures: List[(ArrowType,Option[Int],Option[JavaFunctional])],
				      isMethod: Boolean,
				      oa: OverloadingOracle,
				      debug:Boolean=false): Boolean = {
      val (fa, fsp, _) = first
      val (ga, gsp, _) = second
      true
      
      // the one test that reads no type, first
      if (functionalMethodsAtOnePosition(first, second, isMethod)) { true }
      else if (oa.lteq(fa, ga)) { true }
      else if (oa.lteq(ga, fa)) { true }
      else if (meetRule(first, second, signatures, isMethod, oa, debug)) { true }
      else if (oa.excludes(forExclusion(fa), forExclusion(ga))) { true }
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
    private def functionalMethodsAtOnePosition(first: (ArrowType,Option[Int],Option[JavaFunctional]),
                                               second: (ArrowType,Option[Int],Option[JavaFunctional]),
                                               isMethod: Boolean): Boolean =
      !isMethod && first._2.isDefined && first._2 == second._2 &&
      first._3.exists(isFunctionalMethod) && second._3.exists(isFunctionalMethod)

    private def meetRule(first: (ArrowType,Option[Int],Option[JavaFunctional]),
    	                 second: (ArrowType,Option[Int],Option[JavaFunctional]),
			 signatures: List[(ArrowType,Option[Int],Option[JavaFunctional])],
			 isMethod: Boolean,
			 oa: OverloadingOracle,
			 debug : Boolean = false): Boolean = {
      val (fa, fsp, _) = first
      val (ga, gsp, _) = second
      val b1 = fsp == gsp
      // a varargs declaration offers its expansion at the pair's number of arguments
      val b2 = (fsp == gsp) &&
      declarationsAt(signatures, arityOf(fa), isMethod).exists(third => third match {
           case (ha, hsp, _) => {
              val a1 = (hsp == fsp) 
              val a2 = a1 && oa.lteq(ha, fa) 
              val a3 = a2 && oa.lteq(ha, ga) 
              val a4 = a3 && (if (isMethod && fsp.isDefined)
                                oa.isMeet(withoutSelf(ha, fsp.get), withoutSelf(fa, fsp.get), withoutSelf(ga, fsp.get), false, debug)
                              else oa.isMeet(ha, fa, ga, isMethod, debug))
     //         if (debug)
     //             println("" + ha + " " + a1 + a2 + a3 + a4)
                   
              a4}})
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
    private def coverageRule(first: (ArrowType,Option[Int],Option[JavaFunctional]),
                             second: (ArrowType,Option[Int],Option[JavaFunctional]),
                             signatures: List[(ArrowType,Option[Int],Option[JavaFunctional])],
                             isMethod: Boolean,
                             oa: OverloadingOracle): Boolean = {
      val (fa, fsp, _) = first
      val (ga, gsp, _) = second
      if (fsp != gsp || (isMethod && fsp.isEmpty)) false
      else {
        val hs = declarationsAt(signatures, arityOf(fa), isMethod).collect {
          case (ha, hsp, _) if hsp == fsp && !(ha eq fa) && !(ha eq ga) &&
                               oa.lteq(ha, fa) && oa.lteq(ha, ga) => ha }
        if (isMethod) {
          val i = fsp.get
          oa.coversOverlap(withoutSelf(fa, i), withoutSelf(ga, i), hs.map(withoutSelf(_, i)))
        }
        else oa.coversOverlap(fa, ga, hs)
      }
    }

    /* The return types of a declaration o and of a declaration p that it keeps the type
     * declaring it from inheriting (STypesUtil.providedAndOverridden). Where their parameter
     * types are the same, the two are checked as the pair of an overloading was, o being the
     * more specific, two getters among them, a dotted method's receiver read as the type that
     * declares it (declaredReceiverArrow) (overloading.tex, "Declarations with Static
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
        if (isFunctionalMethod(d._1)) toFunctionalMethodArrows(Set(d), oracle).headOption
        else declaredReceiverArrow(d)
      (arrow(o), arrow(p)) match {
        case (Some(oa), Some(pa)) =>
          if (equal) {
            returnTypeCheck(name, oa, pa, oracle)
            returnTypeCheck(name, pa, oa, oracle)
          } else {
            def own(a: ArrowType) = toListFromImmutable(a.getInfo.getStaticParams).filter(!_.isLifted)
            // the self parameter, or a dotted method's receiver, apart
            val at = oa._2.getOrElse(0)
            val holds =
              if (own(oa._1).isEmpty && own(pa._1).isEmpty)
                isTrue(typeAnalyzer.subtype(oa._1.getRange, pa._1.getRange))(typeAnalyzer)
              else oracle.sa.subtypeUA(withoutSelf(oa._1, at), withoutSelf(pa._1, at)) &&
                   oracle.satisfiesPositionalRule(oa._1, pa._1)
            if (!holds)
              returnTypeError(mergeSpan(oa._1, pa._1),
                    "For " + name + ",\nthe return type of the overriding declaration " + typeAndSpanToString(oa._1) +
                    " should be a subtype of the\n    return type of the declaration it overrides " + typeAndSpanToString(pa._1))
          }
        case _ =>
      }
    }

    /* Each declaration with the modifier override that the trait or object tt declares must
     * override some inherited declaration: one of its name and kind, with self at the same
     * position, whose parameter types without self are strictly below its own, the pairs that
     * keep tt's walk from inheriting (STypesUtil.providedAndOverridden). It is a static error
     * if it overrides none, so also where the parameter types are equal (traits.tex, "Method
     * Declarations"). A declaration whose own parameter types, or those of an inherited
     * declaration of its name, kind and self position, have a missing type is not judged:
     * that type has its own error. */
    private def checkOverridesSomething(kindAndName: String, tt: TraitType,
                                        methods: Relation[IdOrOpOrAnonymousName, (JavaFunctional, StaticTypeReplacer, TraitType)],
                                        overridden: List[(IdOrOpOrAnonymousName, (JavaFunctional, StaticTypeReplacer, TraitType),
                                                          (JavaFunctional, StaticTypeReplacer, TraitType), Boolean)],
                                        oracle: OverloadingOracle): Unit = {
      val owner = NU.nameString(tt.getName)
      def selfAt(f: JavaFunctional): Int = f match { case h: JavaHasSelfType => h.selfPosition; case _ => -1 }
      def sameKind(o: JavaFunctional, p: JavaFunctional) =
        o.isInstanceOf[JavaFunctionalMethod] == p.isInstanceOf[JavaFunctionalMethod] && selfAt(o) == selfAt(p)
      // a declaration is gathered under its own name (STypesUtil.declaredMethods)
      for (d@(o, _, ot) <- toSet(methods.secondSet) ;
           if o.mods.isOverride && NU.nameString(ot.getName) == owner &&
              !overridden.exists(x => (x._2._1 eq o) && !x._4) &&
              paramsWithoutSelf(d).isDefined &&
              !toSet(methods.matchFirst(o.name)).exists(p => !(p._1 eq o) && NU.nameString(p._3.getName) != owner &&
                                                             sameKind(o, p._1) && paramsWithoutSelf(p).isEmpty)) {
        val shown =
          (if (isFunctionalMethod(o)) toFunctionalMethodArrows(Set(d), oracle).headOption
           else toMethodArrows(Set(d)).headOption) match {
            case Some((a, _, _)) => typeAndSpanToString(a)
            case None => o.toString }
        error(o.getSpan,
              "Invalid override of " + o.name + " in " + kindAndName + ":\n    " + shown +
              " has the modifier override and does not override any inherited declaration.")
      }
    }

    private def returnTypeCheck(name: IdOrOpOrAnonymousName,
    	    			first: (ArrowType,Option[Int],Option[JavaFunctional]),
                                second: (ArrowType,Option[Int],Option[JavaFunctional]),
			        oa: OverloadingOracle) = {
      val (fa, fsp, _) = first
      val (ga, gsp, _) = second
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

    /* Returns the type of the given list of parameters. */
    private def paramsToType(params: JavaList[Param], span: Span): Type =
      STypesUtil.paramsToType(toListFromImmutable(params), span) match {
        case Some(ty) => ty
        case _ =>
          val span = NU.spanAll(params)
          error(span,
                "Type checking couldn't infer the type of " + params)
          NodeFactory.makeVoidType(span)
      }

    /* Returns the type of the given self type and a list of parameters. */
    private def paramsToType(self: Type, params: JavaList[Param], span: Span): Type = {
      val span = params.size match {
        case 0 => NU.getSpan(self)
        case _ => NU.spanAll(params)
      }
      val elems = toListFromImmutable(params).map(paramToType)
      if (elems.forall(_.isDefined))
        NodeFactory.makeTupleTypeOrType(span, toJavaList(List(self) ++ elems.map(_.get)))
      else {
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
  /* A functional's static parameters (getStaticParameters), each of its own with all its bounds,
   * those that its where clause gives it too (Signature). */
  def boundedStaticParameters(f: JavaFunctional, lifted: Boolean): JavaList[StaticParam] =
    Signature.of(f, STypesUtil.whereClauseRead(f)) match {
      case Some(s) => toJavaList(if (lifted) s.ofTrait ++ s.own else s.own)
      case None => getStaticParameters(f, lifted) // a parameter has no type: refused already
    }
}
