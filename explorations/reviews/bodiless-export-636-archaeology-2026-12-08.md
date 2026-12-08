<!-- The archaeology behind review-queue item 636 (R-770), gathered on 2026-12-08 from git and the tree at `1011ad7cc2` (branch `review-636`), reading only: the exact words and dates of the export section's note 2 and of the api chapter's "matching definition", who wrote the export check's `equalMember` and the desugarer's `abstract` marking and when, what the team did in its libraries and tests at `a874948ac` about an api method that is not `abstract` and that its component declares without a body (a counted survey, with its script and rows), the same count on today's tree, the 2012 restart's and the papers' words, and R-770's history and test. It weighs nothing and recommends nothing. -->

# Does a bodiless component method satisfy an api's non-abstract one? The archaeology (item 636, R-770)

Names are as `research/authorship.md` gives them, with the git user name beside them where git records another. A commit's author "Claude" is the revival's. Line numbers are `HEAD`'s (`1011ad7cc2`) unless a commit is named. Every quotation is verbatim.

Two things git cannot give, said once. The team's spec sources entered this repository by one import, `0f49d86983` (2009-11-06, Sukyoung Ryu, git: `sukyoungryu`), whose parent is `997a0dc6a0` (2009-11-06, David Chase, git: `dr2chase`) and whose files, `Specification/basic/components/source-code.tex` and `apis.tex`, did not exist before it (`git show cec470a34b:Specification/basic/components/source-code.tex` is a 16-line stub, and `d8859d236f`, `1a51f191e1`, `7e6e404589` hold no such path). So no commit before the import shows who wrote a sentence of either file. And `git log -L` stops early: `git log -L443,443:Specification/basic/components/source-code.tex` lists `576b4c287c` (the revival), then `5a68404fdf` (2012-07-19, David Chase, "Added odd random longs to MagicNumbers", a parentless snapshot of the whole tree, the seam commit of `research/authorship.md`), and nothing older; the content comparison below is what dates the note.

## 1. Note 2: its words, its place, its date, what the team's notes were

### 1.1 The words

`Specification/basic/components/source-code.tex:442-448`, whole (the `\note` opens at `:442`, the numbered items at `:443`, `:445`, `:447`):

```
\note{
2. A trait with a comprises clause is considered to have a concrete method declaration with a particular signature even if its declaration is actually abstract provided that all its listed types are considered to have concrete method declaration with that signature.  Thus, such a trait can have a method declaration that is abstract in the component, but not so declared in the API.  (And we might also allow the analogous thing for top-level functions.)

3. A component may have a functional declaration that is not in the API provided that it is "covered" by some overloaded declaration.

4. A component exporting an API with an "abstract function declaration" need not have that declaration (or any matching one).  It does, however, need matching declarations for the concrete functional declarations in that API.
}

\subsection{Cross-Component Overloading}
```

There is no item 1. The box stands at the end of the subsection "Export Statements" (`:288` onward), after the text on functional declarations: "Given a set of overloaded declarations, it is not permitted to export some of them and not others." (`:438-440`).

