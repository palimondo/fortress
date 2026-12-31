package com.sun.fortress.scala_src.typechecker

import com.sun.fortress.compiler.Types
import com.sun.fortress.nodes._
import com.sun.fortress.nodes_util.{ExprFactory => EF}
import com.sun.fortress.nodes_util.{Modifiers, Span}
import com.sun.fortress.nodes_util.{NodeFactory => NF}
import com.sun.fortress.nodes_util.{NodeUtil => NU}
import com.sun.fortress.runtimeSystem.Naming
import com.sun.fortress.scala_src.disambiguator.SelfParamDisambiguator
import com.sun.fortress.scala_src.nodes._
import com.sun.fortress.scala_src.overloading.Signature
import com.sun.fortress.scala_src.typechecker.staticenv.{KindEnv, STypeEnv}
import com.sun.fortress.scala_src.useful.ExpressionWalker
import com.sun.fortress.scala_src.useful.Lists._
import com.sun.fortress.scala_src.useful.Options._
import com.sun.fortress.scala_src.useful.STypesUtil
import scala.collection.mutable.{LinkedHashMap, LinkedHashSet}

/**
 * An object expression (Specification/basic/expressions/object.tex) as the declared object that it
 * becomes. Before the check of its component it gets the header of one (named): a name that no source
 * can write and the static parameters of the declarations around it, with the variables of a function's
 * or a method's where clause, so that inside it self has a type of its own, and whatever reads the
 * component's declared objects reads it too (declared). The check writes into the header what the
 * expression takes from the variables, the local functions and the methods around it, as value
 * parameters at their types (captured). After the check it is lifted: the declaration goes to the top
 * level of the component, and the expression becomes a call of its constructor (lifted).
 */
object ObjectExpressions {

  /* The names made here: that of the object, by the place of its expression; that by which its members
   * reach the self around it; and those of the functions that reach a variable or leave to a label. */
  private val OBJECT = "object" + Naming.GENERATED
  private val OUTER_SELF = "self" + Naming.GENERATED
  private def reader(x: Id) = NF.makeId(x, "get" + Naming.GENERATED + x.getText)
  private def writer(x: Id) = NF.makeId(x, "set" + Naming.GENERATED + x.getText)
  private def leaver(label: Id) = NF.makeId(label, "exit" + Naming.GENERATED + label.getText)

  /** Whether the name is that of an object expression. */
  def isName(n: IdOrOpOrAnonymousName): Boolean = n match {
    case i: Id => i.getText.startsWith(OBJECT)
    case _ => false
  }

  /** The name, in the members of the object expression named n, of the self around the expression. */
  def outerSelf(n: IdOrOpOrAnonymousName): Id = {
    val i = n.asInstanceOf[Id]
    NF.makeId(i, OUTER_SELF + i.getText.substring(OBJECT.length))
  }
  def isOuterSelf(n: Name): Boolean = n match {
    case i: Id => i.getText.startsWith(OUTER_SELF)
    case _ => false
  }

  /** What a message says in place of the name of an object expression. */
  def said(n: Id): String = "object expression at " + n.getText.substring(OBJECT.length).replace('_', ':')

  /** An object as a message names it, with its kind. */
  def kindAndName(n: IdOrOpOrAnonymousName): String = if (isName(n)) n.toString else "object " + n

