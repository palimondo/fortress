<!-- A consistency review of the published page "Arrays in Fortress", version 11 (source `explorations/coordinator/pages/arrays-in-fortress.html`), for the curator: the passages that contradict each other, the terms used with two meanings and the sections that assume a decision that another section calls open; the claims that the record and the representation design documents now supersede; and whether to rewrite the page or patch it, with the outline of a rewrite. Written on 2026-12-14 by an Opus review worker for the coordinator, at the curator's ask, from `main` at `a08c80ea2c`. Read only: nothing was built or run, and neither the page nor its source was changed. The page was read whole, as text, section by section; the record was read with `coordinator/tools/facts-extract.sh`; the design documents are those under `representation-design/` at that commit (the rung table whole, the four documents by their headings and the sections that the page's claims touch). Section numbers are the page's own, 1 to 31. Paths are under `explorations/` unless they start with `Library/` or `ProjectFortress/`. -->

# The Arrays page, version 11, against itself and against the record

## In short

- **The page contradicts itself in 19 places**: 15 pairs of passages that disagree or tell one story twice in conflicting terms, 3 words used with two meanings, and 1 fault of structure.
- **19 of its claims are superseded by the record or by the design documents.** Together the two kinds touch 22 of the page's 31 sections. Sections 3 to 8 (the language and the interpreter) and 11 and 12 (the compiled path as it runs today) hold.
- **The three worst contradictions inside the page:**
  1. Parts 1 and 2 say that decision D is open and that C4's arrays are unsized; Part 3 quotes C4's sized last line, `Gpt[\16, 16, 4, 4, 27\]`, as the model.
  2. Decisions A and B have two sets of option names, A1 to A5 and B1 to B3 in section 15, and 1a to 1h and 2a to 2e in sections 21 and 22, never mapped. Section 18 sends the curator to the first set; section 30 recommends from the second.
  3. Section 17 lists "the unboxed store stays outside transactions" as an open way; section 23 says it was settled on 8 December that the store takes part.
- **The three worst stale claims:**
  1. Section 30 recommends 1a, the witness `typecase` in `PrimitiveArray`'s field, for decision A. P-192 decided A on 13 December: the class loader lays an array out by its element type's representation, from the compiler's one table. P-192 also says that 1a "is not the design", because library text cannot name a program's own type.
  2. Part 3 presents all eight forks as open and "not your decision". Review-queue item 661 closed every fork on 13 December. P-191 and P-192 make A and B one mechanism, and the coordinator's determinations settle forks 3, 4, 5 and 7. Fork 8's remaining options are rungs, and A1's default has replaced 3e.
  3. Decision D appears as the curator's open question, with C4's `rmsn` quoted at `Array[\RR64,ZZ32\]`. P-87 decided it on 10 December, and climb batch 40b's rung Z built it on 11 December (F-487).
- **Recommendation: rewrite the page whole**, from the record and the design documents. Reuse sections 3 to 8, 11 and 12 as content, after their programs are run again. The reasons and the outline are in part 4.

## 1. Where the page disagrees with itself

### Passages that contradict each other, or tell one story twice in conflicting terms

1. **Decision D: open in one part, built in another.** Sections 1, 2, 10, 16 and 18 say three things:
   - C4 and the APL program keep their arrays unsized, and five model lines wait for decision D.
   - When decision D comes, and in which form, is the curator's open question. The two forms are September's diff through `reflect` and the 8 December probe's static parameters of one object.
   - Section 10 quotes C4's `rmsn(x: Array[\RR64,ZZ32\])`.

   Part 3 quotes C4 already in the probe's form:
   - Section 26 calls `run(): () = Gpt[\16, 16, 4, 4, 27\]().train[\1\]()` "C4's last line: the model's sizes, written once, as the static parameters of one generic object".
   - Section 27 quotes `PView[\nat r, nat c\]` and `view[\vocabSize,nEmbd\](p)`. Before decision D landed, C4's `view` answered an unsized `Array[\RR64,(ZZ32,ZZ32)\]`, and its `run` held no `Gpt` object (`git show 5c15ef575c^`).

   A listener first hears that the model is unsized and that the choice is open, then hears the chosen form quoted as the model.

