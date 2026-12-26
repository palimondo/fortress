# Cold read of `fortress-repo` after climb batch 46

Read as a worker new to the repository, from base `9f2ed8916` to `HEAD` `bc7448f2f`. I read the skill's `SKILL.md`, the seven changed parts, and nothing else of the project. I ran no command of the parts. So where two sentences pull apart, I cannot say which one is right.

## Answers, section by section

**`SKILL.md`, "The caches".**
Moment: `fortress run P` answers with a refusal, and I did not expect one from a program that ran yesterday.
I would link P again, and not look for a defect in P. "When the build empties the caches" is gone, so I no longer expect empty folders after a build.

**`build-and-caches.md`, "Before you believe a result" and "Symptoms of a skipped step".**
Moment: I repaired something in the code generator, built, and ran P at once. P still gives the old answer, or the new one.
I would like to know from these two sections whether the run could have used old code. They give me two answers (flag 1).
I would treat a refusal right after a `link` as a defect, and not link a second time. That sentence works.

**`build-and-caches.md`, "The library order" and "Building".**
Moment: I list `bytecode_cache/` after a build, see the library's jars there, and am about to start a compiled test.
I would not trust the jars because they are there. I would run the library order. After `library-build.sh`, I would link my own programs again. Both work.

**`compiler.md`, the distance stage; "The count stage".**
Moment: my edit of the checker is done, and the count went from 3 to 5.
I would not take the rise for a fault of my edit at once. I would look at the distance. But I would not know what a new row means (flag 3).
I would look in `STAGES` before I add a step. I would not have known that name.

**`compiler.md`, "What each path has of its own".**
Moment: a compiled object runs the wrong one of two inherited methods.
I would open `ClassPlan.java` first, and not the code that writes the class. The part names one place, and that is what I need.

**`compiler.md`, "What the compiled path cannot compile yet".**
Moment: a compile stops with "Can't compile", and I search this file for the words.
I would rename my varargs function, or leave the `override` out. The messages do the work here, and the sentences around them are hard to read (flags 8 and 9).

**`compiler.md`, "Traps": 'A defect of the compiler, found in the tree ...'.**
Moment: I see this message on a program of my own.
I would leave my program as it is, and look in the phase that the message names. Without the entry I would have changed my program. A good entry.

**`compiler.md`, "What the code generator does".**
Moment: an imported component prints before the first line of my program.
I would not look for a race. I would know that a coercion ran in the initializer. The new file of `ManglingClassWriter` spares me a search.

**`compiler.md`, "Natives".**
Moment: I add a Java method for a library function, and choose its parameter types.
I would choose them from the table in `interpreter.md`, for both paths. I would make each other method of the class `private` if its types are not in the table. I would run `compile`, and then believe that the binding is right (flag 4).

**`interpreter.md`, "Natives".**
Moment: walk refuses my binding at load, and I write the `.test` file for the refusal.
I would copy the words of the message into the key. I would bind over `FlatString`, and not over `String`. I would not rename a program's own `FlatString` any more. All three work. The entry about several methods that fit does not (flag 2).

**`library.md`, the entry on `Index`.**
Moment: a `typecase` on a pair of indices takes the `else` arm in a compiled test, and the right arm under walk.
I would look up the ledger row, and not open a new one. But I would first read it as a decision (flag 5).

**`tests-running.md`, "The two suites".**
Moment: none comes. The suites use private caches, so nothing there makes me look at the tree's own.
I would do nothing because of it. The passage may go (flag 10).

**`tests-running.md`, "Compiled tests".**
Moment: I have built my Java edit, and type the `junit.sh` line.
I would run the library order first. It works.

**`tests-writing.md`, "Writing an `XXX` test".**
Moment: I write the two `.test` files, and open the pair that is named, to copy it.
I would copy other files than before. Nothing else changes. That is right for a changed example.

**`worktrees.md`, "Finding or building a base build".**
Moment: `git worktree list` shows three old worktrees, and one stands at my commit.
I would compare the stamps before I seed from it. I would not have done that. I would have to work out the command (flag 7).

**`worktrees.md`, "Seeding a worktree".**
Moment: the script exits 2.
I would build the worktree by myself, as before. The new cause tells me what to write in the report.

## Flags, the weightiest first

