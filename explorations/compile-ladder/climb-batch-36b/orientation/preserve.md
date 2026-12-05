<!-- The orientation workflow's preservation check, update mode, for climb batch 36b: each admitted change (A to D) against the new orientation.md, its sources and its named destination; two failures, one root: the compiled path's spelling of the conversion into RR64, against the prelude, is in neither file. -->

# Preservation check: climb batch 36b

**Inputs.**
- The old part: `.claude/skills/fortress-repo/references/revival-changes.md` at `6895901c3` (34,447 bytes).
- The new text: `orientation.md` in this folder (34,301 bytes).
- The plan: `admission.md` in this folder.
- The sources:
  - F-324, F-342, P-165, P-173 and F-109, each read whole with `facts-extract.sh`.
  - `explorations/coordinator/climb-batch-36-review.md:132-133`.
  - `explorations/coordinator/CLIMB-BATCH-36.md:850`.
  - `explorations/reviews/batch-36b-review.md:48`, `:335`, `:338`, and Part 4.
  - `explorations/coordinator/PLAN-history.md:3600`.
  - `explorations/compile-ladder/rung-as-rr64-getter/SKEPTIC.md:28`.
  - `Library/FortressLibrary.fsi`, `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi`, `tests/expTest.fss` and `tests/AsRR64GetterWalk.fss`.
- No probe was run.

## Failures

### 1. Change B drops the compiled path's limit on the conversion into `RR64`. It reaches neither the new text nor its named destination.

**Old** (`revival-changes.md:112`):

> The one library departs: each declares `asFloat(self): RR64` instead, so write `asFloat(x)` (F-324). Until the switch-over, the compiler's prelude has no `asFloat` (`compiler.md`).

**New** (`orientation.md:112`): both sentences are cut, and nothing marks the prelude. The paragraph now reads:

> Each of the eight number types converts into `RR64` by its own getter, `x.asRR64`. [...] To compare values across types at known types, write `x.asRR64 = y` for an `RR64` `y`.

Cutting `asFloat` is right (F-324). The scope distinction went with it: the one library's form is not the compiled path's until the switch-over. The old sentence carried that distinction, and its pointer `(compiler.md)` sent a worker to the prelude's form.

**The named destination does not hold the rule.** The admission (its "Outside the orientation", item 2, and its B, second bullet) makes `compiler.md:144`, "Traps of the compiled path", the home of this limit. Opened at `6895901c3`, that file reads:

> Write `i.asRR64` for a `ZZ32` value `i`. The prelude has no `asFloat`, and no `isInfinite`.

That is the refused form. `climb-batch-36-review.md:133` gives the true limit:

> The prelude declares `asRR64()` as a method, on `ZZ32` and `NN32` only (`CompilerBuiltin.fsi:268`, `:327`). Compiled against the prelude on this tree, `c: RR64 = i.asRR64` for a `ZZ32` is refused, 'ZZ32 has no getter called asRR64', and `n.asRR64()` for a `ZZ64`, 'No such method ZZ64.asRR64.' So after rung F the two paths spell the conversion differently until the switch-over.

F-109 and `batch-36b-review.md:48` agree with it. Today that limit is in neither file.

**The sources put it at `:112`, not only in `compiler.md`.**
- `CLIMB-BATCH-36.md:850` gives `compiler.md:144` the prelude's form `i.asRR64()`, and adds: "The passage rewritten at `references/revival-changes.md:112` says so too."
- The review's rewrite of `:112` (`batch-36b-review.md:335`) keeps the limit: "until the switch-over the prelude declares a method `asRR64()` on `ZZ32` and `NN32` only (`CompilerBuiltin.fsi:268`, `:327`), so there `i.asRR64()`".
- The orientation already states the prelude's getter limits for the sibling conversion, P-161's integer getters, at `:110` ("Until the switch-over, the compiler's prelude has only these getters: ..."). By `:7`, a worker reads `:112`'s silence as "no limit".

**Consequence for a worker.** A worker on the compiled path against the prelude follows `:112`. That is `fortress compile` without `FORTRESS_LIBRARY=one`, as the compiled suites run.
- He writes `x.asRR64`, or `x.asRR64 = y`, at any of the eight types.
- It is refused statically: 'ZZ32 has no getter called asRR64', or no member at all on the other six.
- The pointer to `compiler.md` is gone. If he finds `compiler.md:144`, it prescribes `i.asRR64`, which is refused too.

It is not silent, but the skill now teaches two wrong spellings and gives the right one, `i.asRR64()` on `ZZ32` and `NN32` only, nowhere.

**Fix.** Either of these:
- Install B only together with the rewrite of `compiler.md:144` (admission item 2), in one install.
- Keep one sentence at `:112`: "Until the switch-over, the compiler's prelude declares the method `asRR64()` on `ZZ32` and `NN32` only, so there write `i.asRR64()` (`compiler.md`)."

The second also settles failure 2.

### 2. Change D's example says more than its sources: it drops their scope to walk and the one library.