2. **Two sets of option names for decisions A and B.**
   - Section 15 names decision A's ways A1 to A5 and decision B's ways B1 to B3. Section 18 sends the curator to those names: "A1 to A5 (section 15)", "B1 to B3 (section 15)".
   - Sections 21 and 22 name the same options 1a to 1h and 2a to 2e, and section 30 recommends 1a and 2d.
   - The page never maps one set onto the other:
     - A1 is close to 1d. A2 is 1e, A3 is 1f, A4 is 1g and A5 is 1h. 1a, 1b and 1c have no A name.
     - B1 covers 2a and 2b. B2 is 2c and B3 is 2e.
     - 2d, the recommended answer, has no B name. Neither has 1a.
   - Section 15 also calls B2 "the largest code-generator work in the plan", but section 22 sizes 2c at 7 to 10 rungs and 2d at 12 to 16.

3. **How many ways there are, and which one changes no library line.**
   - Section 1 says: "Five ways on file give a number array an unboxed store, and three say where the arithmetic runs on bare doubles. Only the class loader's way, the team's direction, changes no library line."
   - Section 21 lists eight ways for the store, and its 1b "Touches: the Java store only, no library line".
   - Section 22 lists five ways for the arithmetic.

4. **The timing question, asked twice with two sets of options.**
   - Sections 10 and 18 ask when the array decisions and decision D come. Their three options are: in phase 5, before the prelude is deleted; after the deletion; or the array questions now and decision D's diff at microGPT's first compile. Both sections say "no default on record".
   - Section 26, fork 6, asks when the array work starts. Its three options are different: 6a, after the deletion; 6b, after climb batch 41 and before the names work; 6c, a split.
   - Section 30 recommends 6b. Neither passage mentions the other.

5. **Decision A: a lean to confirm, or a lean to depart from.**
   - Section 18 lists decision A as open, and says "A4, the class loader's way, is on file as your lean to confirm".
   - Section 21 ("A can follow the library") and section 30 ("It departs from your lean toward the loader for A") recommend 1a against that lean.
   - Section 18 also lists "How the factory picks each element type's store" as a question apart from decision A, and section 9 calls it "your first open question". Section 21's fork 1 shows that the two are one question.

6. **Transactions over the unboxed store: open in one section, settled in another.**
   - Section 17 says: "How an unboxed store takes part is open: it stays outside, recorded as a departure; or a slot interface for double ...; or one check per whole-array operation."
   - Section 23 says: "One part is settled. An array of unboxed numbers takes part in transactions: the triage of 8 December settled it."
   - So section 17 still offers a way, staying outside, that section 23 says was ruled out on 8 December. Section 17 was written again on 10 December, after that triage.

7. **The step's cost, told twice with different figures.**
   - Sections 1 and 14 use F-488 and F-489, measured on climb batch 40b's tree with one workaround per program. The step takes about 150 to 200 times the Java step. The matrix product takes about two thirds of it, box construction 10 to 15 % and the transaction checks about 3 %. Section 1 calls this "now timed".
   - Sections 20 and 29 use slice 3's profile of the floor F1. The step takes about 95 to 130 times the Java step. The product takes 55 to 66 %, box construction 19 to 29 % by innermost frame, and tasks, lookups and transaction checks together 1.1 to 2.2 %.
   - Neither passage names the tree that the other measured, so the short answers give the older figure as the current one.

8. **What the JIT does with the boxes.**
   - Section 13 says four things:
     - "The record observed the compiled boxes once, while the number types were traits, and not since they are value objects."
     - The bounds check's boxes "may stay. Not measured".
     - The reason is C2's inline depth of 16.
     - Escape analysis "drops each box that nothing keeps, such as the product's".
   - Section 20 cites measurements of those boxes: the store probe's 12.7 to 29.3 MB of boxes a step, and slice 3's profile, with box construction at 19 to 29 %.
   - Section 22 cites slice H's log of C2's inlining and a size limit of 325 bytes, and says "The JIT does not remove these boxes".
   - Both accounts can be true: section 13's product is Dot's code written at `RR64`, and section 22's is the library's generic code at `T`. The page never says so.

