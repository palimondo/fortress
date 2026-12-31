<!-- What the reader of the probe members, methods rung, found, 31 December 2026: the attacks and their programs, each finding with its output, the repairs with their commits and tests, what stays open, what XXX6an.test and XXX6m.test must say beside probe/test-tracks, and what in record.md and REPORT.md no longer holds. By an Opus reader. -->

# Members, the methods rung, read

I read `d944027a41` of `probe/members`. My commits are on `wip/read-members`, from there.

**Ready, with my commits.** Without them it is not. One program that `main` refuses compiled and died at run time; two that `main` runs were refused, one of them without a word; two that must be refused were taken; and one crashed the code generator. Both libraries compile on the end of the branch, and their class files are those of the rung but for one.

The programs are in `programs/reader/`. "Before" is `d1bbbfa4ca`, "the rung" is `d944027a41`.

## Findings, mended

By weight. Each test was seen to fail on the rung, in the way named here.

| | what was wrong on the rung | program | test, repair |
|---|---|---|---|
| 1 | A call on `self` compiled and died at run time | `SelfListed` | `67e206f599`, `d3713011e9` |
| 2 | A refused compile looked like a success | `circ2/` | `dbc83c5c8a`, `0d1eb9099e` |
| 3 | Two declarations that no rule orders were taken, by the order of the `extends` entries | `PathCond` | `d4c100412f`, `174924974d` |
| 4 | The code generator crashed at a method that a supertype has only under a condition | `CondBody` | `3d56340b00`, `5b5b1b9e83` |
| 5 | An override was no override if an imported trait has it as a functional method | `fm/FmImp` | with 2 |
| 6 | An abstract declaration counted as implemented by one that is itself replaced | `BehindFm` | `0061790028`, `14186d544c` |
| 7 | A return type was no longer inferred | `CondInfer` | `d75b1a2689`, `5f575c9fa2` |
| 8 | The check took a time exponential in the conditional entries of a type | `ManyCond` | none, with 3 |

**1. `self` in a closed trait.** Where the trait declares the name too, at other parameters, and a listed type has the declaration that the call chose, the code generator still cast to the trait. The checker had begun to accept such calls, so what `main` refuses became `NoSuchMethodError` at `Wrap.label1` in the running program. Also on a variable or a `typecase` binder that has the type of `self` (`SelfTypecase`), and in a generic trait (`SelfListedGeneric`). Now the call goes to the owner of the chosen declaration. Test: `ComprisesSelfGetterCompiled`.

**2. The empty refusal.** Two components import each other. `PotApi` declares `trait Pot` with `puts(self, x: Fruit)`, and imports from `ExtraApi` only the trait `Extra`, which has its own `puts` in place of that one. The call `puts(Z, Lemon)` in `PotApi`, `Z` below `Extra`, then had no candidate: the replaced declaration was thrown out, and the replacing one is not in scope. An application error without reasons has an empty text, and `Shell` does not count an error with an empty text. So:

    $ fortress link UsePot.fss      (prints nothing, exits 0, writes no class)
    $ fortress run UsePot
    Could not load UsePot

Before, and under walk, it prints `Extra Extra`, `PASS`. Now a replaced declaration leaves a call only where a declaration in its place is among those that the call offers (`Members.isNamed`, which was `has`). `wide/WUse` holds the same with wider parameter types, numerals, type variables and generic traits; all run the override. Test: `OverrideOfImportedTrait`.

**3. A way under a condition beside a way without.** `object Ax[\T\] extends { Mid, Base where { T extends Shown } }`, where `Mid` extends `Base` and overrides its `kind` with a wider parameter. At `Ax[\Yes\]` the object has both declarations, and neither is more specific. Before, and under walk, the object is refused by the Meet Rule. The rung took it, and refused it with the two entries the other way round (`PathCond2`). A use then said 'Ambiguous method invocation'. The table left out a condition to a type that another way reaches without one, though the one way can have the method replaced and the other not. Test: `XXXOverrideInheritedThroughOtherSupertype`, `W` and `Z`.

