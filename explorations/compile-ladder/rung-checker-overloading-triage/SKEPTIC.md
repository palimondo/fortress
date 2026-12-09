<!-- Climb batch 39c, rung O's skeptic: what was checked of the rung's change and record, the programs run old code against new, the corrections committed, and the verdict. -->
# Rung O: the skeptic's check

One launch of this role. The worker's head: `fd5548e2d1`. The base: `229ff3c188`, whose code is the base build's `2f1b01c2d1` (`git diff --stat 2f1b01c2d1 229ff3c188 -- ProjectFortress Library build.xml bin` prints nothing). My commits: `4380efd4d9`, `e848aa450e`, `48af771cf3` (corrections), and this file. No commit of mine changes code, so nothing of mine was built.

## 1. The stages and the checker's time

The diff changes the checker's Scala, so I ran the count stage myself, from the base build and on the worker's head, in one session, nproc 4, Intel Xeon @ 2.30 GHz, JDK 25.0.5.1, each `time explorations/coordinator/tools/checker-count/run.sh $S/count/$N.txt $S/count/$N` (`S=<tree>/tmp/rung-checker-overloading-triage/skeptic`):

    base (/home/user/fortress-base39c, load 0.56):   real	1m15.120s
    head (fd5548e2d1, whose code is 19f229e8b6's, load 1.11):   real	1m19.006s

The worker's were 76.5 s and 86.3 s: the same size. My base table equals the worker's `base` table and my head table the worker's `change` table (`diff` prints nothing for either). Base against head, the tables differ in one row:

    < #shadow	matches the tracked StaticChecker
    > #shadow	STALE: ProjectFortress/src/com/sun/fortress/compiler/StaticChecker.java has changed since the copy was taken; refresh the copy and the checksum in run.sh

Every other row is equal: `#total 0`, `#locations 0`, `#crash none`. The two `run.txt` files, each tree's path replaced by `TREE`, are equal, and equal the worker's but for my shell's `_JAVA_OPTIONS` line. The stale row is the checksum on `explorations/coordinator/tools/checker-count/run.sh:70`; the shadow copy itself differs from the tracked `StaticChecker.java` only by its instrumentation, as at the base (`diff` of the two), and the tracked file's `sha256sum` is `db4c3a3b3ef728c4e49108afaf91eecb854b5967906e968bf9a8d7a2ca275b82`. The worker's edit of that line was refused by the session's permission check (transcript call `e1sS2p`, 19:45:49), and I did not try it again: it is left for the gather, since the gate's `checker_compare` reads a stale row as red (`explorations/coordinator/tools/gate-functions.sh:107-109`).

The stages' calls against the last change of code: the last edit of code is call `GPTwud` (19:45:35, the deletion), its build `UrTrxa` (19:46:13, ended 19:51:28), the count stage `3Ype4G` (19:51:48) and the distance stage `JTsrnk` (19:53:32). Both ran on the final code; the worker's distance table reads `#total 0`, `#crash none`, and `compare.sh` against climb batch 39b's gate prints `DISTANCE SAME   0`. The report's tables are those of the worker's head; I ran no stage after my commits, which change no code.

## 2. Test first, in the worker's transcript

- Call `P5qgS2` (19:29:43) echoed five 'Expected failure:' lines, then ran `junit.sh basefail` on the five new tests on the base's build: 'Invalid overloading of tint in component ExclusionExcludingBoundsBox', 'There are multiple declarations of m with the same parameter type: (Second)', '... of h with the same parameter type: U', '... of f with the same parameter type: T', 'Tests run: 10,  Failures: 10'. The first edit of code is `sAT7si` (19:32:11), its build `5zxo8w` (19:32:27). The fifth test failed as 'Saw failure, but did not satisfy compile_err_contains', where its line said 'Expected failure or exception, saw none': the harness prints that for an `XXX` test whose compile passes with an unmet key (`ProjectFortress/src/com/sun/fortress/tests/unit_tests/FileTests.java:406-410`), the same failure, the program compiling; REPORT.md section 2 gives the cause.
- The three tests changed after that run were seen red again on the old code through `old-fortress.sh junit`, each with its 'Expected failure:' line echoed first (`5cTXZj` 19:34:25, `Jo3oB9` 19:37:55, `nJvM5k` 19:42:07); the methods' pair at `SJwPD3` (19:40:12), and its deliberate run at `ThJ5pa` (19:41:53). The `fm` assertions added to `TraitMethodDiamondRedeclaredGenericCompiled` pass on the base (only `m` is refused there, `old-r1037.txt`); the test as a whole was red there.
- Passing: `ant testQuick` on the final code (`bng4sX`, 19:55:21), the lines REPORT.md section 2 quotes, and `ant testOneLibrary` 'Tests run: 157, Failures: 0'. `OneLibraryNumeralPowerTie` passes on the base: item 455 had no defect, as the worker says, the tie rule's condition having gone in `b190b8eb25`.

## 3. My programs, old code against new

Under `tmp/rung-checker-overloading-triage/skeptic/p/`, each compiled and run with the rung's build and with the old code (`old-fortress.sh` on the base build), and under walk on both where the table gives walk; all at `FORTRESS_THREADS=1`, the compiler's prelude. The rung touches no mutable state.

| program | old checker | new checker | walk (old = new) |
|---|---|---|---|
| `TraitBoundsExcl`: `tint` over `Box[\T\]`, bounds `A`, `B`, `A excludes { B }` | 'Invalid overloading of tint' | accepted, runs 'A', 'B' | 'A', 'B' |
| `TraitBoundsOverlap`: bounds `A`, `C` that do not exclude | refused | refused | refused |
| `ThreeBounds`: `A`, `C` and the object `Red` | three refusals | only `A` beside `C` refused | refused |
| `FboundExcl`, `FboundPlain`: `T extends Cmp[\T\]` beside `U extends K`, `object K extends Cmp[\K\]`, overlapping at `K` | 'Invalid overloading of g' | the same | loads: 'cmp', 'k' (NEW-O-4) |
| `ObjBoundOverlap`: the same with a plain trait `A` | refused | refused | refused |
| `DiaSingle` (one path) | 'Mid' | 'Mid' | 'Mid' |
| `DiaAbstract` (the top abstract, both orders) | 'multiple declarations of m ... (O)', '(P)' | 'Again', 'Again' | 'Again', 'Again' |
| `DiaThree` (three levels) | two refusals | 'Low', 'Low' | 'Low', 'Low' |
| `DiaGenericMethod` (`m[\S extends Object\]`) | '(O, S)' refused | 'Again' | 'Again' |
| `DiaNarrow` (the lower narrows `Object` to `String`) | two errors | 'Again' | 'Again' |
| `DiaSiblings` (two siblings redeclare) | 'multiple declarations ... (O)' | the same | 'B1' |
| `DiaSiblingsOwn` (`O` declares its own) | 'O' | 'O' | 'O' |
| `DiaMixedSelf` (`Again[\O\]` beside plain `Other`) | accepted, 'Other' | the same | 'Again' (NEW-O-3) |
| `WhereFm` (two generic functional methods bounded by `where`) | 'multiple declarations of hf' | accepted; code generator 'ClassCastException' as its header twin `HeaderFm` (R-724) | 'A', 'A'; `HeaderFm` 'A', 'B' (NEW-O-5) |
| `WhereOverlap` (`where` bounds `A`, `C` overlapping) | 'multiple declarations of q' | 'Invalid overloading of q' | refused |
| `WhereRetType` (narrower `where` arm returns `Object`) | two errors | the Return Type Rule's | refused |
| `WhereTraitParam` (condition on the trait's parameter) | refused | refused (not folded) | refused |
| `WhereReplace` (object redeclares a `where`-bounded method without it) | accepted, 'O', 'O' | 'Invalid overloading of m in object O' | 'O', 'O' (NEW-O-6) |
| `HeaderReplace` (its header twin) | refused | refused | refused |
| `WhereImplements` (`where` method implements header-bounded abstract) | refused | refused, 'has no concrete implementation' | refused (NEW-O-7) |
| `SizedEeLess` (`ee[\nat n\](x: Any)` beside `ee(x: ZZ32)`, `ee(5)`) | 2 | 2 | 2 |
| `SizedAlone` (`one(5)`, one sized declaration) | 'not applicable to ... NaturalNumeral' | 'Could not infer static argument nat n without context' | 'undefined variable [n]' |
| `SizedFixedByType` (size fixed by the expected type) | 'PASS' | 'PASS' | walk's `Vec[\BOTTOM\]` (no change) |
| `SizedWritten` (`ee[\7\](5)`, `ee("s")`) | 7, 2 | 7, 2 | 7, 2 |
| `SizedEeZZ64` (`ee(5)` beside `ee(x: ZZ64)`) | 2 | 2 | 'undefined variable [n]' (NEW-O-2) |
| `SizedEeRR64` (`ee(5)` beside `ee(x: RR64)`) | 2 | 2 | not run (NEW-O-2) |
| `SizedEeZZ64Var` (`ee(z)`, `z: ZZ32`, beside `ee(x: ZZ64)`) | 2 | 2 | not run (NEW-O-2) |
| `PlainZZ64Tie` (`ff(x: ZZ32)` beside `ff(x: ZZ64)`, `ff(5)`) | 1 | 1 | not run |
| `OverrideAfterWhereBoundWalk` (the list's new entry) | 'Invalid overloading of g in trait G', 'Invalid override of g' | the same | its `.test`'s refusal |

Commands: `diff.sh` beside them, which runs `timeout -k 5 120 <tree>/bin/fortress compile P.fss`, `bin/fortress run P`, and the same through `/home/user/fortress-base39c/explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base39c <tree>/tmp/old-caches`, and both walks. For example, `SizedEeZZ64`:

    == new compile
    rc=0
    == new run
    2
    == new walk
    com.sun.fortress.exceptions.ProgramError: SizedEeZZ64.fss:4:30:
    undefined variable [n]

The rung's verdicts each follow the rule they build: no instance is `Bottom` and bounds that meet only there exclude (P-48), without making excluding any pair whose bounds meet at a type (the F-bounded and plain overlaps stay refused); the lower redeclaration is more specific by its receiver (item 559), siblings staying refused (P-149); a `where` condition on a function's or method's own static parameter reads as its header bound (P-151), every `where` program taking its header twin's verdict. No loud failure turned quiet: each change either accepts a valid program, which then runs the declaration the rules name, or refuses at compile one whose compiled run died or ran an arm that walk does not.

## 4. Findings and their homes

1. **The numeral's refusal is narrower than the record said (NEW-O-2).** `ee(5)` beside `ee[\nat n\](x: ZZ32)` and `ee(x: ZZ64)`, or `ee(x: RR64)`, runs 2 on both codes: the attempt without coercion holds only the sized declaration's unfixed-size error, so the attempt with coercion is kept (`impls/Functionals.scala:1125`), and its candidate runs. By P-46 the numeral's choice is the sized declaration, which its default fits where the two are not ordered, and by P-40 the call is refused; for a `ZZ32` variable, P-46's "never changes which declaration runs when one already fits" gives the same. The rung's fix is right where the wider declaration takes the numeral at its default, as the section's `ee(x: Any)`; this sibling's fix changes which attempt every call keeps, with the numeral's tie read against an unfixed declaration, and is not small. Home: draft row NEW-O-2 in record.md, no reproducer (the checker accepts a program the rules refuse, which no gated test can hold while it shows). record.md's finding 4 and FACTS hand-over now name the limit (`e848aa450e`).
2. **A self-typed trait's dotted method is ordered by its self type (NEW-O-3).** The general form of R-1037's cause: `toMethodArrows` reads the receiver as the self type for every rule, where P-157 keeps the plain signature for specificity. The rung's `lowerByReceiver` reads the plain receivers only where two arrows tie, which is what the section asks; the worker named the general reading and did not take it (its decision 2). `DiaMixedSelf` shows the general form's defect: accepted on both codes, compiled 'Other', walk 'Again'. Home: draft row NEW-O-3, no reproducer, as R-1073.
3. **The `where` fold reaches the replace reading.** `ownStaticParamsApart` feeds `paramsWithoutSelf`, which `providedAndOverridden` reads, so `WhereReplace`, which the base's checker accepted, is now refused as its header twin is on both paths: right by P-151, and a program the checker now refuses. Walk loads it (NEW-O-6). The abstract-method check reads no such condition, on either path (NEW-O-7). record.md's finding 3 says so now.
4. **Walk's departures that my programs met:** `FboundExcl` loads (NEW-O-4), `WhereFm` runs the wrong declaration (NEW-O-5). Walk's overloading check and dispatch are climb batch 39c's rung V's in this run (R-713, R-1314), so a gated expected failure written now on the base could turn red on the merged tree for a reason no rung here can run; the rows say their tests are owed after V lands.
5. **`tests/OverrideAfterWhereBoundWalk.fss`** is refused at compile on the base's code too, so its joining the list is no change of this rung; REPORT.md section 8 and record.md finding 8 say so (`48af771cf3`).
6. **`XXXSizedArmUnfixableRefused.fss`'s comment** cited `overloading.tex`, "Overloading Resolution", which says nothing of a size that a call cannot fix (`Specification/basic/overloading.tex:291-`); the inference chapter lists such a size among what it does not describe (`Specification/basic/inference.tex:420-421`). The citation is gone (`4380efd4d9`); `junit.sh skcomment` after: ' Saw expected failure', 'OK (1 test)'.
7. **R-871's row compares the `pick` pair with its header twin, which the base accepts:** the worker's probe `GG5Uw8` (19:19:12) compiled `PickHeader` and ran 'named cat', 'int'. Only the `h` pair carried the defect; record.md says so.
8. **The skill's `compiler.md`, "The checker's gaps"**, states R-786's and R-1037's refusals, which the rung makes false; record.md quotes both with the true words.

The specification's sentences: `appendices/changes.tex:3273-3283` and `:6906-6909` are made false, as REPORT.md section 10 gives; `:6886-6889` (R-446) is not, `ee(a)` still reaching the sized arm by dispatch alone. No sentence names R-1037 or R-871.

The ledger: `ledger.py find --open --all` with 'Meet Rule', 'walk' 'bounds', 'self' 'dotted', 'sibling', 'passes over', 'unfixed', 'functional method' 'where', 'F-bound' printed no row holding a case above; each draft row passes `ledger.py check --rows` but for its number.

Names the rung adds (`noInstance`, `withDeclaredReceiver`, `declaredArrows`, `toMethodArrowsWithReceivers`, `lowerByReceiver`, `boundedStaticParameters`, and the seven test components) have no other declaration in `ProjectFortress/src/com/sun/fortress/` or the test folders.

## 5. Where I differ from the worker

- The worker's forCurator item on the count stage's checksum is a correction the gather makes, not a question of form; I list it for the gather.
- The worker's reserved point counts `OverrideAfterWhereBoundWalk` as a program the checker now refuses; it does not (item 5).
- The worker's "R-446's numeral form ... fixed" holds where the other declaration takes the numeral at its default (item 1).

## 6. Fixes

No fix of the change: its code does what its section asks, and the siblings above are rows of their own, each not small or another rung's. The corrections: `4380efd4d9` (a test's comment), `e848aa450e` (record.md: the limits, six draft rows, the skill's sentences), `48af771cf3` (REPORT.md and record.md on the listed program). None is contested.

## Verdict

approved