9. **A loader rule that every class gets alike: allowed for decision B, denied for decision A.**
   - Section 4 says that an unboxed store comes "from the library's own code, or from a rule of the loader that every class gets alike (section 21)". Section 21 holds no such rule.
   - Sections 1 and 15 say that "no source describes a rule that gives every class the layout alike".
   - Section 22 then gives exactly such a rule as 2d's general form ("the rules at every class that the loader makes at a number type"), and judges it outside P-190.

10. **Declined options still weighed as if live.**
    - Section 22 opens by saying that 2a, 2b and 2e's kernel "are declined".
    - Its "How they weigh" still says "Gain per rung. 2b buys most now: 55 to 73 % off F1 for 3 or 4 rungs" and "Toward the goal. 2b leaves the step about 30 to 55 times Java's".
    - Section 29 lists the declined kernel as the option nearest Java's step.
    - Section 28 weighs fork 8's gain only "with 2b's kernel in".

11. **The version notes in reverse order.** Part 3's lead gives "What changed in version 11" before "What changed in version 10". So the last note a listener hears says that "B1's and B3's Java helpers lie outside its words and against its reason". The version-11 note and section 15 say the reverse: the rewritten letter of P-190 covers them.

12. **Climb batch 41 in three tenses.**
    - Section 16: "No stage has yet compiled C5 whole on the landed tree."
    - Section 20: "climb batch 41 lands a leaf of this kind", and "F1 is about the next floor".
    - Section 26: "Climb batch 41 aims to compile and run C4, C5 and the APL program".
    - Section 30: "Climb batch 41 has landed, and needed none of them."

13. **Five probes or four.** Part 3's lead says "Five probes measured them". Section 20 says "The four probes, and the floor" and "Four probes ran". The fifth, the sized-bounds probe, appears only in section 28.

14. **The rung total leaves out a rung that the page names.** Section 23 says that both placements of the transaction question "need transaction slots over a double[] ... They are one rung". Section 30's total for the recommended answers, 17 to 23 rungs, has no rung for the slots, and none for 3b, 3c and 3e.

15. **"This page leaves them to it."** Section 17 says that a separate review lays out the ways to cut the transaction checks, "so this page leaves them to it". Section 23 lays those ways out (3a, 3b) and recommends one.

### Terms used with two meanings

16. **"Today".**
    - The standfirst and Parts 1 and 2 mean 10 December: "Each program on the page ran today", "landed today", "Found today", "your answer of today".
    - Section 28 means 12 December: "Your question of today".
    - The masthead dates version 11 to 13 December, so for a listener on 14 December no "today" on the page means today.
    - "Each program on the page ran today" also contradicts Part 3's "Nothing was run for this part".

17. **"View".**
    - Sections 5 and 6 use it for the library's own views: `w[#]`, `shift`, `subarray` and a range subscript.
    - Section 20 defines a view as "an object of a program's own code that reads part of another array as a matrix", and fork 7 (section 27) depends on that meaning: "No library text can name C4's PView".
    - In the first meaning, every view is library code.

18. **"Store".**
    - Section 9 uses it for the Fortress trait `JavaArrayStore`.
    - Section 20 defines it as "the Java object that holds an array's elements".
    - Section 20's figure labels the Java array itself "double[4]: the store of q", and section 27 says that a view's element "sits in the store at off + i c + j", which is an index into the Java array.
    - Section 21's "On 1a's store the same array sits one object further down" needs the second meaning; the figure needs the third.

### Structure

19. **The closing comes before the last part.**
    - The page's list of sections stops at section 19. Part 3's twelve sections are missing from it; only the part's heading is listed.
    - "Closing. Your decisions, and the reports to read" (sections 18 and 19) sits between Part 2 and Part 3. So the list of decisions (section 18) uses Part 2's option names.
    - The reading list (section 19) leaves out the review of 12 December and the five probes' reports, which all of Part 3 rests on.