  /** The component with a header for each object expression. */
  def named(c: Component): Component = {
    if (all(c).isEmpty) return c
    object namer extends Walker {
      private var sparams = List[StaticParam]()
      private var where: Option[WhereClause] = None
      private val taken = LinkedHashSet[String]()

      private def within(ps: List[StaticParam], w: Option[WhereClause], node: Any): Any = {
        val around = (sparams, where)
        sparams = sparams ++ ps
        where = (where, w) match {
          case (Some(SWhereClause(info, bs, cs)), Some(SWhereClause(_, bs2, cs2))) =>
            Some(SWhereClause(info, bs ++ bs2, cs ++ cs2))
          case _ => w.orElse(where)
        }
        val result = super.walk(node)
        sparams = around._1
        where = around._2
        result
      }

      private def fresh(span: Span): Id = {
        val place = OBJECT + span.getBegin.getLine + "_" + span.getBegin.column
        val text = Iterator.from(1).map(i => if (i == 1) place else place + "_" + i).find(!taken(_)).get
        taken += text
        NF.makeId(span, text)
      }

      override def walk(node: Any): Any = node match {
        case _: Type | _: FunctionalRef => node
        case d: TraitObjectDecl =>
          within(toListFromImmutable(NU.getStaticParams(d)),
                 KindEnv.withExtendsConditions(toOption(NU.getWhereClause(d)), toListFromImmutable(NU.getExtendsClause(d))), node)
        case f: FnDecl =>
          // The variables of its where clause are its last static parameters where it is compiled
          // (codegen/WhereVariables), so they are among the object's, and no longer in its clause.
          val variables = toListFromImmutable(Signature.variablesAtCall(f.getHeader))
          val names = variables.map(_.getName.getText)
          within(toListFromImmutable(NU.getStaticParams(f)) ++ variables,
                 toOption(f.getHeader.getWhereClause).map { case SWhereClause(info, bs, cs) =>
                   SWhereClause(info, bs.filterNot(b => names.contains(b.getName.getText)), cs) },
                 node)
        case SObjectExpr(info, STraitTypeHeader(_, mods, _, _, throwsC, contract, extendsC, _, decls), _) =>
          val name = fresh(info.getSpan)
          val self = NF.makeSelfType(NF.makeTraitType(name, STypesUtil.staticParamsToArgs(toJavaList(sparams))))
          within(Nil, KindEnv.withExtendsConditions(None, extendsC), new SelfParamDisambiguator().replaceSelfParamsWithType(
            SObjectExpr(info, STraitTypeHeader(sparams, mods, name, where, throwsC, contract, extendsC, Some(Nil), decls),
                        Some(self)), self))
        case _ => super.walk(node)
      }
    }
    namer.walk(c).asInstanceOf[Component]
  }

  /** The object expressions in the node, one inside another too, in the order of their places. */
  def all(node: Node): List[ObjectExpr] = {
    var found = List[ObjectExpr]()
    node.accept(new NodeDepthFirstVisitor_void() {
      override def forObjectExpr(o: ObjectExpr): Unit = { found = o :: found ; super.forObjectExpr(o) }
    })
    found.reverse
  }

  /** The object expression as a declared object, once it has its header. */
  def declared(o: ObjectExpr): ObjectDecl =
    new ObjectDecl(NF.makeSpanInfo(NU.getSpan(o)), o.getHeader, o.getSelfType)

  /** The same where the static parameters around it and their conditions are in scope. */
  def declaredWithin(o: ObjectExpr): ObjectDecl = {
    val STraitTypeHeader(_, mods, name, _, throwsC, contract, extendsC, _, decls) = o.getHeader
    new ObjectDecl(NF.makeSpanInfo(NU.getSpan(o)),
                   STraitTypeHeader(Nil, mods, name, None, throwsC, contract, extendsC, Some(Nil), decls), o.getSelfType)
  }

  /** The object declarations that the component's object expressions with a header are. */
  def declaredIn(c: Component): List[ObjectDecl] =
    all(c).filter(o => isName(o.getHeader.getName)).map(declared)

  /**
   * What the checked object, an object expression's, takes from around the expression, each a value
   * parameter that is hidden, so that it gives the object no getter, with the type that it has at the
   * expression's place, and var where it can change: a local variable, a value parameter or a field of the object
   * around it, a local function, and the self around it. env is the environment at that place.
   */
  def captured(decl: ObjectDecl, env: STypeEnv): List[Param] = {
    val own = toListFromImmutable(decl.getHeader.getDecls).collect { case SVarDecl(_, lhs, _) => lhs.map(_.getName.getText) }.flatten.toSet
    val found = LinkedHashMap[String, Param]()
    def meets(x: IdOrOp): Unit = x match {
      case x: Id if x.getText != "self" && !own(x.getText) && !found.contains(x.getText) && env.isLocalVariable(x) =>
        for (t <- env.getType(x))
          found(x.getText) = NF.makeParam(NU.getSpan(x),
            if (env.isMutable(x)) Modifiers.Hidden.combine(Modifiers.Var) else Modifiers.Hidden, NF.makeLocalId(x), t)
      case _ =>
    }
    object finder extends ExpressionWalker {
      override def walk(node: Any): Any = node match {
        case v: VarRef => meets(v.getVarId) ; node
        case f: FunctionalRef => meets(f.getOriginalName) ; node
        case o: ObjectExpr => for (ps <- toOption(NU.getParams(declared(o))) ; p <- toListFromImmutable(ps)) meets(p.getName) ; node
        case _ => super.walk(node)
      }
    }
    toListFromImmutable(decl.getHeader.getDecls).foreach(finder.walk(_))
    found.values.toList
  }

