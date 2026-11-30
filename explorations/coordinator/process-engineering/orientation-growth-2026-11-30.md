<!-- The review of the fortress-repo skill's orientation, `references/revival-changes.md`, from its consolidation at 6becc28f9 to today: its growth landing by landing, its passages sorted by kind with their ledger rows and the team's intent, the passages false today, the plan-35 inventory against today, and what the corrections of defaults alone would leave. -->

# The orientation's growth since 2026-10-22, and its content by kind

Read on `main` at `35886fe96` (2026-11-30 20:30 UTC). The orientation last changed at `1959157fb` (2026-11-24). Paths below are under `.claude/skills/fortress-repo/` unless they start with `explorations/` or `ProjectFortress/`. "L" is a line of `references/revival-changes.md` today. Nothing was built or run; I changed no skill text and no code.

The curator's decision of today (HELD.md:8, 20:0x UTC): the orientation stays a small part that every worker reads whole, and the admission test guards its growth. P-180: the work fixes defects, and the skill drops each passage that taught a worker to live with one.

## In short

Measured:

- The file grew from 15,792 to 34,495 characters (34,503 bytes; the brief's figure is bytes). That is +18,703 in 48 commits over 22 landings or follow-ups.
- 98 % of the growth (+18,279) came before 2026-11-23 11:52, when new traps were routed to the coordinator, not the skill (`403a0e60c`). Since then the net is +424.
- The cold reads added a net +4,722, a quarter of the growth.
- It cites 42 ledger rows: 37 `NEGATIVE-VERIFIED`, 1 `NEGATIVE-BOUNDED`, 3 `CONTESTED`, 1 `FIXED`. It teaches 3 more open rows without citing them (95, 729, 746), two defects that no row holds (both at L81), and three prelude limits that no row holds (L48, L89, L116).
- Of the plan-35 inventory's 54 entries in this file, 45 stand unchanged, 7 were rewritten, and 2 were removed. Batches 36 to 37b fixed none of the rows that the file cites.

Judged, by sentence (a passage can hold several kinds):

- (a) corrections of defaults: 20,689 characters (60 %).
- (b) workarounds and defect behaviour: 7,935 (23 %).
- (c) defects written as rules: 398 (1 %).
- (d) repeats of `SKILL.md` or another part: 2,457 (7 %).
- (e) history: 156 (0.5 %).
- (f) other (preface, legend, walk's mechanics, messages, terms): 2,514 (7 %).
- Headings 210, newlines 136.

The three largest findings:

1. A quarter of the file (b and c, 8,333 characters) is defect behaviour and its workarounds. 41 of its 42 cited rows are open. Under P-180 these passages are the ledger's work, not the orientation's.
2. The corrections of defaults alone are 20.7K, nearly twice the top of the 8K to 12K budget. About 9.6K of them serve one area (checker internals, a program's own number type, `Index` details) and belong in an area part. About 11K are needed by most workers; written tightly, they would fit the budget.
3. Five passages are false today: the `asFloat` sentences (L93, L112, L116) since climb batch 36b's `asRR64` rung (`dad1b1c96`), row 1052's sentence (L41, `FIXED`), and the `reflect` sentence (L85), which the record corrected at `35886fe96` today. And by the team-intent check, five (b) or (c) passages teach behaviour that the team built on purpose (rows 746, 1064, 923, 908 and 405), 1,080 characters.

## 1. The growth, landing by landing

Measured: the characters before and after each commit (Python's `len` of `git show C:FILE`). Judged: the few words on each.

Climb batch 21, 2026-10-23, +2,363:

- `f6f7de70c` 15,792 → 17,410 (+1,618): installs the update. Self-typed traits as two conditions; `self` in signatures (P-157); the new `Index` rule (P-156) with rows 805 and 806.
- `2d5820c89` 17,410 → 18,155 (+745), cold read: P-157's bounds sentence in the P-152 rule; the indexed type defined; a numeral at an `Index` parameter.

Climb batch 21b, 2026-10-24, +1,026:

- `98c104b30` 18,155 → 18,749 (+594): the "Until the switch-over" convention; an abstract functional method under the Meet Rule; the new "`/` answers a `QQ`" rule; rows 416 and 551 cited.
- `1c10695d7` 18,749 → 19,130 (+381), cold read: the Meet Rule defined; "do not fix it in the compiler's prelude"; `DIV`'s rounding; `asFloat` for `ZZ64`.
- `dab13f1ef` 19,130 → 19,181 (+51): "route C" glossed (record vocabulary).

Climb batch 24, 2026-10-31, +658:

- `ca542e07e` 19,181 → 19,773 (+592): the code generator emits no code for a `where` clause; row 867's death at run time; `NatReflect`'s two walls (row 307).
- `f00fd0c2b` 19,773 → 19,839 (+66), cold read: rewording.

Climb batch 26, 2026-11-06, +356:

- `d5cd3bc2c` 19,839 → 20,151 (+312): walk loads the self-typed pair, with two exceptions (later row 999); row 804's sentence out (fixed).
- `c242e4915` 20,151 → 20,195 (+44), cold read: wording.
- `c3df95aad` 20,195 → 20,192 (−3): "runtime" spelled one way, at the curator's word.

Climb batch 27, 2026-11-07 and 08, +3,952, the largest:

- `eb0dfd81a` 20,192 → 22,974 (+2,782): the new `SEQV` rule (P-168) with its bullets and examples; the Meet Rule beside the library's `+` (P-160); "`Number` declares nothing" (P-165); walk's printed numeral classes.
- `044e3fb29` 22,974 → 23,447 (+473), cold read: examples; walk's `FloatLiteral`; a `Cell` workaround.
- `e9f828f30` 23,447 → 23,749 (+302), follow-up: the spellings of `≣`, `≡` and `≠`; the object as a fix of the Meet Rule overlap.
- `4ccaeaaf5` 23,749 → 24,144 (+395), its cold read: functions under `SEQV`; row 184's workaround (`a <-> b`); string literals new under walk.

Climb batch 28, 2026-11-08, +1,302:

- `1baf51120` 24,144 → 25,113 (+969): the new integer-conversion rule (P-161), with the prelude's getters (row 349).
- `623d6912d` 25,113 → 25,446 (+333), cold read: each low-bits function's target.

The curator's comment of 2026-11-08, −109:

- `6ec749a8e` 25,446 → 24,983 (−463): walk's and the compiled path's numeral and string defects (rows 364, 578, 721, 943, 944, 945) moved to `interpreter.md` and `compiler.md`; P-171 and P-172 stated as rules.
- `6d7a9b1ad` 24,983 → 25,337 (+354), cold read: the `||` fold; row 923's question; the factories' sentence back.

Climb batch 29, 2026-11-09, +2,686:

- `523a69054` 25,337 → 27,684 (+2,347): numerals rewritten for P-173 and P-174 (numeral types, the places that fix a type, defaults, the exact fold); rows 962 and 387.
- `a41378d7a` 27,684 → 28,023 (+339), cold read.

Climb batch 29b, 2026-11-10, +1,086:

- `27cb304a2` 28,023 → 29,283 (+1,260): the numeral types' static arguments; a program's own coercion with a `where` bound (`Byte`); coercions do not chain; `u = 0` under walk (row 973).
- `a88795499` 29,283 → 29,109 (−174), cold read: walk's answers moved to `interpreter.md`.

Climb batch 30, 2026-11-13, +267:

- `8d7694dd4` 29,109 → 29,140 (+31): six sections rewritten in place, long paragraphs split.
- `f88205fc5` 29,140 → 29,376 (+236), cold read: "a behaviour that is not settled" defined; the prelude's infinity.

Climb batch 32, 2026-11-16, +1,686:

- `3a9bf9f86` 29,376 → 30,641 (+1,265): the new P-46 rule with rows 1016 and 1017; the reductions' static argument on both paths, with rows 1008 and 1007; row 663.
- `f01e68397` 30,641 → 31,062 (+421), cold read: examples with their declarations.

The curator's six held points, 2026-11-16, −16:

- `aa3709957` 31,062 → 31,061 (−1) and `220916891` 31,061 → 31,046 (−15): "Write every parameter type" reworded, then restored.

Climb batch 31, 2026-11-17, +1,071:

- `33ecda80a` 31,046 → 32,048 (+1,002): `self` at `X` runs compiled (row 695 fixed); three failing shapes with workarounds (rows 1050, 1051, 1052).
- `e64da5d94` 32,048 → 32,117 (+69), cold read: row 1037 added.

Climb batch 31b, 2026-11-17, +1,162:

- `ed05ab19b` 32,117 → 33,025 (+908): the number types as value objects (P-178), `QQ` over `Ratio`; the new rule that `Int`, `Long`, `Float`, `BigNum` and `UnsignedLong` do not exist (row 959).
- `efcb7f924` 33,025 → 33,279 (+254), cold read.

Climb batch 33, 2026-11-18, +9:

- `77a3dcd55` 33,279 → 33,257 (−22): rows 1050 and 1051 fixed, so their shapes and workarounds go; row 1070 stays; a `typecase` arm at an undefined name is refused (row 959 fixed); row 1064 added.
- `8952ab629` 33,257 → 33,288 (+31), cold read.

Climb batch 33b, 2026-11-18, +140:

- `4c5a5f121` 33,288 → 33,210 (−78): the opening reworded; an object below a prelude number type is refused (rows 866 and 1003 fixed).
- `f4d63205c` 33,210 → 33,306 (+96): row 1083 added.
- `52b7f33e6` 33,306 → 33,428 (+122), cold read: row 1083's example and workaround.

Climb batch 34, 2026-11-20, +659:

- `dc425262b` 33,428 → 33,949 (+521): row 1094's departure, with two workarounds.
- `86acf0407` 33,949 → 34,087 (+138), cold read.

The curator's five flagged passages, 2026-11-23, −16:

- `f4b33d0fa` 34,087 → 34,061 (−26): infinity by `import Constants.{infinity}` (the overflow trick out); the prelude sentences.
- `91dde58f8` 34,061 → 34,071 (+10), cold read.

Climb batch 35, 2026-11-23, +684:

- `ac72aee37` 34,071 → 34,521 (+450): F-N departures in the legend; rows 653 and 650 out (fixed), F-400's static refusal in; the `Byte` departure (F-341, F-342, F-347); `asRR64` with F-324's `asFloat` departure.
- `2dd2936b4` 34,521 → 34,755 (+234), cold read: row 1106; "the prelude has no `asFloat`".

Climb batch 35b, 2026-11-23, +390:

- `71d9fba7f` 34,755 → 34,779 (+24): `≡` and `≢` for booleans (row 184 fixed); the prelude's `===`; the scope of the `Index` bound.
- `abd58e52a` 34,779 → 34,916 (+137): row 1125's departure added.
- `7b7d4c1c5` 34,916 → 35,145 (+229), cold read: row 1125's example.

Climb batch 36, 2026-11-24, −650:

- `e6931853d` 35,145 → 34,458 (−687): row 1125's departure out (fixed); row 780's example out (moved to `interpreter.md`); the `Byte` departure out (fixed).
- `1959157fb` 34,458 → 34,495 (+37), cold read.

Climb batches 36b, 37 and 37b landed with no change to the file.

## 2. The present content, by kind

Judged: each passage's kinds. Measured: the characters, by sentence. A mixed passage gives its main kind first.

**Team intent.** For each (b) and (c) item I checked whether the code behind it is at the team's last commit `a874948ac`, and read its comment there. The marks:

- **[team design]**: team code made on purpose (a comment, a user-facing error, or the same choice across types, or the team's own tests rely on it). Not a defect.
- **[team, no intent]**: team code, but the comment says it is temporary, or it crashes.
- **[revival code]**: the code is not at `a874948ac`, so the behaviour cannot be the team's design.
- **[walk without types]**: walk runs without static types, the team's set-up that P-12 plans to end. Not a coding slip.
- **[prelude]**: a limit of the compiler's prelude, deleted at the switch-over (P-37).
- **[not checked]**.

The cut parent links stop `git log -S` at `5a68404fd` (2012-07-19), so the commit that wrote team code is not found.

### Opening

- L3 "This part gives the departures of revived Fortress from the team's Fortress…" (315): (f), preface.
- L5 "Each bold rule states the rule of this tree…" (559): (f) 276, a reading key.
  - (a) 118: "Most rules follow the team's later type papers (`Papers/`) over the specification's early text (P-26…)". Default: the specification is the authority. Mistake: following its early text.
  - (d) 165: "Question a rule only on new evidence" repeats `SKILL.md`, "When to explore". The Appendix I sentence repeats `specification.md`.
- L7 "A sentence that cites a ledger row states a behaviour that is not settled…" (1,050): mostly (d), 601.
  - The rules on how to test such a sentence repeat `tests-writing.md`, "How a defect is recorded".
  - "do not fix it in the compiler's prelude" repeats `compiler.md`, "The compiler's prelude, until the switch-over".
  - "search FACTS and POSITIONS … before you call a disagreement a conflict" repeats `SKILL.md`, "When to explore".
  - (f) 259: the legend for sentences that cite a row or start "Until the switch-over". It exists because the part holds (b).
  - (a) 190: "An old note, a team test and your training can be right about the team's walk and wrong here: the number types do not nest, fixed-width arithmetic does not wrap, and walk converts arguments."

### Dispatch and overloading

- L11 "Overloads may differ in their static parameters (P-45)." (586): (a). Default: as in Java or the Working Draft, overloads may not differ only in their static parameters. Mistake: refusing or renaming a valid pair (regression quiz, question 3). Area: the checker, walk's check, the library.
- L13 "Where a declaration has static parameters, exclusion is read over the whole tuple of parameter types (P-152)." (1,094): (a). Default: exclusion is read position by position. Mistake: an edit of the checker or of walk that refuses a valid pair. Area: checker internals.
- L15 "Walk chooses by declared parameter types, never by the order of the declarations." (421): (f), walk's dispatch mechanics, which `interpreter.md` owns. Its "never by the order" is what remains of row 1125's fix (e).
- L17 "Walk's load check is not the verdict of these rules." (344): (a). Default: what the implementation accepts is the language. Mistake: editing valid code to pass walk. It points to the defect list of `interpreter.md`.
- L19 "Two functional methods with equivalent parameter types are duplicates, wherever `self` stands." (205): (a). Default: the receiver's position tells two methods apart. Mistake: declaring both.
- L21 "both paths refuse an abstract and a concrete method with the same parameter types in one trait" (97): (a), weak. Java and Scala refuse it too.
- L22 "both paths refuse an object that inherits an abstract functional method from one trait and its body from another…" (200): (a). Default: Scala's linearization accepts it. Mistake: relying on the mixin.
- L24 "The Meet Rule asks for a declaration that covers the meet…" (1,145): (a) 886. Default: a trait's own operator stays with its trait, as in a Scala trait or a Haskell class. Correction: it overlaps the library's `+` between an array and a number (P-160); three fixes. Mistake: walk refuses the program at load, "fails the Meet Rule".
  - (d) 158: the first sentence repeats `SKILL.md`, "Fortress as a language".
  - (b) 101: "The checker refuses such a pair in one component, but accepts it against the library's `+` (row 918)." Row 918 NV. [not checked]

### Traits and objects

- L28 "The compiled checker applies the exclusion rule (P-43, P-97)." (436): (b) 192, "Walk does not apply the rule: it runs such a type, and refuses overloads on two instantiations … (row 416)". Row 416 NV. Also `interpreter.md:71`. The refusal is team code ("are unrelated (neither subtype, excludes, nor equal)", `OverloadedFunction.java:545` at `a874948ac`). But the team's later compiled checker accepts the pair (the row's notes), and P-97 takes the later word. So: a defect.
  - (d) 139: the first two sentences repeat `SKILL.md` ("No type may extend two instantiations of one generic trait").
  - (a) 105: do not copy the Working Draft's examples marked "Not allowed".
- L30 "A `comprises` clause speaks of values (P-60)." (548): (a) 450. Default: Java's `permits` or Scala's `sealed` names each direct subtype. Mistake: missing that several declarations together cover a meet.
  - (b) 98: "At load, walk checks extenders only against the clauses of the program's main component (row 551)." NV. Also `interpreter.md:86`. [revival code: `checkComprisesClauses` is not at `a874948ac`]
- L32 "`override` widens." (848): (a) 564. Default: a Java or Scala `override` replaces the inherited method at its own signature. Mistake: "a Java-style `override` in the library stops every program" under walk.
  - (b) 284: "The checker refuses such a redeclaration where an object reaches the method of a generic self-typed trait along two paths (row 1037…)". NV. Also `compiler.md:175`. [team, no intent: the team's message, but it refuses the generic case and accepts the plain one]
  - and "The code generator refuses some forms where static parameters take part (`compiler.md`, row 1106)". NV. Also `compiler.md:84`. [revival code; its message says "yet"]
- L34 "An object defines an inherited abstract method by bodies that together cover its parameter types (P-147)." (595): (a) 305. Default: Java needs one method at the exact signature.
  - (b) 171: "Walk skips this check for a generic object (row 665)" NV [revival code], and "The checker refuses a cover by several bodies where the abstract or a covering method has static parameters (row 725)" NV [revival code: `coveredByParts`].
  - (d) 119: a pointer to `interpreter.md` for the search's limits.
- L36, L38, L39 "In a self-typed trait the checker types `self` as the trait met with the implementing type." (399): (a). Default: in F-bounded code, as Java's `Comparable<T>`, `this` is only `T[X]` and needs a cast to `X`. Mistake: writing casts, or refusing `floor(self): I = self`. Area: the library and the checker.
- L41 "In `T`'s bodies, `self` has the intersection type of `T[\X\]` and `X`." (871): (b) 481.
  - "One shape fails the JVM's verification when its class loads … (row 1070). In that arm, bind `self` at the returned type" (214). Row 1070 NV. [revival code: `castToTypeBelow` is not at `a874948ac`; a `VerifyError`]
  - "For a generic object that lists `T` first in its `extends` clause, no test covers such a body (row 1052). Before a compiled program relies on one, write a compiled test of it." (267). Row 1052 is FIXED (section 3).
  - (a) 234: the first three sentences.
  - (e) 156: "A compiled body of `T` that returns `self` at `X` runs, also from an arm of a conditional or a `case` expression, a function expression or a local function." This is the story of rows 695, 1050 and 1051, all fixed.
- L43 "When the checker applies the overloading rules to a method of `T`…" (1,276): (b) 732.
  - "In a departure, the checker also reads the intersection where an object redeclares an abstract dotted method of `T` … (row 1094)", with two workarounds (637). NV. Also `compiler.md:173`. [revival code: `checkOverridingReturnType`]
  - "In two cases walk does not read `self` so, and its load check refuses the valid pair (row 999)" (95). NB. [revival code: `selfTypeParameter`]
  - (a) 229: the first two sentences, checker internals.
  - (f) 315: "the library's generic `+` and `-` between an array and a number are valid beside `AdditiveGroup`'s own" and "Walk reads `self` in the same way…". A fact of the library and of walk; what remains of row 804's fix.
- L45, L46 (122): (b), row 999's two cases.
- L48 "An indexed type's index parameter is bounded by `Index` (P-156)." (647): (a) 536. Default: an index parameter is unbounded, or any integer. Mistake: the checker refuses the library against the interpreter's library, as the count stage does.
  - (b) 111: "Until the switch-over, the compiler's prelude declares no `Index`…". No row. [prelude]
- L50 "Of the integer types, only `ZZ32` extends `Index`, and `Range` excludes `Index`." (572): (a) 557. A tuple of `Index` types is an `Index`, against the Working Draft. Area: library. (b) 15: "Two departures:".
- L52 (149): (b), row 805 NV, "the checker refuses a tuple expression at a parameter of type `Index`…". Team code (`checkApplicableWithoutInference`), but the tuple rule is the revival's (P-156), so the team had no intent here.
- L53 (131): (b), row 806 NV, "walk loads a function over `Index` beside one over a pair…". Also `interpreter.md:76`. The rule is the revival's (P-156). [not checked further]
- L55 "Pairs and triples are ordered only where each element type extends `StandardPartialOrder`." (670): (a) 525. Default: Python orders any tuple. Correction: `Unordered`, and a list is ordered only at `StandardTotalOrder` (P-154).
  - (b) 145: "Walk departs for numbers of two run-time types … (row 511)" NV [not checked], and "Walk orders every list (row 774)" NV [revival code: `boundsUnread`].
- L57, L59 to L62 "Where a type declares no `=`, `=` is strict equivalence, `SEQV` (P-168)." (870): (a). Default: Java's `equals`, or a Scala case class, compares fields by content, strings included, and `≡` reads as identity. Correction: `SEQV`; a string is a reference object; `≡` is logical equivalence on booleans. Mistake: expecting `V(s) = V(t)` to be true.
- L64 "So for a value object `V` without its own `=`, `V(s) = V(t)` is `false`…" (961): (a) 568.
  - (b) 145: "The interpreter's library declares `=` on pairs and triples only, so `(s, 1, 2, 3) = (t, 1, 2, 3)` falls back to `SEQV` and is `false` (row 923)." NV, `design limit (library)`. **[team design]**: the pair's and the triple's `=` and the fallback `opr =(a:Any, b:Any):Boolean = a SEQV b` are all at `a874948ac` (`Library/FortressLibrary.fss:96`, `:4244`, `:4296`). The team's tuple order (L55) stops at triples too. The team's comment at `:4242` questions their form ("Shouldn't these operators have to extend something?"), not their length.
  - (b) 248: "Until the switch-over, the compiler's library declares no `=` over `Any` … Its `≣` … compares strings and `ZZ32`, `ZZ64`, `RR32` and `RR64` by `=` … (row 908)." NV. [prelude] **[team design]**: `Library/CompilerLibrary.fss:63-68` at `a874948ac` declares `===` as `a=b` at five types alike.

### Static parameters, `where` clauses and sizes

- L68 "A type parameter that a call does not fix takes its bound, not Scala's `Nothing` (P-48)." (597): (d) 313. It repeats `SKILL.md`, "Static parameters" ("takes its bound … stays open, and every value passes it").
  - (b) 284: row 663, CONTESTED, "in a generic object whose `T` stayed open, a call `pick((1, 2))` … runs the first". [revival code: `OPEN` is the revival's design, F-143]
  - "Walk still gives `Bottom` to these parameters:".
- L70, L71, L72 (253): (b), rows 591, 612 and 587, NV. `SKILL.md` points here for them. Row 591: [team, no intent]: `TypeLatticeOps.java:42` calls `bug` when the meet is not one type. Row 612: [revival code: `boundAtInstances`]. Row 587: [not checked].
- L74 "Only the checker gives a call written as an argument the enclosing call's context (P-51)." (392): (a) 275, weak: Java and Scala also type an argument against its parameter.
  - (b) 117: row 705 NV, with "Under walk, write `mk[\ZZ64\]()`". [walk without types]
- L76, L78, L79 "Three `where` forms are built (P-151)." (582): (a). Default: every `where` form of the specification works. Mistake: writing a fourth form, which the checker reads as unconditional without a message.
- L81 "The checker reads an `extends` entry with any other `where` clause as unconditional, without a message." (585): (b) 546.
  - That first sentence has no row (inventory a53). [not checked]
  - Row 774 NV [revival code] and row 777 NV [not checked].
  - "The code generator accepts a declaration's own `where` clause but emits no code for it": no row. Also `compiler.md:84`. [not checked]
  - Row 867 NV, a `NoClassDefFoundError`. Also `compiler.md:84`. [team, no intent: a crash]
  - (d) 39: a pointer.
- L83 "Sizes are compared by their written form (P-55)." (621): (a) 496. Default: type-level naturals normalize, as in Haskell's `GHC.TypeLits`, so `s0 s1` is `s1 s0`. Area: the checker.
  - (b) 125: row 675 NV, "The class loader computes a size without checking its kind…". [revival code: `foldSize`]
- L85 "A size known only at run time comes from `reflect` in `NatReflect.fsi`." (511): (f) 284, how to use a library facility.
  - (c) 61: "Such a call runs only under walk, also after the switch-over." It stated row 307's former half as a permanent rule. It is false since `35886fe96` (section 3).
  - (b) 166: "A compiled call fails the JVM's verification … (row 307)". NV; the failure is now held by rows 1173 and 307 (F-129). Also `compiler.md:184`. [revival code: the code generator writes the opened size's name]

### Numbers

- L89 "The number types are flat siblings (P-43)." (733): (a) 622. Default: a program can extend a number type, or numbers are primitives. Correction: seven value objects; `QQ` is a trait over `Ratio`; a program's own number goes below `Number`. Mistake: `object Mine extends ZZ32`. The bold clause repeats `SKILL.md`. The refusal messages are what remains of rows 866 and 1003, fixed (e).
  - (b) 40: "The compiler's prelude declares no `QQ`." [prelude]
  - (f) 71: "The record calls the number types 'the tower', though they do not nest."
- L91 "The team's `Int`, `Long`, `Float`, `BigNum` and `UnsignedLong` do not exist." (821): (a) 502, strong. Default: the team's tests and old notes write `Int`, and `x =>` in a `typecase`. Mistake: copying them.
  - (b) 319: "In a tuple arm, an undefined name is still read as a binder that takes any element … (row 1064)". CONTESTED. **[team design]**: `TypeDisambiguator.typeToPatternBinding` (`:202-222` at `a874948ac`) turns an undefined name of a tuple arm into a pattern bound over `Any`. The team's compiled test `Compiled7.PatternMatching.a.fss` uses the form (the row's notes).
- L93 "A numeral converts where it stands (P-173)." (664): (a) 610. Default: a numeral is an `Int` or `Double` literal, as in Java or Scala, or `fromInteger`, as in Haskell. Its "no `asFloat`" names a method that no type declares since `dad1b1c96`.
  - (f) 54: "The compiler's prelude follows the same design (P-37)."
- L95 "A place fixes a type when its declared type has a coercion from the numeral type…" (791): (a) 580. Default: `u: NN32 = 5` needs a cast, and `q: QQ = 0.1` is a binary float.
  - (f) 110: walk's messages.
  - (b) 101: "To get an `RR64` infinity, write `import Constants.{infinity}`. Test a value `x` with `x.isInfinite`." This is the workaround of row 95 (NV, the specification's `∞` is not built), which it does not cite. `Constants`' `infinity` is the team's own stand-in (`Library/Constants.fss:17` at `a874948ac`); the gap is the unbuilt `∞`.
- L97 "Elsewhere the numeral takes its default…" (714): (a) 471. Default: Haskell defaults to `Integer`, and Scala refuses `3000000000`.
  - (d) 135: "A `nat` or `int` parameter used as a value … is a `ZZ32`" repeats `SKILL.md`.
  - (b) 108: row 962, CONTESTED. Also `compiler.md:147` and `interpreter.md:26`. [revival code: 'Not in range for ZZ32']
- L99 "Write a numeral type only as the parameter type of a coercion or an operator." (1,825): (a) 1,364, a how-to for a program's own number type. Default: Haskell's `fromInteger`, or a Scala implicit from `Int`. Mistake: a coercion from `ZZ32` that numerals never reach. Area: library, one task.
  - (f) 220: when each path computes the coercion's value.
  - (c) 163: "The library's factories `array1` and `array2` give a `Vector` or a `Matrix` only at the eight number types; at a program's own number type they give a plain array." This is row 729 (CONTESTED), uncited. Not [team design]: the team's `array1` gave a vector at every `Number` (`Library/FortressLibrary.fss:2240-2244` at `a874948ac`: `() -> Number => vector[\T,s0\]()`).
  - (d) 78: a pointer.
- L101 "An expression of numerals alone folds exactly before the checker, on both paths (P-173)." (1,289): (a) 1,077, strong. Default: Java and Scala fold constants with wrapping, and `0.1 + 0.2 = 0.3` is false. Mistake: an overflow test written with numerals passes for the wrong reason.
  - (d) 212: "`||` of string literals folds" repeats L64. "A test of run-time arithmetic … needs a variable operand" repeats `tests-writing.md:35`.
- L103 "Arguments convert by declared coercions, and a generic call promotes." (1,066): (a) 677. Default: Java widens, and Scala chooses an implicit statically. Correction: walk chooses by the value (P-59); promotion (P-74); "Ambiguous coercion".
  - (b) 389: "The rule converts at a declared return type too, but walk does not (row 387)". NV. Also `interpreter.md:30`. [team, no intent]: `Simple_fcn.java:44-45` at `a874948ac` reads "// Jam on, for now." above `if (true || t.typeMatch(x)) return x;`.
  - Row 1083 NV, with "Declare the function at the parameter's arrow type." [not checked]
  - Rows 395 and 511 NV, "Walk does not promote the elements of a tuple or varargs". [not checked]
- L105 "A numeral can run a more specific declaration than the one that fits its default type (P-46)." (459): (a) 444; its first sentence repeats `SKILL.md`'s "A numeral is the one exception". (b) 15: "Two departures:".
- L107 (159): (b), row 1016 NV, `design limit (walk)`, "under walk, a numeral in a call whose other argument is a variable declared `Any` converts by that value's run-time type". Also `interpreter.md:27`. [walk without types]
- L108 (110): (b), row 1017 NV, "`g(5)` runs `g[\T\](x: T)` beside `g(x: NN32)`". [revival code: `open`, `belowByNumerals`]
- L110 "An integer converts to another integer type by a checked getter or by a low-bits function (P-161)." (1,214): (a) 922. Default: Java's `(int)` and Scala's `.toInt` wrap silently. Mistake: `narrow` where a checked conversion is meant.
  - (b) 292: "Until the switch-over, the compiler's prelude has only these getters…", row 349 NV. [prelude]
- L112 "`Number` declares nothing (P-165)." (1,154): (a) 886. Default: Haskell's `Num` or Scala's `Numeric` lets generic code add and convert. Mistake: generic code over `Number` that calls an operator, or `=` read as numeric across types.
  - (b) 268, false today: "The one library departs: each declares `asFloat(self): RR64` instead, so write `asFloat(x)` (F-324). Until the switch-over, the compiler's prelude has no `asFloat`" and "write `asFloat(x) = y` for an `RR64` `y`" (section 3).
- L114 "An integer power answers its base's type (P-153)." (711): (b) 363, the prelude's powers, rows 441 and 523 NV. [prelude] [team, no intent]: `simpleIntArith.intExp` (`:389-395` at `a874948ac`) checks only `result > Integer.MAX_VALUE`; the rest comes from an `(int)` cast of `Math.pow`.
  - (a) 348. Default: Java's `Math.pow` gives a double. Mistake: `10^(-k)`, which raises `IntegerOverflow`.
- L116 "`/` on two integers answers a `QQ`." (500): (a) 385, strong. Default: Java and Scala truncate. Its "as `asFloat(s) / asFloat(n)`" is false today (section 3).
  - (b) 115: "Until the switch-over, the compiler's prelude declares `/` only at `RR64`…". No row. [prelude]

### Reductions and comprehensions

- L120 "A clause form is a reduction or comprehension with generators in brackets…" (99): (f), a term.
- L122 "Where a reduction's bound names its parameter … the two paths fix an unwritten static argument from different places." (1,096): (a) 599, the checker's use of the expected type. Default: Scala infers from the body. Mistake: `x: RR64 = SUM[j <- 0#n] f(j)` read as a `ZZ32` sum.
  - (d) 407: walk's instance (the declared type, else the join) repeats `SKILL.md`, "Static parameters".
  - (f) 90: walk's message.
- L124 "At a method's return type, a field, a top-level variable and an assignment, the checker reads the declared type…" (658): (b) 504.
  - Row 1008 NV, "Write the argument there in a program for both paths". [walk without types]
  - Row 1007 NV, "Write both arguments of `BIG MIN_MAX`". [revival code]
  - "Departures under walk:".
  - (a) 154: a call's argument has no expected type.
- L126, L127, L128 (265): (b). Row 716 NV [walk without types], row 717 NV [walk without types], row 436 NV [revival code: `cast[\T\](0)`]. Rows 716 and 436 are also in `library.md:25`.
- L130 "A reduction without an identity lifts its elements to `Maybe[\R\]` inside the reduction." (477): (a). Default: copying the team's tests, which declare `simpleJoin` at `Any`. Mistake: walk refuses that at load.

### Implementation limits

- L134 "Walk has no static types." (287): (b) 196, "walk takes a `Maybe` as an `if` condition … so do not write a `Maybe` condition". Row 746 NV, `deliberate (walk)`, uncited. **[team design]**: `Evaluator.forIf` tests the type name `"Just"` (`:594-596` at `a874948ac`), and the team's tests `maybeTest` (added 2007-06-26, `b451f5506`) and `naturalsTest` write `if` on a `Maybe`. The specification's `if` takes only a `Boolean`, so two of the team's sources disagree.
  - (d) 91: repeats `SKILL.md`, "The phases".
- L136 "Write every parameter type." (405): (c) 172. The bold rule states the checker's refusal, which row 405 (NV, `implementation gap (checker)`) calls a gap. **[team design]**: `STypeEnv.scala:190-191` at `a874948ac` raises `TypeError.make("Missing parameter type for " + name, node)`, a user-facing error, not a `bug`. The row's specification cell says that the specification asks for inference but does not describe it. So two of the team's sources disagree (a question below).
  - (b) 75: walk's half of row 405. [not checked]
  - (a) 156: a component's function takes the api's return type.

### Totals by kind

Measured, by sentence:

- (a) 20,689.
- (b) 7,935. Of it: [team design] 908; [walk without types] 778; [prelude] 1,248 (248 also team design); closed or false 535; the rest, open defects of revival or team code, about 4,700.
- (c) 398 (172 of it team design).
- (d) 2,457.
- (e) 156, and about 490 more of what remains of fixes inside (a) and (f) passages (L15, L43, L89).
- (f) 2,514.
- Headings 210, newlines 136.

Measured, by each passage's main kind: (a) 24,179; (b) 6,013; (c) 405; (d) 1,647; (f) 1,905.

## 3. The defects already fixed

Measured. Each passage below teaches something that is no longer so.

- L41: "For a generic object that lists `T` first in its `extends` clause, no test covers such a body (row 1052). Before a compiled program relies on one, write a compiled test of it." (267). Row 1052 is FIXED by `1f6c166b0`. Its notes keep the generic-object case "by reading, not run … no test holds it (F-385)", with no open row (the inventory's a86).
- L112: "The one library departs: each declares `asFloat(self): RR64` instead, so write `asFloat(x)` (F-324). Until the switch-over, the compiler's prelude has no `asFloat` (`compiler.md`)." and "To compare values across types at known types, write `asFloat(x) = y` for an `RR64` `y`." (268). False since `dad1b1c96` (2026-11-29, climb batch 36b): no library file declares `asFloat` (grep of `Library/*.fsi` and `*.fss`: no hit). The eight types declare `getter asRR64()` (F-324; `Library/FortressLibrary.fsi:323` and on). The prelude has a method `asRR64()` on `ZZ32` and `NN32` (`CompilerBuiltin.fsi:268`, `:327`). No ledger row; F-324 was the citation.
- L116: "No coercion carries a `ZZ64` into `RR64`, so convert each `ZZ64` operand with the one library's `asFloat`, as `asFloat(s) / asFloat(n)`." (136). False since the same commit.
- L93: "a numeral type has no getters, no `asFloat`…": the word names nothing now.
- L85: "Such a call runs only under walk, also after the switch-over." (61). False since `35886fe96`, today: "A size that `reflect` makes from a number known only at run time runs compiled" (F-129, `NatReflectTest` observed under both libraries). Row 307 now keeps only the `bool` inference refusal.

The first four are items 1 to 3 of climb batch 36b's review, Part 3 (`explorations/reviews/batch-36b-review.md:334-336`), held since 2026-11-29. The reviews of batches 37 and 37b list nothing in this file.

No other row that the file cites is closed. Rows 1065 and 1068 (37b) touch L91's tuple arm, and row 1135 (37b) touches L99, but neither sentence is false.

## 4. The inventory against today

Measured. The inventory read the file at `86acf0407`. Every later edit replaced lines one for one, so its line numbers are today's. 54 of its entries point into this file.

Still there, unchanged (45):

- (a): a5 (L28, row 416), a9 (L43 to L46, 999), a10 (L53, 806), a18 (L34, 665), a21 (L55 and L81, 774), a22 (L81, 777), a23 (L30, 551), a31, a32 and a33 (L70 to L72, 591, 612, 587), a36, a37 and a38 (L126 to L128, 716, 717, 436), a49 (L24, 918), a51 (L34, 725), a52 (L52, 805), a53 (L81, still no row), a54 (L108, 1017), a71 (L81, 867), a83 (L83, 675), a84 (L85, 307), a86 (L41, 1052).
- (b): b1 (L64, 923), b3 (L91, 1064), b5 (L97, 962), b11 (L68, 663), b12 (L32, 1037), b18 (L134, 746), b19 (L136, 405).
- (c): c4 (L110, 349), c5 (L114, 441 and 523), c33 (L43, 1094), c36 (L41, 1070), c37 (L124, 1007), c39 (L99, 729), c40 (L55 and L103, 511 and 395), c41 (L103, 387), c42 (L103, 1083), c44 (L107, 1016), c45 (L124, 1008), c49 (L74, 705).
- (d): d4 (L130), d5 (L101), d6 (L112), d7 (L68). The inventory judged these not defects.

Rewritten (7):

- a40 (L57): row 184 FIXED. Now "declares it and its negation `≢` (`NEQV`) for booleans only" (`71d9fba7f`).
- a50 and a63 (L32): rows 653 and 650 FIXED. Now F-400's static refusal and row 1106 (`ac72aee37`, `2dd2936b4`).
- b2 (L95): the overflow trick replaced by `import Constants.{infinity}` (`f4b33d0fa`). Row 95 is still open and uncited.
- c1 (L48), c2 (L64), c6 (L116 and L89): reworded, with the prelude's limit kept (`71d9fba7f`, `91dde58f8`).

Removed (2):

- a2 (L17): row 780's example, moved to `interpreter.md` (`e6931853d`). Row 780 is still NV.
- c3 (L95): the prelude's `TIMES` and `isInfinite` (`f4b33d0fa`).

So of the 50 defect entries here (a to c), the rows of 3 were fixed (184 in batch 35b; 653 and 650 in batch 35). Batches 36 to 37b fixed 1125 and the `Byte` departure, both added after the inventory, and none of the inventory's rows here.

## 5. What would remain

Measured: the (a) sentences total 20,689 characters. By main kind, the (a) passages total 24,179.

Judged: of the 20,689,

- **About 11,100 are needed by most workers.** These are: later papers over early text (L5); the summary (L7); walk's check is not the verdict (L17); the Meet Rule beside the library's `+` (L24); do not copy the "Not allowed" examples (L28); `override` widens (L32); the `Index` bound (L48); `SEQV` (L57 to L64); the number types as value objects (L89); `Int` and its kin do not exist (L91); numerals and their defaults (L93 to L97); the exact fold (L101); integer conversions (L110); `Number` declares nothing (L112); integer powers (L114); `/` gives a `QQ` (L116); `simpleJoin` (L130).
- **About 9,600 serve one area** and would sit in its part by the admission rule ("or an area part owns it"). These are: overloads by static parameters and whole-tuple exclusion (L11, L13); duplicates and inherited bodies (L19 to L22); `comprises` (L30); covers (L34); self-typed traits (L36 to L43); `Index` details (L50); tuple order (L55); P-51 (L74); `where` forms (L76 to L79); sizes (L83); a program's own number type (L99); coercion and promotion (L103); the numeral's more specific declaration (L105); the reductions' checker rule (L122, L124); api types (L136).

A cold reader with only `SKILL.md` would still need nearly all of the 11,100 in substance. `SKILL.md` already holds only their one-line forms: the flat number types, the exact fold, and the numeral's exception. Many of these passages carry several examples. Written tightly, I judge the core at 7K to 9K, inside the budget.

I did not check each (a) passage's evidence of a mistake. The regression quiz (`explorations/coordinator/tools/orientation/regression/questions.md`, 39 questions) is where that evidence would be measured.

## Decisions

- **The kinds are given by sentence, and the main kind by the most characters.** The alternative, one kind per passage, overstates (a): it gives (a) 24,179 against 20,689 by sentence.
- **A limit that opens "Until the switch-over" is (b), marked [prelude].** The alternative was a kind of its own. The brief's kinds have none, and the inventory files such limits as defects that the road removes (its group c).
- **A sentence whose behaviour the team built on purpose keeps its letter, (b) or (c), and gets the mark [team design].** This follows the coordinator's message during the work. It names row 932's post-mortem (`explorations/coordinator/postmortem-2026-11-30-row-932/REPORT.md`, section 1).
- **The team's intent was checked only by code at `a874948ac`, its comment, and the row's notes.** I did not search the specification's notes or the papers. Rows marked [not checked] were not opened in code.
- **Headings and newlines are counted apart**, outside the kinds.

## Questions for the curator

1. **Is "Write every parameter type" (L136) a rule of the language, or row 405's defect?**
   - The sources: the team's compiled checker refuses an untyped parameter with a user-facing error (`STypeEnv.scala:190-191` at `a874948ac`). The team's specification asks for inference and does not describe it (row 405's specification cell; `Specification/basic/components/type-inference.tex`, box `revival-paramtype`). Walk runs the program, except a method that implements an abstract one. The date of the checker's line is hidden by the cut links.
   - Way (i): the checker's refusal is the rule. Row 405 is retired, and the passage is (a).
   - Way (ii): inference is the rule. The checker is fixed, and the passage goes.
   - Way (i) keeps today's behaviour.
2. **Are four behaviours that the team built on purpose rules of revived Fortress?** They are rows 746 (a `Maybe` as an `if` condition), 1064 (an undefined name in a tuple arm binds), 923 (`=` declared on pairs and triples only) and 908 (the prelude's `===` by `=`).
   - The sources are under each in section 2. For 746, the specification's `if` chapter disagrees with walk and the team's tests. For 908, the specification's bit rule disagrees with the prelude. 908 goes at the switch-over in any case.
   - Way (i): each is the team's design. Its row is retired as row 932's was, and its passage is (a) or goes to its area part.
   - Way (ii): each stays a defect, and is fixed under P-180.
   - Way (iii): each stays as it is.
   - Way (iii) keeps today's behaviour.
3. **Where do the area-specific corrections go (about 9.6K)?**
   - Way (i): to `interpreter.md`, `compiler.md` and `library.md`, by the admission rule.
   - Way (ii): they stay, and the budget is raised.
   - Way (ii) keeps today's file.

## Report items

- **Defects.** None newly measured. Taught but uncited: rows 95 (L95), 729 (L99) and 746 (L134). Two defects are taught with no row: the checker reads an `extends` entry with another `where` clause as unconditional (L81; the inventory's a53), and the code generator emits no code for a declaration's own `where` clause (L81; `compiler.md:84` has no row either; a ledger search for its words finds none).
- **Sentences of the specification made false.** None: no change to the tree.
- **Points to report.** The brief's five, in sections 1 to 5.
- **For FACTS.** None.
- **Commands.**
  - The size of the file at each commit, in characters: `python3 -c` over `git show C:.claude/skills/fortress-repo/references/revival-changes.md`, for each `C` of `git log --reverse --format=%h 6becc28f9..HEAD -- FILE`.
  - Whether a defect's code is the team's: `git show a874948ac:FILE | grep -c -F 'PATTERN'` beside `grep -c -F 'PATTERN' FILE`. A count of 0 at `a874948ac` means the revival wrote it.
  - The split of a passage into sentences: `re.split(r'(?<=[.!?:])\s+(?=[A-Z`'"*(]|\*\*)', line)`. It also splits at a colon inside code, so a sentence's count can include its code's tail. The totals are unaffected.
