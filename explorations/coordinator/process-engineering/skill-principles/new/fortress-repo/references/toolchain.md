# Toolchain and generated sources

The build needs JDK 25: every javac task compiles at level 25 (`javaSourceVersion` in `build.xml`). The container's profile sets `JAVA_HOME` to JDK 21, under which the build stops: `invalid target release: 25`. The setup lines in `build-and-caches.md` set JDK 25, and say how to install it.

Scala 2.13.18 and ASM 9.10.1 are vendored in `ProjectFortress/third_party/`. scalac runs through `scala.tools.nsc.Main`, because Scala 2.13 has no ant tasks. All sources compile as UTF-8.

- In `compiler/asmbytecodeoptimizer/`, Fortress's own `Opcodes` hides `org.objectweb.asm.Opcodes`. Write ASM's constants there fully qualified.
- The modernization plan has a step for each change of a tool's version. TOOL is `JDK`, `Scala` or `ASM`: `$T 'doc:explorations/modernization-plan.md#The ladder@TOOL'`. Read it before you change a version: each step broke in places that nobody had predicted, and the next one meets the same places.

## Generated sources

These generated sources are committed, so they look like files that one may edit. The next build writes them anew, and an edit there is gone. Change what they are made from:

- `ProjectFortress/astgen/Fortress.ast` generates `nodes/`, `scala_src/nodes/FortressAst.scala`, and `Library/FortressAst.fss` and `.fsi`.
- The parser grammars generate the parsers.
- `parser_util/precedence_resolver/operators.txt` generates `Operators.java`. Juxtaposition and operator precedence are resolved there, outside the parser grammars.

The template parser, `parser/templateparser/`, is part of each parser made for a DSL grammar (`build-and-caches.md`). Its grammar copies each module of `parser/*.rats`, and adds `Gaps.rats`.

An edit of a rule in `parser/*.rats` does not reach its copy. So make the change there too, and fit it to the place, because the two differ here and there. Otherwise the templates in a program's own grammar go on speaking the old syntax, and the suites stay green: they check the copy on one program only (`tests-running.md`).

**A generated file that changed by itself is a finding.** After a build, `git status` shows one, though you have not touched what it is made from. `git checkout` would put it back. But the same input should give the same output, so something has changed that nobody meant. Look for the cause, or the next one has the same surprise. If you did edit the input, the new output belongs to your change and is committed with it.

- If scalac reports arity errors in `S*Pattern` nodes, the generated nodes are stale. Run `touch ProjectFortress/astgen/Fortress.ast && ant compileAll`.