**Sources:**
- F-342: "`(2.5).asRR64` is `RR64`'s, and `(1/256).asRR64` is `QQ`'s ... (F-339; `tests/expTest.fss`, a team test that passes compiled against the one library)".
- F.worker.3 (`PLAN-history.md:3600`): "walk and the compiled checker under the one library both accept a getter on a numeral receiver, `(2.5).asRR64`".
- The rung's skeptic (`SKEPTIC.md:28`, NumGet): "Walk new and old, and compiled new and old under the one library, each print ... `asRR64 2.5`".

**New** (`orientation.md:97`):

> So `n = 3000000000` is a `ZZ64`, `Cell(0.5)` is a `Cell[\RR64\]`, and `(2.5).asRR64` runs `RR64`'s getter.

The sentence names no path. The same paragraph marks its other path difference: "a `ZZ64` under walk, and raises an error on the compiled path (R-962)". Against the prelude, `RR64` declares no `asRR64`, since `CompilerBuiltin.fsi` declares it only at `:268` and `:327`, on `ZZ32` and `NN32`, as a method. So the example's line does not compile there. This follows from the declarations; it was not probed here.

The clause "a receiver" holds on every path:
- F-342 types the numeral types "under both libraries";
- `climb-batch-36-review.md:132`: against the prelude, `c: RR64 = (3).asRR64()` compiles and prints `3.0`.

Only the example's getter is limited.

**Consequence for a worker.** He copies the example into a compiled test against the prelude, and the compile is refused. He may then take the refusal for a defect of the receiver rule, which is the reading that F.worker.3 filed and that D exists to prevent.

**Fix.** Failure 1's sentence settles it, as long as it says that the prelude has no getter `asRR64`. Otherwise, scope the example: "and, under walk and the one library, `(2.5).asRR64` runs `RR64`'s getter".

## Checked and kept

**The whole file.** The new text differs from the old part at four lines only (`:93`, `:97`, `:112`, `:116`, by `diff`), and no `asFloat` is left in it. `git grep -w asFloat -- Library ProjectFortress/LibraryBuiltin` prints nothing.

**A** (`:93`, F-324). "no `asFloat`," is cut, as admitted.
- The rest of the list stands: "no getters, no `asString` and no `=` with a number type".
- The admission's scope note is kept: D is not widened to the numeral type, so a coercion's parameter `x: NaturalNumeral[\n, r, v\]` still has no getters.

**B** (`:112`, F-324 and P-165).
- The departure sentence and its `(F-324)` are cut, as admitted. By `:7`, a cited F-N would mark a departure that no longer exists.
- `x.asRR64 = y` is P-165's own words ("otherwise the program writes the conversion, `x.asRR64 = y`") and F-324's ("a written `x.asRR64 = y`").
- The rest of the paragraph is unchanged and still true by F-324:
  - nothing callable on `T extends Number`;
  - `=` only through a coercion, else `SEQV` and `false`;
  - `u = 0` on both paths;
  - `h = 0.5` under walk;
  - one declaration for each number type in generic code.
- The prelude sentence's cut is failure 1.

**C** (`:116`, F-324). The new words are "the one library's getter `asRR64`, as `s.asRR64 / n.asRR64`".
- `ZZ64` declares `getter asRR64(): RR64` at `FortressLibrary.fsi:664`, in `value object ZZ64` (`:649`).
- "the one library's" keeps the scope, since the prelude's `ZZ64` declares no conversion into `RR64`.
- The paragraph's "Until the switch-over" sentence on `/` stays.

**D** (`:97`, F-342 and P-173).
- "a receiver" is in F-342's list of places that fix no type. P-173 covers walk ("no declared type", and a dotted call's receiver has none: `batch-36b-review.md`, Part 4).
- The admission's caution is kept: nothing says that the compiled run prints.
- The example's scope is failure 2.

**`sources-mapping.md`.** Each of the seven lines of `references/sources.md` that it names as superseded holds the words that it quotes: `:845`, `:1091`, `:1235`, `:1273`, `:1559`, `:1571` and `:1593`.
- The `compiler.md` source line `:1548` ("the prelude has no `asFloat` and no `isInfinite`") is not named. It belongs to item 6 of the admission's "Outside the orientation", not to this text.

**An observation, not a preservation failure** (for the cold read). D's correction stands at `:97`, three paragraphs after the sentence that F.worker.3 misread, `:93`'s "a numeral type has no getters", which is unchanged. The admission chose this on purpose, since `:93` speaks of the numeral type (case 32). Whether a reader joins the two passages is the cold read's question.

**Outside this check:** the regression keys that the admission names as made wrong (cases 5, 23 and 26) belong to the quiz author.

## Count

- 4 admitted changes (A to D), carrying 3 entries (F-324, P-165 and F-342), with P-173 as D's ground.
- They hold 7 claims: A, 1; B, 3 (the departure cut, the prelude sentence cut, `x.asRR64 = y`); C, 1; D, 2 ("a receiver", the example). All 7 were checked against their sources, and the one claim that moves out of the orientation was checked in its named destination.
- 2 failures, from one root: the compiled path's spelling against the prelude.