**4. A bare call in a body.** `tell()` in a member of `Bx[\T\]`, where `Bx` extends `Celled[\T\]` and only `Celled` extends `Shown`, under `where { E extends Shown }`. The checker took it, and the compile ended in 'Can't find the owner of tell'. Nothing around the member says that the condition holds (`basic/trait-parameters.tex`, "Where Clauses": only the type's own entries' conditions hold in its members), and `self.tell()` there was refused already. Now both are: 'No such method Bx[\T\].tell.' Before and under walk the program ran. Walk's half is R-774's kind. Test: `XXXCondExtendRefuseChecker`.

**5. Functional methods of imported traits.** The choice asked for the declaring trait by its name without its api, found none, and kept each replaced declaration. So the rows R-694, R-1655, R-1760 and R-1817 ended for dotted methods, and for functional ones only inside one component. `adds(Obj, 3, 4)` with an imported `Obj` still said 'Ambiguous coercion in call to function adds', as before the rung. Now it runs. Test: `OverrideOfImportedTrait`, `Goose` and `GooseOf`.

**6. Behind a replaced one.** `E` declares `g(self, other: ZZ32)` abstract, `E2` gives it a body, `E3` overrides that with `Number`. A trait that extends `E3` and `E` has `E`'s and `E3`'s, and nothing on their meet. The rung took it, since `E2`'s stood before `E`'s. Before and under walk it is refused. Test: `XXXOverrideInheritedThroughOtherSupertype`, `U`.

**7. Inference.** 'The return type for dotted could not be inferred', for a member without a return type whose body calls what the type's own conditional entry brings. Before, dotted calls and getters were inferred, and functional ones were not. Now all are. Test: `CondExtendDottedMemberCall`.

**8. Time.** Each name was read under every union of a type's conditions. A name is now read only under conditions that bring a declaration of it which the type does not have yet. Processor time of a compile, one run each on the loaded machine: at 12 entries 15.6 s, now 7.6 s, before 8.1 s; at 14 entries over 60 s (stopped), now 7.5 s, before 8.6 s. Where each of the entries brings a declaration of one and the same name, every union is still read (`SameCond`, 10 entries: 14.9 s, before 12.8 s).

## What I ran

On `174924974d`:

- Both libraries compile (`library-build.sh`). Against the rung's class files (`library-same.py`): the prelude, 588, none differs; the one library, 3544, one differs. `FortressLibrary$QQ$DefaultTraitMethods` calls `isNaN` at `Ratio`, which declares it, and not at `QQ` (finding 1).
- 151 `.test` files of `compiler_tests/`, 230 cases, all as expected: `Comprises*`, `Cond*`, `Override*`, `FunctionalMethod*`, `OprParam*`, `Getter*`, `WhereClause*` and their like, plain and `XXX`.
- 67 `.test` files of `one_library_tests/`, 144 cases, all as expected, chosen by the same words, with `List`, `Equality` and `Fill`.
- Not run: whole suites, the gate, the count stage, `plan-versus-table.sh`. `CodeGen` asks the table what it asked before, and the libraries' classes are the same.

## What stays open

**A type that extends a conditional trait at itself overflows the stack in the checker.** `trait Celled[\E\] extends { Shown where { E extends Shown } }`, `object InCell extends { Shown, Celled[\InCell\] }` (`CondLoop`; `CondLoop3` without `Shown` beside it). Whether `InCell` extends `Shown` asks the condition, which asks the same again. It does so on `d1bbbfa4ca` too, so it is not this rung's; R-1825 ended only the loops through type variables. Walk runs it. It has no row. The test that a row can cite: `XXXCondExtendAtItselfCompiled` (`0d97a5aadd`). The repair would be in `TypeAnalyzer.condition`: a question of a condition that is open already answers no, as for a type variable. I did not build it, because the open questions are part of the key of the analyzer's memo, and what that costs in the library's check has to be measured on a quiet machine.

