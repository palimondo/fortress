<!-- Whether a run that imports a grammar ever reused the Rats! parser that it generates, what the generation costs a walk run, how a cache of generated parsers would work on the model of the tree's caches, and whether the deletion that landed for gap-ledger row 702 (`e3623bfec`) stands in its way, written 2026-11-30 for the curator's question on that commit. -->
<!-- Read at `main` `0709a71d63`, whose build (`ProjectFortress/build/implementation.stamp`, 02:59) holds `e3623bfec`. Runs: five walk runs of `ProjectFortress/syntax_abstraction_tests/ForUse.fss` (in place, and from two copies under the gitignored `tmp/gpr/`) and one of `explorations/apl/mg/MicroGptAplQuick.fss`, each with a private caches folder under `tmp/gpr/` (`FORTRESS_CACHES`) and `java.io.tmpdir` there, with `-debug syntax 2 repository 1` (the APL run: `syntax 1`), and stderr stamped line by line with seconds since the start by a four-line Perl filter in `tmp/gpr/`. No tracked file was changed; no build, suite or gate was run. Machine: 4 CPUs, Intel Xeon @ 2.10 GHz (2100 MHz), OpenJDK 25, `FORTRESS_THREADS=1`, `-Xmx4g -Xss64m`; another batch's `ant compileAll` and javac were running in `/home/user/fortress-walk-load-coercion-spawn` throughout, load average 3.96 at the start and 4.7 to 7.4 during the runs, so every time below is under load, one run each, and gives shares, not walk's speed. -->

# The generated parser of a grammar run: never reused, about 3 to 11 s a generation, a content-keyed cache is small work, and the deletion does not stand in its way

Java paths are under `ProjectFortress/src/com/sun/fortress/`.

## 1. The generated parser was never reused, by the team's code or the revival's

- **Each generation makes a new folder and a new class name, and loads the class with a throwaway loader.** `RatsParserGenerator.generateParser` (`syntax_abstractions/rats/RatsParserGenerator.java:30-68`) takes a fresh folder from `RatsUtil.getTempDir` (`syntax_abstractions/rats/RatsUtil.java:138-149`: `IOUtil.createAndMarkTempDirectory("fortress", "rats")`, a random name), names the parser `TemplateParser<N>` from a counter that starts at 0 in each JVM (`RatsUtil.java:156-160`), copies the base grammar into the folder (`:35-40`), runs Rats! (`:53`), compiles the Java with the in-process javac (`:56`, `rats/JavaC.java:30-47`) and loads the class with a new `ParserLoader` over that folder (`:61-63`, `:70-100`). No code reads a folder of an earlier run: the folder's path lives only in that call, and before `e3623bfec` the 723 folders that filled the disk (row 702's history line, `explorations/fortress-gap-ledger-history.md:12121`) were left, never read.
- **The team's code has had this shape since 2009 at least** (`git log --reverse -S'createAndMarkTempDirectory("fortress", "rats")'` starts at `b02a5e4107`, 2009-07-24, Eric Allen). The revival changed only the deletion (`git show e3623bfec -- .../RatsUtil.java`: four lines, the shutdown hook).
- **No cache holds a parser or its classes.** The caches are the ones of `ProjectProperties.java:304-318`. Two names look close, `presyntax_cache` and `syntax_cache` (`:307`, `:311`), but they were the team's caches of syntax trees before and after expansion (`1a3411016f` 2008-02-05 "Added project property infrastructure for syntax cache"; `def9dbdd18` 2008-04-12 removed the `CacheBasedRepository(PRESYNTAX_CACHE_DIR)`), and today nothing but `ProjectProperties` names them: `grep -rn 'SYNTAX_CACHE_DIR\|PRESYNTAX_CACHE_DIR' ProjectFortress/src` hits only `ProjectProperties.java`, which creates them empty (`:324`, `:329`); both were empty after the runs below.
- **What a re-run does reuse is the expanded tree, so a warm re-run generates nothing.** The repository loads a component's cached entry when it is not older than its sources (`repository/GraphRepository.java:282-285`), and only out-of-date components go through `syntaxExpand`, which calls `Parser.macroParse` (`:505-511`, `:815-823`), which generates the component's parser only when it imports a grammar (`compiler/Parser.java:111-136`, `:262-271`). The run, from `ProjectFortress/syntax_abstraction_tests`, cold then warm, same private caches:

      bin/fortress -debug syntax 2 repository 1 ForUse.fss
      cold:  8.70 GrammarComposer: create parser for grammar For.ForLoop   ...  25.23 GrammarComposer: create parser for component
             2 lines "Rats! Parser Generator"                                 32.31 rc=0
      warm:  0 lines "Rats! Parser Generator"                                  3.73 rc=0

  So the curator's model is right in part: the parsed-tree caches (`interpreter_parsed_cache/`, `interpreter_cache/`) already make a re-run of an unchanged program skip the generation. They do not help when the program changes and its grammar does not (section 2).

