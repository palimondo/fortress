/*******************************************************************************
    Copyright 2009,2010, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

 ******************************************************************************/

package com.sun.fortress.scala_src.typechecker

import _root_.java.util.{Set => JavaSet}
import com.sun.fortress.compiler.index.{Unit=>JUnit,_}
import com.sun.fortress.exceptions.InterpreterBug.bug
import com.sun.fortress.nodes._
import com.sun.fortress.nodes_util.{NodeUtil => NU}
import com.sun.fortress.scala_src.nodes._
import com.sun.fortress.scala_src.typechecker.staticenv.KindEnv
import com.sun.fortress.scala_src.useful.Options._
import com.sun.fortress.scala_src.useful.ErrorLog
import com.sun.fortress.scala_src.useful.Sets._
import com.sun.fortress.scala_src.useful.STypesUtil._
import edu.rice.cs.plt.collect.CollectUtil
import edu.rice.cs.plt.collect.Relation
import edu.rice.cs.plt.collect.UnionRelation
import edu.rice.cs.plt.lambda.{LazyThunk, SimpleBox, Thunk}
import edu.rice.cs.plt.tuple.{Option => JOption}
import scala.collection.mutable.Stack


class Thunker(var typeChecker: STypeChecker)
             (implicit val cycleChecker: CyclicReferenceChecker) {

  type TypeThunk = Thunk[JOption[Type]]

  def walk(node: Node):Unit = node match {

    case SComponent(info, name, imports, decls, comprises, isNative, exports) =>
      decls.map(walk(_))

    case v@SVarDecl(info, lhs, rhs) => {
      // Create a TryChecker and prime the indices for this decl.
      val tryChecker = STypeCheckerFactory.makeTryChecker(typeChecker)
      val ids = lhs.map(lv => lv.getName)
      val variables = ids.map(id =>
        typeChecker.current.variables.get(id).asInstanceOf[DeclaredVariable])
      Thunker.primeVariables(variables, v, tryChecker)
    }

    case t@STraitDecl(info,
                      STraitTypeHeader(sparams, mods, name, where, throwsC, contract, extendsC, params, decls),
                      selfType, excludes, comprises, hasEllipses) => {
      // A conditional extension's conditions hold in the members' bodies (Decls).
      typeChecker = typeChecker.extend(sparams, params, KindEnv.withExtendsConditions(where, extendsC))
      // Add field declarations (getters/setters?) to method_checker
      typeChecker = decls.foldRight(typeChecker)
                                      {(d:Decl, c:STypeChecker) => d match {
                                        case SVarDecl(_,lhs,_) => c.extend(lhs)
                                        case _ => c }}
      toOption(typeChecker.traits.typeCons(name.asInstanceOf[Id])) match {
        case Some(ti:TraitIndex) =>
          // Extend method checker with methods and functions
          // that will now be in scope
          val inheritedMethods = Members.of(name.asInstanceOf[Id], typeChecker.traits).get.inherited
          val functionalMethods = ti.functionalMethods
          val dottedMethods = toSet(ti.dottedMethods.secondSet)
          val methods = inheritedMethods ++ dottedMethods
          typeChecker = typeChecker.extendWithListOfFunctions(methods)
          // Extend method checker with self
          selfType.foreach(ty => typeChecker = typeChecker.addSelf(ty))
          //Create a tryChecker
          val tryChecker = STypeCheckerFactory.makeTryChecker(typeChecker)
          // Prime all the functional indices in this object to set their return
          // types.
          Thunker.primeFunctionals(dottedMethods, tryChecker)
          Thunker.primeFunctionals(functionalMethods.secondSet, tryChecker)
          Thunker.primeFunctionals(CollectUtil.asSet(ti.getters.values), tryChecker)

        case _ => ()
      }
    }

    case o@SObjectDecl(info,
                       STraitTypeHeader(sparams, mods, name, where, throwsC, contract, extendsC, params, decls),
                       selfType) => {
      // A conditional extension's conditions hold in the members' bodies (Decls).
      typeChecker = typeChecker.extend(sparams, params, KindEnv.withExtendsConditions(where, extendsC))
      // Add field declarations (getters/setters?) to method_checker; a field
      // without a type takes its initializer's
      val fields = Thunker.typedFields(typeChecker, decls)
      typeChecker = fields.foldRight(typeChecker)
                                      {(lhs:List[LValue], c:STypeChecker) => c.extend(lhs)}
      toOption(typeChecker.traits.typeCons(name.asInstanceOf[Id])) match {
        case Some(to:ObjectTraitIndex) =>
          // The getter of a field without a type answers its initializer's type
          for (lv <- fields.flatten; g <- Option(to.getters.get(lv.getName))
               if g.fnDecl.isNone && !g.hasThunk)
            g.putThunk(SimpleBox.make(lv.getIdType.asInstanceOf[JOption[Type]]))
          // Extend method checker with methods and functions
          // that will now be in scope
          val inheritedMethods = Members.of(name.asInstanceOf[Id], typeChecker.traits).get.inherited
          val functionalMethods = toSet(to.functionalMethods.secondSet)
          val dottedMethods = toSet(to.dottedMethods.secondSet)
          val methods = inheritedMethods ++ dottedMethods
          typeChecker = typeChecker.extendWithListOfFunctions(methods)
          // Extend method checker with self
          selfType match {
            case Some(ty) =>
              typeChecker = typeChecker.addSelf(ty)
            case _ =>
          }
          //Create a TryChecker
          val tryChecker = STypeCheckerFactory.makeTryChecker(typeChecker)
          // Prime all the functional indices in this object to set their return
          // types.
          Thunker.primeFunctionals(dottedMethods, tryChecker)
          Thunker.primeFunctionals(functionalMethods, tryChecker)
          Thunker.primeFunctionals(CollectUtil.asSet(to.getters.values), tryChecker)

        case _ => ()
    }
  }

    case _ =>
  }

}