**1. Does `fortress run` notice that everything is old?** `build-and-caches.md:24`, `:122`, `:131`; `SKILL.md:196`.
Line 24: the run compares the jars "only with each other". So after a build and no `link`, P's jars and the library's are all of the older build. They fit each other, and the old code runs.
Line 122: "`fortress run` refuses the older code". Line 131: "After an edit of an api or of the implementation, ... it stops before the program's first statement". By these, the same run stops.
What I would have done wrong: I build, run P, see no refusal, and believe that my new code ran. This is the moment that "Know which code ran" is about.
If line 24 is right, line 122 loses "and `fortress run` refuses the older code", and line 131 reads: "If you skip the step, the run can use the old code and give no warning. It stops only if some of P's jars were made again and others not, or if a library jar is missing: '...'".
If line 131 is right, "only with each other" goes from line 24.
Also in line 131, "an edit of a body" can be the body of a Java method, which is an edit of the implementation. Clearer: "an edit of a `.fss` file".

**2. "The one that takes the least".** `interpreter.md:219`; `compiler.md:254`.
The least of what is not said. I read it first as the fewest parameters. `SKILL.md` calls this "the most specific".
Line 219 also asks for a method that "has the Java types of the table above". Java allows one such method for a name. So I do not see how "several fit", and "If none of them does" has nothing to refer to.
What I would have done wrong: I add a second overload to a helper class, and guess which one is bound.
Clearer: "Of several that fit, walk binds the most specific. If no one is the most specific, the message says 'overloads that fit'." And one sentence should say when a method fits.

**3. An error that "only follows from another", and then comes up.** `compiler.md:321`, `:323`.
Line 321: an error that only follows from another is not shown. Such an error goes when the other is mended. Line 323: a fix of an error can bring up one that was not shown. Such an error did not only follow.
What I would have done wrong: I see a new row after my fix, and take it for a fault of my fix.
Clearer, if this is what happens: "The checker leaves out an error that looks like a follow-up of another. If it is one of its own, it shows once the other is mended. The distance counts the left-out errors too."
"The count holds the errors of all steps, as a programmer is shown them" says two things in one. The first half can go.
Line 321 also reads two ways: "Only an error of the type hierarchy ... ends the check", but `STAGES` says "which earlier ones each needs". Does a step run when an earlier step that it needs found errors?

**4. "Test a binding with `compile`."** `compiler.md:261`, against `:257`.
Line 257: against the one library, the compile accepts any string outside the package, and the call stops the run. So a slip in the package's name passes `compile`.
What I would have done wrong: I compile, see no error, and report that the binding works.
Line 263 already gives the right step, a compiled test that calls the helper. The cut: drop "Test a binding with `compile`."
Line 257 also stands under "The compile stops in these cases", and half of it is a case in which the compile does not stop.

**5. A shortfall in the list of decisions.** `library.md:30`.
"The compiled run time does not know this yet" stands in "The curator's decisions on the library". Four lines below stands the list for this: "Here the paths fall short today. Nobody decided this".
What I would have done wrong: I take the behaviour for decided, and assert it in a test.
Move the sentence into that list, as: "On the compiled path, a `typecase` or a dispatch does not take a tuple of `Index` types for an `Index` (ledger R-1853)."
A run time does not know. And "run time" is the program's time in `SKILL.md`, where the thing is called "the runtime".

**6. A jar that lies there.** `worktrees.md:37`, against `:24` and `build-and-caches.md:122`.
Line 37 still judges by presence: if the folder "holds no `fortress.FortressLibrary.jar`, run `library-build.sh`". Line 122 says that a jar in a folder does not show that it is this build's. The seeding script looks at the prelude's jars only (line 42).
What I would have done wrong: I seed from a base build whose jars of the one library are old, see the jar, and start a run with `FORTRESS_LIBRARY=one`.
Clearer: "If its one-library jar is missing or is not of its build (above), run `library-build.sh` in it."

**7. The stamp check gives no command.** `worktrees.md:24`.
The two checks above it are commands. This one is four sentences about a link, a file beside its target, and a line in it. `<jar>.fingerprint` can be `X-<hash>.jar.fingerprint` or `X-<hash>.fingerprint`: `SKILL.md` writes `<entry>.fingerprint`.
I would have searched for the file. One command in place of the last three sentences would do.

**8. The advice before the colon.** `compiler.md:115`.
"Give the varargs declaration its own name there:" introduces the list of the two refused forms. The list belongs to the sentence before. The condition also has three layers: "where another declaration ...", "the varargs parameter counted as one", "if some arguments can fit both".
Clearer: "Against the one library, it refuses these two, beside another declaration of the same name and number of parameters:", then the list, then "Give the varargs declaration its own name."

