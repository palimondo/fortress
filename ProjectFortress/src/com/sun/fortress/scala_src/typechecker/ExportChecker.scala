/*******************************************************************************
    Copyright 2009,2010, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

 ******************************************************************************/

package com.sun.fortress.scala_src.typechecker

import _root_.java.util.ArrayList
import _root_.java.util.{List => JavaList}
import _root_.java.util.{Set => JavaSet}
import edu.rice.cs.plt.collect.CollectUtil
import edu.rice.cs.plt.collect.Relation
import edu.rice.cs.plt.tuple.{Option => JavaOption}
import com.sun.fortress.compiler.GlobalEnvironment
import com.sun.fortress.compiler.index.ApiIndex
import com.sun.fortress.compiler.index.ComponentIndex
import com.sun.fortress.compiler.index.{Constructor => JavaConstructor}
import com.sun.fortress.compiler.index.{DeclaredFunction => JavaDeclaredFunction}
import com.sun.fortress.compiler.index.{DeclaredMethod => JavaDeclaredMethod}
import com.sun.fortress.compiler.index.{FieldGetterMethod => JavaFieldGetterMethod}
import com.sun.fortress.compiler.index.{FieldSetterMethod => JavaFieldSetterMethod}
import com.sun.fortress.compiler.index.{DeclaredVariable => JavaDeclaredVariable}
import com.sun.fortress.compiler.index.{Dimension => JavaDimension}
import com.sun.fortress.compiler.index.{Function => JavaFunction}
import com.sun.fortress.compiler.index.{FunctionalMethod => JavaFunctionalMethod}
import com.sun.fortress.compiler.index.{ParamVariable => JavaParamVariable}
import com.sun.fortress.compiler.index.{SingletonVariable => JavaSingletonVariable}
import com.sun.fortress.compiler.index.{TypeAliasIndex => JavaTypeAliasIndex}
import com.sun.fortress.compiler.index.TypeConsIndex
import com.sun.fortress.compiler.index.{Unit => JavaUnit}
import com.sun.fortress.exceptions.InterpreterBug
import com.sun.fortress.exceptions.StaticError
import com.sun.fortress.exceptions.TypeError
import com.sun.fortress.exceptions.InterpreterBug.bug
import com.sun.fortress.repository.FortressRepository
import com.sun.fortress.scala_src.nodes._
import com.sun.fortress.scala_src.overloading.OverloadingOracle
import com.sun.fortress.scala_src.types.TypeAnalyzer
import com.sun.fortress.scala_src.types.TypeSchemaAnalyzer
import com.sun.fortress.compiler.typechecker.StaticTypeReplacer
import com.sun.fortress.scala_src.useful._
import com.sun.fortress.scala_src.useful.Lists._
import com.sun.fortress.scala_src.useful.Options._
import com.sun.fortress.scala_src.useful.Sets._
import com.sun.fortress.nodes._
import com.sun.fortress.nodes_util.Modifiers
import com.sun.fortress.nodes_util.NodeFactory
import com.sun.fortress.nodes_util.NodeUtil
import com.sun.fortress.nodes_util.Span
import com.sun.fortress.parser_util.IdentifierUtil
import com.sun.fortress.useful.HasAt

/**
 * Declarations of one exported API that the component does not satisfy, each
 * with the text that the error gives it.
 */
class ExportError(component: APIName, before: String, entries: List[(ASTNode,String)],
                  separator: String, after: String)
  extends TypeError(before + entries.map(_._2).mkString(separator) + after, component) {

  /** The error of the declarations that p does not hold for, if there are any. */
  def without(p: ASTNode => Boolean): Option[ExportError] =
    entries.filterNot(e => p(e._1)) match {
      case Nil => None
      case rest if rest.size == entries.size => Some(this)
      case rest => Some(new ExportError(component, before, rest, separator, after))
    }
}

/* Check the set of exported APIs in this component.
 * Implements the semantics of export statements described
 * in Section 20.2.2 "Export Statements"
 * in the Fortress language specification Version 1.0.
 *
 * The following declarations are not checked yet:
 *     dimensions
 *     units
 *     tests
 *     properties
 *
 * The following types are ignored for now:
 *     TaggedDimType
 *     TaggedUnitType
 *
 * The following static arguments are ignored for now:
 *     DimArg
 *     UnitArg
 *
 * The where clause of a trait's or object's header, of an entry of its extends
 * clause, of a function's and of a method's is compared.  A type alias that one
 * declares is compared by its text, as every alias is, but not that of a function
 * or a concrete method, which the parameter types satisfy, its aliases expanded.
 * Contracts and default expressions are ignored for now.
 */

/* From the spec:
 * "Export statements specify the APIs that a component exports.
 *  One important restriction on components is that
 *  no API may be both imported and exported by the same component.
 *  This restriction helps to avoid some (but not all)
 *  accidental cyclic dependencies."
 *
 * -- checked by com.sun.fortress.compiler.Disambiguator.checkExports
 */
object ExportChecker {