**An error with an empty text is dropped by `Shell.compileWithErrorHandling`.** No program that I know reaches it since finding 2 is mended. The next one would again look like a compile that worked. An `ApplicationError` without reasons should have a text.

**Smaller, no change here:**

- `SelfDeep`: `self` in `Q`, which comprises `P`, which comprises `R`, has the methods of `P` and not those that every `R` has. It was so before.
- `CondNever2`: a bare `show()` in an object whose condition never holds says 'No such method O.show.', though a top-level `show()` is there. Name binding took the method. It crashed on the rung. `CondNever`: an abstract method under a condition that never holds must still be implemented, on all three. Both belong to the question of R-773.
- `GetterMethod`: `o.x()` on a getter is refused, and walk runs it.
- `WalkGenOver`: walk refuses an override that has a static parameter of its own, 'fails the Meet Rule'; compiled it runs. A sibling of R-1291.

## Attacked, and sound

Walk and the rung agree, or the rung is right where walk has a row: `CondKept`, `CondMany`, `CondDeep`, `PathDeep` (conditions at several depths); `UnionMore`, `UnionCond`; `Opers`, `OneInst`, `KindMix`, `Vara`, `TwoBounds`, `MethWhere`, `GenOver` (operators, varargs, two bounds, static parameters of a method, from inside other generic functions); `Naked`, `FmTop` (a method beside a top-level function of its name); `Asif` (crashed before); `WhereOver`, `WhereOverFm`, `WhereOverRet` (the overloading check under the type's own `where` clause, both ways: it takes what the clause orders, and refuses a wrong return type); `UseOrchard`, `NakedApi`, `UseHid`, `UseCondApi` (another component's traits, hidden overrides, a trait of the program with the name of one that is not imported); `two/` (as `circ2/`, without the circle). `ObjExp`: the object expressions refuse what they refused before.

## `XXX6an.test` and `XXX6m.test`, beside `probe/test-tracks`

Where both land, the two files are as they are on `main` and on this branch: they end with

    compile_out_equals=

and have neither the comment ('The checker prints its own workings …') nor `compile_out_contains=Domain () is not a subtype of BottomType`. The `compile_err_equals` text stays. `test-tracks` makes the harness heed the empty key, and on this rung it holds: `Compiled6.an.fss` and `Compiled6.m.fss` write 0 bytes on standard output, with the prelude and with `FORTRESS_LIBRARY=one`. **Git does not warn:** this rung does not touch the two files, so the merge has no conflict there (`git merge-tree`), takes those of `test-tracks`, and both tests turn red. Its `record.md` and `REPORT.md` name them as the reproducer of R-1799; that row ends, and its test is `XXXReabstractedMethodNotImplemented`.

## What a batch corrects in the worker's papers

- `record.md`, R-1071: "The code generator casts to the listed type only where the trait has no method of the name" was finding 1. It casts to the type that has the chosen declaration.
- `record.md`, R-694, R-1760, R-1817: they hold for functional methods of imported traits only with `0d1eb9099e`.
- `REPORT.md`, who asks what: `Members.has` is `Members.isNamed`; `OverloadingChecker` asks `readingsOf` too; `inherited` leaves out what comes under another type's condition.
- `REPORT.md`, class files: 5 of the one library differ from `d1bbbfa4ca`, with `QQ`'s.

## For the other branches

- **The second rung of `members`** goes on from `d944027a41` and works in `Members.scala`. It takes `isNamed` for `has`, and `readingsOf(name)` where it checks one name. Finding 1 is worth trying with `self` inside an object expression.
- **`dispatch`** lists `CodeGen.methodOwner` among the places that will ask its one order. `forMethodInvocation` now asks `methodOwner` for every call on `self` or on a variable of its type, so that place has more behind it.
- **`takes`** carries the two commits of R-1825 as they are; none of mine touches `TypeAnalyzer`.
- My commits add no conflict with `probe/takes` or `probe/dispatch`: `git merge-tree` names the same files with `d944027a41` and with my branch.
