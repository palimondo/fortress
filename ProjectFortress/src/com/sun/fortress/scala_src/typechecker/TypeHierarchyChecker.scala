/*******************************************************************************
    Copyright 2009,2010, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

 ******************************************************************************/

package com.sun.fortress.scala_src.typechecker

import _root_.java.util.ArrayList
import _root_.java.util.{List => JavaList}
import _root_.java.util.{Set  => JavaSet}

import com.sun.fortress.compiler.GlobalEnvironment
import com.sun.fortress.compiler.index.ApiIndex
import com.sun.fortress.compiler.index.CompilationUnitIndex
import com.sun.fortress.compiler.index.ProperTraitIndex
import com.sun.fortress.compiler.index.TypeConsIndex
import com.sun.fortress.compiler.index.TraitIndex
import com.sun.fortress.compiler.Types
import com.sun.fortress.exceptions.StaticError
import com.sun.fortress.exceptions.TypeError
import com.sun.fortress.nodes._
import com.sun.fortress.nodes_util.NodeFactory
import com.sun.fortress.nodes_util.NodeUtil
import com.sun.fortress.scala_src.disambiguator.SelfParamDisambiguator
import com.sun.fortress.scala_src.nodes._
import com.sun.fortress.scala_src.typechecker.Formula._
import com.sun.fortress.scala_src.types.TypeAnalyzer
import com.sun.fortress.scala_src.types.TypeAnalyzerUtil._
import com.sun.fortress.scala_src.useful.Errors._
import com.sun.fortress.scala_src.useful.ExpressionWalker
import com.sun.fortress.scala_src.useful.Lists._
import com.sun.fortress.scala_src.useful.Options._
import com.sun.fortress.scala_src.useful.SNodeUtil
import com.sun.fortress.scala_src.useful.STypesUtil
import com.sun.fortress.scala_src.useful.Sets._

/* Check type hierarchy to ensure the following:
 *  - acyclicity
 *  - comprises clauses
 */