  /* Called by com.sun.fortress.compiler.StaticChecker.checkComponent */
  def checkExports(component: ComponentIndex)
                  (implicit globalEnv: GlobalEnvironment): JavaList[StaticError] = {
    val overloadingChecker = new OverloadingChecker(component, globalEnv)
    val errors = new ArrayList[StaticError]()
    val componentName = component.ast.getName
    /* The declarations of the exported APIs that each definition of the component
     * satisfies: a function, of which several can have one name, by itself; any other
     * definition by its kind and name.  A declaration is known by its place, and stands
     * with the API that it was first seen in: an API that comprises others holds theirs,
     * so one declaration can be met in several exported APIs.
     */
    var satisfied = Map[Any,List[(APIName,Span)]]()
    /* From the spec:
     * "A component must provide a declaration, or a set of declarations,
     *  that satisfies every top-level declaration in any API
     *  that it exports, as described below.
     *  A component may include declarations that do not participate in
     *  satisfying any exported declaration (i.e., a declaration of
     *  any exported API)."
     */
    // An API is exported with the APIs that it comprises (ExportExpander), and with
    // theirs.  The APIs that comprise others come last, so that an error names the API
    // that declares a declaration, and not one that holds it.
    def withConstituents(e: APIName): Set[APIName] =
      toSet(globalEnv.api(e).comprises).flatMap(withConstituents) + e
    val (whole, simple) =
      toSet(component.exports).flatMap(withConstituents).toList.
        sortWith((a1,a2) => (a1.getText compareTo a2.getText) < 0).
        partition(e => ! globalEnv.api(e).comprises.isEmpty)
    val exported = simple ::: whole
    /* The component's functions of a name that can satisfy an exported declaration. */
    def candidates(name: IdOrOpOrAnonymousName): Set[FnDecl] =
      satisfyingFunctions(overloadingChecker, toSet(component.functions.matchFirst(name)),
                          exported.flatMap(e => declaredFunctions(toSet(globalEnv.api(e).functions.matchFirst(name)))))
    for ( e <- exported ) {
      // We are assured at this point that all exported API names refer to an
      // API in the globalEnv
      val api = globalEnv.api(e)
      val apiName = api.ast.getName
      var missingDecls  = List[ASTNode]()
      var multipleDecls = List[(ASTNode,(String,String))]()
      var wrongDecls  = List[(ASTNode,String)]()

      /* The component's definition satisfies here, this API's declaration of name.  From
       * the team's note in the spec (components/intro.tex, "Declaration exported by multiple
       * APIs"): "A definition in a component must not match more than one declaration in
       * exported APIs."
       */
      def satisfies(definition: Any, name: IdOrOpOrAnonymousName, here: ASTNode): Unit = {
        val known = satisfied.getOrElse(definition, Nil)
        val place = NodeUtil.getSpan(here)
        if ( ! known.exists(_._2 == place) ) {
          for ( (first, _) <- known.headOption )
            multipleDecls = (here, (first + "." + name, apiName + "." + name)) :: multipleDecls
          satisfied = satisfied + ((definition, known ::: List((apiName, place))))
        }
      }

      // A trait's or an object's opr parameters are its own, whatever their names.  The
      // component's type aliases are dropped by now (TypeAliasExpander).
      for ( t <- toSet(api.typeConses.keySet) ;
            if component.typeConses.containsKey(t) ||
               ! NodeUtil.isTraitOrObject(api.typeConses.get(t)) )
        satisfies(("type", t), t, api.typeConses.get(t).ast.asInstanceOf[ASTNode])
      for ( d <- toSet(api.dimensions.keySet) )
        satisfies(("dimension", d), d, api.dimensions.get(d).ast)
      for ( u <- toSet(api.units.keySet) )
        satisfies(("unit", u), u, api.units.get(u).ast)

      /* From the spec:
       * "A top-level variable declaration declaring a single variable
       *  is satisfied by any top-level variable declaration that declares
       *  the name with the same type (in the component, the type may be
       *  inferred).  A top-level variable declaration declaring
       *  multiple variables is satisfied by a set of declarations (possibly
       *  just one) that declare all the names with their respective types
       *  (which again, may be inferred).  In either case, the modifiers
       *  including the mutability of a variable must be the same in
       *  the exported and satisfying declarations."
       */
      val vsInComp = component.variables.keySet
      for ( v <- toSet(api.variables.keySet) ) {
        // v should be in this component
        if ( vsInComp.contains(v) ) {
          (api.variables.get(v), component.variables.get(v)) match {
            case (SDeclaredVariable(lvalueInAPI),
                  SDeclaredVariable(lvalueInComp)) =>
              satisfies(("variable", v), v, lvalueInAPI)
              val ltopt = NodeUtil.optTypeOrPatternToType(lvalueInAPI.getIdType)
              val rtopt = NodeUtil.optTypeOrPatternToType(lvalueInComp.getIdType)
              // should be with the same type and the same mutability
              val diffType = ! equalOptTypes(ltopt, rtopt)
              // The var modifier is compared as the mutability: a component
              // declares a mutable variable by var or by := alone (variables.tex,
              // "Top-Level Variable Declarations").
              val diffMods = ! lvalueInAPI.getMods.remove(Modifiers.Var).equals(lvalueInComp.getMods.remove(Modifiers.Var))
              val diffMuts = ! lvalueInAPI.isMutable == lvalueInComp.isMutable
              var cause = ""
              if ( diffType ) cause = addMessage(cause, "different types")
              if ( diffMods ) cause = addMessage(cause, "different modifiers")
              if ( diffMuts ) cause = addMessage(cause, "different mutabilities")
              if ( diffType || diffMods || diffMuts )
                wrongDecls = (lvalueInAPI, cause) :: wrongDecls
            case _ => // non-DeclaredVariable:
                      //   ParamVariable or SingletonVariable
          }
        } else {
          api.variables.get(v) match {
            case SDeclaredVariable(lvalue) =>
              // possibly abstract function declarations
              if ( lvalue.getIdType.unwrap.isInstanceOf[ArrowType] &&
                   component.functions.firstSet.contains(v) ) {
                // no overloading for abstract function declarations for now
                val overloadingInComp = candidates(v)
                matching(lvalue, overloadingInComp) match {
                  case Some(f) => satisfies(f, v, lvalue)
                  case None =>
                    TypeError.b2(overloadingInComp, v);
                    missingDecls = lvalue :: missingDecls
                }
              } else {
                TypeError.b2(vsInComp, v);
                missingDecls = lvalue :: missingDecls
              }
            case _ => // non-DeclaredVariable
                      //   ParamVariable or SingletonVariable
          }
        }
      }

      /* From the spec:
       * "For functional declarations, recall that several functional
       *  declarations may define the same entity (i.e., they may be
       *  overloaded).  Given a set of overloaded declarations,
       *  it is not permitted to export some of them and not others."
       */
      val fnsInAPI  = api.functions
      val fnsInComp = component.functions
      for ( f <- toSet(fnsInAPI.firstSet) ;
            if overloadingChecker.isCheckedName(f) && isDeclarationName(fnsInAPI, f) ) {
        // f should be in this component
        if ( fnsInComp.firstSet.contains(f) ) {
          val overloadingInAPI =
            uncoveredDeclarations(overloadingChecker, toSet(fnsInAPI.matchFirst(f)))
          val compFns = toSet(fnsInComp.matchFirst(f))
          val overloadingInComp = candidates(f)
// 	  if (f.isInstanceOf[IdOrOp] && f.asInstanceOf[IdOrOp].getText.contains("println")) {
// 	        System.out.println("API overloadingInAPI:\n" + overloadingInAPI)
// 		System.out.println("Component overloading:\n" + overloadingInComp)
// 		System.out.println(fnsInComp.firstSet)
// 		System.out.println(fnsInComp)
//           }     
          // A function satisfies its declaration also where a wider one of its name covers both.
          for ( g <- declaredFunctions(toSet(fnsInAPI.matchFirst(f))) ;
                d <- matching(g, declaredFunctions(compFns)) )
            satisfies(d, f, g)
          for ( g <- overloadingInAPI ) {
            if ( matching(g, overloadingInComp).isEmpty ) {
              // This junk is all here because Scala does not play nice with
              // the Eclipse debugger.  Since the bug is a Heisenbug, the
              // offending code is repeated several times to give multiple
              // shots at figuring it out when it finally goes wrong.
              val oicTest =
                   overloadingChecker.coverOverloading(compFns)
              TypeError.b5(overloadingInComp, oicTest, g, f, compFns);
              val oicTest2 =
                   overloadingChecker.coverOverloading(compFns)
              TypeError.b0();
              val oicTest3 =
                   overloadingChecker.coverOverloading(compFns)
              TypeError.b0();
              val oicTest4 =
                   overloadingChecker.coverOverloading(compFns)
              TypeError.b0();
              val oicTest5 =
                   overloadingChecker.coverOverloading(compFns)
              TypeError.b0();
              missingDecls = g :: missingDecls
            }
          }
          
        } else {
          for ( d <- toSet(fnsInAPI.matchFirst(f)) ) {
            d match {
              case SDeclaredFunction(fd) => {
                TypeError.b2(fnsInAPI, fd);
                missingDecls = fd :: missingDecls
              }
              case _ =>
            }
          }
        }
      }

      /* From the spec:
       * "A trait or object declaration is satisfied by a declaration that
       *  has the same header, and contains, for each field declaration
       *  and non-abstract method declaration in the exported declaration,
       *  a satisfying declaration (or a set of declarations).
       *  When a trait has an abstract method declared, a satisfying trait
       *  declaration is allowed to provide a concrete declaration.
       *
       *  A satisfying trait or object declaration may contain method and
       *  field declarations not exported by the API but these
       *  might not be overloaded with method or field declarations provided
       *  by (contained in or inherited by) any declarations
       *  exported by the API."
       */
      val typesInAPI  = api.typeConses
      val typesInComp = component.typeConses
      for ( t <- toSet(typesInAPI.keySet) ;
            if NodeUtil.isTraitOrObject(typesInAPI.get(t)) ) {
        // t should be in this component
        val declInAPI = NodeUtil.getDecl(typesInAPI.get(t))
        if ( typesInComp.keySet.contains(t) ) {
          val traitOrObject = typesInComp.get(t)
          val declInComp = NodeUtil.getDecl(traitOrObject)
          val equalHeaders = equalTraitTypeHeaders(declInAPI.getHeader,
                                                   declInComp.getHeader)
          var cause = ""
          if ( ! equalHeaders._1 )
              cause = addMessage(cause, equalHeaders._2)
          if (NodeUtil.isTrait(traitOrObject)) {
            if (!declInAPI.isInstanceOf[TraitDecl]) {
              cause = addMessage(cause, "non-trait in api, but trait in component")
            } else {
              if (! equalClauseTypes(toListFromImmutable(NodeUtil.getExcludesClause(declInAPI)),
                                     toListFromImmutable(NodeUtil.getExcludesClause(declInComp)))) {
                cause = addMessage(cause, "different excludes clauses for traits")
              }
              if (! equalComprises(declInAPI, declInComp)) {
                cause = addMessage(cause, "different comprises clauses for traits")
              }
            }
          } else if (NodeUtil.isObject(traitOrObject)) {
            if (declInAPI.isInstanceOf[TraitDecl]) {
              if ( ! isEmptyComprisesEllipses(declInAPI)) {
                cause = addMessage(cause, "trait in api must comprise {...} to match object in component")
              }
            } else if (! equalOptListParams(toOptList(NodeUtil.getParams(declInAPI)),
                                            toOptList(NodeUtil.getParams(declInComp)))) {
              cause = addMessage(cause, "different parameters for object constructors")
            }
          }
          if ( ! cause.equals("") )
            wrongDecls = (declInAPI, cause) :: wrongDecls
        } else {
          TypeError.b2(typesInComp.keySet, t);
          missingDecls = declInAPI :: missingDecls
        }
      }

      def toString(x:ASTNode) = x.getInfo.getSpan.toString
      // Collect the error messages for the missing declarations.
      if ( ! missingDecls.isEmpty ) {
        def comp(x:ASTNode,y:ASTNode) = toString(x) < toString(y)
        errors.add(new ExportError(componentName,
              "Component " + componentName + " exports API " + apiName +
              "\n    but does not define all declarations in " + apiName +
              ".\n    Missing declarations: {",
              missingDecls.sortWith(comp).map(d => (d, getMessage(d))),
              ",\n                           ", "}"))
      }

      // Collect the error messages for the multiple declarations.
      if ( ! multipleDecls.isEmpty ) {
        def comp(x:(ASTNode,(String,String)),y:(ASTNode,(String,String))) = x._2._1 < y._2._1
        errors.add(new ExportError(componentName,
              "Multiple exported API declarations must not be satisfied by a " +
              "single definition.\n" +
              "    Multiple declarations: {",
              multipleDecls.sortWith(comp).map(d => (d._1, d._2.toString)),
              ",\n                           ", "}"))
      }

      // Collect the error messages for the wrong declarations.
      if ( ! wrongDecls.isEmpty ) {
        def comp(x:(ASTNode,String), y:(ASTNode,String)) =
          toString(x._1) < toString(y._1)
        errors.add(new ExportError(componentName,
              "The following declarations in API " + apiName +
              " are not matched\n    by the declarations in component " +
              componentName + ".\n    Unmatched declarations: {\n        ",
              wrongDecls.sortWith(comp).map(d => (d._1, d.toString)),
              ",\n        ", "\n    }"))
      }
    }
    errors
  }
  // End of checkExports

