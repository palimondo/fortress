/*******************************************************************************
    Copyright 2009,2010, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

 ******************************************************************************/

package com.sun.fortress.scala_src.typechecker

import _root_.java.util.ArrayList
import com.sun.fortress.compiler.GlobalEnvironment
import com.sun.fortress.compiler.Types
import com.sun.fortress.compiler.index.CompilationUnitIndex
import com.sun.fortress.compiler.index.TraitIndex
import com.sun.fortress.compiler.typechecker.StaticTypeReplacer
import com.sun.fortress.exceptions.StaticError
import com.sun.fortress.exceptions.TypeError
import com.sun.fortress.nodes._
import com.sun.fortress.nodes_util.NodeUtil
import com.sun.fortress.nodes_util.SizeConditions
import com.sun.fortress.nodes_util.SourceLoc
import com.sun.fortress.nodes_util.Span
import com.sun.fortress.scala_src.nodes._
import com.sun.fortress.scala_src.typechecker.Formula._
import com.sun.fortress.scala_src.types.TypeAnalyzer
import com.sun.fortress.scala_src.useful.Lists._
import com.sun.fortress.scala_src.useful.Options._

class TypeWellFormedChecker(compilation_unit: CompilationUnitIndex,
    globalEnv: GlobalEnvironment,
    typeAnalyzer: TypeAnalyzer) extends Walker {
  val errors = new ArrayList[StaticError]()
  var analyzer = typeAnalyzer

  // A numeral's own type is written in a program only as the type of a
  // parameter of a coercion or an operator; the library's own files are
  // exempt. A type that the checker infers from a parameter keeps the
  // parameter type's span, and is not written where it stands.
  private val unitFile = NodeUtil.getSpan(compilation_unit.ast).getFileName
  private val libraryUnit = {
    val f = "/" + unitFile.replace('\\', '/')
    f.contains("/LibraryBuiltin/") || f.contains("/Library/")
  }
  // The spans of the parameter types of the unit's functions, methods,
  // coercions, operators and function expressions, and of those of its
  // coercions and operators.
  private lazy val parameterTypeSpans: (Set[String], Set[String]) = {
    var spans = Set[String]()
    var allowed = Set[String]()
    def add(ps: List[Param], ok: Boolean) = ps.foreach {
      case SParam(_, _, _, idType, _, varargsType) =>
        (idType.toList ++ varargsType.toList).foreach { t =>
          val s = NodeUtil.getSpan(t).toString
          spans += s
          if (ok) allowed += s
        }
    }
    object finder extends Walker {
      override def walk(node: Any): Any = {
        node match {
          case f@SFnDecl(_, SFnHeader(_, _, name, _, _, _, params, _), _, _, _) =>
            add(params, name.isInstanceOf[Op] || NodeUtil.isCoercion(f) || NodeUtil.isLiftedCoercion(f))
          case SFnExpr(_, SFnHeader(_, _, _, _, _, _, params, _), _) => add(params, false)
          case _ =>
        }
        if (node.isInstanceOf[GrammarDecl]) node else super.walk(node)
      }
    }
    finder.walk(compilation_unit.ast)
    (spans, allowed)
  }
  // The refusal of the numeral type t written where it stands, if any.
  private def numeralTypeWritten(t: TraitType, name: Id): Option[String] =
    if (!libraryUnit &&
        (name.getText == Types.INT_LITERAL.getName.getText || name.getText == Types.FLOAT_LITERAL.getName.getText) &&
        NodeUtil.getSpan(t).getFileName == unitFile &&
        toOption(name.getApiName).forall(a => Set("CompilerBuiltin", "CompilerLibrary", "FortressBuiltin", "FortressLibrary")(a.getText))) {
      val at = NodeUtil.getSpan(t).toString
      if (parameterTypeSpans._2(at)) None
      else if (parameterTypeSpans._1(at))
        Some(name.getText + " can be written as a parameter's type only of a coercion or an operator.")
      else Some(name.getText + " cannot be written in a program except as a parameter's type.")
    } else None

  def check() = {
    walk(compilation_unit.ast)
    // An error placed at an expression, at each place that holds no other place of the same
    // message and node place, and at none where that node is ill-formed where it is written.
    val keys = moved.keySet.iterator
    while (keys.hasNext) {
      val key = keys.next
      if (!written.contains(key)) {
        val ps = moved.get(key)
        var i = 0
        while (i < ps.size) {
          val sp = NodeUtil.getSpan(ps.get(i).expr)
          var holds = false
          var j = 0
          while (j < ps.size) {
            val o = NodeUtil.getSpan(ps.get(j).expr)
            if (within(o, sp) && !within(sp, o)) holds = true
            j += 1
          }
          if (!holds) errors.add(TypeError.make(key._1, ps.get(i).expr))
          i += 1
        }
      }
    }
    errors
  }

  // An error on n is reported at n. Where n lies outside the nearest expression the walk is
  // in, as a call's type keeps the spans of the callee's declared type, and n is not
  // ill-formed where it is written, the error is reported at an expression instead: at the
  // innermost expression the walk met n in, n being the type that one call made and that
  // the expressions its value flows to share; check places these errors.
  private def error(s:String, n:Node) = {
    val key = (s, n.at)
    outside(n) match {
      case None =>
        errors.add(TypeError.make(s,n))
        written.add(key)
      case Some(e) if !written.contains(key) =>
        var ps = moved.get(key)
        if (ps == null) { ps = new java.util.ArrayList[Placed](); moved.put(key, ps) }
        var p: Placed = null
        var i = 0
        while (i < ps.size) { if (ps.get(i).node eq n) p = ps.get(i); i += 1 }
        if (p == null) ps.add(new Placed(n, e))
        else {
          val (es, pe) = (NodeUtil.getSpan(e), NodeUtil.getSpan(p.expr))
          if (within(es, pe) && !within(pe, es)) p.expr = e
        }
      case _ =>
    }
  }

  // A node an error was placed at an expression for, and that expression.
  private class Placed(val node: Node, var expr: Expr)

  // The nearest expression the walk is in, if any.
  private var enclosingExpr: Option[Expr] = None

  // For each message and place of a node, each node met with it and its place, in the
  // order met.
  private val moved = new java.util.LinkedHashMap[(String, String), java.util.ArrayList[Placed]]()

  // Each message and place of a node whose error was reported at the node.
  private val written = new java.util.HashSet[(String, String)]()

  // The nearest expression the walk is in, where n lies outside it.
  private def outside(n: Node): Option[Expr] = (n, enclosingExpr) match {
    case (t: ASTNode, Some(e)) if !within(NodeUtil.getSpan(t), NodeUtil.getSpan(e)) => Some(e)
    case _ => None
  }

  // Whether span a lies within span b.
  private def within(a: Span, b: Span): Boolean = {
    def le(x: SourceLoc, y: SourceLoc) =
      x.getLine < y.getLine || (x.getLine == y.getLine && x.column <= y.column)
    a.getFileName == b.getFileName && le(b.getBegin, a.getBegin) && le(a.getEnd, b.getEnd)
  }

  private val nn32Max = java.math.BigInteger.valueOf(4294967295L)
  private val zz32Min = java.math.BigInteger.valueOf(Int.MinValue.toLong)
  private val zz32Max = java.math.BigInteger.valueOf(Int.MaxValue.toLong)

  // A size, a literal or one computed from literals, outside the values of every kind its
  // parameters have: a nat parameter is an NN32 value and an int parameter a ZZ32 value.
  // No kinds known means either.  An operation on numerals that folding leaves uncomputed,
  // a power beyond Naming.sizeOp's exponent, is at least 2^4097, outside every kind.
  private def sizeOutOfRange(sarg: StaticArg, kinds: List[StaticParamKind]): Option[String] = {
    val nat = kinds.exists(_.isInstanceOf[KindNat])
    val int = kinds.exists(_.isInstanceOf[KindInt])
    def outOfRange(shown: String) =
      if (nat && !int)
        Some("The static argument " + shown + " is out of range for a nat parameter, whose values are those of NN32, 0 to 4294967295.")
      else if (int && !nat)
        Some("The static argument " + shown + " is out of range for an int parameter, whose values are those of ZZ32, -2147483648 to 2147483647.")
      else
        Some("The static argument " + shown + " is out of range for a nat parameter, whose values are those of NN32, and for an int parameter, whose values are those of ZZ32.")
    def uncomputed(e: IntExpr): Option[IntExpr] = e match {
      case b@SIntBinaryOp(_, _, _: IntBase, _: IntBase, _) => Some(b)
      case SIntBinaryOp(_, _, l, r, _) => uncomputed(l).orElse(uncomputed(r))
      case _ => None
    }
    sarg match {
      case SIntArg(_, _, e) if foldSize(e).isInstanceOf[IntBase] =>
        val v = foldSize(e).asInstanceOf[IntBase].getIntVal.getIntVal
        val fitsNat = v.signum >= 0 && v.compareTo(nn32Max) <= 0
        val fitsInt = v.compareTo(zz32Min) >= 0 && v.compareTo(zz32Max) <= 0
        if ((nat && fitsNat) || (int && fitsInt) || (!nat && !int && (fitsNat || fitsInt))) None
        else outOfRange(v.toString)
      case SIntArg(_, _, e) => uncomputed(foldSize(e)).flatMap(b => outOfRange(b.toString))
      case _ => None
    }
  }

  // The kinds of the static parameters at each position, from the declared schemas of a
  // checked reference; before type checking a reference has none, and its sizes wait.
  private def kindsAt(schemas: List[Type], n: Int): Option[List[List[StaticParamKind]]] = {
    val lists = schemas.map(t => toListFromImmutable(t.getInfo.getStaticParams)).filter(_.size == n)
    if (lists.isEmpty) None else Some(List.tabulate(n)(i => lists.map(_(i).getKind)))
  }

  private def walkStaticArgs(sargs: List[StaticArg], kinds: Option[List[List[StaticParamKind]]]) =
    sargs.zipWithIndex.foreach {
      case (a: IntArg, i) =>
        kinds.foreach(ks => sizeOutOfRange(a, ks(i)).foreach(m =>
          error("Ill-formed static argument: " + a + "\n    " + m, a)))
      case (a, _) => walk(a)
    }

  // A size written as a static argument of the unit's one generic function of
  // the reference's name with as many static parameters, at a nat parameter
  // that the function's body reads as a value: there it is a ZZ32, so one that
  // fits a nat parameter but not a ZZ32 is refused; a size beyond a nat
  // parameter's values sizeOutOfRange refuses. Written arguments only: the
  // reference holds no others before the type check, which this walk precedes
  // while the reference has no schemas.
  private def sizesReadAsValues(name: IdOrOp, sargs: List[StaticArg]) = name match {
    case SId(_, None, text) =>
      toListFromImmutable(new java.util.ArrayList[com.sun.fortress.compiler.index.Function](
          compilation_unit.functions.matchFirst(name))).collect {
        case d: com.sun.fortress.compiler.index.DeclaredFunction => d.ast }.collect {
        case fd: FnDecl if fd.getBody.isSome && NodeUtil.getStaticParams(fd).size == sargs.size => fd
      } match {
        case List(fd) =>
          sargs.zip(toListFromImmutable(NodeUtil.getStaticParams(fd))).foreach {
            case (a@SIntArg(_, _, e), sp) if sp.getKind.isInstanceOf[KindNat] =>
              foldSize(e) match {
                case b: IntBase =>
                  val v = b.getIntVal.getIntVal
                  if (v.compareTo(zz32Max) > 0 && v.compareTo(nn32Max) <= 0 &&
                      readsAsValue(fd.getBody.unwrap, sp.getName.getText))
                    error("Ill-formed static argument: " + a + "\n    The static argument " + v +
                          ", which " + text + " reads as a value, is out of range for ZZ32, " +
                          "-2147483648 to 2147483647.", a)
                case _ =>
              }
            case _ =>
          }
        case _ =>
      }
    case _ =>
  }

  // Whether body reads the static parameter named name as a value.
  private def readsAsValue(body: Expr, name: String): Boolean = {
    var reads = false
    object finder extends Walker {
      override def walk(node: Any): Any = node match {
        case SVarRef(_, SId(_, None, t), Nil, _) if t == name => reads = true; node
        case _ => super.walk(node)
      }
    }
    finder.walk(body)
    reads
  }

  private def getTypes(typ:Id) = {
    val types = typ match {
      case SId(info,Some(name),text) =>
      globalEnv.api(name).typeConses.get(SId(info,None,text))
      case _ => compilation_unit.typeConses.get(typ)
    }
    if (types == null) error("Unknown type: " + typ, typ)
    types
  }

  override def walk(node:Any):Any = {
    val outer = enclosingExpr
    node match { case e: Expr => enclosingExpr = Some(e) ; case _ => }
    node match {
      // Static parameters and where-clause variables may be introduced.
      // To Do: Check for the where-clause variables.
      case STypeAlias(_, _, sparams, typeDef) =>
        val oldAnalyzer = analyzer
        analyzer = analyzer.extend(sparams, None)
        walk(typeDef)
        analyzer = oldAnalyzer
      case STraitDecl(_,
                      STraitTypeHeader(sparams, _, _, where,
                                       throwsC, contract, extendsC,
                                       params, decls),
                      self, excludes, comprises, _) =>
        val oldAnalyzer = analyzer
        // The header holds at every instance, so it is checked without a conditional
        // extension's conditions,
        val header = oldAnalyzer.extend(sparams, where)
        analyzer = header
        walk(sparams); walk(where); walk(throwsC); walk(contract)
        // which hold while the value parameters and the members are checked,
        val inDecl =
          if (extendsC.exists(e => !staticenv.KindEnv.extendsConditions(e).isEmpty))
            oldAnalyzer.extend(sparams, staticenv.KindEnv.withExtendsConditions(where, extendsC))
          else header
        analyzer = inDecl
        // and an extends entry is checked with its own conditions only.
        for (tw <- extendsC) {
          if (extendsC.exists(e => !(e eq tw) && !staticenv.KindEnv.extendsConditions(e).isEmpty))
            analyzer = oldAnalyzer.extend(sparams, staticenv.KindEnv.withExtendsConditions(where, List(tw)))
          walk(tw); analyzer = inDecl }
        walk(params); walk(decls); walk(self)
        analyzer = header
        walk(excludes); walk(comprises)
        analyzer = oldAnalyzer
      case SObjectDecl(_,
                       STraitTypeHeader(sparams, _, _, where,
                                        throwsC, contract, extendsC,
                                        params, decls),
                       self) =>
        val oldAnalyzer = analyzer
        // The header holds at every instance, so it is checked without a conditional
        // extension's conditions,
        val header = oldAnalyzer.extend(sparams, where)
        analyzer = header
        // and so are the value parameters, which the constructor takes at every instance,
        walk(sparams); walk(where); walk(throwsC); walk(contract); walk(params)
        // which hold while the members are checked,
        val inDecl =
          if (extendsC.exists(e => !staticenv.KindEnv.extendsConditions(e).isEmpty))
            oldAnalyzer.extend(sparams, staticenv.KindEnv.withExtendsConditions(where, extendsC))
          else header
        analyzer = inDecl
        // and an extends entry is checked with its own conditions only.
        for (tw <- extendsC) {
          if (extendsC.exists(e => !(e eq tw) && !staticenv.KindEnv.extendsConditions(e).isEmpty))
            analyzer = oldAnalyzer.extend(sparams, staticenv.KindEnv.withExtendsConditions(where, List(tw)))
          walk(tw); analyzer = inDecl }
        walk(decls); walk(self)
        analyzer = oldAnalyzer
      case SFnDecl(_,
              SFnHeader(sparams, _, _, where,
                  throwsC, contract, params, returnType),
                  _, body, _) =>
        val oldAnalyzer = analyzer
        analyzer = analyzer.extend(sparams, where)
        walk(sparams); walk(where); walk(throwsC); walk(contract); walk(params)
        walk(returnType); walk(body)
        analyzer = oldAnalyzer

    // Check the well-formedness of types.
      case _:AnyType => // OK
      case _:BottomType => // OK
      case t@SVarType(_, name, _) =>
      if ( ! analyzer.env.contains(name) )
        error("Unbound type: " + name, t)
      case t@STraitSelfType(_, named, tys) => walk(named); tys.foreach(walk)
      case t@SObjectExprType(_, tys) => tys.foreach(walk)
      case t@STraitType(_, name, sargs, _) =>
      numeralTypeWritten(t, name).foreach(m => error(m, t))
      getTypes(name) match {
        case si:TraitIndex => // Trait name should be defined.
        // Static arguments should satisfy the corresponding bounds.
        val sparams = si.staticParameters
        if ( sargs.size == sparams.size ) {
          // A numeral type's four numbers have any size (P-174).
          if (!Types.isNumeralType(t))
          sargs.zip(toListFromImmutable(sparams)).foreach { case (a, p) =>
            sizeOutOfRange(a, List(p.getKind)).foreach(m => error("Ill-formed type: " + t + "\n    " + m, t)) }
          val replacer = new StaticTypeReplacer(sparams, toJavaList(sargs))
          def wfStaticArgs(pair:(StaticArg,StaticParam)) =
            for ( bound <- toListFromImmutable(pair._2.getExtendsClause);
            if pair._1.isInstanceOf[TypeArg] ) {
              val new_bound = replacer.replaceIn(bound)
              if ( ! isTrue(analyzer.subtype(pair._1.asInstanceOf[TypeArg].getTypeArg,
                  new_bound))(analyzer))
                error("Ill-formed type: " + t +
                    "\n    The static argument " + pair._1 +
                    " does not satisfy the corresponding bound " + new_bound + ".", t)
            }
          sargs.zip(toListFromImmutable(sparams)).foreach(wfStaticArgs)
          // A trait's or object's own where clause bounds the static parameters its
          // constraints name, so its static arguments meet them as they meet the
          // bounds. A constraint whose bound names a where-clause variable is not
          // read here.
          toOption(NodeUtil.getWhereClause(si.ast)) match {
            case Some(SWhereClause(_, bindings, cs)) if cs.exists(_.isInstanceOf[WhereExtends]) =>
              val vars = bindings.map(_.getName.getText).toSet
              var named = false
              object finder extends Walker {
                override def walk(node: Any): Any = node match {
                  case v: VarType if vars(v.getName.getText) => named = true; node
                  case r: IntRef if vars(r.getName.getText) => named = true; node
                  case _ => super.walk(node)
                }
              }
              for (SWhereExtends(_, n, supers) <- cs;
                   pair <- sargs.zip(toListFromImmutable(sparams)).find(_._2.getName.getText == n.getText).toList;
                   if pair._1.isInstanceOf[TypeArg];
                   bound <- supers) {
                named = false; finder(bound)
                if (!named) {
                  val new_bound = replacer.replaceIn(bound)
                  if ( ! isTrue(analyzer.subtype(pair._1.asInstanceOf[TypeArg].getTypeArg,
                      new_bound))(analyzer))
                    error("Ill-formed type: " + t +
                        "\n    The static argument " + pair._1 +
                        " does not satisfy the corresponding bound " + new_bound + ".", t)
                }
              }
            case _ =>
          }
          // Its own size conditions hold at its static arguments where they
          // are numerals; one still open is decided where the type is made.
          val vals = SizeConditions.bindings(sparams, toJavaList(sargs))
          SizeConditions.firstFalse(NodeUtil.getWhereClause(si.ast), vals) match {
            case null =>
            case c => error("Ill-formed type: " + t + "\n    " + t + " does not meet the where clause of " +
                            name.getText + ": " + SizeConditions.explain(c, vals) + ".", t)
          }
        } else error("Ill-formed type: " + t +
            "\n    The numbers of the static parameters and " +
            "the static arguments do not match.", t)
        case _ => error("Unbound type: " + name, t)
      }
      // Keyword parameters are not yet supported...
      case STupleType(_, elements, varargs, keywords) =>
      elements.foreach(walk)
      varargs match {
        case Some(ty) => walk(ty)
        case _ =>
      }
      // Effects are not yet supported...
      case SArrowType(_, domain, range, effect, io, _) => walk(domain); walk(range)
      case SIntersectionType(_, elements) => elements.foreach(walk)
      case SUnionType(_, elements) => elements.foreach(walk)
      case _:LabelType => // OK
      case _:DimBase => // OK
      case a:IntArg =>
        sizeOutOfRange(a, Nil).foreach(m => error("Ill-formed static argument: " + a + "\n    " + m, a))
      case SFunctionalRef(_, args, _, name, _, _, newOverloadings, _, schema) if !args.isEmpty =>
        val schemas = newOverloadings.flatMap(o => toOption(o.getSchema).toList) ++ schema.toList
        // A coercion generic over a numeral's four numbers takes them at any size (P-174).
        val numeral = schemas.exists { case a: ArrowType => Types.isNumeralType(a.getDomain); case _ => false }
        if (numeral) args.foreach { case _: IntArg => ; case a => walk(a) }
        else walkStaticArgs(args, kindsAt(schemas, args.size))
        if (schemas.isEmpty) sizesReadAsValues(name, args)
      case SFunctionalRef(_, args, _, _, _, _, _, _, _) =>
        // Only the static arguments are written at the reference site.  The two
        // overloading lists and the overloading type are assembled by overload
        // resolution out of the declared types of every functional of this name in
        // the environment, and a generic declaration contributes its own static
        // parameters free: they are not in this compilation unit's kind environment,
        // so checking them here either reports them unbound or fails the kind-env
        // lookup outright.  Each declaration is checked where it is declared.
        walk(args)
      case SMethodInvocation(_, getObj, getMethod, getStaticArgs, getArg, getOverloadingType, getOverloadingSchema) =>
        walk(getObj)
        walk(getMethod)
        walkStaticArgs(getStaticArgs, kindsAt(getOverloadingSchema.toList, getStaticArgs.size))
        walk(getArg)
        walk(getOverloadingType)
      case SOverloading(_, _, _, t, _) => walk(t)
      // A variable's right-hand side before the body that uses it, so that a type it gives
      // the variable is met first where it is made.
      case SLocalVarDecl(info, body, lhs, rhs) =>
        walk(info); walk(lhs); walk(rhs); walk(body)
        
      // Nodes with subnodes we want to ignore.
      case SCaseExpr(getInfo, getParam, getCompare, getEqualsOp, getInOp, getClauses, getElseClause) =>
      SCaseExpr(walk(getInfo).asInstanceOf[ExprInfo],
          walk(getParam).asInstanceOf[Option[Expr]],
          getCompare,
          getEqualsOp,
          getInOp,
          walk(getClauses).asInstanceOf[List[CaseClause]],
          walk(getElseClause).asInstanceOf[Option[Block]])

          /* Not yet implemented...
      case SFixedPointType(_, name, body) =>
      case STaggedDimType(_, elemType, dimExpr, unitExpr) =>
      case STaggedUnitType(_, elemType, unitExpr) =>
      case SDimRef(_, name) =>
      case SDimExponent(_, base, power) =>
      case SDimUnaryOp(_, dimVal, op) =>
      case SDimBinaryOp(_, left, right, op) =>
      */
      // A grammar's templates are checked where they expand, as the disambiguator
      // leaves them; a template gap is no node of the class that it stands for.
      case _: GrammarDecl =>
      case _ => super.walk(node)
    }
    enclosingExpr = outer
    node
  }
}