The text that the note qualifies, `:373-390` (the revival's added lines in square brackets): "A trait or object declaration is satisfied by a declaration that has the same header, ... and contains, for each field declaration and non-abstract method declaration in the exported declaration, a satisfying declaration (or a set of declarations), [and, for each abstract method declaration in the exported declaration, a method declaration with the same header, apart from the modifier \KWD{abstract}, with a body or without one.] When a trait has an abstract method declared, a satisfying trait declaration is allowed to provide a concrete declaration." `:413-418` adds: "A method declaration is satisfied by a set of method declarations the union of whose parameter types is the parameter type of the exported declaration, and each of whose return types is a subtype of the return type of the exported declaration." Neither sentence says that the satisfying declaration needs a body; "matching definition" in `apis.tex` (section 2) does.

### 1.2 One word differs between the team's text and today's

At the team's last commit the note says "provided that all its **immediate subtraits** are considered to have concrete method declaration" (`git show a874948ac:Specification/basic/components/source-code.tex`, one match of "immediate subtraits", none of "listed types"; the same in `Specification-1.0-frozen/basic/components/source-code.tex:429`). The revival changed it to "listed types" in `576b4c287c` (2026-09-30, author Claude), whose diff of this file is that one word pair and nothing else in the note (`git show 576b4c287c -- Specification/basic/components/source-code.tex`). No other commit between `a874948ac` and `HEAD` touches the note (`git log a874948ac..HEAD -- ...source-code.tex`: `576b4c287c` and `cc47b637d8`, the latter adding the `abstract` sentences and the `\revision`, not the note).

### 1.3 When and by whom

- The note and the sentences around it are first in this repository in `0f49d86983` (2009-11-06 19:31:17 +0000, Sukyoung Ryu, "[spec] Added the entire spec files.  The next task is to integrate the technical decisions since 1.0."): `git show 0f49d86983:Specification/basic/components/source-code.tex` has one match of "considered to have a concrete method declaration" and "immediate subtraits"; `cec470a34b` (2009-11-02, same author), the parent chain's last version of the path, has 16 lines and none. The text stood unchanged from there to `a874948ac` (a comparison of `0f49d86983`, `c02fa44d0a`, `2eb54ef20a`, `5a68404fdf`, `a874948ac`: each has the "immediate subtraits" form).
- Ryu's commit is an import, not an authorship record. The authors of the sentence are not in git. What the file's other notes name: Victor Luchangco ("Victor:" at `:331`, `:362`, `:364`, `:419`, `:422`) and "Victor's email on March 7, 2009 1:28:48 AM EST titled 'Re: Exposing a partial type hierarchy in an API'" (`:291-292`). Note 2 itself has no name on it.
- Dates around it: the import is 2009-11-06; the email its neighbour cites is 2009-03-07; the covering rule that note 3 asks for was built by Ryu in the export check on 2009-03-14 (`f765207b0`, per `export-rule-616-evidence-2026-12-06.md`, 5.2); the export check for "abstract function declarations" in api variables, which note 4 describes, on 2009-07-15 (`96d02095d8`, Ryu: "[export checker] Implemented export checking of abstract function declarations that have the form of variable declarations with arrow types."). Git cannot order the note against them.
- The Specification's 1.0 release does not have it. `Specification/fortress.1.0.pdf` (added by `403afbe0b9`, 2008-03-31, Sukyoung Ryu, "Added the Fortress Language Specification, Version 1.0."; its text read by `pdftotext`) has, under "Export Statements" (section 20.2.2), "A trait or object declaration is satisfied by a declaration that has the same header, and contains, for each field declaration and non-abstract method declaration in the exported declaration, a satisfying declaration (or a set of declarations). When a trait has an abstract method declared, a satisfying trait declaration is allowed to provide a concrete declaration." and no note; its words on "matching" are none (`grep -i "matching definition"` of its text: no hit).
- Nothing in the team's code or tests cites note 2. `grep -n -i comprises ExportChecker.scala` at `a874948ac` and at `HEAD` finds only `equalComprises` (comparing the two clauses) and `isEmptyComprisesEllipses`; no line reads the listed types of a clause to decide whether a member is defined. A search of `ProjectFortress/src` for "considered to have a concrete" finds nothing.

### 1.4 What the team's `\note` boxes were

- The macro: `Specification/fortress/fortress.tex` at `a874948ac` (lines 25-40): `\newif\ifrelease`, then "% Please uncomment the following line for a release version. / % -- Sukyoung / %\releasetrue", then `\ifrelease \newcommand{\note}[1]{} ... \else \newcommand{\note}[1]{\framebox[\textwidth][t]{\parbox[t]{\textwidth}{#1}}}`. A draft build prints each note in a box; a release build drops it. The signed line is Ryu's. The revival has restyled the draft rendering (the comment at `fortress.tex:36-45` says so) and left the release behaviour.
- What the boxes hold, by the other notes of the chapter (all in `Specification/basic/components/`):
  - Questions to a named author: `source-code.tex:331` "Victor: what about trait/object/etc declarations with test modifier?"; `:419-422` "Victor: need to be dotted iff exported decl is dotted. / Victor: also need type of thrown checked exceptions"; `:12-17` "Victor: Define (in lexical structure?) when program constructs are ``the same'' ..."; `apis.tex:235-244` an exchange: "Victor: Is it the \apiN\ name that includes the vendor, etc.? It used to just say \apiN, and I changed it to \apiN\ name. / Jan: I changed it back, because we don't claim to distinguish APIs this way in the remainder of the text, and don't give a mechanism for specifying these details in an import."
  - Open additions to the text, signed and unsigned: `source-code.tex:362-369` "Victor: it may also be satisfied by a declaration or set of declarations whose parameter type is a supertype of the exported declaration's parameter type provided that there is an overloaded exported declaration whose parameter type is a supertype of the satisfying declarations. (This comment also applied to the method declarations below. We need a term for this concept.)" (the note that `export-rule-616-evidence-2026-12-06.md` 4 quotes whole).
  - Records of agreements: `intro.tex:80-83` "API integration ... We agreed to extend Fortress to allow APIs to extend other APIs."; `intro.tex:108-111` "Resolve ambiguity in favor of longest API name. (07/23/09) ... We agreed with the following:".
  - Plans and gaps: `intro.tex:21` "This chapter including various syntax is out of date."; `source-code.tex:52` "``import api AliasedAPINames'' syntax and qualified names are not yet supported."; `basic.tex:148` "THERE IS ANOTHER RESTRICTION ON LINKING, but it is trivially met if you can't hide APIs."; `source-code.tex:472` "This example is not tested nor run by the interpreter."
  - A pasted email: `source-code.tex:290-299`, with its date and title, stating a rule: "Because the extends clause of a trait declaration in a component must be the same as in an API exported by the component, ... Fortress does not allow components to contain private supertypes for traits in an exported API."
  - Of these, note 2 is the form of `:290-299`: a numbered list of rules (2, 3, 4) in the indicative ("A trait with a comprises clause is considered to have ...", "A component may have ...", "A component exporting ... need not have ..."), with one hedge in a parenthesis, "(And we might also allow the analogous thing for top-level functions.)". It reads as a rule for the text or the checker to follow; nothing in the box marks it as undecided, and nothing marks it as built. The same shape as note 3, which the export check built (`f765207b0`, 2009-03-14, `coveredBy`).
  - 227 `\note{` boxes stand in `Specification/` (`grep -rn '\\note{' Specification --include=*.tex | wc -l`); 40 files.
- The revival's Appendix I reads Victor's notes as "draft notes" it answers (`Specification/appendices/changes.tex:138`, `:1600`).

## 2. The api chapter's "matching definition"

`Specification/basic/components/apis.tex:250-257`, whole:

```
A component must include, for every \apiN\ $A$ it exports,
matching definitions for all the declarations in $A$.
A matching definition of a declaration $d$
is a definition $d'$ with the same name as $d$
that includes definitions for all declarations
other than the methods or fields declared \KWD{abstract} in $d$.
The header and type of $d'$ must be the same as the header and type of $d$.
$d'$ may include additional definitions not declared in $d$.
```

(`:250-257` at `HEAD`; the review-queue item cites `:251-255`, its first five lines). Two paragraphs earlier in the chapter, `apis.tex:160-162`: "A method or field declaration may include the modifier \KWD{abstract}. (Whether a declaration includes the modifier \KWD{abstract} has a significant effect on its meaning, as discussed below)." The paragraph above it (`:243-248`): "For convenience, a compiler can also produce an \apiN\ directly from a project with the same name as the component it is derived from. Such an \apiN\ includes \emph{matching} declarations of the component. All declarations in the component appear in the API."

- First in the tree in `0f49d86983` (2009-11-06, Ryu's import; at `:255-262` there), moved to `:251-257` by `a874948ac`, unchanged since (`git diff a874948ac HEAD -- Specification/basic/components/apis.tex` prints nothing; the frozen copy's `apis.tex` is identical at `a874948ac`). `93f5018fd2` (2009-11-11, Ryu, "[spec] Added the technical decisions since F1.0beta and the issues to discuss.") touched the file once, adding one `\note` at `:15`.
- Not in the 1.0 release's text. Its introduction says instead (`fortress.1.0.pdf` text, "Components and APIs" tutorial passage): "A component that exports an API must provide a definition for every program construct declared in the API. For example, because our component HelloWorld ... exports the API Executable, it must include a definition for the function run." The 1.0 text of the export section has the "non-abstract method declaration" sentence of section 1.1 and no "matching definition".
- Who wrote it: not in git (the import). The neighbouring note at `:235-244` is the Victor and Jan exchange above.

## 3. `equalMember`, `AbstractDesugarer` and the revival's changes

### 3.1 `equalMember` and the `abstract` modifier in the export check

All dates from `git log --follow` of `ExportChecker.scala` (226 commits from 2009-02-03; the plain log stops at `5a68404fdf`), each first appearance found by testing every commit's content.

- **2009-02-03** `80d8c678a5`, Sukyoung Ryu, "[Compiled0] Implemented checking matching top-level declarations in components and APIs in Scala.": the first export checker, and the block comment that states its intent for traits and objects, still at `a874948ac:ExportChecker.scala:327-340`: "From the spec: 'A trait or object declaration is satisfied by a declaration that has the same header, and contains, for each field declaration and non-abstract method declaration in the exported declaration, a satisfying declaration (or a set of declarations). When a trait has an abstract method declared, a satisfying trait declaration is allowed to provide a concrete declaration. ...'".
- **2009-03-10** `edb516dbab`, Sukyoung Ryu, "[compiler library] Fixed mismatch between the API CompilerBuiltin and the component CompilerBuiltin. / [export checker] Added checks for traits and object trait types.": `equalMember(left, right)` and `equalFnHeaders(left, right, ignoreAbstract: boolean)` first appear. `equalMember` called `equalFnHeaders(headerL, headerR, true)`: the abstract modifier was removed from both sides before comparing (`modsL.remove(Modifiers.Abstract).equals(modsR.remove(Modifiers.Abstract))`). From this commit to 2012-04-26 the check ignored `abstract` on a member: an api's non-abstract member and a component's bodiless (or abstract) one matched.
- **2012-04-27 14:01:23 -0400** `9f26d81d64`, Tristan King, "Bug fix: enforcement of abstract", the one commit that changed it. In `ExportChecker.scala` it replaced

  ```
  -      case (SFnDecl(_,headerL,_,_,_), SFnDecl(_,headerR,_,_,_)) =>
  -        equalFnHeaders(headerL, headerR, true)
  +      case (SFnDecl(_,headerL,_,_,_), SFnDecl(_,headerR,_,e,_)) =>
  +/*        if (e.isEmpty) { 
  +        	val mods = headerR.getMods().combine(Modifiers.Abstract) 
  +        	headerR match {
  +        	  case SFnHeader(a,_,c,d,e,f,g,h) => equalFnHeaders(headerL, SFnHeader(a,mods,c,d,e,f,g,h), false) 
  +        	}         	
  +        }
  +        else */ equalFnHeaders(headerL, headerR, false)
  ```

  so that `abstract` counts. The commented block is the only comment about the intent: it would have made the export check itself treat a component method with an empty body as `abstract` before comparing; it is left commented out because, in the same commit, `PreTypeCheckDesugarer.java` gained "// Mark bodyless FnDecl as abstract" (`:122-126` at `a874948ac` and today) running `AbstractDesugarer`, which does the same to the tree. The commit's other changes: `abstract` written on 2 api members of `Library/CompilerLibrary.fsi` (`getter lowerBound`, `getter upperBound`) and 8 of `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi` (`getter asJavaString`, `getter isEmpty`, `opr |self|`, `opr ||`, `opr juxtaposition`, `opr[i:ZZ32]`, `substring`, `opr ^`), a one-line `opr <` added to `other_compiler_tests/TestComparisonLibrary.fss`, and a line break in `AbstractMethodChecker.scala`. The commit message has one line.
- **2012-05-03 17:01:51 -0400** `aadfc4befe`, Tristan King, "Bug fix: the export checker ensures that abstract method are revealed in API": `allAbstractsMadePublic` (a component's abstract member must have an api member with `equalMember`, else "Asbtract method ... is not declared in the API"), and `abstract` added in the api where the component's declaration was bodiless: `CompilerBuiltin.fsi` `abstract getter asString(): String`, `CompilerLibrary.fsi` `abstract getter asString()`, `TestComparisonLibrary.fsi` `abstract opr <(self, other:TestComparison): Boolean`, and a new `ProjectFortress/test_library/Compiled3.f.fsi` member `abstract f(x: String): ()`. This is the team's own practice when the check began to refuse: it wrote `abstract` on the api (section 4).
- At `a874948ac` the call is at `ExportChecker.scala:801` (`equalMember` at `:790`); at `HEAD` it is `:969` (`equalMember` at `:958`). The body of `equalMember` is the same text, commented block included, at both (`git diff a874948ac HEAD -- ...ExportChecker.scala` changes its callers and neighbours, not those lines).

### 3.2 `AbstractDesugarer`

- `ProjectFortress/src/com/sun/fortress/compiler/desugarer/AbstractDesugarer.java` (50 lines): `forFnDecl` returns the declaration with `Modifiers.Abstract` combined into its header when `x.getBody().isNone() && !x.getHeader().getMods().isAbstract()` (`:42-45`). No comment in the file states intent; the one comment about it is the "// Mark bodyless FnDecl as abstract" of `9f26d81d64` above.
- Added in `31811efd86` (2012-04-30 21:35:17 -0400, David Chase, "Another step towards cleaning up genericmethodnaming", 3 files, the file 50 lines). The file was referenced by `9f26d81d64`'s `PreTypeCheckDesugarer.java` three days earlier without being in it: `a7fc5ed2e4` (2012-04-27 14:34:20, David Chase) is "merge that doesn't compile, needs one more file". Git records Chase as the author of the commit that adds the file and King as the author of the call; who wrote the 50 lines is not recorded. The file's header reads "Copyright 2012, Oracle and/or its affiliates."
- It runs only under the compiled path's desugaring: `if (Shell.getCompiledExprDesugaring())` (`PreTypeCheckDesugarer.java:123-125`).

### 3.3 What the revival changed

- `AbstractDesugarer.java`, `PreTypeCheckDesugarer.java` (the lines above): `git diff a874948ac HEAD` prints nothing for either.
- `ExportChecker.scala`: 200 insertions and 27 deletions, none in `equalMember`'s body. The changes that bear on an abstract member: `031c38bbcf` (2026-10-23) `allAbstractsMadePublic` calls `equalMember(r,d)` (api first) and `isAbstractMember` is added; `cc47b637d8` (2026-10-30, "The export check counts every api member again, and the library's components declare the 12 members their apis write abstract", climb batch 22c rung A, P-158) adds `equalAbstractMember`: `handleOne` accepts a component member for an api member when `equalMember(l, r) || (isAbstractMember(l) && equalAbstractMember(l, r))`, where `equalAbstractMember` compares the headers with `abstract` removed (`equalFnHeaders(headerL, headerR, true)`), so an api member written `abstract` is satisfied by a member of the same header with a body or without; the revival's commit message: "the team's check compared every api member from 2009, and the compiler's prelude restates each abstract api method bodyless". For an api member not `abstract`, the branch is the team's: `equalMember`, `abstract` compared. P-158 (`explorations/coordinator/POSITIONS.md:71`) is the decision (25 October 2026), "Why: the compiler's prelude, the team's later work, restates each such member in the component without a body, and the team's export check enforces it; that way wins over the interpreter's library".
- The specification: `cc47b637d8` added the `abstract` sentences and the `\revision{revival-export-abstract}` of `source-code.tex:384-399`; note 2 got only the word change of 1.2.

## 4 and 5. The team's practice at `a874948ac`, and at `HEAD`

### 4.1 Method

`explorations/reviews/bodiless-export-636-count.py` (a heuristic line scanner, not a Fortress parser: it blanks comments and strings, reads each `trait` and `object` body, splits members, and finds a body by a top-level `=` after the header). For each component it takes the apis it exports (`export A`, `export { A, B }`), finds each api by file name (same folder first), and for each trait or object present in both, each method, getter, setter or operator of the api's one that the component's one restates (same name and header text, else same name and arity; `private` members of the component skipped). Class A: the api's member is not `abstract` and the component's has no body. Class B: the api's member is `abstract` and the component's has no body. For a trait whose clause (the component's, when the api's is `comprises { ... }`) lists types, it asks whether each listed type, or recursively its own listed types, declares the same member with a body in the component. Trees: `git archive REV` of every `.fsi` and `.fss`. Samples read by hand: `Library/Map.fss`, `Treap.fss`, `Compiled5.a`, `Compiled5.bk`, `RecA`, the prelude's `String`. Every row is in `bodiless-export-636-rows-a874948ac.tsv` (540 rows) and `bodiless-export-636-rows-1011ad7cc.tsv` (588 rows): class, `api:line`, `component:line`, trait or object, member, whether the component writes `abstract`, whether the trait has a `comprises` clause, whether the listed types define it.

At `a874948ac`: 1,714 api and component pairs from 1,727 components, 655 traits or objects present in both an api and its component. The mass of pairs is a component exporting `Executable` (a function, no trait).

### 4.2 Counts at `a874948ac`

| | members | component files |
|---|---|---|
| A: api not `abstract`, component bodiless | 200 | 34 |
| B: api `abstract`, component bodiless | 340 | 25 |

A by place (members): the interpreter's `Library/` 153 in 13 components (`FortressLibrary.fss` 56, `Map.fss` 16, `RangeInternals.fss` 16, `Set.fss` 15, `FileSupport.fss` 9, `List.fss` 9, `PureList.fss` 9, `Stream.fss` 7, `Reflect.fss` 5, `Treap.fss` 5, `Heap.fss` 4, `IntMap.fss` 1, `QuickCheck.fss` 1), `Library/incomplete` 9, `ProjectFortress/demos` 26, `BirdyLib` 2, `not_working_library_tests` 3, `test_library` 5, `compiler_tests` 2. **The compiler's prelude (`Library/CompilerLibrary.*`, `CompilerAlgebra.*`, `ProjectFortress/LibraryBuiltin/CompilerBuiltin.*`): 0.** In A, the component writes `abstract` for 5 (`Library/Stream.fss`: `write(c:Char)`, `write(s:String)` and `flush()` of `WriteStream`; `Library/FortressLibrary.fss`: `shiftLeft` and `shiftRight` of `Range`); the other 195 are bodiless without the keyword.

B by place: `Library/` outside the prelude 154 (9 components, `FortressLibrary.fss` 78, `IntMap.fss` 29, `GeneratorLibrary.fss` 17, `Random.fss` 12, `QuickCheck.fss` 9; `GeneratorLibrary.fss` is the compiler-world file that Guy Steele split out of `GenTest5` on 2012-05-22, `e177c3e2c2`, so some of these 154 belong to the compiled path's library), the prelude 82 in 3 components (`CompilerBuiltin.fss` 61, `CompilerLibrary.fss` 16, `CompilerAlgebra.fss` 5), `BirdyLib` 91, `lib/` 10, `compiler_tests` 1 (`Compiled3.f.fss`), `other_compiler_tests` 1 (`TestComparisonLibrary.fss`), `LibraryBuiltin/NatReflect` 1. In B the component writes `abstract` in 34 of 340; the rest restate without the keyword.

Examples, A, with `api:line` and `component:line` at `a874948ac` (also in the rows file):

- `Library/FileSupport.fsi:19` `close():()` and `Library/FileSupport.fss:20`, the same without a body, in `trait Closeable` (no `comprises`).
- `Library/Heap.fsi` `merge(h:Heap[\K,V\])` and `Library/Heap.fss`, bodiless in `trait Heap`.
- `ProjectFortress/test_library/TestImports1.fsi:15` `myname():String` and `.fss:16`; `RecA.fsi:16` `getter anEven(): Even` and `.fss:17`.
- `ProjectFortress/compiler_tests/Compiled5.a.fss:16` `m(): T` against `ProjectFortress/test_library/Compiled5.a.fsi:15`: this pair is the fixture of `XXX5a.test.disabled`, whose expected message is about a different member, `n` ("due to different method n"); `Compiled5.bk.fss:16` `m(s: String): ()` against `compiler_tests/TypesInAPI.fsi:14`; no `.test` file at `a874948ac` names `Compiled5.bk`, `RecA`, `TestImports1`, `TestImports2` or `TestImports4`.
- Examples of B: `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi:26` `abstract getter asJavaString(): JavaString` and `CompilerBuiltin.fss:370` `getter asJavaString(): JavaString` (no body, no `abstract`); `Library/CompilerLibrary.fsi:122` `abstract getter lowerBound(): ZZ32` and `CompilerLibrary.fss:389` `getter lowerBound(): ZZ32`; `ProjectFortress/test_library/Compiled3.f.fsi:14` `abstract f(x: String): ()` and `compiler_tests/Compiled3.f.fss:16`.

What walk does with these: nothing compares them. The earlier record says walk checks no component against its api (R-841, `export-rule-616-evidence-2026-12-06.md` 3.1: `BuildApiEnvironment.forFnDecl` binds an exported function by name alone); so the interpreter's library was never refused for an A member. The compiled export check ran on the prelude, the compiled tests' components and the `compiler_tests` fixtures.

### 4.3 The A members whose trait has a `comprises` clause, at `a874948ac`

48 of the 200 A members stand in 11 traits that have a `comprises` clause (the api's is mostly `{ ... }`; the component's is read):

- Listed types all declare the member with a body: **41 members in 7 traits**: `Map` 16 (`Library/Map.fsi:24-27`, `comprises { ... }`; component `Library/Map.fss:31-34`, `comprises {NodeMap[\Key,Val\], EmptyMap[\Key,Val\]}`; `getter isEmpty():Boolean` bodiless at `Map.fss:34`, defined `= true` at `:223` in `EmptyMap` and `= false` at `:275` in `NodeMap`); `Set` 15 (`Library/Set.fss:25-27`, `NodeSet`, `EmptySet`); `Treap` 5 (`Library/Treap.fsi:14-15` `comprises {...}`, `getter isEmpty(): Boolean`; `Treap.fss:23-24`, `comprises { NonEmpty, Empty }`, defined at `:71` and `:101`); `RuntimeValue` 2 (`ProjectFortress/demos/DynamicSemantics.fsi:18`, `.fss:20`, `comprises { Val, FnValue }`); `ObjectOrTraitType` 1 (`Library/Reflect.fsi:76` `getter typeComprises()`, `Reflect.fss:110`; `comprises {ObjectType, TraitType}`); `ReadableArray1` 1 (`Library/FortressLibrary.fsi:1398`, `.fss:2032`, `subarray`); `Comparison` 1 (`ProjectFortress/not_working_library_tests/ComparisonLibrary.fsi:30`, `.fss:64`, `opr <`).
- Not every listed type defines it: `QQ` 4 (`FortressLibrary.fsi:370-376`, `getter isNaN`, `getter isInfinite`, `numerator(self)`, `denominator(self)`; `comprises { Ratio, AnyIntegral }` at `FortressLibrary.fss:521`), `IntMap` 1 (`check()`), `GenericType` 1 (`apply(args:Type...)`).
- Not settled by the script: `Number`'s `opr juxtaposition` (1).

The other 152 A members are in traits with no `comprises` clause (as `Closeable`, `Heap`).

### 4.4 Today (`HEAD`, `1011ad7cc2`)

| | members | component files |
|---|---|---|
| A | 117 (was 200) | 35 |
| B | 471 (was 340) | 34 |

- The interpreter's library fell from 153 to 66 A members (`FortressLibrary.fss` 56 to 1, `RangeInternals.fss` 16 to 0, `List.fss` 9 to 0, `Stream.fss` 7 to 0), its B rose from 154 to 284: the revival wrote `abstract` on the api's side. `Library/FortressLibrary.fsi` holds 88 lines that begin with `abstract` at `a874948ac` and 174 at `HEAD`; the commits are `031c38bbcf` (2026-10-23, "FortressLibrary's api states its component's members"), `8dd64e8fca`, `c8e013fafa` (2026-10-24, "String's api writes abstract on its bodyless and undeclared members") and `cc47b637d8` (2026-10-30). The components that write `abstract` themselves in A: 0 of 117 (5 before).
- The prelude: A stays 0; B 76 (was 82; the revival rewrote the prelude's number types, e.g. `75f9f2fbf4` 2026-11-18, `2a969fed6e` 2026-11-24).
- The traits with a `comprises` clause among the 117 A members: 43 members in 9 traits (41 of them with all listed types defining: `Map`, `Set`, `Treap`, `RuntimeValue`, `ObjectOrTraitType`, `Comparison`, and the revival's `Q`); the `QQ` and `ReadableArray1` members left A with `FortressLibrary`'s. The new A member in a test is R-770's own: `ProjectFortress/compiler_tests/XXXApiFunctionalMethodOfComprisedObject.fsi:4` `num(self): ZZ32` in `trait Q comprises { R }`, `.fss:6`, with `object R` defining it (`.fss:8-9`). Others added by the revival: `Library/FortressLibrary.fss:465` `RR64`'s `opr juxtaposition`, `ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:146` `RR32`'s, `ProjectFortress/test_library/ApiPostfixExponentOpLib.fss`, `ProjectFortress/demos/GenomeUtil2d.fss`.
- The revival's B tests: `compiler_tests/ExportAbstractMemberBodylessApi.fsi:5` `abstract`-restated bodiless, `ApiTraitMethodNotFirstApi`, `TraitTableApiTraitApi` and `test_library/TraitTableApiTraitWalkApi` (with `abstract` written in the component).

So by the count: the team's compiled-path libraries wrote `abstract` on the api for each member whose component declaration has no body (82 B, 0 A in the prelude), the interpreter's library, never export-checked, wrote both (153 A, 154 B), and the revival moved the interpreter's library toward the first way (A 153 to 66).

## 6. The 2012 restart and the papers

- `Documentation/Specification/Prose/Language/components.tick` (the restart's chapter on components, 12 lines): the copyright header and one line, `\newchap{Components and APIs}{components}`. Nothing on what satisfies an api declaration. The restart's other Prose files hold no sentence on exports or `abstract` in an api; `Documentation/Specification/Data/fortress-keywords:28` lists `export`; `Prose/Language/overloading.tick:107` ("must satisfy the overloading rules") is about overloading. The only commit that git holds for `components.tick` is the seam snapshot `5a68404fdf` (2012-07-19, David Chase), so git dates it no closer.
- `Papers/Dispatch/body.tick:1022-1030` (the dispatch paper of Steele, Chase, Allen, Luchangco and Ryu, `Papers/Dispatch/main.tex:43-47`; `SteelePOPL2011.pdf` in the folder; the file's history is cut at the seam, the earliest dated commit of the folder is `aa0885ab50`, 2011-04-08, Guy Steele, "version of dispatch paper for OOPSLA submission"): "Each component contains definitions of traits, objects, top-level functions, and top-level variables, as well as (abstract) declarations of top-level functions. ... A component may export one or more APIs; in order to export an API, a component must provide a (concrete) definition corresponding to every declaration appearing in the API. (A Fortress component can ``provide'' a definition either by containing an actual definition or by importing it from another API; for present purposes we will require that the component itself contain the definition.)" Its example (`:737-752`) is an api `IntegerToString` declaring `trait ZZ getter asString(): String end` and a component that defines it with a body. The paper's rule is a definition for every declaration, with no word on `abstract` in an api and none on `comprises` in one. The same paper's trait text: "Traits may also contain (abstract) method declarations" (`:169`), "A trait declaration may contain declarations and (when within a component) definitions of dotted methods and functional methods" (`:1035-1036`).
- `Papers/Implementation/MethodMapping.tex:146` says only that static parameter names should match "between the api's declaration and the components definition of the same generic function". `Papers/Types` and `Papers/Welterweight` use `comprises` for the type system and say nothing on apis (`grep -rn -i "comprises" Papers/Welterweight/*.tick Papers/Types/*.tick`: exclusion and grammar figures).
- `Papers/Dispatch/body.tick:612`: "Each API must be exported by exactly one component."

## 7. R-770's history and its test

The row now (`facts-extract.sh 'R-770'`): `CONTESTED`, class implementation gap (checker), spec citation `basic/components/source-code.tex`, "Export Statements", found by "climb batch 17 rung C's skeptic", notes ending: "It turns on whether a declaration without a body satisfies: the section's note 2 lets a `comprises` trait whose listed types define it; `apis.tex`'s "matching definition" asks a definition; "Import Statements" does not bear. Workaround: `abstract` on the api's declaration."

Its six earlier lines (`facts-extract.sh 'history:R-770'`, `fortress-gap-ledger-history.md:6021, :8169, :11421, :11505, :15195, :20337`):

1. The row's first line (history `:6021`): `NEGATIVE-VERIFIED`, citing `basic/traits.tex`, "Method Declarations"; the compiled checker's message "There are multiple declarations of num with the same parameter type" for an api whose trait `Q comprises { R }` and object `R extends Q` both declare `num(self): ZZ32`; the cause read in the overloading check's `toFunctionArrows` (an api's set reads every functional method, a component's leaves out an abstract one that a subtype implements); workaround "leave the object's declaration out of the api".
2. `:8169`: sibling 815 added; "Without an api, compiled, `num(R)` on the object dies at run time (row 815)."
3. `:11421`, `:11505`: line numbers moved to `c124c6b65`; the second says the compiled call runs without an api.
4. `:15195`: the refusal's message changed to "Unmatched declarations ... due to different method num" and the cause moved to the export check: "the export check, which runs after it, matches no member of the component's `Q` with the api's `num`, 'Asbtract method num ... is not declared in the API' (`ExportChecker.scala:791-800`, `:829-850` at b5a758846d); untraced further. The same at b5a758846d without a `comprises` clause".
5. `:20337`: citations rewritten as R-N.
6. The current line, which is the first to cite `AbstractDesugarer.java:42-45` and `equalMember`, and the first `CONTESTED`: `500cfd04c1` (2026-12-08 01:20:40 +0000, author Claude, "In the compiled checker, read a redeclared dotted method's receiver as its declaring type, read an override under a conditional extension's bound, and check each object expression as a provider"), climb batch 38b rung O; the rung's report, `explorations/compile-ladder/rung-checker-overriding-export/REPORT.md:81`, "R-770: not small", gives the cause, four probes (a dotted method, the object's declaration left out, no `comprises` and no object, `abstract` on the api) and says "R-770 reported not small, its test left as on the base ... Ways not taken: note 2 built in the export check ... (reaches past `handleOne`, and turns on a question for the curator); the test's api respelled with `abstract`, which passes today and would test nothing of the row." The question became review-queue item 636 (`explorations/coordinator/review-queue.md:127`, `:199`).

The test, `ProjectFortress/compiler_tests/XXXApiFunctionalMethodOfComprisedObject.test`, with `.fsi` and `.fss` beside it:

- Added in one commit, `091ec54dfd` (2026-10-17 17:46:38 +0000, author Claude), "The compiled checker takes a left-out return type from the api declaration of the function's own parameter types, names an object as an object, reads a component's abstract functional methods in its top-level set, and infers a size written with a static parameter". Its body: "Climb batch 17, rung C (wip/rung-checker-four-rows, 933138744..94e540098), composed from the branch's net change with the skeptic's expected failures for rows 768 to 770 ... ledger rows 767 (NEW-C-1) to 770 (NEW-C-4) added". So the test is the rung's skeptic's, the first line of the row is the skeptic's finding (NEW-C-4), and the commit is the coordinator's composition. Git does not record which session wrote the test.
- Its three lines then: `tests=XXXApiFunctionalMethodOfComprisedObject`, `compile`, `compile_err_contains=There are multiple declarations of num with the same parameter type`. The `.fsi`: `trait Q comprises { R }` with `num(self): ZZ32`, `object R extends Q` with `num(self): ZZ32`. The `.fss`: `trait Q comprises { R }` with `num(self): ZZ32`, `object R extends Q` with `num(self): ZZ32 = 1`, and a `run()` that asserts `num(q)` is 1. Its comment: "An api's object that declares the abstract functional method of the trait comprising it, with the same parameter type, declares that one method, not a second declaration with the same parameter type (traits.tex, section "Method Declarations")." (cited as `traits.tex`, not the export section.)
- Changed once: `da5f707779` (2026-11-24 05:42:01 +0000, author Claude; climb batch 36 rung K) gave the test a first line, "# An api whose trait and the object that it comprises both declare a functional method of one name compiles.", and the expected message "due to different method num".
- Today the test is an expected failure (the `XXX` name): `compile` is expected to succeed, and the compiled export check refuses with "due to different method num".

## What the history does not show

- Who wrote note 2 and when before 2009-11-06; whether the 2009 checker was meant to build it (it never read a clause's listed types); why note 2 was left in a `\note` and not in the text.
- Who wrote the "matching definition" paragraph; whether "definition" there meant a body or a declaration at the header (the paragraph's own words: "with the same name", "includes definitions for all declarations other than the methods or fields declared abstract").
- Why Tristan King's `9f26d81d64` changed `ignoreAbstract` from true to false (the message is "Bug fix: enforcement of abstract"); what failed; the commented block in `equalMember` is the only trace of a second way (the check marking the component's bodiless methods itself).
- Who wrote `AbstractDesugarer.java` (Chase committed it, King's commit calls it).
- Whether any team test ran an A member through the compiled export check and accepted it: none found; the two `compiler_tests` A hits are a disabled expected-error fixture and a component no test names.
- The script's limits: a line scanner, so a member split across lines in an unusual way, an operator named with `=` in an unusual place or a trait declared inside an expression would be missed or mis-read; the counts are of its reading of the sources, not of a run.