  /* Called by com.sun.fortress.compiler.TypeAliasExpander, which expands every
   * use of a type alias before the checker, on both paths, and then drops the
   * component's alias declarations: so this half of the export check runs
   * there, on each api that the component exports.
   *
   * From the spec:
   * "Type aliases and dimension, unit, test and property declarations
   *  are satisfied only by declarations that are the same."
   * Its footnote compares them "after ASCII conversion and scanning", so each
   * declaration is compared by its scanned text (ScannedText): an alias that it
   * names is not replaced by the type that the alias stands for, a parenthesis
   * counts, and a name counts as written, whatever type it denotes.
   */
  def checkTypeAliases(componentName: APIName,
                       inComp: JavaList[TypeAlias],
                       apiName: APIName,
                       inAPI: JavaList[TypeAlias]): JavaList[StaticError] = {
    val errors = new ArrayList[StaticError]()
    val comp = toListFromImmutable(inComp).map(a => (a.getName.getText, a)).toMap
    var missing = List[TypeAlias]()
    var wrong = List[TypeAlias]()
    for ( a <- toListFromImmutable(inAPI) )
      comp.get(a.getName.getText) match {
        case Some(c) => if ( ! equalTypeAliases(a, c) ) wrong = a :: wrong
        case None => missing = a :: missing
      }
    def bySpan(x: TypeAlias, y: TypeAlias) =
      NodeUtil.getSpan(x).toString < NodeUtil.getSpan(y).toString
    if ( ! missing.isEmpty )
      error(errors, componentName,
            "Component " + componentName + " exports API " + apiName +
            "\n    but does not define all declarations in " + apiName +
            ".\n    Missing declarations: {" +
            missing.sortWith(bySpan).map(aliasMessage).mkString(",\n                           ") + "}")
    if ( ! wrong.isEmpty )
      error(errors, componentName,
            "The following declarations in API " + apiName +
            " are not matched\n    by the declarations in component " +
            componentName + ".\n    Unmatched declarations: {\n        " +
            wrong.sortWith(bySpan).map(a => "(" + aliasMessage(a) +
                                       ",\n         due to a different declaration of the type alias)")
                 .mkString(",\n        ") + "\n    }")
    errors
  }
  
  /* The function of set that satisfies the function g of an API, if any. */
  private def matching(g: FnDecl, set: Set[FnDecl])(implicit env: GlobalEnvironment): Option[FnDecl] =
    set.find(f => equalFnHeaders(g.getHeader, f.getHeader, false))

  /* The function of set that satisfies the variable g of an API, if any.
   * Invariant: The first argument g has an arrow type.
   */
  private def matching(g: LValue, set: Set[FnDecl])(implicit env: GlobalEnvironment): Option[FnDecl] = {
    val arrow = g.getIdType.unwrap.asInstanceOf[ArrowType]
    set.find(f => equalTypes(arrow.getDomain, NodeUtil.getParamType(f)) &&
                  equalTypes(arrow.getRange, f.getHeader.getReturnType.unwrap))
  }

  private def getMessage(n: ASTNode) =
    if ( NodeUtil.isTraitObjectDecl(n) ) n.toString
    else n.toString + " at " + NodeUtil.getSpan(n)

  /* A type alias as a message names it: its name, its static parameters, the
   * type that it stands for, and its place.
   */
  private def aliasMessage(a: TypeAlias) = {
    val sparams = toListFromImmutable(a.getStaticParams)
    "type " + a.getName.getText +
    (if (sparams.isEmpty) "" else sparams.mkString("[\\", ", ", "\\]")) +
    " = " + a.getTypeDef + " at " + NodeUtil.getSpan(a)
  }

  /* Returns true if two type aliases are the same: the same scanned text, so
   * the same name, static parameters and type as written, whatever types the
   * names denote where each is declared.
   */
  private def equalTypeAliases(inAPI: TypeAlias, inComp: TypeAlias): Boolean =
    ScannedText.of(inAPI) == ScannedText.of(inComp)

  /* A declaration as the export rule compares it: its source text, read by its
   * span, scanned into input elements after ASCII conversion (lexical-structure.tex,
   * "ASCII Conversion", "Input Elements and Scanning", "Comments" and "Whitespace
   * Elements"; ascii-to-unicode.tex).  Each token is converted as the parser reads
   * it: an operator, -> among them, to PrecedenceMap's one spelling of it, and [\
   * and \] to their characters, as the parser takes either.  An identifier stays as
   * written: the parser converts no restricted word that names a character.  Each
   * whitespace element, comments included, is one element that keeps only whether it
   * breaks the line, so that the characters within it may differ.  Whitespace being
   * an element, where a token that no operator's name joins is cut changes no answer.
   */
  private object ScannedText {
    private val BREAKING = "\u0000whitespace, line-breaking"
    private val SPACING = "\u0000whitespace"

    private val ops = com.sun.fortress.parser_util.precedence_resolver.PrecedenceMap.ONLY

    /* An operator's one spelling, as the parser takes it, and a static bracket's; any
     * other token as it is.
     */
    private def canonical(t: String) = t match {
      case "[\\" => "\u27e6"
      case "\\]" => "\u27e7"
      case _ => if (ops.isOperator(t)) ops.canon(t) else t
    }

    def of(d: TypeAlias): List[String] = {
      val span = NodeUtil.getSpan(d)
      source(span) match {
        case Some(text) => declaration(text)
        case None => throw StaticError.make("The text of the type alias " + d.getName.getText +
                                            " cannot be read for the export check.", d)
      }
    }

    /* The text from the span's first character to the end of its file, its line
     * terminators each one line feed; none where the file cannot be read.  The
     * parser counts a tab, which only a comment may hold, on to the next multiple of
     * eight (xtc's ParserBase, column).  The span's last column is not exact
     * (Fortress.rats, createSpan), so the scan finds where the declaration ends
     * (declaration).
     */
    private def source(span: Span): Option[String] = {
      Some(new _root_.java.io.File(span.getFileName)).filter(_.isFile).flatMap(f => {
        val lines = new String(_root_.java.nio.file.Files.readAllBytes(f.toPath), "UTF-8").split("\r\n|\r|\n", -1)
        val line = span.getBegin.getLine
        lines.lift(line - 1).map(first => {
          var (i, column) = (0, 1)
          while (column < span.getBegin.column && i < first.length) {
            column = if (first.charAt(i) == '\t') (column / 8 + 1) * 8 else column + 1
            i += 1
          }
          (first.substring(i) :: lines.drop(line).toList).mkString("\n")
        })
      })
    }

    private def isWordChar(c: Char) =
      Character.isLetterOrDigit(c) || c == '_' || c == '\'' || c == '\u202f'
    private def isLineTerminator(c: Char) =
      c == '\n' || c == '\u2028' || c == '\u2029'

    private val openers = Set("(", "[", "{", "\u27e6")
    private val closers = Set(")", "]", "}", "\u27e7")
    private val enders = closers ++ Set(",", ";", "end")
    private def goesOnAfter(t: String) = ops.isOperator(t) || Set("type", "io", "throws", "in")(t)
    private def goesOnBefore(t: String) = ops.isOperator(t) || t == "\u27e6" || t == "in"