object Thunker {

  type TypeThunk = Thunk[JOption[Type]]

  /**
   * The names that the fields among an object's members declare, member by
   * member, each with its type. A field declared without a type takes its
   * initializer's (objects.tex, "Field Declarations"), found by a try checker
   * that sees the checker's names and the fields before it. A name whose
   * initializer does not check is left out; its declaration's own check
   * reports the error.
   */
  def typedFields(checker: STypeChecker, decls: List[Decl]): List[List[LValue]] = {
    val fields = decls.collect { case v@SVarDecl(_, lhs, _) => (v, lhs) }
    def typed(lhs: List[LValue]) = lhs.forall(_.getIdType.isSome)
    if (fields.forall(f => typed(f._2))) return fields.map(_._2)
    var c = checker
    fields.map { case (v, lhs) =>
      val names =
        if (typed(lhs)) lhs
        else STypeCheckerFactory.makeTryChecker(c).tryCheck(v) match {
          case Some(SVarDecl(_, checked, _)) => checked.filter(_.getIdType.isSome)
          case _ => lhs.filter(_.getIdType.isSome)
        }
      c = c.extend(names)
      names
    }
  }

  /**
   * Primes the members of an object expression that give no type, at the types that the names
   * around it have for the checker. A member keeps no type of an earlier visit: the checker can
   * visit one expression more than once, with other types around it.
   */
  def primeObjectExpression(checker: STypeChecker, decl: ObjectDecl)
                           (implicit cycleChecker: CyclicReferenceChecker): Unit = {
    for (oi <- toOption(checker.traits.typeCons(NU.getName(decl).asInstanceOf[Id])).collect { case oi: ObjectTraitIndex => oi })
      (toSet(oi.dottedMethods.secondSet) ++ toSet(oi.functionalMethods.secondSet) ++
       toSet(CollectUtil.asSet(oi.getters.values))).foreach((f: Functional) => f.clearThunk())
    new Thunker(checker).walk(decl)
  }

  /** For each index in the set, construct and insert its thunk. */
  def primeFunctionals[T<:Functional]
      (fns: JavaSet[T], tryChecker: TryChecker)
      (implicit cycleChecker: CyclicReferenceChecker) = toSet(fns).foreach(primeFunctional(cycleChecker, tryChecker))

  def primeFunctionals[T<:Functional]
      (fns: Iterable[T], tryChecker: TryChecker)
      (implicit cycleChecker: CyclicReferenceChecker) = fns.foreach(primeFunctional(cycleChecker, tryChecker))

  def primeFunctional[T<:Functional](cycleChecker: CyclicReferenceChecker,
                                      tryChecker: TryChecker)(fn: T) = {
    implicit val check = cycleChecker
    if (!fn.hasThunk)
      fn match {
        case m:FieldGetterMethod if m.fnDecl.isSome =>
          m.putThunk(makeThunk(m.fnDecl.unwrap, m, tryChecker))
        case m:DeclaredMethod =>
          m.putThunk(makeThunk(m.ast, m, tryChecker))
        case d:DeclaredFunction =>
          d.putThunk(makeThunk(d.ast.asInstanceOf[FnDecl], d, tryChecker))
        case f:FunctionalMethod =>
          f.putThunk(makeThunk(f.ast.asInstanceOf[FnDecl], f, tryChecker))
        case _ =>
      }
  }

