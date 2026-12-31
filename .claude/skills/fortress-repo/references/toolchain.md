# Toolchain and generated sources

## When the build stops

- `invalid target release: 25`: the JDK is the wrong one. The build needs JDK 25, since every javac task compiles at level 25 (`javaSourceVersion` in `build.xml`), and the container's profile sets `JAVA_HOME` to JDK 21. The setup lines in `build-and-caches.md` set JDK 25, and say how to install it.
- Arity errors in `S*Pattern` nodes, from scalac: the generated nodes are stale. Run `touch ProjectFortress/astgen/Fortress.ast && ant compileAll`. The build should have made them again by itself, so note what you had edited, and report it.

## The tools

Scala 2.13.18 and ASM 9.10.1 are vendored in `ProjectFortress/third_party/`. scalac runs through `scala.tools.nsc.Main`, because Scala 2.13 has no ant tasks. All sources compile as UTF-8.

- In `compiler/asmbytecodeoptimizer/`, Fortress's own `Opcodes` hides `org.objectweb.asm.Opcodes`. Write ASM's constants there fully qualified.
- The modernization plan has a step for each change of a tool's version. TOOL is `JDK`, `Scala` or `ASM`: `$T 'doc:explorations/modernization-plan.md#The ladder@TOOL'`. Read it before you change a version: some steps broke in places that nobody had predicted, and the plan says where, and how each was mended.

## Generated sources

These generated sources are committed, so they look like files that one may edit. The build makes them again only when their input is newer. So it keeps an edit of the output, and the suites are green with it, until the next change of the input wipes it out without a word. Change what they are made from:

- `ProjectFortress/astgen/Fortress.ast` generates `nodes/`, `scala_src/nodes/FortressAst.scala`, and `Library/FortressAst.fss` and `.fsi`.
- The parser grammars, `parser/*.rats`, generate the parsers: `parser/Fortress.java`, and `PreFortress.java`, `ImportCollector.java` and `TemplateParser.java` in folders below it.
- `parser_util/precedence_resolver/operators.txt` generates `Operators.java`. Juxtaposition and operator precedence are resolved there, outside the parser grammars.

The template parser, `parser/templateparser/`, is part of each parser made for a DSL grammar (`build-and-caches.md`). Its modules take over the modules of `parser/*.rats` by Rats!'s `modify`, and add `Gaps.rats` and some alternatives of their own. So an edit of a rule reaches the templates by itself, and the build makes both parsers again (F-424). But a module of `templateparser/` can build on a rule or a labelled alternative by its name, such as `<Fn1>` or `<As>`. If you rename or remove one, search that folder for it. The suites try the template parser on one program only (`tests-running.md`).

**A generated file that changed by itself is a finding.** After a build, `git status` shows one, though you have not touched what it is made from. `git checkout` would put it back. But the same input should give the same output, so something has changed that nobody meant. Look for the cause, or the next one has the same surprise. If you did edit the input, the new output belongs to your change and is committed with it.