    /* The input elements of a type alias's declaration, from the start of the text:
     * outside the brackets that it opens, a type alias ends before a semicolon, the
     * `end` of its unit, the comma or brace that follows it in a where clause, or a
     * line break, but for a line break that stands beside a token over which the
     * declaration goes on (OtherDecl.rats, TypeAlias; Type.rats; NoNewlineType.rats).
     */
    private def declaration(text: String): List[String] = {
      val out = new scala.collection.mutable.ListBuffer[String]()
      val n = text.length
      var i = 0
      var inSpace = false
      var breaking = false
      var ampersand = false
      var depth = 0
      var done = false
      def space(lineEnds: Boolean) = {
        inSpace = true
        if (lineEnds) { if (!ampersand) breaking = true; ampersand = false }
      }
      def token(t: String) = {
        if (depth == 0 && (enders(t) || breaking && !goesOnAfter(out.last) && !goesOnBefore(t))) done = true
        else {
          if (inSpace) out += (if (breaking) BREAKING else SPACING)
          inSpace = false; breaking = false; ampersand = false
          if (openers(t)) depth += 1 else if (closers(t)) depth -= 1
          out += t
        }
      }
      while (i < n && !done) {
        val c = text.charAt(i)
        if (text.startsWith("(*)", i)) {
          var j = i + 3
          while (j < n && !isLineTerminator(text.charAt(j))) j += 1
          space(false); i = j
        } else if (text.startsWith("(*", i)) {
          var depth = 0
          var j = i
          var ends = false
          do {
            if (text.startsWith("(*)", j)) j += 3    // within another comment, no comment of its own
            else if (text.startsWith("(*", j)) { depth += 1; j += 2 }
            else if (text.startsWith("*)", j)) { depth -= 1; j += 2 }
            else { if (isLineTerminator(text.charAt(j))) ends = true; j += 1 }
          } while (depth > 0 && j < n)
          space(ends); i = j
        } else if (c == '&') {
          inSpace = true; ampersand = true; i += 1
        } else if (isLineTerminator(c)) {
          space(true); i += 1
        } else if (Character.isWhitespace(c) || Character.isSpaceChar(c)) {
          space(false); i += 1
        } else if (isWordChar(c)) {
          var j = i
          while (j < n && isWordChar(text.charAt(j))) j += 1
          token(canonical(text.substring(i, j).replace('\u202f', '\'')))    // a numeral's digit-group separator
          i = j
        } else {
          // The longest operator or static bracket that the parser knows, else one character.
          val t = (4 to 2 by -1).map(k => text.substring(i, math.min(i + k, n))).find(p =>
            p.length > 1 && (canonical(p) != p || ops.isOperator(p))).getOrElse(text.substring(i, i + 1))
          token(canonical(t)); i += t.length
        }
      }
      out.toList
    }
  }

  private def addMessage(original: String, added: String) =
    if ( added.equals("") ) original
    else if ( original.equals("") &&
              ! added.startsWith("\n         due to ") )
           "\n         due to " + added
         else if ( original.equals("") ) added
         else original + ", " + added

  private def error(errors: JavaList[StaticError], loc: HasAt, msg: String) =
    errors.add(TypeError.make(msg, loc))

  /* Returns true if two types are same.
   * An array type and a matrix type, which an api and its component can each
   * write, are the same where their element types and their extents are.
   * If any of the following types are compared, returns false:
   *
   *     _InferenceVarType: removed after type checking
   *     TaggedDimType    : not supported yet
   *     TaggedUnitType   : not supported yet
   *     IntersectionType : not in APIs
   *     UnionType        : not in APIs
   *     FixedPointType   : not in APIs
   *     LabelType        : not in APIs
   *     TraitType with non-type static arguments : not supported yet
   */
  def equalTypes(left: Type, right: Type)(implicit env: GlobalEnvironment): Boolean =
    (left, right) match {
      case (SAnyType(_), SAnyType(_)) => true
      case (SBottomType(_), SBottomType(_)) => true
      case (SVarType(_, nameL, _), SVarType(_, nameR, _)) =>
        equalIds(nameL, nameR)
      case (STraitSelfType(_, namedL, tysL),
            STraitSelfType(_, namedR, tysR)) =>
        equalTypes(namedL, namedR) &&
        (tysL.isEmpty || equalListTypes(tysL, tysR))
        /*
         * Bug above with tysL.isEmpty -- comprises {...} must match ordinary
         * self type, however both are encoded as an empty comprises list.
         * This seems wrong.
         */
      case (SObjectExprType(_, tysL), SObjectExprType(_, tysR)) =>
        equalListTypes(tysL, tysR)
      case (STraitType(_, nameL, argsL, paramsL),
            STraitType(_, nameR, argsR, paramsR)) =>
        equalIds(nameL, nameR) &&
        equalListStaticArgs(argsL, argsR) &&
        equalListStaticParams(paramsL, paramsR)
      case (STupleType(_, elmsL, varargsL, kwdL),
            STupleType(_, elmsR, varargsR, kwdR)) =>
        equalListTypes(elmsL, elmsR) &&
        equalOptTypes(varargsL, varargsR) &&
        equalListKeywordTypes(kwdL, kwdR)
      case (SArrowType(_, domL, ranL, effL, ioL, miL),
            SArrowType(_, domR, ranR, effR, ioR, miR)) =>
        equalTypes(domL, domR) &&
        equalTypes(ranL, ranR) &&
        equalEffects(effL, effR) &&
        ioL == ioR &&
        equalOptMethodInfos(miL, miR)
      case (SArrayType(_, elemL, SIndices(_, extentsL)),
            SArrayType(_, elemR, SIndices(_, extentsR))) =>
        equalTypes(elemL, elemR) && equalListExtentRanges(extentsL, extentsR)
      case (SMatrixType(_, elemL, dimsL), SMatrixType(_, elemR, dimsR)) =>
        equalTypes(elemL, elemR) && equalListExtentRanges(dimsL, dimsR)
      case _ => false
  }

  /* Returns true if two lists of an array's or a matrix's extents are same. */
  private def equalListExtentRanges(left: List[ExtentRange],
                                    right: List[ExtentRange])(implicit env: GlobalEnvironment): Boolean =
    left.length == right.length &&
    (left, right).zipped.forall((l, r) => equalExtentRanges(l, r))

  /* Returns true if two extents are same: their bases, their sizes and their
   * operators, as in 2#3 or 3:5.
   */
  private def equalExtentRanges(left: ExtentRange, right: ExtentRange)(implicit env: GlobalEnvironment): Boolean =
    (left, right) match {
      case (SExtentRange(_, baseL, sizeL, opL), SExtentRange(_, baseR, sizeR, opR)) =>
        equalOptStaticArgs(baseL, baseR) && equalOptStaticArgs(sizeL, sizeR) &&
        ((opL, opR) match {
           case (None, None) => true
           case (Some(l), Some(r)) => equalIdOrOps(l, r)
           case _ => false
         })
    }

  /* Returns true if two optional static arguments are same. */
  private def equalOptStaticArgs(left: Option[StaticArg], right: Option[StaticArg])(implicit env: GlobalEnvironment): Boolean =
    (left, right) match {
      case (None, None) => true
      case (Some(l), Some(r)) => equalStaticArgs(l, r)
      case _ => false
    }

  /* Returns true if two optional types are same. */
  private def equalOptTypes(left: Option[Type], right: Option[Type])(implicit env: GlobalEnvironment): Boolean =
    (left, right) match {
      case (None, None) => true
      case (Some(tyL), Some(tyR)) => equalTypes(tyL, tyR)
      case _ => false
    }

  /* Returns true if two lists of types are same. */
  private def equalListTypes(left: List[Type], right: List[Type])(implicit env: GlobalEnvironment): Boolean =
    left.length == right.length &&
    (left, right).zipped.forall((l,r) => equalTypes(l,r))

  /* Returns true if two lists have the same entries, in any order: each entry of
   * the one is the same as an entry of the other, each used once.
   */
  private def equalInAnyOrder[T](left: List[T], right: List[T])(same: (T, T) => Boolean): Boolean =
    left match {
      case Nil => right.isEmpty
      case l :: ls => right.indexWhere(same(l, _)) match {
        case -1 => false
        case i => equalInAnyOrder(ls, right.patch(i, Nil, 1))(same)
      }
    }

  /* Returns true if two extends, excludes or comprises clauses list the same
   * types, or two static parameters or where-clause variables have the same
   * bounds.  From the spec (source-code.tex, "Export Statements"): "The order of
   * ... the types in the extends, excludes and comprises clauses may differ."
   */
  private def equalClauseTypes(left: List[Type], right: List[Type])(implicit env: GlobalEnvironment): Boolean =
    equalInAnyOrder(left, right)((l, r) => equalTypes(l, r))

  /* Returns true if two optional lists of types are same. */
  private def equalOptListTypes(left: Option[List[Type]],
                                right: Option[List[Type]])(implicit env: GlobalEnvironment): Boolean =
    (left, right) match {
      case (None, None) => true
      case (Some(tyL), Some(tyR)) => equalListTypes(tyL, tyR)
      case _ => false
    }

  /* Returns true if two lists of keyword types are same. */
  private def equalListKeywordTypes(left: List[KeywordType],
                                    right: List[KeywordType])(implicit env: GlobalEnvironment): Boolean =
    left.length == right.length &&
    (left, right).zipped.forall((l,r) => equalKeywordTypes(l,r))