  /** Make the thunk used for the given functional that checks its body. */
  def makeThunk(decl: FnDecl,
                index: Functional,
                tryChecker: TryChecker)
               (implicit cycleChecker: CyclicReferenceChecker): TypeThunk =

    new TypeThunk() {
      def value() = {
        if (cycleChecker.push(index)) {
          tryChecker.tryCheck(decl) match {
            case Some(node) =>
              cycleChecker.pop
              // Any function without a body must have a return type
              node.asInstanceOf[FnDecl].getBody.unwrap.getInfo.getExprType

            case None =>
              cycleChecker.pop
              none[Type]
          }
        }
        else
          none[Type]
      }
    }

  /** Put the thunk in all the given variables for this decl. */
  def primeVariables(vars: List[DeclaredVariable],
                     decl: VarDecl,
                     tryChecker: TryChecker)
                    (implicit cycleChecker: CyclicReferenceChecker): Unit = {

    // Create a shared, caching thunk that checks the decl.
    val sharedThunk = makeSharedThunk(decl, tryChecker)
    for (index <- vars) {

      // Create the thunk for this particular index.
      val thunk = new TypeThunk() {
        def value() = {
          if (cycleChecker.push(index)) {

            // Evaluate shared thunk to get type of RHS and pop this index.
            val rhsType = toOption(sharedThunk.value)
            cycleChecker.pop

            // Get this variable's type out of the RHS type.
            rhsType match {
              // This is not general enough, could have ( a, (b, c)) = expr
              // isEntireLHS handles Compiled17e, declaration t34 = (3,4)
              case Some(t:TupleType) => some(if (index.isEntireLHS) { t } else {t.getElements.get(index.position)})
              case Some(t) => some(t)
              case None => none[Type]
            }
          }
          else
            none[Type]
        }
      }

      index.putThunk(thunk)
    }
  }


  /** This thunk actually checks the decl and is shared by all vars. */
  def makeSharedThunk(decl: VarDecl,
                      tryChecker: TryChecker): TypeThunk =

    // Make a single caching thunk for all vars in the decl to share.
    LazyThunk.make[JOption[Type]](new TypeThunk() {
      def value() = {
        tryChecker.tryCheck(decl) match {
          case Some(node) =>
            // Any variable without a RHS must have a declared type
            node.asInstanceOf[VarDecl].getInit.unwrap.getInfo.getExprType

          case None => none[Type]
        }
    }})


}

/**
 * Checks for cyclic references to names whose types must be inferred. When
 * inferring types of declarations, we need to determine if there is a
 * cyclic dependency like the following:
 *
 *   x = f()
 *   f() = ... x ...
 */
class CyclicReferenceChecker(val errors: ErrorLog) {

  protected val stack = new Stack[InferredTypeIndex]

  def push(index: InferredTypeIndex): Boolean = {
    // Check if this index is in the stack; if so, error. else push
    if (stack.contains(index)) {
      val cycle = extractCycle(index)
      val cycleStr = cycle.mkString(", ")
      val kind = index match {
        case _:Variable => "variable"
        case _:ParametricOperator => "parametric operator"
        case _:FunctionalMethod => "functional method"
        case _:Function => "function"
        case _:Method => "method"
        case _ => "index"
      }
      errors.signal("Cannot infer type for %s %s because it has reference cycle: %s".format(kind, index, cycleStr), index.getSpan)
      false
    } else {
      stack.push(index)
      true
    }
  }

  /**
   * Extract out the cycle of elements from the stack starting at the top and
   * ending at the first occurrence of the `endpoint` element (which should
   * be in the stack). The resulting cycle should go from bottom to top and
   * have `endpoint` as both its first and last element.
   */
  private def extractCycle(endpoint: InferredTypeIndex): List[InferredTypeIndex] = {

    // Helper function pulls elements off the top of the stack and prepends them
    // to the cycle.
    var stackItr = stack.iterator
    def helper(cycle: List[InferredTypeIndex]): List[InferredTypeIndex] = {
      val x = stackItr.next
      if (x == endpoint)
        x :: cycle
      else
        helper(x :: cycle)
    }

    // First and last elements should be endpoint.
    helper(List(endpoint))
  }

  def pop(): InferredTypeIndex = stack.pop

}