**9. Two sentences that only their example explains.** `compiler.md:120`, `:152`.
"An `override` between a varargs method and one without the same varargs parameter": an override is not between two methods, and "the same" can mean the name or the type. Clearer: "An `override`, if one of the two methods has a varargs parameter that the other lacks."
"a call, at an assumption of a generic trait at a tuple type, of a method whose parameter has the trait's type parameter": start with the example. "`(q asif Tagged[\(ZZ32, ZZ32)\]).stamp((1, 2))`, where `stamp(x: T)` stands in `Tagged[\T\]`: the static argument is a tuple type, and the method's parameter has the type `T`."

**10. A sentence with no use where it stands.** `tests-running.md:27`.
"After an edit of Java or Scala, the library in `default_repository/caches` is then an older build's." The suites do not read that folder. Line 117 says it where it counts. The cut: the whole sentence.

**11. "Carries" in two directions.** `compiler.md:254`, `:258`, `:274`, `:279`, `:281`.
In line 254, a Java type carries a Fortress type. In lines 274 to 281, the table carries a Java type. I read line 274 twice.
Clearer: "that is not in the table", "Against the prelude, the table also holds `int[]` and `String[]`".
Line 254 gives for the prelude only `String` and `JavaString`. It should say whether the other rows are those of the one library.
In line 258, "a varargs parameter's among them" reads as if the table could hold one. Clearer: "It has none for a varargs parameter."

**12. `systemOps`, a reason that I cannot follow.** `compiler.md:281`.
It breaks the rule "by the result of its `getArgs`". From the name, I expect an array of strings. But line 274 says that the generator skips a method with an array type that is not in the table. Then nothing would break. Name the type of the result, or cut the reason and keep: "Against the one library, bind no helper of `nativeHelpers/systemOps`."

**13. Things that know, see or set.**
- `compiler.md:272`: "The table sets types against each other, and does not know for which of them a helper computes." Clearer: "The table only pairs types. It does not say for which of the seven a helper computes."
- `build-and-caches.md:24`: jars that "saw different texts of an api". Clearer: "were compiled against different texts of an api".
- `SKILL.md:196`: "if they were not made for each other". It can mean another library, another build or another api. Line 24 of `build-and-caches.md` has the plain words.

**14. Small ones.**
- `build-and-caches.md:123`: "takes the names of another build's programs out of `bytecode_cache/`". The entries there are links, by `SKILL.md`. Clearer: "removes from `bytecode_cache/` the links of programs that another build compiled".
- `build-and-caches.md:125`: "it takes about 4 s" now follows two entries about other commands. Clearer: "the build takes about 4 s".
- `compiler.md:238`, `:239`: `ManglingClassWriter` is in `runtimeSystem/`, and then "a `ManglingClassWriter` or its subclass `CodeGenClassWriter`, in `compiler/codegen/`" can place both there. Put the folder in brackets after the second name.
- `compiler.md:7`: the definition is one sentence with a list, a command and a time in it. Cut it after "their apis". Then: "It prints each error, also those that a programmer is not shown."
- `compiler.md:329`: "the first crash of a step, or of the type check on one declaration, that the run survived, or `none`". Clearer: "the first crash that the run survived, or `none`".
- `worktrees.md:42`: three causes and a result in one sentence. Clearer: "Exit code 2: the script made nothing. The base build is not built, is not clean, or holds the prelude of another build."

## The lint

`skills-lint.py --since 9f2ed8916` on the eight parts: exit 1, 23 hits, all of the kind `register`.

- `long25`, 11: `build-and-caches.md:24`, `:122`, `:131`; `compiler.md:120`, `:152`, `:159`, `:274` (two); `interpreter.md:219`; `library.md:30`; `worktrees.md:42`. The new sentences of flags 1, 2, 5, 9 and 14 shorten most of them. `compiler.md:159` is long by its quoted message, and reads well.
- `noun_of`, 7: `build-and-caches.md:123`, `:131`; `compiler.md:321`, `:323`; `tests-running.md:27`, `:117`; `worktrees.md:14`. None of them stopped me.
- `so_open`, 5: `compiler.md:71`, `:272`, `:281` (two), `:323`. In `:281`, two sentences of one paragraph open with "So".

Count: 14 flags, of which 1 to 6 would make me act wrongly; 23 lint hits.