  /* Returns true if two keyword types are same. */
  private def equalKeywordTypes(left: KeywordType, right: KeywordType)(implicit env: GlobalEnvironment): Boolean =
    (left, right) match {
      case (SKeywordType(_, nameL, typeL), SKeywordType(_, nameR, typeR)) =>
        equalIds(nameL, nameR) && equalTypes(typeL, typeR)
    }

  /* Returns true if two effects are same. */
  private def equalEffects(left: Effect, right: Effect)(implicit env: GlobalEnvironment): Boolean =
    (left, right) match {
      case (SEffect(_, throwsL, ioL), SEffect(_, throwsR, ioR)) =>
        equalOptListTypes(throwsL, throwsR) &&
        ioL == ioR
    }

  /* Returns true if two IdOrOps denote the same type. */
  private def equalIdOrOps(left: IdOrOp, right: IdOrOp)(implicit env: GlobalEnvironment): Boolean =
    (left, right) match {
      case (idl@SId(_,_,_), idr@SId(_,_,_)) => equalIds(idl, idr)
      case (SOp(_, apiL, textL, fixityL, enclosingL),
            SOp(_, apiR, textR, fixityR, enclosingR)) =>
        equalOptAPINames(apiL, apiR) && textL == textR &&
        fixityL == fixityR && enclosingL == enclosingR
      case _ => false
    }

  /* Returns true if two Ids denote the same type: one name in one API, or in
   * two that hold one declaration of it (oneDeclaration).
   */
  def equalIds(left: Id, right: Id)(implicit env: GlobalEnvironment): Boolean =
    (left, right) match {
      case (SId(_, apiL, textL), SId(_, apiR, textR)) =>
        textL == textR && (equalOptAPINames(apiL, apiR) || oneDeclaration(left, right))
    }

  /* Returns true if the APIs of two names of one text both hold the one
   * declaration of it, as an API that comprises others holds theirs
   * (ApiLinker).  A component that exports both names its own type by one of
   * the two (TopLevelEnv.apiQualifyIfComponentExports).  A declaration is known
   * by its place.
   */
  private def oneDeclaration(left: Id, right: Id)(implicit env: GlobalEnvironment): Boolean = {
    def holder(name: Id) = toOption(name.getApiName).filter(env.definesApi(_)).map(env.api(_))
    def place(t: TypeConsIndex) = NodeUtil.getSpan(t.ast.asInstanceOf[ASTNode])
    (holder(left), holder(right)) match {
      case (Some(l), Some(r)) if ! (l.comprises.isEmpty && r.comprises.isEmpty) =>
        val name = SId(left.getInfo, None, left.getText)
        (l.typeConses.get(name), r.typeConses.get(name)) match {
          case (null, _) | (_, null) => false
          case (dl, dr) => place(dl) == place(dr)
        }
      case _ => false
    }
  }

  /* Returns true if two optional method infos are the same. */
  private def equalOptMethodInfos(left: Option[MethodInfo],
                                  right: Option[MethodInfo])(implicit env: GlobalEnvironment): Boolean =
    (left, right) match {
      case (None, None) => true
      case (Some(SMethodInfo(typL, posL)), Some(SMethodInfo(typR, posR))) =>
        equalTypes(typL, typR) && (posL == posR)
      case _ => false
    }

  /* Returns true if two optional APINames are same. */
  private def equalOptAPINames(left: Option[APIName],
                               right: Option[APIName])(implicit env: GlobalEnvironment): Boolean =
    (left, right) match {
      case (None, None) => true
      case (Some(SAPIName(_, idsL, _)), Some(SAPIName(_, idsR, _))) =>
        idsL.length == idsR.length && (idsL, idsR).zipped.forall((l,r) => equalIds(l,r))
      case _ => false
    }

  /* Returns true if f is the name of a function declared in fns, and not the
   * unambiguous name made from a declaration's span, under which the index
   * also files each function (IndexBuilder.buildFunction).
   */
  private def isDeclarationName(fns: Relation[IdOrOpOrAnonymousName, JavaFunction],
                                f: IdOrOpOrAnonymousName): Boolean =
    toSet(fns.matchFirst(f)).exists {
      case SDeclaredFunction(fd) => NodeUtil.getName(fd).equals(f)
      case _ => false
    }

  /* The declared functions of fns that no other function of fns covers, which
   * is the answer of OverloadingChecker.coverOverloading: its cover test is
   * made here only for the declared functions, the only ones that the answer
   * keeps, and not for the functional methods filed under the same name.
   */
  private def uncoveredDeclarations(checker: OverloadingChecker,
                                    fns: Set[JavaFunction]): Set[FnDecl] =
    declaredFunctions(uncoveredIn(checker.globalOracle, checker.typeAnalyzer, fns))

  private def declaredFunctions(fns: Set[JavaFunction]): Set[FnDecl] =
    fns.collect { case SDeclaredFunction(fd) => fd }

  /* The declared functions of fns, the component's of one name, that can satisfy a
   * declaration of exported, the exported APIs' of that name: all but those that a
   * function covers which no exported API declares, since from the spec
   * (source-code.tex, "Export Statements"), "Given a set of overloaded declarations,
   * it is not permitted to export some of them and not others."
   */
  private def satisfyingFunctions(checker: OverloadingChecker, fns: Set[JavaFunction],
                                  exported: List[FnDecl])(implicit env: GlobalEnvironment): Set[FnDecl] = {
    val unexported = fns.filter {
      case SDeclaredFunction(fd) => ! exported.exists(g => equalFnHeaders(g.getHeader, fd.getHeader, false))
      case _ => true
    }
    fns.collect {
      case f@SDeclaredFunction(fd)
        if ! unexported.exists(g => f != g && coveredBy(checker.globalOracle, checker.typeAnalyzer, f, g)) => fd
    }
  }

  /* The cover: g, another function of f's name, covers f where g's parameter
   * type is strictly wider than f's and g's return type lies below f's, as
   * the specification asks of each satisfying declaration's return type
   * (section "Export Statements"), besides the Return Type Rule's f's below
   * g's (OverloadingOracle.satisfiesReturnTypeRule, which asks nothing of a
   * pair whose first is not the more specific).  The export check and the code generator's call of an api
   * declaration both read it, so that the two cannot drift.
   */
  private def coveredBy(oracle: OverloadingOracle, ta: TypeAnalyzer,
                        f: JavaFunction, g: JavaFunction): Boolean =
    oracle.lteq(f, g) && !oracle.lteq(g, f) && oracle.satisfiesReturnTypeRule(f, g) &&
      returnBelow(ta, g, f)

  /* g's declared return type is a subtype of f's.  Where either has static
   * parameters, whose return types name them, g's return type is read at the
   * instance of g that f's parameter types give it, with f's own static
   * parameters in scope: so f[\T\](x: T): Object does not cover
   * f(x: ZZ32): ZZ32, and f[\T\](x: T): T does.  Where no such instance is
   * found, or it leaves a static parameter of g open in g's return type, the
   * cover keeps the Return Type Rule's clause alone.
   */
  private def returnBelow(ta: TypeAnalyzer, g: JavaFunction, f: JavaFunction): Boolean =
    if (!g.staticParameters.isEmpty || !f.staticParameters.isEmpty) returnBelowAtInstance(ta, g, f)
    else (toOption(g.getReturnType), toOption(f.getReturnType)) match {
      case (Some(rg), Some(rf)) => ta.lteq(rg, rf)
      case _ => true
    }

  private def returnBelowAtInstance(ta: TypeAnalyzer, g: JavaFunction, f: JavaFunction): Boolean =
    (STypesUtil.makeArrowFromFunctional(f, true), STypesUtil.makeArrowFromFunctional(g, true)) match {
      case (Some(fa0), Some(ga0)) =>
        def renamed(a: ArrowType) =
          SNodeUtil.alphaRenameTypeSchema(a, ta.extend(STypesUtil.getStaticParams(a), None).env).asInstanceOf[ArrowType]
        val (fa, ga) = (renamed(fa0), renamed(ga0))
        val sa = new TypeSchemaAnalyzer()(ta)
        sa.subEDsolution(sa.makeDomainWithSelfFromArrow(fa), sa.makeDomainWithSelfFromArrow(ga)) match {
          case Some((_, args)) if args.size == STypesUtil.getStaticParams(ga).size =>
            val rg = new StaticTypeReplacer(toJavaList(STypesUtil.getStaticParams(ga)), toJavaList(args)).
              replaceIn(ga.getRange)
            STypesUtil.hasInferenceVars(rg) ||
              ta.extend(STypesUtil.getStaticParams(fa), None).lteq(rg, fa.getRange)
          case _ => true
        }
      case _ => true
    }

