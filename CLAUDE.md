# Fortress revival

Fortress was an experimental programming language from Sun Labs (2003–2012).
This repository revives it: the goal is to finish the original team's design,
judged by its specification (`Specification/`) and its type research
(`Papers/`), and measured by one program, microGPT, compiled to bytecode and
running fast. The project is agentic coding research done fully in public.
Everything is public, and all session transcripts are backed up on public git.

## Where your training applies, and where it does not

- Known languages: the interpreter, the code generator and the run time are
  Java (`ProjectFortress/src/com/sun/fortress/`); the static type checker is
  Scala (`.../scala_src/`); the parser grammars are Rats! (`.../parser/*.rats`);
  the syntax tree is generated from `ProjectFortress/astgen/Fortress.ast`; the
  build is Ant; the specification and the papers are LaTeX.
- Fortress itself: the library (`Library/`, `ProjectFortress/LibraryBuiltin/`),
  the tests (`ProjectFortress/tests/`, `compiler_tests/` and the other test
  folders) and every `.fss` and `.fsi` file. Fortress is not in your training
  in any depth. It looks like Scala in places, and its library's algebraic
  traits recall Haskell's numeric classes, but its rules differ (multiple
  dispatch, juxtaposition as an operator, loops parallel by default), so
  assuming it behaves like a language you know can lead you astray.

## How to work here

- Before any build, test run, edit, measurement, commit or agent launch, load
  the `fortress-repo` skill, which also covers long commands and waits; for
  the cloud container's machine, disk, stops and restarts, and a lost
  container, the `cloud-container` skill.
- The coordinating session loads the `fortress-repo` skill, then the
  `coordinator` skill, at session start and after every compaction, and boots
  and works by the `coordinator` skill, which also covers running agents and
  resuming runs.