  /** The checked component with each object expression lifted, the inner ones first. */
  def lifted(c: Component): Component = {
    if (all(c).isEmpty) return c
    object lifter extends Walker {
      var made = List[Decl]()
      // the label blocks around, each with the type of its value
      private var labels = Map[String, Type]()
      override def walk(node: Any): Any = node match {
        case _: Type | _: FunctionalRef => node
        case l: Label =>
          val around = labels
          labels = labels + (l.getName.getText -> typeOf(l))
          val result = super.walk(l)
          labels = around
          result
        case o: ObjectExpr =>
          val (decl, call) = lift(super.walk(o).asInstanceOf[ObjectExpr], labels)
          made = decl :: made
          call
        case _ => super.walk(node)
      }
    }
    lifter.walk(c) match {
      case SComponent(info, name, imports, decls, comprises, isNative, exports) =>
        SComponent(info, name, imports, decls ++ lifter.made.reverse, comprises, isNative, exports)
    }
  }

  private def typeOf(e: Expr): Type = toOption(e.getInfo.getExprType).get
  private def variable(x: Id, t: Type): VarRef = EF.makeVarRef(NU.getSpan(x), some(t), x)
  private def call(info: ExprInfo, f: Expr, arg: Expr): Expr = S_RewriteFnApp(info, f, arg)