  /* The declared functions of fns that no other function of fns covers. */
  private def uncoveredIn(oracle: OverloadingOracle, ta: TypeAnalyzer,
                          fns: Set[JavaFunction]): Set[JavaFunction] =
    fns.filter {
      case f@SDeclaredFunction(_) => !fns.exists(g => f != g && coveredBy(oracle, ta, f, g))
      case _ => false
    }

  /* Called by the code generator (CodeGen and OverloadSet): where the cover
   * drops the declared function d of fns, the functions of one name of an
   * api, the uncovered declared function of fns that covers d, whose header
   * the export check asks of every component that exports the api; of
   * several, the most specific, and the first by place among equals.  Null
   * where no function of fns covers d, or no uncovered declared one does.
   */
  def uncoveredAbove(ta: TypeAnalyzer, fns: JavaSet[JavaFunction],
                     d: JavaFunction): JavaFunction = {
    val oracle = new OverloadingOracle()(ta)
    val all = toSet(fns)
    if (!all.exists(g => d != g && coveredBy(oracle, ta, d, g))) return null
    val above = uncoveredIn(oracle, ta, all).filter(w => coveredBy(oracle, ta, d, w)).toList
    val least = above.filter(w => !above.exists(v => v != w && oracle.lteq(v, w) && !oracle.lteq(w, v)))
    least.sortWith(STypesUtil.declaredBefore).headOption.getOrElse(null)
  }

  /* Returns true if two names of declarations are same. */
  private def equalNames(left: IdOrOpOrAnonymousName,
                         right: IdOrOpOrAnonymousName)(implicit env: GlobalEnvironment): Boolean =
    (left, right) match {
      case (l: IdOrOp, r: IdOrOp) => equalIdOrOps(l, r)
      case _ => false
    }

  /* Returns true if two FnHeaders are same.  The constraints of a where clause
   * can stand in another order, but for an abstract method of an API, which
   * asks for the same header: from the spec (source-code.tex, "Export
   * Statements"), any other function or method is satisfied by its parameter
   * types, which the constraints limit alike in any order, and in which the
   * type aliases that the clause declares are expanded.
   */
  private def equalFnHeaders(left: FnHeader, right: FnHeader,
                             ignoreAbstract: Boolean)(implicit env: GlobalEnvironment): Boolean = (left, right) match {
      case (SFnHeader(sparamsL, modsL, nameL, whereL, throwsL, contractL,
                      paramsL, retTyL),
            SFnHeader(sparamsR, modsR, nameR, whereR, throwsR, contractR,
                      paramsR, retTyR)) =>
        (equalNames(nameL, nameR) &&
          equalListStaticParams(sparamsL, sparamsR) &&
          ( if (ignoreAbstract)
              modsL.remove(Modifiers.Abstract).equals(modsR.remove(Modifiers.Abstract))
            else modsL.equals(modsR) ) &&
        ( if (modsL.isAbstract) equalOptWhereClauses(whereL, whereR, true)
          else equalOptWhereClauses(withoutAliases(whereL), withoutAliases(whereR), false) ) &&
        equalOptListTypes(throwsL, throwsR) &&
        equalListParams(paramsL, paramsR) && equalOptTypes(retTyL, retTyR))
  }

  /* Returns true if two lists of static parameters are same. */
  private def equalListStaticParams(left: List[StaticParam],
                                    right: List[StaticParam])(implicit env: GlobalEnvironment): Boolean =
    left.length == right.length &&
    (left, right).zipped.forall((l,r) => equalStaticParams(l,r))

  /* Returns true if two static parameters are same. */
  private def equalStaticParams(left: StaticParam, right: StaticParam)(implicit env: GlobalEnvironment): Boolean =
    (left, right) match {
      case (SStaticParam(_, varianceL, nameL, extendsL, dominatesL, dimL, absorbsL, kindL, _),
            SStaticParam(_, varianceR, nameR, extendsR, dominatesR, dimR, absorbsR, kindR, _)) =>
        equalIdOrOps(nameL, nameR) && varianceL == varianceR && equalClauseTypes(extendsL, extendsR) &&
        equalClauseTypes(dominatesL, dominatesR) &&
        equalOptTypes(dimL, dimR) && 
        absorbsL == absorbsR && kindL == kindR
    }

  /* Returns true if two lists of static arguments are same. */
  private def equalListStaticArgs(left: List[StaticArg],
                                  right: List[StaticArg])(implicit env: GlobalEnvironment): Boolean =
    left.length == right.length &&
    (left, right).zipped.forall((l,r) => equalStaticArgs(l,r))

  /* Returns true if two static arguments are same. */
  private def equalStaticArgs(left: StaticArg, right: StaticArg)(implicit env: GlobalEnvironment): Boolean =
    (left, right) match {
      case (STypeArg(_, liftedL, typeL), STypeArg(_, liftedR, typeR)) =>
        equalTypes(typeL, typeR) && liftedL == liftedR
      case (SIntArg(_, liftedL, intL), SIntArg(_, liftedR, intR)) =>
        equalIntExprs(intL,intR) && liftedL == liftedR
      case (SBoolArg(_, liftedL, boolL), SBoolArg(_, liftedR, boolR)) =>
        equalBoolExprs(boolL, boolR) && liftedL == liftedR
      case (SOpArg(_, liftedL, opL), SOpArg(_, liftedR, opR)) =>
        equalIdOrOps(opL, opR) && liftedL == liftedR
      // dimension and unit arguments are not built (ledger R-26)
      case _ => false
    }

  /* Returns true if two BoolExprs are same: two values, two names, or two
   * operations on the same.
   */
  private def equalBoolExprs(left: BoolExpr, right: BoolExpr)(implicit env: GlobalEnvironment): Boolean =
    (left, right) match {
      case (SBoolBase(_, _, valL), SBoolBase(_, _, valR)) => valL == valR
      case (SBoolRef(_, _, nameL, _), SBoolRef(_, _, nameR, _)) => equalIds(nameL, nameR)
      case (SBoolUnaryOp(_, _, valL, opL), SBoolUnaryOp(_, _, valR, opR)) =>
        equalBoolExprs(valL, valR) && equalIdOrOps(opL, opR)
      case (SBoolBinaryOp(_, _, leftL, rightL, opL), SBoolBinaryOp(_, _, leftR, rightR, opR)) =>
        equalBoolExprs(leftL, leftR) && equalBoolExprs(rightL, rightR) && equalIdOrOps(opL, opR)
      case _ => false
    }

  /* Returns true if two IntExprs are same. */
  private def equalIntExprs(left: IntExpr, right: IntExpr): Boolean = Formula.nEq(left, right)

  /* Returns true if two parameters are same.
   * The var modifier is not compared, as fieldFor does not compare it on a
   * field: an object's value parameter is one of its fields, and an API
   * cannot write var on it, since the modifiers of a field in an API are
   * ApiFldMods (objects.tex, "Field Declarations"). A function's parameter
   * has no modifiers.
   */
  private def equalParams(left: Param, right: Param)(implicit env: GlobalEnvironment): Boolean =
    (left, right) match {
      case (SParam(_, nameL, modsL, typeL, initL, varargsL),
            SParam(_, nameR, modsR, typeR, initR, varargsR)) =>
        modsL.remove(Modifiers.Var).equals(modsR.remove(Modifiers.Var)) &&
        ((typeL, typeR) match {
           case (Some(tl@SType(_)), Some(tr@SType(_))) => equalTypes(tl, tr)
           // a varargs parameter has its type in its varargs slot
           case (None, None) => varargsL.isDefined
           case _ => false
         }) &&
        equalOptTypes(varargsL, varargsR)
    }

  /* Returns true if two lists of parameters are same. */
  private def equalListParams(left: List[Param], right: List[Param])(implicit env: GlobalEnvironment): Boolean =
    left.length == right.length &&
    (left, right).zipped.forall((l,r) => equalParams(l,r))

  /* Returns true if two optional lists of an object's value parameters are
   * same.  They name the object's fields, so their names count too, in their
   * order; a function's parameter names do not (equalListParams).
   */
  private def equalOptListParams(left: Option[List[Param]],
                                 right: Option[List[Param]])(implicit env: GlobalEnvironment): Boolean =
    (left, right) match {
      case (None, None) => true
      case (Some(paramL), Some(paramR)) =>
        equalListParams(paramL, paramR) &&
        (paramL, paramR).zipped.forall((l, r) => equalNames(l.getName, r.getName))
      case _ => false
    }