## 2. Where the record now supersedes the page

Each item gives the page's claim and its sections, then the entry or document that supersedes it and what changed.

1. **Decision A is decided, and not as the page recommends.**
   - The page: sections 9, 15, 18, 21 and 30 call decision A open, with no default, and section 30 recommends 1a, the witness `typecase` in `PrimitiveArray`'s field.
   - The record: P-192 (13 December, `13e683a145`) and P-85 decide it. An array's unboxed layout comes from the compiler's one table of representations. The class loader applies that table as it stamps the generic instance's class. What triggers it is the element type's representation, never the name of a class or a function.
   - P-192 says of 1a that it "cannot serve a program's own type, since library text cannot name it, so it is not the design".
   - Review-queue item 320 is closed: the curator's lean toward the loader is confirmed, in this general form that names no class.
   - P-193 adds that no change may put knowledge of representations anywhere but that table. A `typecase` that lists element types in library text would do exactly that.

2. **Section 21 says the opposite of P-192 about a program's own type.** Its P-190 line for 1a says that "A program's own type can choose its store by the same typecase". P-192's ground is that it cannot.

3. **The general rule that the page says no source describes is now the design.**
   - The page: sections 1, 15 and 21 say that "no source describes a rule that gives every class the layout alike", and that under 1g "no class of a program's own gets that layout by the same rule".
   - The record: F-497, as it now reads, and P-192 name that rule: "the loader gives an instance its layout from the compiler's one table of representations, by the element type's representation, a rule that gives every class, a program's own included, the layout alike". Document 2 designs it, in sections 1, 2 and 4.1.
   - What still holds: slice 3's loader, keyed to the name `PrimitiveArray`, stays a measurement only (F-497), as the page says.

4. **The design's layout is not 1g's.**
   - The page:
     - Section 21 and its figure describe the loader rewriting `PrimitiveArray⟦RR64,n⟧` to hold its own `double[]`. `get`, `put` and `init` are rewritten, and `getD` and `putD` are added. It says "Walk: nothing, so walk keeps its boxed store", and costs 4 to 6 rungs.
     - Section 15 has the code generator "mark the templates".
     - Section 15's "What every store way but A4 needs first" asks for a `put` on `FortressRR64ArrayStore` and a mutable Fortress object written for `RR64` alone.
   - The design (document 2, sections 4.1 to 4.4; document 3, section 2; rungs SA, L4a and S4a):
     - The store stays an object whose type names its element type: `JavaArrayStore[\E\]`, made by `makeJavaArrayStore[\E\](n)`. This is rung SA, and it changes the library's text.
     - When the loader stamps a class whose field has the store's type at a flat `E`, it gives that class document 3's store class for that kind of value: `DoubleStore`, `IntStore`, `FlatStore` and the others.
     - The store's natives go through P-191's template.
     - The hand-written `RR64` path is removed (L4a).
     - Walk gets its own flat store, chosen through walk's side of the table (S4a).
   - So section 1's "Only the class loader's way ... changes no library line" no longer holds either: rung SA changes the library's text. P-193 makes that store api the one exported seam behind which stores can change.

5. **Decision B is decided, as one mechanism with A, and it has a part that the page lacks.**
   - The page: sections 15, 18 and 30 call decision B open, and section 22 says "Between 2c and 2d, no answer is on record".
   - The record: P-191 and P-192 answer it, and P-85 says so. Decisions A and B are one mechanism, the one table. The code generator applies it to code written at a representable type, and the class loader to code stamped at one. That is 2d in its general forms, which F-500 names.
   - P-191 adds the native-binding template. Walk calls the named helper, and the code generator emits the operation directly on unboxed values, in place of the boxed wrapper that C2 must inline away (document 1, section 5).
   - The template replaces the page's general form of rule G in section 22 ("calls ... the Java helper that the binding names, or leaves the call to C2").