- **There are two generations, not one.** The first is for the grammar's own api: the grammar phase parses the templates of the api's transformers with a parser made for that grammar (`compiler/phases/GrammarPhase.java:39`, `syntax_abstractions/phases/GrammarRewriter.java:123`, `phases/TemplateParser.java:97-99`, `ParserMaker.parserForGrammar`). The second is for the component that imports it (`ParserMaker.parserForComponent`, from `Parser.java:269`). Each makes its own folder.

## 2. What a run pays for it, and how often

Times are seconds since the JVM's start, from the stamped `-debug` lines: a generation runs from its "GrammarComposer: create parser" line to the line after javac's "done: 0" (the grammar's composition takes 0.1 to 0.7 s of it, Rats! 1.0 to 1.8 s, javac the rest).

| Run (under load) | Whole run | Grammar's api parser | Component's parser | Both, share |
|---|---|---|---|---|
| `ForUse.fss`, empty caches | 32.31 | 8.70 to 16.22: 7.5 (Rats! 1.4, javac 5.5) | 25.23 to 28.57: 3.3 (Rats! 1.0, javac 2.2) | 10.8, 33 % |
| `ForUse.fss` copied to a new path, library warm | 15.68 | 3.28 to 9.55: 6.3 | 9.67 to 12.51: 2.8 | 9.1, 58 % |
| the same copy again, warm | 5.94 | none | none | 0 |
| the same copy after `touch ForUse.fss` (program changed, grammar not) | 18.86 | none (the api is current) | 4.17 to 15.05: 10.9 (javac 8.0, the first in this JVM) | 10.9, 58 % |
| `MicroGptAplQuick.fss`, empty caches (VERDICT 7 PASS of 7) | 81.93 | 9.08 to 18.53: 9.5 (`AplMgSyntax.AplMgG`) | 33.81 to 39.42: 5.6 (`MicroGptApl`) | 15.1, 18 % |

The first javac call in a JVM costs most (5.5 to 8.0 s), the second 2 to 4 s; the folder holds about 4.8 MB at its largest, of which 162 class files are 1.0 MB, the generated Java 2.9 MB and the copied grammar 0.27 MB (a `du`/`find` poll every 0.5 s during a third copy's run; the hook removed the folder at exit, `ls -d tmp/gpr/fortress*rats` 0).

**How often.** 41 apis declare a grammar (`grep -rlE '^\s*(native\s+)?grammar\s' --include=*.fsi`, outside `tmp/`): `Library/FortressSyntax.fsi` (the native grammars, which every user grammar extends), 34 under `ProjectFortress/syntax_abstraction_tests/`, 6 under `explorations/apl/`.

- Gated: one program, `ForUse.fss`, through `SyntaxAbstractionJUTest` (`syntax_abstractions/SyntaxAbstractionJUTest.java:31`, included by `build.xml:1603`); `SyntaxAbstractionJUTestAll`, which runs the 40 `*Use*.fss` of `syntax_abstraction_tests/`, is excluded from the suites (`build.xml:1304`, `:1346`, `:1381`, `:1424`) and runs only by its own target (`build.xml:1587-1604`).
- The microGPT check: the APL program imports a grammar, `explorations/apl/mg/MicroGptApl.fss:16` `import AplMgSyntax.{...}`, so every APL quick and full check generates two parsers; `mg-run.sh` starts each check from a fresh caches folder (`explorations/coordinator/tools/mg-run.sh:24`), so it pays the 15 s every time. The flat program imports none (`explorations/run-c4/src/MicroGptFlatQuick.fss:13-16`).
- Ungated: 37 `.fss` under `explorations/apl/` import one of the six APL grammars (rungs 1 to 6, `microgpt/`, `mg/`).

## 3. How a cache would work

**What the generated parser depends on.**
- The base grammar: every `.rats` under `parser/` and `parser/templateparser/`, read at run time from the source tree, not from the build (`RatsUtil.java:130-136`, `:151-153`; `ParserMaker.java:118-119`), and edited by `ParserMaker.makeParser` (`ParserMaker.java:94` on).
- The user grammars: for the api's parser, that grammar and the grammars it extends; for a component's parser, the grammars that it imports (`Parser.java:214-254`) with their extends closure (`EnvFactory.initializeGrammarIndexExtensions`, `Parser.java:266`), so the `.fsi` of each, `FortressSyntax.fsi` included.
- The compiler's build: `ParserMaker`'s composition and mangling, Rats! (`third_party/xtc/xtc.jar`), and javac's class path, which is `ProjectFortress/build/` and the third-party jars (`JavaC.java:32-33`, `:49-69`).

**The key.** All of these meet in the composed Rats! modules that `fortressGrammar.clone(grammarTempDir)` writes (`RatsParserGenerator.java:40`) just before Rats! runs. A hash of those module texts with the build's `implementation.stamp` is a complete key, computed after the cheap composition (0.1 to 0.7 s) and before the costly part. One snag: the counter's `TemplateParser<N>` is written into the modules (`:39`), and the counter is shared with the transformers' names (the runs made `TemplateParser23`, `35`, `395`, `593`), so N depends on what else the JVM did; the key must hash the modules with the name left out, and the cached class keeps its name in the entry (or the name becomes the hash).

**Where.** A folder per key, `<caches>/parser_cache/<hash>/`, holding the class files (about 1 MB; the 2.9 MB of Java and the copied grammar need not be kept), written to a temporary name and renamed into place, since the harness runs tests in parallel. `ParserLoader` already loads a class from any folder (`RatsParserGenerator.java:70-100`), so a hit is `new ParserLoader(entry).findClass(name)`. The unused `syntax_cache/` name is free, but its name and the team's use of it were trees; a new name says what it holds.

**When it goes stale.** Never in place: any change to an input changes the hash, so it is a miss, as the bytecode jars are not. Old entries pile up as new keys; the build empties `default_repository/caches` and `caches-one` when the stamp changes (`build.xml`, "The caches and the implementation"), and a private caches folder dies with its run. The stamp in the key covers a private folder that outlives a rebuild.

**What it would save.** The whole generation but loading: 2.8 to 10.9 s a generation in the runs above. In the case the tree caches do not cover, an edited program with an unchanged grammar, about 11 of 19 s (the `touch` run). It saves nothing for the runs that start from empty caches, which are the gate's, the harness's and `mg-run.sh`'s (15 s of 82 s per APL check), unless the parser cache sits outside the private caches folder, for example in `default_repository/` beside it, where the key makes sharing safe.

**What it would cost.** Small, a rung's side task: one method in `RatsParserGenerator.generateParser` (hash, look up, else generate and move the classes into place), the name fix above, and a JUnit test beside `RatsTempDirJUTest` that a second generation of the same grammar in one JVM finds the entry. The name and the parallel write are its only risks.

**The ledger holds no row for it.** `ledger-find:parser cache` and `ledger-find:grammar cache` find only row 266 (its "about 40 s on a cold parser cache" means the parsed-tree caches) and row 354 (an unrelated checker refusal); `ledger-find:generated parser` and `ledger-find:Rats temp*` find rows about the parser's behaviour and row 702 itself.

## 4. The landed fix does not stand in the way

The fix deletes the working folder of a generation at exit (`RatsUtil.java:140-143`). A cache keeps what it needs elsewhere: the compiled classes moved or copied into `parser_cache/<hash>/` before the generation returns. The 3.2 MB of Java and grammar copies that the deletion removes are the part a cache would not keep, so the deletion stays right with a cache. If a cache is built, keep the fix and its test (`syntax_abstractions/rats/RatsTempDirJUTest.java`); on a hit no working folder is made at all, so `getTempDir` should then be called only on a miss.

## Defects

None in the code. Two statements of the record and the skill are stale:

- `.claude/skills/fortress-repo/references/build-and-caches.md`, "parser directory": "The run makes it in its JVM's temporary directory and never deletes it." Since `e3623bfec` the run deletes it at exit (the poll above: no folder left).
- The same file, "Setting up each call": "The library and microGPT import no DSL grammar". The APL program does: `explorations/apl/mg/MicroGptApl.fss:16`, and the APL quick check's run generated two parsers (table above).

## Decisions

- I timed walk runs although `references/interpreter.md` says to take and record no timing of walk, because the brief asks for the phase's time inside one walk run; the numbers are shares of single runs under load, not a measure of walk.
- I used a copy of `ForUse.fss` under `tmp/gpr/` and `touch` on that copy to make "the program changed, the grammar did not", not `touch` on the tracked file.

## For FACTS

- **A run never reuses a generated parser; a re-run of an unchanged grammar program skips generation through the parsed-tree caches.** Each generation makes a new folder and class and loads it once (`RatsParserGenerator.java:30-68`); a warm re-run of `ForUse.fss` prints no "Rats! Parser Generator" line and the cold run two. It means a changed program with an unchanged grammar pays the generation again (about 11 of 19 s under load), and every APL check from `mg-run.sh` pays about 15 s. Command and output: section 1 and 2 above. No test checks it.

## Commands

- The stamped debug run: `( bin/fortress -debug syntax 2 repository 1 P.fss 2>&1; echo rc=$? ) | perl ts.pl`, where `ts.pl` prints `time - $ENV{T0}` before each line (`use Time::HiRes`), with `T0` set just before the run. The phase marks are `GrammarComposer: create parser`, `Rats! Parser Generator`, `compiling a temporary parser...` and `done: 0`.

## Questions for the curator

- **Build a cache of generated parsers?** Options: (a) none: the parsed-tree caches already cover unchanged re-runs, and the gated suite has one grammar program; (b) a cache inside each caches folder, which helps edited programs and long-lived caches only; (c) the same keyed cache in one folder that private caches folders share, which also saves about 15 s of each APL microGPT check and the grammar tests of the gate. Not taken; the evidence is sections 2 and 3.
