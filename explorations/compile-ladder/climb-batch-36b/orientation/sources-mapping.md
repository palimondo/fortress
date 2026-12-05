<!-- The orientation update for climb batch 36b: for each changed passage of "Numbers", its sources and the lines of references/sources.md that it supersedes. -->

# Sources of the changed passages

The update changes four passages in "Numbers". It adds no section.

## A. "A numeral converts where it stands (P-173)", first paragraph

- Change: "no `asFloat`," is cut from the list of what a numeral type lacks.
- Sources: F-324. `git grep -w asFloat -- Library ProjectFortress/LibraryBuiltin` prints nothing.
- Supersedes: `references/sources.md:1235`, its "no `asFloat`".

## B. "`Number` declares nothing (P-165)"

- Changes:
  - The sentence on the one library's departure, `asFloat(self): RR64`, is cut.
  - The sentence "Until the switch-over, the compiler's prelude has no `asFloat`" is cut. Its true limit (the prelude's method `asRR64()` on `ZZ32` and `NN32` only) belongs to `compiler.md`, "Traps of the compiled path".
  - `asFloat(x) = y` becomes `x.asRR64 = y`.
- Sources: F-324, P-165. `Library/FortressLibrary.fsi:323`, `:414`, `:528`, `:592`, `:664`, `:734`. `ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:65`, `:131`. `tests/AsRR64GetterWalk.fss:24-37`.
- Supersedes: `references/sources.md`:
  - `:1091`, "each type's own `asFloat`" and "`asFloat(x) = y`";
  - `:1273`, "`asFloat` named as a functional method";
  - `:1571`, the one library's departure, `asFloat(self): RR64`;
  - `:1593`, "the compiler's prelude has no `asFloat`".

## C. "`/` on two integers answers a `QQ`"

- Change: `asFloat(s) / asFloat(n)` becomes `s.asRR64 / n.asRR64`, by the one library's getter `asRR64`.
- Sources: F-324. `ProjectFortress/demos/BiCGSTAB.fss:177`.
- Supersedes: `references/sources.md:845`, "`asFloat` for a `ZZ64`"; `:1559`, "`asFloat` named as the one library's".

## D. "A numeral converts where it stands (P-173)", third paragraph

- Change: the places where a numeral takes its default gain "a receiver", with the example "`(2.5).asRR64` runs `RR64`'s getter".
- Sources: F-342, P-173. `tests/expTest.fss:22`, `:24`. `PLAN-history.md:3600` (F.worker.3). `rung-as-rr64-getter/REPORT.md`, "Decisions", D3. `reviews/batch-36b-review.md`, Part 4.
- Supersedes: nothing.

## Fix round

- "`Number` declares nothing (P-165)" gains: "Until the switch-over, the compiler's prelude has no such getter: it declares the method `asRR64()` on `ZZ32` and `NN32` only, so there write `i.asRR64()`." Sources: F-109; `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi:268`, `:327`; `climb-batch-36-review.md:133`. It answers `preserve.md`, failures 1 and 2, and `cold-read.md` 2.5. It also scopes change D's example to the one library.
- "Numbers", first rule: "The compiler's prelude declares no `QQ`" now opens "Until the switch-over" (`cold-read.md` 2.2). No change of meaning.
- "A numeral converts where it stands", fourth paragraph: "It is a `ZZ`" becomes "A static argument is a `ZZ`" (`cold-read.md` 2.12). No change of meaning.
- The R-1016 bullet: "as `a = 0`" becomes "as in the comparison `a = 0`" (`cold-read.md` 2.11). No change of meaning.
- "still" is cut from "Walk still gives `Bottom`" and "is still read as a binder" (`cold-read.md`, section 3). No change of meaning.