  /* Returns true if two TraitTypeHeaders are same. */
  private def equalTraitTypeHeaders(inAPI:  TraitTypeHeader,
                                    inComp: TraitTypeHeader)(implicit env: GlobalEnvironment): (Boolean, String) =
    (inAPI, inComp) match {
      case (STraitTypeHeader(sparamsL, modsL, _, whereL, throwsL, contractL,
                             extendsL, paramsL, declsL),
            STraitTypeHeader(sparamsR, modsR, _, whereR, throwsR, contractR,
                             extendsR, paramsR, declsR)) =>
        var cause = ""
        if ( ! equalListStaticParams(sparamsL, sparamsR) )
          cause = addMessage(cause, "different static parameters")
        if ( ! modsL.equals(modsR) )
          cause = addMessage(cause, "different modifiers")
        if ( ! equalOptListTypes(throwsL, throwsR) )
          cause = addMessage(cause, "different throws clauses")
        if ( ! equalOptWhereClauses(whereL, whereR, true) )
          cause = addMessage(cause, "different where clauses")
        if ( ! equalListTraitTypeWheres(extendsL, extendsR) )
          cause = addMessage(cause, "different extends clauses")
        if ( ! equalOptListParams(paramsL, paramsR) )
          cause = addMessage(cause, "different parameters")
        val equalDecls = equalListMembers(declsL, declsR, cause)
        if ( ! equalDecls._1 )
          cause = addMessage(cause, equalDecls._2)
        val abstractOK = allAbstractsMadePublic(declsL, declsR, cause)
        if ( ! abstractOK._1 )
          cause = addMessage(cause, abstractOK._2)  
        (cause.equals(""), cause)
    }

  /* A where clause without the type aliases that it declares; none where nothing else is in it. */
  private def withoutAliases(where: Option[WhereClause]): Option[WhereClause] = where match {
    case Some(SWhereClause(info, bindings, constraints)) =>
      constraints.filterNot(_.isInstanceOf[WhereTypeAlias]) match {
        case Nil if bindings.isEmpty => None
        case kept => Some(SWhereClause(info, bindings, kept))
      }
    case None => None
  }

  /* Returns true if two optional where clauses are same: their bindings, in order,
   * and their constraints, in order where ordered says so, each compared as the rest
   * of a header is, and a type alias of the clause as every type alias is, by its
   * scanned text.
   */
  private def equalOptWhereClauses(left: Option[WhereClause],
                                   right: Option[WhereClause],
                                   ordered: Boolean)(implicit env: GlobalEnvironment): Boolean =
    (left, right) match {
      case (None, None) => true
      case (Some(SWhereClause(_, bindingsL, constraintsL)),
            Some(SWhereClause(_, bindingsR, constraintsR))) =>
        bindingsL.length == bindingsR.length &&
        (bindingsL, bindingsR).zipped.forall((l, r) => equalWhereBindings(l, r)) &&
        constraintsL.length == constraintsR.length &&
        ( if (ordered)
            (constraintsL, constraintsR).zipped.forall((l, r) => equalWhereConstraints(l, r))
          else constraintsL.forall(l => constraintsR.exists(r => equalWhereConstraints(l, r))) &&
               constraintsR.forall(r => constraintsL.exists(l => equalWhereConstraints(l, r))) )
      case _ => false
    }

  /* Returns true if two where-clause variables are same: their names, their
   * bounds and their kinds.
   */
  private def equalWhereBindings(left: WhereBinding, right: WhereBinding)(implicit env: GlobalEnvironment): Boolean =
    (left, right) match {
      case (SWhereBinding(_, nameL, supersL, kindL), SWhereBinding(_, nameR, supersR, kindR)) =>
        equalIds(nameL, nameR) && equalClauseTypes(supersL, supersR) &&
        kindL.getClass == kindR.getClass
    }

  /* Returns true if two constraints of a where clause are same. */
  private def equalWhereConstraints(left: WhereConstraint, right: WhereConstraint)(implicit env: GlobalEnvironment): Boolean =
    (left, right) match {
      case (SWhereExtends(_, nameL, supersL), SWhereExtends(_, nameR, supersR)) =>
        equalIds(nameL, nameR) && equalClauseTypes(supersL, supersR)
      case (SWhereTypeAlias(_, aliasL), SWhereTypeAlias(_, aliasR)) =>
        equalTypeAliases(aliasL, aliasR)
      case (SWhereCoerces(_, fromL, toL, coercesL, widensL), SWhereCoerces(_, fromR, toR, coercesR, widensR)) =>
        equalTypes(fromL, fromR) && equalTypes(toL, toR) && coercesL == coercesR && widensL == widensR
      case (SWhereEquals(_, leftL, rightL), SWhereEquals(_, leftR, rightR)) =>
        equalIds(leftL, leftR) && equalIds(rightL, rightR)
      case (SUnitConstraint(_, nameL), SUnitConstraint(_, nameR)) =>
        equalIds(nameL, nameR)
      case (SIntConstraint(_, leftL, rightL, opL), SIntConstraint(_, leftR, rightR, opR)) =>
        equalIntExprs(leftL, leftR) && equalIntExprs(rightL, rightR) && equalIdOrOps(opL, opR)
      case (SBoolConstraintExpr(_, boolL), SBoolConstraintExpr(_, boolR)) =>
        equalBoolExprs(boolL, boolR)
      case _ => false
    }

   /* Returns true if two extends clauses have the same entries, in any order. */
  private def equalListTraitTypeWheres(inAPI:  List[TraitTypeWhere],
                                       inComp: List[TraitTypeWhere])(implicit env: GlobalEnvironment): Boolean =
    equalInAnyOrder(inAPI, inComp)((l, r) => equalTraitTypeWheres(l, r))

  /* Returns true if two TraitTypeWheres are same. */
  private def equalTraitTypeWheres(inAPI:  TraitTypeWhere,
                                   inComp: TraitTypeWhere)(implicit env: GlobalEnvironment): Boolean =
    (inAPI, inComp) match {
      case (STraitTypeWhere(_, typeL, whereL),
            STraitTypeWhere(_, typeR, whereR)) =>
        equalTypes(typeL, typeR) && equalOptWhereClauses(whereL, whereR, true)
    }

  /* Returns true if two comprises clauses are "same" in the presence of "..." */
  private def equalComprises(declInAPI:  TraitObjectDecl,
                             declInComp: TraitObjectDecl)(implicit env: GlobalEnvironment): Boolean = {
    val comprisesInAPI  = toOptList(NodeUtil.getComprisesClause(declInAPI))
    val comprisesInComp = toOptList(NodeUtil.getComprisesClause(declInComp))
    if ( NodeUtil.isComprisesEllipses(declInAPI) )
      (comprisesInAPI, comprisesInComp) match {
        case (Some(tysInAPI), Some(tysInComp)) =>
          tysInAPI.forall(t => tysInComp.exists(equalTypes(t, _)))
        case (Some(tysInAPI), None) => false
        case _ => true
      }
    else (comprisesInAPI, comprisesInComp) match {
      case (None, None) => true
      case (Some(tysInAPI), Some(tysInComp)) => equalClauseTypes(tysInAPI, tysInComp)
      case _ => false
    }
  }

  /* Returns true if declInAPI has simply {...} as a comprises clause. */
  private def isEmptyComprisesEllipses(declInAPI: TraitObjectDecl): Boolean =
    NodeUtil.isComprisesEllipses(declInAPI) &&
    toOptList(NodeUtil.getComprisesClause(declInAPI)).map(_.isEmpty).getOrElse(true)

  /*
   * Returns true if abstract members of a component are declared in the corresponding api  
   * (a private member is not among them: no private declaration takes part in satisfying an api)
   */
    
  private def allAbstractsMadePublic(inAPI: List[Decl], inComp: List[Decl], original: String)(implicit env: GlobalEnvironment): (Boolean, String) = {
    var cause = original
    (inComp.forall( 
    	d => d match {
    	  case SFnDecl(_,h,_,_,_) => if (h.getMods().isAbstract() && !h.getMods().isPrivate()) {
    	    val b = inAPI.exists(r => equalMember(r,d) || standsForField(r,d))
    	    if (b) true else { cause = addMessage(cause, "Asbtract method " + h.getName() + " @ " + NodeUtil.getSpan(d) + " is not declared in the API") ; false }
    	  }  else true
    	  case _ => true
    	}
        
    ),cause)
  }                  	
                                 
    
    
  /* Returns true if a member of a trait or object is declared abstract:
   * a method, or a field all of whose names are.
   */
  private def isAbstractMember(d: Decl): Boolean = d match {
    case SFnDecl(_, h, _, _, _) => h.getMods.isAbstract
    case SVarDecl(_, lhs, _) => lhs.nonEmpty && lhs.forall(lv => lv.getMods.isAbstract)
    case _ => false
  }