  /*
   * The declaration of an object expression, in which no other is left, and the call that takes its
   * place. Each value parameter that the check made of what is around the expression stays one and
   * takes its value, but for a variable that can change: of that the object gets a function that reads it
   * and one that assigns to it, each made where the expression stands, so that all share the variable's
   * one cell. A label around the expression that the object exits to gives it a function too, which exits.
   */
  private def lift(o: ObjectExpr, labels: Map[String, Type]): (ObjectDecl, Expr) = {
    val span = NU.getSpan(o)
    val STraitTypeHeader(sparams, mods, name: Id, where, throwsC, contract, extendsC, params, decls) = o.getHeader
    val captures = params.getOrElse(Nil)
    def ofType(p: Param) = toOption(p.getIdType).get.asInstanceOf[Type]
    val (changing, given) = captures.partition(_.getMods.isMutable)
    val changes = changing.map(p => (p.getName.getText, ofType(p))).toMap
    // the local functions that it names, each at each type at which it does, and the functions made
    // for it, each with what it is at the expression's place
    val local = LinkedHashMap[(String, String), (Param, Expr)]()
    val passed = LinkedHashMap[String, (Param, Expr)]()

    def hidden(x: Id, t: Type): Param = NF.makeParam(NU.getSpan(x), Modifiers.Hidden, x, t)
    def nothing(at: Span) = EF.makeVoidLiteralExpr(at)
    // the name x of a function from from to to, whose body the value given to it makes
    def function(x: Id, from: Type, to: Type, body: Expr => Expr): Expr = {
      val at = NU.getSpan(x)
      val t = NF.makeArrowType(at, from, to)
      if (!passed.contains(x.getText)) {
        val v = NF.makeId(at, "value" + Naming.GENERATED)
        val (ps, value) = if (NU.isVoidType(from)) (Nil, nothing(at)) else (List(NF.makeParam(at, Modifiers.None, v, from)), variable(v, from))
        passed(x.getText) = (hidden(x, t),
          EF.makeFnExpr(at, false, some(t: Type), EF.makeAnonymousFnName(at, none[APIName]), toJavaList(List[StaticParam]()),
                        toJavaList(ps), some(to), none[WhereClause], none[java.util.List[Type]], body(value)))
      }
      variable(x, t)
    }
    def read(x: Id): Expr = {
      val t = changes(x.getText)
      call(SExprInfo(NU.getSpan(x), false, Some(t)), function(reader(x), Types.VOID, t, _ => variable(x, t)), nothing(NU.getSpan(x)))
    }
    def write(info: ExprInfo, x: Id, value: Expr): Expr = {
      val t = changes(x.getText)
      call(info, function(writer(x), t, Types.VOID, v =>
        SAssignment(SExprInfo(NU.getSpan(x), false, Some(Types.VOID)), List(variable(x, t)), None, v, Nil)), value)
    }
    def leave(info: ExprInfo, label: Id, value: Option[Expr]): Expr = {
      call(info, function(leaver(label), labels(label.getText), Types.BOTTOM, v =>
        SExit(SExprInfo(NU.getSpan(label), false, Some(Types.BOTTOM)), Some(label), Some(v))),
           value.getOrElse(nothing(NU.getSpan(label))))
    }

    /* The members, over the parameters. No name around the expression can be declared in it again but by a
     * typecase, whose clauses can name its variable again. */
    class Members(again: Set[String], inner: Set[String]) extends Walker {
      def isChanging(x: Id) = changes.contains(x.getText) && !again(x.getText)
      override def walk(node: Any): Any = node match {
        case _: Type => node
        case SVarRef(_, x, _, _) if isChanging(x) => read(x)
        case SAssignment(info, List(SVarRef(_, x, _, _)), None, rhs, _) if isChanging(x) =>
          write(info, x, walk(rhs).asInstanceOf[Expr])
        case f: FnRef if given.exists(_.getName.getText == f.getOriginalName.getText) =>
          val x = f.getOriginalName.asInstanceOf[Id]
          val earlier = local.keys.count(_._1 == x.getText)
          val p = local.getOrElseUpdate((x.getText, typeOf(f).toString),
            (hidden(if (earlier == 0) x else NF.makeId(x, x.getText + Naming.GENERATED + earlier), typeOf(f)), f))._1
          variable(NF.makeId(x, p.getName.getText), typeOf(f))
        case _: FunctionalRef => node
        case STypecaseClause(info, x@Some(id), t, body) if isChanging(id) =>
          STypecaseClause(info, x, t, new Members(again + id.getText, inner).walk(body).asInstanceOf[Block])
        case SLabel(info, x, body) =>
          SLabel(info, x, new Members(again, inner + x.getText).walk(body).asInstanceOf[Block])
        case SExit(info, Some(label), value) if !inner(label.getText) =>
          leave(info, label, value.map(walk(_).asInstanceOf[Expr]))
        case _ => super.walk(node)
      }
    }
    val members = new Members(Set(), Set())
    val newDecls = decls.map(members.walk(_).asInstanceOf[Decl])

    val outer = outerSelf(name).getText
    val taken: List[(Param, Expr)] = given.filterNot(p => local.keys.exists(_._1 == p.getName.getText)).map { p =>
      val x = p.getName
      (p, variable(if (x.getText == outer) NF.makeId(x, "self") else x, ofType(p))) } ++ local.values ++ passed.values
    val allParams = taken.map(_._1)
    val header = STraitTypeHeader(sparams, mods, name, where, throwsC, contract, extendsC, Some(allParams), newDecls)

    val made = NF.makeTraitType(name, STypesUtil.staticParamsToArgs(toJavaList(sparams)))
    val domain = STypesUtil.makeDomainType(allParams).get
    val constructor = NF.makeArrowType(span, domain, made)
    val schema = NF.makeArrowType(span, domain, made, toJavaList(sparams))
    val ref = SFnRef(SExprInfo(span, false, Some(constructor)),
                     toListFromImmutable(STypesUtil.staticParamsToArgs(toJavaList(sparams))), EF.defaultLexicalDepth, name, List(name),
                     List(SOverloading(NF.makeSpanInfo(span), name, name, None, None)),
                     List(SOverloading(NF.makeSpanInfo(span), name, name, Some(constructor), Some(schema))),
                     Some(constructor), Some(schema), true)
    val arg = taken.map(_._2) match {
      case Nil => nothing(span)
      case List(a) => a
      case as => STupleExpr(SExprInfo(span, false, Some(domain)), as, None, Nil, true)
    }
    (new ObjectDecl(NF.makeSpanInfo(span), header, o.getSelfType),
     call(SExprInfo(span, NU.isParenthesized(o), Some(made)), ref, arg))
  }
}