class TypeHierarchyChecker(compilation_unit: CompilationUnitIndex,
			   globalEnv: GlobalEnvironment,
			   isApi: Boolean) {
  def checkHierarchy(): JavaList[StaticError] = {
    val errors = new ArrayList[StaticError]()
    for (typ <- toSet(compilation_unit.typeConses.keySet)) {
      checkDeclAcyclicity(typ, List(), errors)
    }
    toJavaList(removeDuplicates(toListFromImmutable(errors)))
  }

  def checkAcyclicHierarchy(analyzer: TypeAnalyzer): JavaList[StaticError] = {
    val errors = new ArrayList[StaticError]()
    for (typ <- toSet(compilation_unit.typeConses.keySet)) {
      checkAcyclicity(typ, List(), errors)
      checkDeclComprises(typ, errors, analyzer)
      checkDeclSelfParams(typ, errors, analyzer)
    }
    if (!isApi) checkObjectExprComprises(compilation_unit.ast, errors, analyzer)
    if (!isApi) checkObjectExprSelfParams(compilation_unit.ast, errors, analyzer)
    toJavaList(removeDuplicates(toListFromImmutable(errors)))
  }

  /* An object expression that extends a trait with a comprises clause, explicitly or
   * through the traits it extends, must be a subtype of a listed type, as the trait's
   * extenders together must be: an object expression has no static parameters and no
   * comprises clause of its own, and the trait table does not know it. */
  private def checkObjectExprComprises(ast: Node,
                                       errors: JavaList[StaticError],
                                       analyzer: TypeAnalyzer): Unit = {
    object finder extends ExpressionWalker {
      var scope = analyzer
      private def within(sparams: JavaList[StaticParam], node: Any): Any = {
        val outer = scope
        scope = scope.extend(toListFromImmutable(sparams), None)
        super.walk(node)
        scope = outer
        node
      }
      override def walk(node: Any): Any = node match {
        case d: TraitObjectDecl => within(NodeUtil.getStaticParams(d), node)
        case f: FnDecl => within(NodeUtil.getStaticParams(f), node)
        case o: ObjectExpr =>
          val extended = toListFromImmutable(o.getHeader.getExtendsClause).map(_.getBaseType).collect {
            case t: TraitType => t }
          val self = NodeFactory.makeMaybeIntersectionType(toJavaList(extended))
          val closed = (extended ++ extended.flatMap(t => scope.ancestors(t).collect { case a: TraitType => a })).distinct
          for (t <- closed; listed <- scope.comprisedTypes(t))
            if (!comprisesContains(listed.map(_.asInstanceOf[NamedType]).toSet, self, scope))
              error(errors, "Invalid comprises clause: " + t.getName +
                    " has a comprises clause\n    but an object expression that extends it" +
                    " is not a subtype of a type it lists.", o)
          super.walk(node)
        case _ => super.walk(node)
      }
    }
    finder(ast)
  }

  /* A trait with no comprises clause whose type parameter X_k is its self parameter
   * (SelfParamDisambiguator.selfParam) types self in its bodies as X_k too. So whatever
   * extends an instantiation C[\A_1, ..., A_n\] of such a trait must be an A_k: a trait or
   * object declaration whose self type is not a subtype of A_k is refused. Its self type
   * is its own type, or (D[\Y_1, ..., Y_m\] & Y_j) when it has a self parameter Y_j itself. */
  def checkDeclSelfParams(decl: Id,
                          errors: JavaList[StaticError],
                          analyzer: TypeAnalyzer): Unit = {
    if (decl.getText.equals(Types.ANY_NAME.getText)) return
    STypesUtil.getTypes(decl, globalEnv, compilation_unit) match {
      case ti:TraitIndex => toOption(ti.typeOfSelf) match {
        case Some(self_type) =>
          val named = SNodeUtil.getTraitType(self_type).getOrElse(self_type)
          val new_analyzer = analyzer.extend(toListFromImmutable(ti.staticParameters), None)
          for (extension <- toListFromImmutable(ti.extendsTypes)) extension match {
            case STraitTypeWhere(_, st@STraitType(_, name, args, _), _) =>
              selfParamArg(name, args) match {
                case Some(a) if !new_analyzer.lteq(self_type, a) =>
                  error(errors, named + " extends " + st + ", whose self parameter is " + a +
                        ", but " + named + " is not a subtype of " + a + ".", extension)
                case _ =>
              }
            case _ =>
          }
        case None =>
      }
      case _ =>
    }
  }

  /* An object expression that extends an instantiation C[\A_1, ..., A_n\] of a trait
   * whose self parameter is X_k must be an A_k, as a declaration must. */
  private def checkObjectExprSelfParams(ast: Node,
                                        errors: JavaList[StaticError],
                                        analyzer: TypeAnalyzer): Unit = {
    object finder extends ExpressionWalker {
      var scope = analyzer
      private def within(sparams: JavaList[StaticParam], node: Any): Any = {
        val outer = scope
        scope = scope.extend(toListFromImmutable(sparams), None)
        super.walk(node)
        scope = outer
        node
      }
      override def walk(node: Any): Any = node match {
        case d: TraitObjectDecl => within(NodeUtil.getStaticParams(d), node)
        case f: FnDecl => within(NodeUtil.getStaticParams(f), node)
        case o: ObjectExpr =>
          val extended = toListFromImmutable(o.getHeader.getExtendsClause).map(_.getBaseType).collect {
            case t: TraitType => t }
          val self = NodeFactory.makeMaybeIntersectionType(toJavaList(extended))
          for (st@STraitType(_, name, args, _) <- extended)
            selfParamArg(name, args) match {
              case Some(a) if !scope.lteq(self, a) =>
                error(errors, "An object expression extends " + st + ", whose self parameter is " + a +
                      ", but the object expression is not a subtype of " + a + ".", o)
              case _ =>
            }
          super.walk(node)
        case _ => super.walk(node)
      }
    }
    finder(ast)
  }

  /* The static argument at the self parameter's position, when the named trait has one. */
  private def selfParamArg(name: Id, args: List[StaticArg]): Option[Type] =
    STypesUtil.getTypes(name, globalEnv, compilation_unit) match {
      case si:TraitIndex => SelfParamDisambiguator.selfParamPosition(si.ast) match {
        case Some(k) if k < args.length => args(k) match {
          case STypeArg(_, _, t) => Some(t)
          case _ => None
        }
        case _ => None
      }
      case _ => None
    }

  private def getTypes(typ:Id, errors:JavaList[StaticError]) = {
    val types = STypesUtil.getTypes(typ, globalEnv, compilation_unit)
    if (types == null) {
      error(errors, "Unknown type: " + typ, typ)
    }
    types
  }

  private def error(errors:JavaList[StaticError], s:String, n:Node) =
    errors.add(TypeError.make(s,n))

  /* Check the given declaration to ensure acyclicity */
  def checkDeclAcyclicity(decl:Id, children:List[Id],
			  errors:JavaList[StaticError]): Unit = {
    val types = getTypes(decl, errors)

    if (children contains decl) {
      error(errors, "Cyclic type hierarchy: Type " + decl +
	    " transitively extends itself.", types.ast)
    }
    else {
      types match {
	case ti:TraitIndex =>
	  for (extension <- toListFromImmutable(ti.extendsTypes)) {
	    extension match {
	      // TODO: Extend to handle non-empty where clauses.
	      case STraitTypeWhere(_,SAnyType(_),_) => {}
	      case STraitTypeWhere(_,STraitType(_,name,_,_),_) =>
		checkDeclAcyclicity(name, decl::children, errors)
	      case _ => error(errors, "Invalid type in extends clause: " +
			      extension.getBaseType, extension)
	    }
	  }
	case _ =>
      }
    }
  }

  /* Check the given declaration to ensure acyclicity including coercions */
  def checkAcyclicity(decl:Id, children:List[Id],
		      errors:JavaList[StaticError]): Unit = {
    getTypes(decl, errors) match {
      case ti:TraitIndex =>
	var kids = children
	for ( c <- toSet(ti.coercions) ) {
	  // The parser checks that:
	  // 1) a coercion declaration should have exactly one parameter,
	  // 2) it should not have an explicitly declared return type, and
	  // 3) it should explicitly declare its parameter type.
	  c.parameters.get(0).getIdType.unwrap match {
	    case STraitType(_,name,_,_) => kids = name::kids
            case STraitSelfType(_,STraitType(_,name,_,_),_) => kids = name::kids
	    case _ =>
	  }
	}
	if (kids contains decl) {
	  error(errors, "Cyclic type hierarchy: Type " + decl +
		" transitively extends/coerces to itself.", ti.ast)
	} else {
	  for (extension <- toListFromImmutable(ti.extendsTypes)) {
	    extension match {
	      // TODO: Extend to handle non-empty where clauses.
	      case STraitTypeWhere(_,SAnyType(_),_) => {}
	      case STraitTypeWhere(_,STraitType(_,name,_,_),_) =>
		checkAcyclicity(name, decl::kids, errors)
	      case _ => error(errors, "Invalid type in extends clause: " +
			      extension.getBaseType, extension)
	    }
	  }
	}
      case _ =>
    }
  }

  /* Check the given declaration to check its comprises clause
   *   - for each trait/object T
   *       for each trait S in T's extends clause
   *         = There should be no exclusive types in T's extends clause.
   *         = S should not exclude T
   *         = T should be eligible to extend S.
   *          (either 1) S does not have any comprises clause, or
   *           2) S's comprises clause contains T's supertype, or
   *           3) T has a comprises clause and every type in the comprises
   *              clause is eligible to extend S)
   *           if S has comprises ... and T is not in S's comprises clause,
   *           T should not be exposed at all!)
   *   - for each trait T
   *       for each naked type variable V in T's comprises clause
   *         V should be one of the static parameters of T
   */
  def checkDeclComprises(decl: Id,
			 errors: JavaList[StaticError],
			 analyzer: TypeAnalyzer): Unit = {
    if (decl.getText.equals(Types.ANY_NAME.getText)) return
    getTypes(decl, errors) match {
      case ti:TraitIndex =>
	// println("checkDeclComprises" + ti.ast)
	val self_type = ti.typeOfSelf.unwrap
	val tt = SNodeUtil.getTraitType(self_type) match {
	  case Some(traitTy) => traitTy
	  case _ =>
	    error(errors, "Invalid trait type: " + self_type, decl)
	    Types.OBJECT // error recovery
	}
	val new_analyzer = analyzer.extend(toListFromImmutable(ti.staticParameters), None)
	// each entry as the checker's normalizer writes it, an abbreviated type written out, as
	// the analyzer's trait table has it: this index is built before the normalizer runs
	// (StaticChecker.checkCompilationUnit)
	val extended = toListFromImmutable(ti.extendsTypes).map {
	  case STraitTypeWhere(i, b, w) =>
	    STraitTypeWhere(i, com.sun.fortress.compiler.typechecker.TypeNormalizer.normalize(b).asInstanceOf[BaseType], w) }
	for (extension <- extended) {
	  extension match {
	    // TODO: Extend to handle non-empty where clauses.
	    case STraitTypeWhere(_,SAnyType(_),_) => {}
	    case STraitTypeWhere(_,st@STraitType(_,name,_,_),_) =>
	      for (second <- extended) {
		second match {
		  case STraitTypeWhere(_,other@STraitType(_,_,_,_),_) =>
		    if ( new_analyzer.definitelyExcludes(st, other) )
		      error(errors, "Types " + st + " and " + other +
			    " exclude each other.  " + decl +
			    " must not extend them.", st)
		  case _ =>
		}
	      }
	      getTypes(name, errors) match {
		case si:ProperTraitIndex =>
		  // every subtrait and object of a value trait is a value type (traits.tex,
		  // "Value Traits"), as walk refuses it at load (FTraitOrObject.enforceValueness)
		  if ( si.ast.getHeader.getMods.isValue && !ti.ast.getHeader.getMods.isValue )
		    error(errors, decl.getText + ": non-value subtype of value type " + st, extension)
		  if ( new_analyzer.definitelyExcludes(tt, st) ) {
		      error(errors, "Type " + tt + " excludes " + name +
			    " but it extends " + name + ".", extension)
		  }
		  val comprises = toSet(si.comprisesTypes)
		  SNodeUtil.validComprises(comprises, si.staticParameters) match {
		    case Some(tv) =>
		      error(errors, tv + " is a naked type variable in the " +
			    "comprises clause of a trait " + name + "\n    but " +
			    "it is not a static parameter of " + name + ".", extension)
		    case _ =>
		  }
		  // A type listed at where-clause sizes is listed at every size, and one
		  // listed at a type where-clause variable at every type below its bound:
		  // each variable's inference variable carries the bound.
		  val whereSizes = analyzer.whereSizes(si)
		  val whereArgs = whereSizes.map(STypesUtil.makeInferenceArg)
		  def atArgs(c: Type): Type =
		    substitute(whereArgs, whereSizes,
			       substitute(toListFromImmutable(st.getArgs),
					  toListFromImmutable(si.staticParameters), c))
		  val subst_comprises = comprises.map(c => atArgs(c).asInstanceOf[NamedType])
		  val whereBounds: List[(Type, Type)] = whereSizes.zip(whereArgs).flatMap {
		    case (p, STypeArg(_, _, iv)) => toListFromImmutable(p.getExtendsClause).map(b => (iv, atArgs(b)))
		    case _ => Nil
		  }
		  if (! comprises.isEmpty &&
		      ! isEligibleToExtend(tt, subst_comprises, new_analyzer, errors, whereBounds) &&
		      ! NodeUtil.isComprisesEllipses(si.ast) )
		    error(errors, "Invalid comprises clause: " + name +
			  " has a comprises clause\n    but its immediate subtype " + decl +
			  " is not eligible to extend it.", ti.ast)
		  if ( isApi && NodeUtil.isComprisesEllipses(si.ast) )
		    error(errors, "Invalid comprises clause: " +
                          "a trait with a comprises ...,\n    such as " + name +
			  ", should not be extended.", ti.ast)
		case _ => error(errors, "Invalid type in extends clause: " +
				extension.getBaseType, extension)
	      }
	    case _ => error(errors, "Invalid type in extends clause: " +
			    extension.getBaseType, extension)
	  }
	}
	ti match {
	  case si:ProperTraitIndex =>
	    for (ty <- toSet(si.comprisesTypes)) {
	      ty match {
		case tty@STraitType(_, name, args, _) =>
		  getTypes(name, errors) match {
		    case tti:TraitIndex =>
                      val subst_extends =
                        toListFromImmutable(tti.extendsTypes).map(tw => substitute(
                                                     args,
                                                     toListFromImmutable(tti.staticParameters),
                                                     tw.getBaseType))
                      if ( ! extendsContains(tt, subst_extends,
					     new_analyzer, errors) )
			error(errors, "Invalid comprises clause: " + ty +
			      " is included in the comprises clause of " + decl +
			      "\n    but " + name + " does not extend " + tt + ".", tti.ast)
		    }
		case _ =>
	      }
	    }
	  case _ =>
	}
       case _ =>
    }
  }

  /**
   *  Either:
   *  1) S does not have any comprises clause, or (already checked)
   *  2) S's comprises clause contains T's supertype, or
   *  3) T has a comprises clause and every type in the comprises
   *     clause is eligible to extend S, or
   *  4) T is generic, and the trait table knows at least one type that
   *     immediately extends T and each such type is a subtype of a type
   *     in S's comprises clause
   */
  private def isEligibleToExtend(tt: TraitType, comprises: Set[NamedType],
				 analyzer: TypeAnalyzer,
				 errors:JavaList[StaticError],
				 bounds: List[(Type, Type)] = Nil): Boolean = {
    comprisesContains(comprises, tt, analyzer, bounds) ||
    (!tt.getArgs.isEmpty &&
       everyKnownSubtypeListed(tt, comprises, analyzer, bounds)) ||
    (getTypes(tt.getName, errors) match {
      case ti:ProperTraitIndex =>
	val t_comprises = ti.comprisesTypes
	! t_comprises.isEmpty &&
	toSet(t_comprises).filter(_.isInstanceOf[TraitType]).forall(t => isEligibleToExtend(t.asInstanceOf[TraitType],
											    comprises, analyzer, errors, bounds))
      case _ => false
     })
  }

  /** Whether the trait table knows at least one type that immediately extends
   *  the generic trait 'tt', and each such type is a subtype of a type in 'comprises'. */
  private def everyKnownSubtypeListed(tt: TraitType, comprises: Set[NamedType],
				      analyzer: TypeAnalyzer,
				      bounds: List[(Type, Type)]): Boolean = {
    val subs = analyzer.traits.iterator.toList.collect{ case ti: TraitIndex => ti }.filter(ti =>
      toListFromImmutable(ti.extendsTypes).exists(tw => tw.getBaseType match {
        case st: TraitType => st.getName.getText.equals(tt.getName.getText)
        case _ => false }))
    subs.nonEmpty && subs.forall(ti => toOption(ti.typeOfSelf) match {
      case Some(self) => SNodeUtil.getTraitType(self) match {
        case Some(sub) => comprisesContains(comprises, sub,
			    analyzer.extend(toListFromImmutable(ti.staticParameters), None), bounds)
        case _ => false }
      case _ => false })
  }

  /* bounds: each inference variable that stands for a type where-clause
   * variable in the listed types, and a bound of that variable. */
  private def comprisesContains(comprises: Set[NamedType],
				decl: Type,
				analyzer: TypeAnalyzer,
				bounds: List[(Type, Type)] = Nil): Boolean = {
    for (ty <- comprises) {
      ty match {
	case _:TraitType =>
	  val f = analyzer.subtype(decl, ty)
	  if (isTrue(f)(analyzer)) return true
	  // At some value of the sizes a listed type holds at every size, and at
	  // some type below its bound at every type
	  if (STypesUtil.hasInferenceVars(ty) &&
	      solve(and(f, and(bounds.map { case (v, b) => analyzer.subtype(v, b) })(analyzer))(analyzer))(analyzer).isDefined) return true
	case _ =>
      }
    }
    false
  }

  /** Whether 'comprises' is a supertype of any type in 'extendsC'
   *  If any type in 'extendsC' is a subtype of 'comprises', then OK.
   *  Otherwise, check the supertypes of the types in 'extendsC'.
   */
  private def extendsContains(comprises: TraitType, extendsC: List[Type],
                              analyzer: TypeAnalyzer,
                              errors:JavaList[StaticError]): Boolean = {
    for (ty <- extendsC )
      if (isTrue(analyzer.subtype(ty, comprises))(analyzer)) return true
    extendsC.map(tty => 
      tty match {
        case STraitType(_, name, args, _) =>
          getTypes(name, errors) match {
            case ti:TraitIndex =>
              val subst_extends =
                toListFromImmutable(ti.extendsTypes).map(tw => substitute(
                                            args,
                                            toListFromImmutable(ti.staticParameters),
                                            tw.getBaseType))
              extendsContains(comprises, subst_extends, analyzer,
                              errors)
          }
      case _ => false}).foldLeft(false)((a,b) => a || b)
  }
}