  /* Returns true if members in traits and objects in an API have
   * corresponding members in the component.
   * From the spec (apis.tex, "Component and API Identity"):
   * "A matching definition of a declaration d is a definition d' with
   *  the same name as d that includes definitions for all declarations
   *  other than the methods or fields declared abstract in d."
   * and (source-code.tex, "Export Statements"), a satisfying trait or object
   * declaration declares each method that the exported declaration declares
   * abstract, at its header, with a body or without one.
   * So every member of the API's trait or object is declared in the
   * component's; one declared abstract in the API needs no body there, and
   * is matched by a member of the same header with a body or without one.
   */
  private def equalListMembers(inAPI: List[Decl], inComp: List[Decl],
                               original: String)(implicit env: GlobalEnvironment): (Boolean, String) = {
    // One field declaration of several names declares as many members.
    def members(ds: List[Decl]) = ds.map { case SVarDecl(_, lhs, _) => lhs.length ; case _ => 1 }.sum
    if ( members(inAPI) > members(inComp) )
      (false, "missing members of the trait/object in the component")
    else {
      var cause = original
      def handleOne(l: Decl) = {
        val eq = inComp.exists(r => equalMember(l, r) ||
                                    (isAbstractMember(l) && equalAbstractMember(l, r))) ||
                 satisfiedField(l, inComp)
        if ( ! eq )
          l match {
            case SVarDecl(_,lhs,_) =>
              cause = addMessage(cause,
                                 "different field " +
                                 lhs.map(lv => lv.getName.getText).mkString(", ") +
                                 " @ " + NodeUtil.getSpan(l))
            case SFnDecl(_,h,_,_,_) =>
              val eq2 = inComp.exists(r => equalMember(l, r))
              cause = addMessage(cause,
                                 "different method " + h.getName +
                                 " @ " + NodeUtil.getSpan(l))
          }
        eq
      }
      (inAPI.forall(handleOne), cause)
    }
  }

  /* Returns true if a member declared abstract in the API has the header of a
   * member of the component, the abstract modifier aside.  An abstract getter
   * is also declared by a field of its name and type that is neither hidden
   * nor private, where the getter has no where clause, which no field states:
   * from the spec (traits.tex, "Abstract Field Declarations"),
   * "Traits may also include abstract field declarations that are implicit
   *  declarations of abstract getter methods."
   */
  private def equalAbstractMember(inAPI: Decl, inComp: Decl)(implicit env: GlobalEnvironment): Boolean =
    (inAPI, inComp) match {
      case (SFnDecl(_,headerL,_,_,_), SFnDecl(_,headerR,_,_,_)) =>
        equalFnHeaders(headerL, headerR, true)
      case (SFnDecl(_, SFnHeader(sparamsL, modsL, nameL, None, throwsL, _,
                                 paramsL, Some(retTyL@SType(_))), _, _, _),
            SVarDecl(_, List(SLValue(_, nameR, modsR, Some(tyR@SType(_)), _)), _)) =>
        modsL.remove(Modifiers.Abstract).equals(Modifiers.Getter) &&
        sparamsL.isEmpty && paramsL.isEmpty && throwsL.forall(_.isEmpty) &&
        ! modsR.isHidden && ! modsR.isPrivate &&
        equalNames(nameL, nameR) && equalTypes(retTyL, tyR)
      case _ => false
    }

  /* Returns true if the component's members satisfy a field of the API: each of
   * its names has the getter and the setter there that the API's field declares
   * (NodeUtil.declaresGetter, declaresSetter), an explicit one or a field's own.
   * From the spec (source-code.tex, "Export Statements"), "A field declaration is
   * satisfied by a (possibly implicit) getter and/or setter declaration, depending
   * on whether the field is declared to be hidden and/or settable by the exported
   * declaration."  A hidden field of an object, which declares neither, is
   * satisfied by a field.
   */
  private def satisfiedField(inAPI: Decl, inComp: List[Decl])(implicit env: GlobalEnvironment): Boolean =
    inAPI match {
      case SVarDecl(_, lhs, _) =>
        lhs.nonEmpty && lhs.forall(lv => (NodeUtil.declaresGetter(lv), NodeUtil.declaresSetter(lv)) match {
          case (false, false) => inComp.exists(fieldFor(lv, _).isDefined)
          case (getter, setter) => (! getter || inComp.exists(isGetterFor(lv, _))) &&
                                   (! setter || inComp.exists(isSetterFor(lv, _)))
        })
      case _ => false
    }

  /* Returns true if a member of the component is a getter or a setter that
   * stands for a field of the API.
   */
  private def standsForField(inAPI: Decl, inComp: Decl)(implicit env: GlobalEnvironment): Boolean =
    inAPI match {
      case SVarDecl(_, lhs, _) =>
        lhs.exists(lv => (NodeUtil.declaresGetter(lv) && isGetterFor(lv, inComp)) ||
                         (NodeUtil.declaresSetter(lv) && isSetterFor(lv, inComp)))
      case _ => false
    }

  /* The field of the component's member, if any, that can stand for the API's:
   * it has its name and its type, is not private, and declares no getter, and by
   * the modifier settable no setter, that the API's field does not.  A setter by
   * var or := alone need not be in the API: from the spec (traits.tex, "Abstract
   * Field Declarations"), "for an API, the var modifier without settable only
   * affects implementations".
   */
  private def fieldFor(lv: LValue, inComp: Decl)(implicit env: GlobalEnvironment): Option[LValue] = {
    def standsFor(r: LValue) =
      equalIds(lv.getName, r.getName) && ! r.getMods.isPrivate &&
      (NodeUtil.declaresGetter(lv) || ! NodeUtil.declaresGetter(r)) &&
      (NodeUtil.declaresSetter(lv) || ! r.getMods.isSettable) &&
      ((toOption(lv.getIdType), toOption(r.getIdType)) match {
        case (Some(tl@SType(_)), Some(tr@SType(_))) => equalTypes(tl, tr)
        case _ => false
      })
    inComp match {
      case SVarDecl(_, lhs, _) => lhs.find(standsFor)
      case _ => None
    }
  }

  /* Returns true if a member is a getter of the field's name and type, with
   * no static or value parameters and no where clause, or a field that
   * declares one.
   */
  private def isGetterFor(lv: LValue, inComp: Decl)(implicit env: GlobalEnvironment): Boolean =
    (lv, inComp) match {
      case (SLValue(_, nameL, _, Some(tyL@SType(_)), _),
            SFnDecl(_, SFnHeader(sparamsR, modsR, nameR, None, throwsR, _,
                                 paramsR, Some(retTyR@SType(_))), _, _, _)) =>
        modsR.remove(Modifiers.Abstract).equals(Modifiers.Getter) &&
        sparamsR.isEmpty && paramsR.isEmpty && throwsR.forall(_.isEmpty) &&
        equalNames(nameL, nameR) && equalTypes(tyL, retTyR)
      case _ => fieldFor(lv, inComp).exists(NodeUtil.declaresGetter(_))
    }

  /* Returns true if a member is a setter of the field's name, with no static
   * parameters, no where clause and one value parameter of the field's type, or
   * a field that declares one.
   */
  private def isSetterFor(lv: LValue, inComp: Decl)(implicit env: GlobalEnvironment): Boolean =
    (lv, inComp) match {
      case (SLValue(_, nameL, _, Some(tyL@SType(_)), _),
            SFnDecl(_, SFnHeader(sparamsR, modsR, nameR, None, throwsR, _,
                                 List(SParam(_, _, _, Some(tyR@SType(_)), None, None)),
                                 retTyR), _, _, _)) =>
        modsR.remove(Modifiers.Abstract).equals(Modifiers.Setter) &&
        sparamsR.isEmpty && throwsR.forall(_.isEmpty) &&
        (retTyR match {
           case None => true
           case Some(STupleType(_, Nil, None, Nil)) => true
           case _ => false
         }) &&
        equalNames(nameL, nameR) && equalTypes(tyL, tyR)
      case _ => fieldFor(lv, inComp).exists(NodeUtil.declaresSetter(_))
    }

  /* Returns true if two methods in traits and objects are same. */
  private def equalMember(inAPI: Decl, inComp: Decl)(implicit env: GlobalEnvironment): Boolean =
    (inAPI, inComp) match {
      case (SFnDecl(_,headerL,_,_,_), SFnDecl(_,headerR,_,e,_)) =>
/*        if (e.isEmpty) { 
        	val mods = headerR.getMods().combine(Modifiers.Abstract) 
        	headerR match {
        	  case SFnHeader(a,_,c,d,e,f,g,h) => equalFnHeaders(headerL, SFnHeader(a,mods,c,d,e,f,g,h), false) 
        	}         	
        }
        else */ equalFnHeaders(headerL, headerR, false)
      case _ => false
    }

  private def toOptList[T](ol: JavaOption[JavaList[T]]): Option[List[T]] =
    if (ol.isNone) None else Some(toListFromImmutable(ol.unwrap))

    /* Returns the set of overloaded function declarations
     * covering the given set of the overloaded declarations.
     * Invariant: set.size > 1
     */

}