6. **The scope is every value type, not only every number type.**
   - The page: sections 13, 15, 18 and 20 state the goal as "every number type's array". Section 13 says that making the number types value objects "for arrays ... changes no decision".
   - The record: P-192 extends the rule to a program's own value types. A `value object` whose fields all have unboxed representations is itself unboxed, laid out as its fields (`CC64(re: RR64, im: RR64)` is two `double`s), and arrays of it take that layout.
   - P-192's criterion is that `CC64` runs as the native types run, measured by two stress programs (F-511).
   - The page has no element of several slots, no `CC64`, and none of the rungs that serve them (C2b, C4's carrier, C6, L4b, S4b).

7. **Decision D is decided and built.**
   - The page: sections 1, 2, 10, 16 and 18 call it the curator's open question, held until microGPT compiles, in one of two forms. Section 19 calls the September diff "still the open decision's diff".
   - The record: P-87, rewritten on 10 December, decides it. Climb batch 40b's rung Z built it on 11 December (`5c15ef575c`; F-487):
     - C4's and the APL program's arrays are sized from the `nat` static parameters of one `object Gpt`.
     - The APL text is unchanged, and its translation layer carries the sizes.
   - F-58: none of the three programs has an error site under the compiled checker.
   - Section 10's quotation of C4's `rmsn` at `Array[\RR64,ZZ32\]` is the old text. The tree now has `rmsn[\nat s\](x: Vector[\RR64,s\])`.

8. **The timing is decided: the array work runs now.**
   - The page: sections 10, 18 and 26 hold the timing open. Section 26 says "Your rule on A and B brings them back after the switch-over".
   - The record:
     - P-85, and review-queue item 634, closed on 13 December on P-33's order as it stands: the array work runs now, on the one library, before the names work. Fork 6 follows this (item 661).
     - On 14 December, the curator's "Agreed." of 10:16 UTC put the switch-over's remaining rungs (the move of the compiled tests) beside the representation batches, as filler (`representation-design/00-rungs.md`, the note under the table; F-522).
   - Section 16's sequence is past: there the switch-over ends first and "microGPT compiles ... in phase 5". PLAN marks phase 5 reached, and the representation program is the first item of phase 6.

9. **Forks 3, 4, 5, 7 and 8 have dispositions.**
   - The page: sections 23 to 28 present each fork as open. Section 30 says "Of these forks, you have answered one question only", and lists "When each answer is needed".
   - The record: review-queue item 661 closed on 13 December.
     - The coordinator determined 3b, 3c, 3e, 4b, 7a and fork 5's order (the arithmetic first, then the store with the unboxed reads), and told the curator, who did not object.
     - Fork 8's remaining options (8i, 8l and 8h, with 8c declined) are implementation inside the design documents (section 1 of documents 1, 2 and 3).
   - The rung table places them:
     - 7a is rung V7, in batch B7.
     - 8l is F8l, in B5.
     - 8i is F8i-a and F8i-b, in B6 and B7.
     - 8h has no rung; it is measured inside L4a.
     - 4b is S4a and S4b.

10. **3e is replaced, and the boxed store's unwritten read is not what the page says.**
    - The page: sections 23 and 30 take 3e, under which an unwritten element reads 0.0 "where an array of objects raises". Section 24 accepts that walk and the compiled path may then differ.
    - The rung table's note on A1's default replaces 3e. The coordinator derived the default from P-66, P-192 and P-193, and cleared it on 14 December when the curator did not object; he can still overturn it before rung S1. The default:
      - A read of an unwritten element gives the element type's zero, where the type has one, and a raise that a `catch` takes, where it has none.
      - The boxed stores and walk do the same, since behaviour follows the type, never the representation (P-193).
      - The default fixes R-1478, and rung S1 revises the specification's sentence.
    - R-1478 also corrects section 23's "A read of an element that holds nothing raises an error". Today such a read stops the program, on both paths, with an error that no `catch` takes.

11. **The unboxed store's transactions are designed.**
    - The page: section 17 gives three open ways, and section 23 says that `Transaction.java` lacks slots over a `double[]`.
    - The record: document 3, section 3, designs them, as rung S1 in batch B1:
      - element slots over the flat stores, checked by the value's bits;
      - the slots of one element of several slots committed together;
      - a count of live transactions, read first.
    - P-193: a transaction keys an element by the store and its logical index, never by a Java array's identity.

12. **Plain access now has a recommendation.**
    - The page: section 23 says "Not settled in the record: whether plain access meets the specification's memory model".
    - Document 3, sections 4.1 and 4.2: 3b is determined, under the memory-model review's four conditions. The document recommends plain access, on four conditions of its own:
      - a 64-bit HotSpot JVM;
      - the access mode in one place, the store's helpers;
      - the racy cases recorded as outside the discipline;
      - opaque access as the remedy if a split value is ever seen.
    - It is the design's recommendation, not the curator's decision. The page's "not settled" leaves it out.

13. **The sizes and the order are now the rung table's.**
    - The page: sections 21, 22 and 30 give 1a 2 to 3 rungs, 1g 4 to 6 and 2d 10 to 13, 17 to 23 in all, with "When each answer is needed".
    - `representation-design/00-rungs.md` holds 33 rows and 30.25 rungs, to be read as 30 to 37. They fall into ten batches, B0 to B9, along the chain K1, C1, C2a, C3, L2a, L3a, L4a, L2b, L4b, L3b.
    - Its new parts:
      - consolidation first: K1 to K5, and C1 widened to the eleven places that today hold the built-in types' representations (F-519: each a partial copy, none reading another);
      - the frames fix, F1477;
      - the rungs for elements of several slots, from item 6.
    - What waits on the curator is the consistency review's A3 and A4, and A1 under its default.

14. **The boxes that C2 removes are now measured.**
    - The page: section 13 says "Not measured" and "The record observed the compiled boxes once ... not since". Section 1 says "The JIT can remove a temporary box where it inlines the whole chain down to it".
    - F-501, from allocation samples grouped by site and from C2's inlining log: C2 removes the temporary boxes of code written at `RR64`. It does not remove:
      - those of the library's generic code at `T := RR64`, whose `+` and juxtaposition are dispatching functions above C2's size limit (F-302);
      - the box made at each read from a `double[]` store;
      - a box made and opened on two sides of a branch.

15. **microGPT compiles.**
    - The page:
      - Section 1: C4 went "from 41 places to 2 and 3 stopped declarations", and "45 of the compiled ladder's 53" programs run.
      - Section 10: "Why C4 and the APL program fail the compiled checker".
      - Section 16: "No stage has yet compiled C5 whole".
      - Sections 10 and 18: "Until then C5 alone carries the compiled measure".
    - The record:
      - F-58: none of the three programs has an error site.
      - F-491: on the landed tree `b8fccfd90d`, all three quick checks compile and run 7 of 7. C4's and the APL program's full checks run 40 of 40, and `MicroGptAgainstC4` runs 14 of 14.
      - PLAN marks phase 5 reached.

16. **The step on the landed tree.**
    - The page: sections 1 and 14 say "about 150 to 200 times". Section 20 calls F1 "about the next floor", and section 29 says "F1, about climb batch 41's floor: 12.6 to 14.4 ms".
    - F-508: on `b8fccfd90d`, compiled against the one library, the steady step takes 10.81 ms for C4 and 10.05 ms for C5 at one thread. That is about 96 and 89 times the Java step, and below F1. Four threads run slower than one.

17. **Printing a whole array no longer dies.** Sections 1, 2 and 16 report that it does, and section 16 says that no ledger row names the failure. Row R-1434 names it, and it is FIXED.

18. **The reading list is out of date.**
    - Section 19 says that the array questions of 29 September are "still the menu" for the unboxed store and the model's sizes, and that the decision D diff is "still the open decision's diff". Both decisions are made (P-192, P-87).
    - The list leaves out:
      - the array review of 12 December;
      - the five probes' reports;
      - the four design documents and their consistency review;
      - the rung table;
      - the compiler architecture review.

19. **What no option reaches.**
    - The page: section 29 says "Only 2d with descriptors reaches it, and no probe built descriptors", and that the roadmap's later stages "build on these".
    - The record:
      - Document 1, section 4, designs the descriptors, in rungs C2a, C2b, C4, C5, C6, C7a, C7b and L3a.
      - P-193 requires every landed change to keep the roadmap's conditional stages open: memory reuse, built when fresh arrays and the collector take more than a fifth of a step; and Valhalla's value classes, probed when a release ships them.
      - The rung table marks the Valhalla changes in rows C4, C6, L4a, L4b and V7.

## 3. What still holds

- **Sections 3 to 8, the language and the interpreter.** These cover the literal and its written static argument, the chain `Array`, `Array1`, `Vector`, the lowest index and the views, and the sizes in the type. No entry of the record contradicts them. Their programs ran on 10 December's tree (`eaf3b4ebc5`). Decision D and climb batch 41 have landed since, so a rewrite should run them again before reusing their output. Their references to decision D and to run 2 also need a new tense.
- **Sections 11 and 12, the compiled path as it runs today.** These cover the compiler's output and one read and one write, layer by layer. No rung of the representation program has landed yet: PLAN's "Next" is batch B1, which launches at the curator's word. So these sections still describe `main`.
- **Section 9's account of today's stores, and section 17's of today's checks.**
- **The probes' measurements quoted in Part 3.** They agree with F-497, F-498, F-500 and F-501.
- **Section 28's account of the specification, the team and other languages on bounds checks**, and the P-190 test of each fork-8 option.

## 4. Recommendation: rewrite the page whole

**What drives the choice:**

- **How much is wrong.** There are 19 contradictions and 19 stale claims, across 22 of 31 sections. Part 3 is about half the page. It is a memo for eight decisions, and every one of them now has a disposition. A patch would have to rewrite each fork's "How they weigh", section 30 and section 18, and that is most of Part 3's text in any case.
- **Whether the structure still fits.** The page grew in layers:
  1. a teaching part (Part 1);
  2. a compiled-path part (Part 2);
  3. a closing of open decisions;
  4. a decision memo appended after the closing (Part 3);
  5. three rounds of version notes.

  The state is now different: the decisions are made, the design is written and the rungs are planned. The material that the curator needs now has no section to go into. That material is P-191 to P-193, the one table, `CC64` and values of several slots, the four documents, the rung table and the consolidation rungs.
- **What cannot be patched in place.** Mapping the two sets of option names, putting the closing after Part 3, and giving "view", "store" and "today" one meaning each would mean renumbering most sections. A fourth round of version notes would make the page harder to follow by ear, not easier.
- **What a rewrite keeps.** Sections 3 to 8, 11 and 12 carry over as content, after their programs are run again. The probes' measurements carry over too, given once and each with its floor.

**The outline**, ordered for a reader who wants the arrays story from the team's design to the representation program. Each line is one section:

1. **The short answers.** What an array is, what runs compiled now, what is decided, and what the representation program builds next, all with dates.
2. **What the team designed and left.** Library array types with the sizes in the type (Maessen, 2007); the loader's stamping (2009) and its empty "expando" branch; Chase's `Unbox.java`; Maessen's immutable `double[]` store; Flood's bytecode optimizer; and the specification's future work (F-502).
3. **An array, written and typed.** The literal and the short form belong to the language; the types and the factories belong to the library (today's sections 3 and 4).
4. **`Array`, `Array1` and `Vector`.** Which way a value passes: walk decides by the value, the checker by the declared type (section 5).
5. **The lowest index, and the library's views** (section 6), keeping "view" for the library's views.
6. **A literal's written static argument, and its declared type** (section 7).
7. **The sizes in the type.** How they are carried, checked and stamped, and a size known only at run time (section 8).
8. **The model programs' arrays.**
   - Decision D as built: C4 and the APL program sized from one object's static parameters, and C5 sized from the start, with no checker site (P-87, F-487, F-58).
   - A program's own views of its weights, called "a program's views".
9. **Where the elements live today.** `PrimitiveArray`'s field below every factory, the boxed store, walk's `AtomicArray`, and the team's immutable `double[]` store (section 9; F-333).
10. **What the compiler makes of an array program today.** Templates, stamped instances, and the sizes in three forms (section 11).
11. **One read and one write today, layer by layer,** with the transaction check at each element (sections 12 and 17).
12. **Where the boxes are made, and which ones C2 removes.** One account: section 13 merged with F-501 and F-302.
13. **What runs compiled, and what the step costs.**
    - microGPT's three programs compile (F-491).
    - A step takes about 10 ms, about 89 to 96 times Java's (F-508), and the time splits as F-489 measures.
    - What still stops: the array literal (R-1245).
14. **What the probes measured.** The store alone, the arithmetic rules, the loader's pass, the Java product and why it was declined, and the bounds checks (F-497, F-498, F-500, F-501, and the sized-bounds probe). Each figure names its floor once.
15. **The four rules that shape the design.**
    - P-190: no fast path for a named library function.
    - P-191: the code generator owns each value's representation.
    - P-192: representations by type, recursively, with `CC64` as the criterion.
    - P-193: a representation is never observable, and the high-performance stages stay open.
16. **The one table, and the code generator's rules** (document 1; F-519's eleven places):
    - the base rows and the recursive rule;
    - rules G, M and Z in their general forms;
    - the descriptors;
    - the native-binding template;
    - the boxed boundary;
    - `CC64` beside `RR64`.
17. **The loader's pass, and an array's stamped layout** (document 2):
    - the trigger by representation;
    - rules a, c with i, and p;
    - the general read that replaces rule r;
    - the store at `E`'s layout, and the store api.
18. **The store, its transactions and its semantics** (document 3; R-1478):
    - the store classes by kind, and element slots checked by bits;
    - the question once per method, with plain access;
    - the second write, and the unwritten read under A1's default;
    - walk's half.
19. **The views protocol and the bounds checks.** 7a, 8l, 8i and 8h, and what no proof reaches (document 2, section 9; rungs V7, F8l, F8i-a and F8i-b).
20. **The rungs.** Ten batches, B0 to B9; consolidation first; the chain; 30 to 37 rungs; where each gain lands; and the switch-over riding beside the batches as filler (`00-rungs.md`).
21. **What is still the curator's:**
    - A3 and A4;
    - A1's default, to confirm or overturn before rung S1;
    - the element width;
    - whether the store also keeps the size as a field;
    - what the factory for a size known only at run time returns;
    - C4's layout;
    - array comprehensions;
    - F1477's raise of the class-file version.
22. **How the forks of 12 December were settled.** Each fork's options in one line; the old names A1 to A5 and B1 to B3 mapped once; and what decided each fork (P-190, P-191, P-192, items 634 and 661).
23. **Glossary,** one meaning for each word: store, view, stamp, template, rung, floor, representation, slot, seam.
24. **Sources and dates.**

**For the rewrite, beyond the outline:**

- Date each state in the text, and write no "today".
- Keep one set of option names for each decision. Section 22 is the only place for the old names.
- Give the probes' figures once, in section 14, not again in each fork. That shortens the page for listening.
- Keep each figure's single text description: every figure now has `role="img"` with a title and a description, which reads well by ear.

## Findings for the record

- F-500 gives the Java product's gain at four threads as "74 and 63 %". Slice 3's report (`perf-probes/unboxing-slice3/REPORT.md`, section 1, the row "N on the floor") gives 73.4 % and 58.3 %, and the page follows the report. The entry may draw on another session; its source should say which.
- F-500's sentence "Decision B, where unboxed arithmetic happens, is the curator's (P-85)" lags P-85, which now says that decision B is one mechanism with A (P-191, P-192).
- F-497's title calls the loader's way "way A4 of array decision A", while the review that it cites calls the same way 1g. So the record has the page's two sets of option names too.
