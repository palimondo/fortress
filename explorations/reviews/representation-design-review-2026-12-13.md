<!-- Consistency review of the four design documents of the representation work (`explorations/representation-design/01` to `04`, commits `817e7d62e5` and `52ee3ddd04`): the seams between the two writers' documents, their conformance to P-190, P-191 and P-192, the attribution of the curator's decisions, the coordinator's determinations and the documents' own recommendations, every open question with whether its answer must go to the curator, the rung decompositions against the batch rule and the probes' sizes, and a spot-check of the numbers; the findings sorted into what goes to the curator, what to fix in the documents before the batch plan, and what is sound. Written on 2026-12-13 by a delegated Opus reviewer for the coordinator, from `main` at `82ac46acd3`; read only: nothing was built or run, and no document was changed. Paths are under `explorations/` unless they start with `Library/`, `ProjectFortress/` or `Specification/`; Java paths without a prefix are under `ProjectFortress/src/com/sun/fortress/`. "Doc 1" to "doc 4" are the four documents, and "§" a section of the document named before it. What the review infers, and no source states, is marked "(inferred)". -->

# The representation design documents: a consistency review

## 0. Ground, and how the findings are sorted

**Read whole:** the four documents; `reviews/array-store-memory-model-2026-12-13.md`; the boot note. **Read in part:** `reviews/array-design-decisions-2026-12-12.md`, sections 0 to 8, 10, 11 and fork 8's recommendation; POSITIONS P-27, P-58, P-84, P-85, P-168, P-169, P-180, P-183, P-186, P-187, P-190, P-191, P-192; FACTS F-350, F-497, F-498, F-500, F-501, F-502, F-511 (as it stands, and as it stood at `5f0e12f1b2`); review-queue items 320, 634, 660, 661; PLAN, "The principle for the batches". **Spot-checked:** the reports and patches of slices 2, 3 and H, `cc64-stress/REPORT.md` sections 5 and 6, `java-baseline/REPORT.md` section 2, and the code at the lines that the documents cite.

**The sorting.**

- **(a)**: an answer changes, bends or reads anew a decision of the curator's, or touches a model line. It goes to him.
- **(b)**: a fix in the documents before the batch plan, with the fix named.
- **(c)**: sound as written.

No finding touches a model line. No rung of the four documents edits a line of microGPT's three programs: the programs' views are compiled as they stand (doc 1 §4.11; doc 2 §3.6).

## 1. (a) For the curator

Ordered by the rung that needs the answer first.

### A1. Rule 3e reads a value that was never written, and both documents carry it without naming the departure (needed before rung S1)

- `Specification/basic/memory-model.tex:41-43`: "a program must not read values that were never written. When a program fails, it must fail gracefully by throwing an exception."
- The memory-model review found the conflict in its section 2.7: "A read of an unwritten element that answers `0.0` (3e) reads a value never written." That review landed at `f1269d5e03` (20:21 UTC), before item 661 closed. The record does not show that the determination 3e weighed it.
- Doc 4 states the principle as M5, then gives, in its §4 table, "an element read before any write | breaks | flat: zero, `CC64(0.0, 0.0)` for a value type (3e)" with no mark of a departure. Doc 3 §4.4 presents 3e only as "what changes against the boxed store".
- Today both paths raise (`compiler/runtimeValues/FortressArrayStore.java:48`; walk's `ArrayOps.get`). Under 4b both paths would read zero, so the paths agree, and both depart.
- By P-26, the chapter (2009) is the team's later word over Maessen's 2008 unboxed store, which read `0.0`. P-180 makes a departure from the specification a defect to fix.
- P-192 sharpens it. A value object can declare a field in its body, with an initial value (`Specification/basic/objects.tex:266-308`). For such a type the all-zero element is a value that its factory cannot make (inferred example: `value object U(x: RR64) inv: RR64 = 1/x end` read as `U` with `inv` zero).
- **The ask.** Keeping 3e bends P-180. The way that keeps P-180 is 3f: a test at each read, with a written mark per element, whose cost is not measured (array review, section 4: "One more load and test on every read of the hot path; not measured"). Rung S1 builds 3e, so the answer comes before S1.
- 3c is not of this kind. The boxed store does not raise at a second `init` either, and the footnote of `arrays-distributed.tex:71` describes the implementation of its day.

### A2. The boxes that the design keeps where a static type fixes the representation (needed before rungs C2 and C7)

P-191: "Boxing remains only where no static type fixes a representation." Doc 1 §6 lists where a value is boxed, and some of its entries are places where a static type does fix one.

**Chosen, and permanent in this design:**

- **Doc 1 Q5** (§4.7, §4.6): a captured `var` and a `var` field of a multi-slot type keep "a cell that holds the box: each write makes a box", for indivisibility. Doc 3 meets the same need for a multi-slot array element without a box (M1', its §4.3).
- **Doc 1 Q3** (§4.2): "A type whose layout takes more than 16 words travels boxed in descriptors". The JVM's limit is 255 words (the same section). The 16 is "this document's estimate", and no reason is given for a cap below the limit.
- **Doc 1 Q6** (§2.3): "Zero-slot types (`()` and a value object with no fields) ... P-192's rule does not ask for them". P-192's rule is "a `value object` whose fields all have unboxed representations is itself unboxed". A value object with no field meets it, vacuously, so the sentence reads his rule otherwise without saying so. `comprises` unions are trait types, which P-192 does not cover; they stay the coordinator's.
- **Doc 2 Q6** (§3.5): in stamped code, a multi-slot value stays boxed between a producer and a consumer that a stack instruction separates, and so does "a one-slot `D` or `J` of two words". Rule p removes such pairs in straight code only: "A box carried across a loop's back edge keeps its `make`" (§3.3).

**Forced by the JVM, or by run-time services that take objects:** exceptions and `exit` values, printing, `typecase` on a subject that is not a leaf, the transaction log (doc 1 §6, item 5).

**Temporary, until a later rung:** multi-slot results as boxes (R1) until rung C4; `SEQV` until doc 1 Q7's rung; values that cross a forked arm inside a generic declaration until doc 2 Q5's stamping.

**The ask:** does P-191's sentence admit the four chosen cases? Where the review disagrees with the documents:

- Q5: use doc 3's M1' device for cells and `var` fields too: a flag per cell that a transaction sets before its commit writes the cell, and a whole read that checks the flag after a fence. One rule then serves elements, cells and fields. A4 is the other half of this question, for racing writes.
- Q3: box only at the JVM's own limit, or state why 16.
- Q6: give a value object with no field, and `()`, zero slots, so that a `()` result flattens to `V`. Doc 2 §4.3 already writes `put$u(ID)V`.
- Doc 2 Q6: for a one-slot `D` or `J`, rewrite the stack instructions by word count (`dup2`, `dup2_x1`, `dup2_x2` and `pop2` exist). Put a multi-slot value into locals. Box only where neither serves. This is inferred: no probe tried it.

### A3. What "runs as the native types run" means, with the multi-slot layout (needed before the first rung that measures the stress programs, C2)

- P-192: "It requires that the work succeed when `CC64` runs as the native types run, measured beside microGPT in two forms".
- Doc 1 §7.4 (Q9) makes the criterion operational. It sets each stress program beside "a twin that carries the complex number as two `RR64` variables", and "The criterion holds where the `CC64` form's time is within the rounds' spread of its twin's, and its orbit loop allocates no more".
- That is a reading of his acceptance criterion, and whether the work succeeds rests on it. He confirms it before a rung measures against it.
- **The stored twin is the planar layout.** Its twin holds two `RR64` arrays, which is planar: doc 2 §4.2 says "A program that wants the planar layout writes two arrays of `RR64`". Under the recommended interleaved layout, the stored criterion therefore sets interleaved `CC64` against planar `RR64` pairs, so a layout effect alone can fail it.
- **A switch to planar would be his.** Both documents recommend interleaved, with planar "only where its gain is beyond the rounds' spread" (doc 2 Q1; doc 3 Q1). Both ground interleaved in P-192's words ("the representation of P-192 laid end to end", doc 3 §2.2; doc 2 §4.2). A later switch to planar on a measurement chooses between readings of P-192's "an array's unboxed layout follows its element type's representation". If a rung's measurement favours planar, it goes to him, not to the coordinator.
- The interleaved recommendation itself needs no ask.

### A4. Racing writes of a multi-slot element (doc 3 Q4, with Q3's M3 fallback and §6.3; needed before rungs S3 and C7)

Doc 3 §5.3 recommends: "Record one ledger row for the departure" from `memory-model.tex:252-256` ("indivisibility holds for a mutable location containing a large value object"), and "Bring it to the curator beside items 504 and 510". It rightly goes to him. Its framing as "accept and record" needs to change, for three reasons:

- **P-180:** "A ledger row records a defect until its fix lands; it is no place to leave one." A departure that is designed in and then recorded is what P-180 rules out. So the ask is for a decision, not a row.
- **A difference between the paths, by design.** Doc 3 §6.3: "One cell per element keeps each element indivisible under walk, which is more than the compiled path promises for racy programs ...; a parity test must not rely on either side of that difference." P-180: "Where the two paths differ, the difference is a defect".
- **Doc 1 answers the same question the other way.** Its multi-slot cell holds a box "so that a read sees one write" (§4.6, §4.7). So a `CC64` held in a captured `var` stays whole under racing writes, and a `CC64` held in an array element does not.

The options to put to him: (i) he accepts the departure for programs outside the discipline; (ii) the strong-atomicity repair takes multi-slot writes into its step (its way is already held for him: `coordinator/CLIMB-BATCH-39.md:776`, review-queue items 504 and 510); (iii) a cost on every multi-slot write, by doc 3's written bit or a lock. One answer then serves elements, cells and fields (A2's Q5).

### A5. Doc 4's G3, and the last clause of G4, close part of what P-186 leaves open (no rung of this work needs it)

- G3: "the grain never depends on the load or the thread count. This rule is the coordinator's, stated in the brief for this note."
- G4: "what the load and the threads may decide: whether an arm forks, never anything else."
- P-186: "a dynamic choice of the grain at each point of use is to be considered later", and "Whether each kind of split later gets a value of its own, or a dynamic choice such as Steele's 2015 talk asks for, is left open."
- A dynamic grain is commonly one that reads the load (inferred: lazy binary splitting, for example, splits when the worker's own queue is empty). G3 and G4 rule that out while P-186 holds it open.
- G3's grounds are real: F-505's draws depend on the knob, and F-506's floating-point sums depend on the grouping. But the draws' ground rests on P-187's "not on the schedule", which the boot note marks as "the record's words, not his", and it adjoins item 660, which he parked.
- **The recommendation:** state G3 as the record's ground against a load-dependent grain, for him to weigh when he takes up P-186's open part, not as a rule. Or ask him now.

## 2. (b) Fix in the documents before the batch plan

### 2.1 Seams between the documents

**B1. One rung table.** The documents assign the same work to two rungs, or put it where their own rules cannot hold it:

- **The multi-slot store.** Doc 2's L4: "It is the loader's half of document 3's rungs S2 and S3". Doc 3: S2 is "about 0.5 rung on top of" that rung, "S3 ... Needs S2. About 1 rung", and "S2's half rung lies inside document 2's layout rung". The `CC64` store of width 2, the M1' check and the layout measurement sit in both L4 and S3.
- **The immutable arrays.** Doc 3's S2: "The loader puts a flat store in `PrimitiveArray⟦T,n⟧` and `PrimImmutableArray⟦T,n⟧`". Doc 2's L5: "the immutable arrays (`PrimImmutableArray`)". Doc 2's own rule ("any stamped class whose store has that type at a flat E gets document 3's flat store", §2.3) reaches `PrimImmutableArray` in L4, so L5 cannot hold it.
- **The hand-written `RR64` path.** Doc 3's S2: "The removal of the hand-written `RR64` path (section 2.3) goes here." Doc 2's L5: "`PrimImmutableRR64Array` and its `JavaRR64ArrayStore` (F-333), which the general store makes redundant".
- **The arrows.** Doc 2's L3: "synthesised arrows and tuples at flat arguments"; its §3.4: "it writes the unboxed `apply` and the bridges of document 1's section 4.9". Doc 1's C5: "arrow interfaces' unboxed `apply`; closures and wrapped arrows (4.9)".
- **The tuple classes.** Doc 2 §3.4, in L3: "a tuple class's flat fields (document 1, section 4.8)". Doc 1's C7: "tuple classes' flat fields (4.8)".
- **L3's dependencies.** Doc 1 §9: "C2, C4". Doc 2 §7: "L2; document 1's C2 and C4".

Fix: one table in one document (doc 1 §9 is the natural home), with each item in exactly one rung, S1 to S5 and L1 to L5 placed in it, and the totals counted once.

**B2. No document owns the store type's form.**

- Doc 2 §4.1: "The library makes the store at `E`: a store factory generic in its element type ... document 3 owns its exact form."
- Doc 3 §6.4: "document 2 says what in the template marks the store of `T`'s elements". Its Q7 recommends a mark "such as a store factory generic in its element type".

Neither writes the api. Fix: one document writes it and keeps it in an exported api, the condition of section 3's P-192 judgment. Its parts:

- the trait, today `JavaArrayStore` at `Any` (`Library/FortressLibrary.fsi:1665-1677`), made generic in `E`, with `makeJavaArrayStore[\E\](n)`;
- walk's glue for the generic trait;
- the compiled helpers for each layout.

The api also says that it leaves P-85's two open questions as they are. The store keeps no size field that Fortress code sees; `FlatStore`'s Java length is substrate, as the length of today's `Object[]` is.

Recommendation: make the change a rung of its own that depends on nothing, boxed on both paths, with no change of representation. L4 and S4 then build on it, and S4 can run in L4's batch. As the documents stand, doc 3's "S4 ... can run beside S2" breaks the batch rule: S2 lies inside L4, and L4 builds the mark that S4 needs.

**B3. No document designs flat cells' transaction log.**

- Doc 1 §4.7: "Inside a transaction, the log may hold the value boxed: that is the slow path, and document 4 owns its form." Doc 1 §10, risk 8: "its log form is document 4's." Doc 1's C7 "depends on C6; document 4".
- Doc 4 is "a reference note and not a design", and holds no such form.
- A `double` cell validated by the identity of a box, or by `==`, meets the `NaN` and `-0.0` cases that doc 3 §3.2 solves for elements.

Fix: design the key, the recorded value and the validation by bits of the five cell classes, after doc 3's `ElementSlot`. C7 then depends on S1, not on "document 4". Also doc 1 §1, "Forks 3 and 4 are designed in documents 3 and 4", should name document 3 only.

**B4. Flatten's receiver, the `()` result, and stamped value objects.**

- **Receivers.** Doc 1 §4.1: "`self` of a flat value object becomes its slots, first: the unboxed entry of a value object's method is static, over the receiver's slots." But a value object that implements a stamped trait interface must also carry an instance entry with a boxed receiver, since an interface of class-file version 50 has no static methods. Doc 2 §3.1's own test meets the case ("a `CC64` that extends `AdditiveGroup[\CC64\]`", and `Matrix.mul` at `CC64`). No document defines that entry or its name.
- **Stamped classes.** Doc 2 §3.4 ("For each method of a stamped class whose stamped descriptor holds a flat type, the pass adds the unboxed entry") says nothing of receivers. So a stamped generic value object's methods (`Just⟦RR64⟧`, doc 1 §2.2) have no rule. Neither does a stamped class's own field of type `T`: doc 1 §4.6's rule for fields is applied only by the code generator, and no rung applies it at stamping.
- **The `()` result.** Doc 2 §4.3 writes `put$u(ID)V`. Doc 1's flatten keeps a `()` result boxed (its Q6; today the `FVoid` descriptor, `compiler/NamingCzar.java:225`).
- **The entries' names.** Doc 1 §4.1 names an entry "The boxed name, then `$u`, then a short digest of the boxed descriptor". Every example in both documents (`TIMES$u`, `get$u`, `make$u`) omits the digest: say that the examples do.

Fix: doc 1 §4.1 and doc 2 §3.4 define all of these in the one flatten function, so that the two layers compute them alike.

**B5. A value object's fields declared in its body.** Doc 1 §2.2: "Its layout is its fields' layouts, concatenated in the order in which the object declares its fields. That is the order of its factory's parameters." An object also declares fields in its body, each with an initial-value expression (`Specification/basic/objects.tex:266-308`). These must be covered by:

- the layout;
- rule G's "a construction of a flat value object: its argument slots are the value, and no object is made" (doc 1 §3.1);
- `make$u` (doc 1 §4.6);
- doc 3's zero element (§4.4; A1 gives the consequence).

The tests of doc 1 §2.5 and §4.6 should include a value object with a body field.

**B6. Fork 7's 7a and fork 8's residue have no rung.**

- Doc 2 §3.6: "Fork 7's 7a ... (the coordinator's determination), is not needed for the general read", and "the descriptor read first (rung L3), then 7a's reads after the store (rung L4, with document 3)". L4's row does not hold 7a, and no other row does. The first sentence is a recommendation that changes the role of the coordinator's determination, stated as fact.
- Item 661: "Fork 8's residue, with 8c declined, is implementation inside the design documents." No document mentions 8i, 8l or 8h.
- The totals (doc 1 §9: 13 to 18 rungs, with doc 3's 4.5 to 5.5 beside them) leave out 7a's 1 rung and fork 8's 3 to 4 (array review, section 10).

Fix: the coordinator decides whether the descriptor read replaces 7a's role, and where 8l and 8i go, and the one table holds the answer.

**B7. Walk's half rests on untraced and undesigned parts.**

- **Walk's front of the table.** Doc 1 §2.5 has walk's choice ask "the same table at the element type that the store factory receives (document 3, section 6.4), through a front over walk's own run-time types". No rung builds that front.
- **The static argument.** Doc 3 §6.4: "whether walk passes their values to an operation was not traced".
- **The zero value.** Doc 3 §6.3 rejects a `double[]` for multi-slot types because "Making a CC64 object out of two `double`s needs walk to construct a program's value object from its slots, which no walk code does today". It then has "each cell starts holding the type's zero value". That needs the same construction, once for each store.
- **One lock per array.** Doc 3 §6.2: "The store's monitor guards each test of 'has element `i` a cell?' together with the array access that follows it". Today each element has its own cell and its own monitor. With one monitor per array, parallel writes of distinct elements contend under walk (inferred). Walk's microGPT check must stay under two minutes (P-30), and doc 3 does not measure it.

Fix: trace whether `NativeApp` passes the static arguments; design walk's front and its zero value; a lock for each element, or striped locks; and S4 measures the walk check against P-30.

**B8. The question, for a program that has opened a block.**

- Doc 3 §4.1 asks the pass to copy the accessor into the method that loops and ask the question once there ("The design asks document 2 to do so wherever it copies an accessor"); otherwise it relies on the begun flag.
- Doc 2's Q4: "copy no code; C2 inlines the accessor, document 3's begun flag lets C2 hoist the question where no block was ever opened, and the question's cost at each call is measured before a copy is built".
- C5 opens `atomic` blocks while it reads its data (`Library/FileSupport.fss:152`, `:221`, reached from `explorations/run-c5/fable/src/MicroGptData.fss:13`; checked). So every element access of C5 keeps the volatile read of the current task.
- F-498's plain form, behind its measured 11 to 14 %, asked no question at each access. No rung names the measurement for C5.

Fix: rung L4 measures the question's cost on C5's step. Doc 3's Q2 is moot under doc 2's Q4: say so.

The review disagrees with doc 3 here. A flag that never resets serves no program that reads a file through the library. A count of live transactions, raised at `TXBegin` and lowered once at each transaction's end, gives C5 the hoist once its data is read. It holds by the same happens-before argument as the flag (inferred), provided that every way out lowers the count exactly once, the JVM-error edge of the memory-model review's section 3.6 included.

**B9. The two layers' static choice, and `OverloadSet`.**

- Doc 1 §4.4 chooses "the declaration that the run-time dispatch would choose", with no mechanism.
- Doc 2 §3.1 defines the choice from the code generator's arms data: "The first arm whose test holds for those leaf types, every earlier arm's test failing".
- One function should serve both layers, as flatten does, or the layers can disagree.
- The arms data's writer is in rung L2 ("rule a in its general form, with the code generator's arms data"). Rung C3 changes the dispatch methods' descriptors in the same file, `compiler/OverloadSet.java`. Both depend only on C2, so a planner can put them in one batch, which the batch rule forbids (one declaration changed by two rungs). And L2's arms data would not describe C3's flat positions.

Fix: the arms data goes into C3, or L2 comes after C3.

**B10. Smaller seams on the layout, the store and the entries.**

- **Range checks.** Doc 3 §2.2: "one range check covers all slots of a kind (inferred)". Doc 2 §4.2's table gives, for one interleaved array, "one range check per slot, which C2 may merge (inferred)". Say the latter.
- **One place.** Doc 3 §2.2: "The logical element is one place in one array." That is false for a `MixedStore`, whose element is one place in each kind's array, as doc 2 §4.2 says.
- **The team's sketch.** Doc 3 §2.2 cites the team's `Contains`, which "concatenates a struct's fields into one record", as support for interleaving. Doc 1 §2.4 rejects the same sketch's packing into integer words, and doc 2 §4.2 cites that packing as the defect of a single interleaved array. Say that doc 3 takes the sketch's field order, not its packing.
- **Width 0.** Doc 3 §2.3 designs "A store of width 0". Doc 1 §2.3 keeps zero-slot types boxed, "though document 3's store has a form of width 0". The answer to A2 settles which.
- **The measured comparison.** Doc 3 §2.3: the two ways "differ by less than the rounds' spread in three of four timings" (slice 3). Doc 2 §4.1: "differed by less than the rounds' spread in six of eight timings, and the field was faster in the other two (F-497)". Cite one.
- **`FlatStore`.** Doc 3 §2.3: "if that pass puts the arrays in the instance instead, the instance implements `FlatStore`'s two bit methods". `FlatStore` is designed as "the abstract base", which a stamped class cannot extend. For doc 2's Q7 alternative it must be an interface.
- **The bits.** Doc 3 §9 asks the table for code that makes a value from its slots, which "the transactional path uses with `long[]` bits". Doc 1 §2.5's list gives the box and its zero, not the conversion to and from `long[]` bits.
- **The one-slot read.** Doc 3 §2.4: "a one-slot read needs no more than a one-slot access", and §4.3: "An immediate field read, `a[i].re`, needs neither M1 nor M1'". Doc 2 gives only the whole-element `get$u` (§4.3), so `a[i].re` pays the M1' fence. Say whether a field read of an element gets an entry of its own.

**B11. A question of the memory-model review that doc 3 does not carry.** The review's question 2 asks whether 3b's plain write is built now, or the strong-atomicity repair's way, which is held for the curator, is chosen first. Doc 3's I2 takes the first answer silently ("Kept by: the repair's rung"). List it as an open question, with its recommendation.

### 2.2 P-190 and P-192: the letter

**B12. The pass's rewrite of the store's accessors is keyed to method names.** Doc 2 §4.1, item 3: "In any stamped method that calls the store's `get`, `put` or `init` on a store at a flat E, the pass writes each access as `daload` or `dastore`". That keys a rewrite of the pass to three method names, and doc 2's "The pass names no library function" is then not true as written.

Fix: the store's three methods are native bindings (`Library/FortressLibrary.fss:2536-2549`). So P-191's native-binding template (doc 1 §5) emits them, calling the substrate helper for E's layout that the table answers. No rule of the pass then names a method.

Doc 3's S2 is worded by class name too ("The loader puts a flat store in `PrimitiveArray⟦T,n⟧` and `PrimImmutableArray⟦T,n⟧`"). Reword it as "every stamped class whose field has the store's type at a flat E".

### 2.3 Attribution

**B13.** These sentences present a recommendation as decided, extend a determination, or name a wrong owner:

- **Doc 2's header:** "with the multi-slot layout decided here for the coordinator to confirm". Write "recommended here".
- **Doc 2 §3.6, on 7a** (B6): a change to the coordinator's determination, stated as fact.
- **Doc 1 §2.3:** "P-192's rule does not ask for them" (A2) states a reading of his rule as the rule's content.
- **Doc 3 §5.3:** "3c's determination already declines the written bit". 3c was weighed for single-slot elements. Extending it to option 3d narrowed to multi-slot elements is the document's own step.
- **Doc 3 §10, last item:** "is answered in section 4.2 ... It goes to the curator with Q1 as the boot note plans". It calls a recommendation an answer. And the boot note now has the coordinator confirm the open recommendations before the curator sees the set.
- **Doc 3 §6.4:** "Walk must never choose by a type's name, by the same reason as the loader (P-192)". P-192 speaks of the class loader, so applying it to walk is the document's reading, a sound one. Mark it so.
- **Doc 4's E5:** its three prescriptions for a rung that changes a grouping have no owner. Mark them as the note's, or the coordinator's.

### 2.4 Rungs

**B14. Rows sized above one rung need their split named, or the planner must design it.** They are C2 ("2 rungs"), and L2, L3, L4, C7 and S4 ("1 to 2").

- C2's split must keep a type's locals with its operators' entries (doc 1 §10, risk 6).
- L3's Q5 is one sentence: "the loader stamps a generic declaration's task classes with the declaration". It stands for loader work with a known failure, slice 2's `ClassCastException` (doc 1 §3.3). Design it, or give it a rung of its own.

### 2.5 Numbers

**B15. Doc 1 §7.1 gives the superseded baseline.** It reads: "The boxed baseline (measured, rough: F-511): 2.9 ms for the `while` counter's pass of 19,046 orbit steps, about 150 ns a step".

- That is the rough cut of `cc64-stress/REPORT.md` section 5, headed "superseded by section 6". F-511 held it at `5f0e12f1b2`.
- F-511 was rewritten at `db2166c3f0`, before doc 1 landed. It now gives "57.0 ms a sweep (15.8 ns an orbit step) for the `while` counter", 33.8 ms (9.3 ns) for the tail-recursive counter, and 99.8 ms (27.6 ns) for the stored sweep.
- So doc 1's figure per step is about ten times the steady one. Replace it.

**B16. Smaller points on numbers and mechanics.**

- **Doc 1 §3:** "M took 19 % more on the product alone, every round". Slice 2's section 1 gives "M +19 %" without "every round".
- **Doc 2 §2.3:** "So the general trigger lost nothing that the rounds show". That was measured on "table all", which covers fewer classes than the general trigger. Mark it inferred.
- **Doc 4's E3:** "Walk's quick check prints the first loss as 3.3659669475848513". That is an output of 2026-11-10 (`java-baseline/REPORT.md` section 2, citing `plan-30/PROBES.md`), stated in the present tense. It stands beside docs 1 and 2's compiled 3.365966947584851, which is a different double. Date it.
- **Doc 2 §5:** "it never computes frames: ASM's frame computation asks for common superclasses ..., which would load classes during a load". The expansion that the pass follows already writes with `COMPUTE_MAXS|COMPUTE_FRAMES` (`runtimeSystem/InstantiatingClassloader.java:479`), through `FortressClassWriter`, whose `getCommonSuperClass` falls back to `Object` on failure (`compiler/codegen/ManglingClassWriter.java:38-56`). Give the pass's own reason: its new locals change the frames, and a class of version 50 verifies by type inference.

**B17. Notes for the record, not edits of the documents.**

- P-169's text goes stale when S4 and the removal of the `RR64` path land: "so walk keeps its `AtomicArray` store", and "The arrays' 7".
- Doc 4's §4 table marks its 3e row as a departure once A1 is answered.

## 3. (c) Sound as written

**The store-type row passes P-192, on conditions.** Doc 2 §4.1, item 2, flags it for this review: "the table holds one row for a type of the library's text, the store's type, bound to the substrate as the number types are bound to their payload classes." The row was judged fresh against two texts:

- P-192: "The Java store classes under the arrays are substrate, as the payload class `FRR64` is; the dimension that stays open is the element type". The layout is "triggered by the element type's representation, never by the name of a class or a function".
- P-190: "Neither the checker, the code generator, the class loader nor the library gives a named function a speed ... that other code cannot get by the same general rule". A native binding is for "an operation the language cannot express".

It passes, for four reasons:

- P-192 itself puts Java store classes under the arrays. Something in the library's text must be bound to them, as `RR64` is bound to `FRR64`.
- The row binds the store's type, the boundary at which the library's text meets those classes. It binds no array class and no algorithm.
- The trigger stays the element type's representation.
- The store's operations are a typed block of memory, which the language cannot express. They are native bindings today.

It would fail in four cases:

- **(1) The store type is not exported.** Then a program's own generic container could not hold the store type and get the same layout. Today `JavaArrayStore` and `makeJavaArrayStore` are exported (`Library/FortressLibrary.fsi:1665-1677`), and B2's api must keep them so.
- **(2) The row or its rewrite names something else.** That is, an array class (`PrimitiveArray`, `__DefaultMatrix`), an element type, or the store's method names. The method names are named as doc 2 §4.1, item 3, is written; B12 fixes it.
- **(3) The substrate classes hold work beyond memory**, such as a sum or a product kernel. That would be a Java body for speed. Doc 3 §2.3's `FlatStore` holds `get`, `put`, `init` and the bits only.
- **(4) The store type stays at `Any`.** The loader would then have to read E from the enclosing class's parameter, which only a known array class could tell it. Doc 2 §4.1, item 1, makes it generic in E.

So the row is P-192's substrate form, provided that conditions (1) and (4) are kept and (2) is fixed by B12. It needs no ask.

**Slice H's and slice 3's names are replaced, not renamed:**

- `inTable`'s class prefixes become the trigger by the static arguments' representation. Doc 2 §2.1: "It reads no class name and no function name: only the static arguments' representations."
- "Table all"'s `FortressLibrary` and `RR64` become any component and any flat argument.
- Rule a's three operators become the arms data.
- Rule r's two classes become `get$u` through the stamped interfaces.
- Slice 3's `PrimitiveArray` key becomes the store type's field.
- Slice 2's table of operators becomes the entries and the template (doc 1 §3.1).

The one name that stays is the store type's, as a row of the table, judged above.

**I5 and I6 agree with doc 2.** Doc 2 §4.1, item 4, and §4.3 take doc 3's `TXReadElement` and `TXWriteElement`, its one access-mode helper and its M1' check as doc 3 states them: "The layout asks of them one thing: a multi-slot element is one transactional element (document 3, invariant I5)". M1''s ordering argument holds on x86-64's total store order, with the fence holding C2 back. Doc 3 says that it rests there (inferred, as doc 3 marks it).

**The layout recommendation.** Both documents say interleaved, one array for each kind, and their reasons agree in substance; B10 lists the small mismatches. Doc 2 records that its writer moved from planar after doc 3 landed, and why.

**Doc 3's transaction design** (§3) is sound: the key, the recorded `long[]` of bits, validation by bits with the `NaN` and `-0.0` cases, the commit's volatile stores under the global lock, and one entry for each element. The begun flag's argument (§4.1) holds for programs that open no block (B8 gives its reach).

**Attribution.** The curator's decisions are cited by entry, and the coordinator's determinations are marked as the coordinator's (doc 1 §1, doc 2 §1, doc 3 §1, doc 4's header), apart from B13.

**Numbers that trace to their sources (checked):**

- slice 2's `unbox.patch` adds 511 lines to `CodeGen.java` and `VarCodeGen.java`;
- slice H's `RR64Unboxer.java` is 665 lines added, 556 of code (its section 3);
- slice 3's layout is 266 lines (its section 2);
- the hook adds 4 lines to `InstantiatingClassloader.java`;
- rule a: 783 and 374 bytes, 1.0 and 0.6 ms, 7 and 4 %, 3.1 and 2.9 MB;
- rule c: 0.7 and 0.6 ms;
- rule r: 1.1 ms (C4, every round) and 0.6 ms (C5, mixed);
- rule i: 30 and 24 % slower;
- U with Z: 4.3 and 3.4 ms (30 and 23 %); with p: 4.5 and 4.0 ms (33 and 30 %);
- "table all": −0.04, −0.08, −1.08 and −1.33 ms;
- the classes rewritten: 27 and 34, and 47 and 53 under "table all";
- slice 3's seven sizes;
- Z on top of G: 6 and 15 %;
- F-498: 1.97 and 1.45 ms;
- F-489: 1.5 to 1.9 %;
- plain access on the leaf: 1.2 to 1.9 ms;
- R-948: 2,405 to 2,994 of 3,000;
- F-505's draws: 521.7676945254582 and 463.24514346229864.

**Code citations (checked):** `NamingCzar.payloadObjects` (`:638-656`); the comment "when we unbox, this will be type-dependent" (`CodeGen.java:6248`); `OverloadSet.java`'s 3,097 lines; `V1_6` (`InstantiatingClassloader.java:78`); the stub (`:168-170`); the store trait (`FortressLibrary.fss:2536-2549`); `equalityRule.fields`, which compares a field that is no Fortress object by `equals` (`nativeHelpers/equalityRule.java:83-92`), so doc 1 §4.6's finding holds in the code, latent until fields are flat; C5's `atomic` blocks in `FileSupport.fss`.

**The first batch.** The decompositions allow a first batch of independent rungs (section 5).

## 4. The open questions, one by one

For each: does it conflict with another document; is it open, or settled by an entry; and must its answer go to the curator. The review's own recommendation is given only where it disagrees.

**Document 1**

- **Q1, a multi-slot result travels in a carrier that the caller passes (R2), after the box (R1).** No conflict: doc 2 §4.3 uses the carrier at `CC64`. Open; the coordinator's.
- **Q2, the layout record as a `static final String` constant.** No conflict: doc 2 §2.2 reads it. Open; the coordinator's.
- **Q3, a cap of 16 words.** No conflict between the documents. Its answer bends P-191: A2.
- **Q4, the caller emits a native helper's call itself.** No conflict. Open; the coordinator's. One point for its rung (inferred): a caller compiled against another component's analysed tree must be recompiled when that binding changes, so the caches' rules must see the dependency.
- **Q5, a captured multi-slot cell holds a box.** Its device conflicts with doc 3's M1' for elements. Its answer bends P-191, and it is one question with A4: A2.
- **Q6, zero-slot types and `comprises` unions stay boxed.** It conflicts with doc 3 §2.3's store of width 0 and doc 2 §4.3's `V`. For a value object with no field, P-192 settles it the other way: A2. The unions stay the coordinator's.
- **Q7, `SEQV` slot by slot in a later rung.** P-168 settles the semantics (bits). The timing is the coordinator's.
- **Q8, the `native.` wrapper folded into the boxed entry.** The coordinator's.
- **Q9, the twin of two `RR64`s.** It reads his acceptance criterion, and meets Q1 of docs 2 and 3: A3.

**Document 2**

- **Q1, interleaved, one array for each kind.** It agrees with doc 3's Q1. The coordinator's, with A3's condition.
- **Q2, the dispatch's arms as a data constant.** It agrees with doc 1 §4.5. The coordinator's; B9 asks that one function serve both layers.
- **Q3, places found by analysis, not by marks.** The coordinator's.
- **Q4, copy no code.** In effect it conflicts with doc 3's ask (B8). The coordinator's. Under the coordinator's own rule it is consequential, since it bears on C5's speed, so it lands with its default and is asked; it does not change a decision of his. The review disagrees with doc 3's flag that never resets (B8).
- **Q5, task classes stamped with their declaration.** The coordinator's. It needs design (B14).
- **Q6, values boxed across stack instructions.** It bends P-191: A2. The review disagrees for `D` and `J`.
- **Q7, the store as an object.** It agrees with doc 3 §2.3. The coordinator's; `FlatStore` must be an interface for the alternative (B10).

**Documents 3 and 4**

- **Q1, interleaved.** As doc 2's Q1.
- **Q2, the answer read at entry in a method that opens blocks.** It extends 3b, the coordinator's. It is moot under doc 2's Q4 (B8).
- **Q3, M1'.** It agrees with doc 2 §4.1. The coordinator's. Its M3 fallback goes to the curator, as doc 3 says.
- **Q4, accept racing multi-slot writes and record them.** A4.
- **Q5, arrays made inside a transaction.** Settled in direction by P-180, with P-183's ground (`atomic.tex:63-66`). The test first and rung S5 are the coordinator's.
- **Q6, walk's multi-slot store.** It narrows 4b, the coordinator's. It contradicts itself on the zero value (B7).
- **Q7, walk sees the element type.** Doc 2 agrees, but no document writes the form (B2).
- **Plain or opaque access (§4.2).** The coordinator's: no decision of his changes. Under the coordinator's own rule it is consequential, since it bears on microGPT's speed (F-498) and the record does not settle the mapping onto the JVM, so it lands with its default and is asked. Doc 3's routing, "to the curator with Q1 as the boot note plans", differs from the boot note's plan now.
- **Not listed:** the memory-model review's question 2 (B11).

**Answers that must go to the curator:** doc 1's Q3, Q5, Q6 and Q9; doc 2's Q6; doc 3's Q4, and its Q3 only if M3 is taken; doc 2's and doc 3's Q1 only if planar is taken. Beside them go determination 3e (A1) and doc 4's G3 (A5).

## 5. The rung decompositions, and the first batch

**A first batch of independent rungs exists:**

- **C1**, the table: the class in `Unbox.java`'s role, `NamingCzar`, `FortressMethodAdapter`, `NumeralCoercionFold`, and the layout record in a value object's class.
- **S1**, the flat store classes and the transaction's element slots: `Transaction.java` and new classes in `compiler/runtimeValues/`.
- **The store-api rung that B2 proposes:** the store trait in `FortressLibrary.fsi` and `.fss`, `NativeArray.fss`, `nativeHelpers/arrayOps`, and walk's glue.

They depend on no rung and change no declaration in common. S1 builds 3e, so it waits for A1. C1 can compute zero-slot layouts whatever A2 answers, since their use is C2's.

**After the first batch:**

- The chain C1 → C2 → (L2, C3, C4) → L3 → L4 is serial, so the batches after the first stay thin.
- L1 can join C2's first half.
- L2 and C3 must not share a batch (B9).
- S4 can join L4 only once the store's api is its own earlier rung (B2).

**The estimates against the probes:**

- Where a prototype exists, the documents' basis matches the reports: 511 lines (C2), 556 of code (L2), 266 (L4), a hook of two calls (L1).
- The other rows are estimates, and most are marked soft.
- L3 looks low for what it holds: entries and bridges in every stamped class, interface and springboard, with the locals renumbered; the synthesised arrows and tuples; the stamping of task classes; and the general read (B14).
- Doc 1's own total, 9 to 11 rungs, is the sum of its rows. Across the documents, 7a and fork 8 are missing from the totals (B6).

**Rows whose content is a hand-wave:**

- L3's Q5 (B14);
- L4's "the store's type at E (with document 3's api)", whose api no document writes (B2);
- C7's "document 4" (B3);
- S4's "walk's choice by the one table" (B7);
- C3's choice mechanism (B9).

The other rows name their files, their rules, their tests written first and what they must show, which is enough to brief.

## 6. Verdict

**Not a rewrite.** The structure, the general forms and the semantics hold. What needs fixing is local:

- B1: one rung table;
- owners for two pieces of design: B2, the store's api, and B3, flat cells' transaction log;
- three gaps in the one function and the table: B4, receivers, `()` and stamped fields; B5, body fields; B7, walk's front and zero value;
- B6: the placement of 7a and fork 8;
- B12: the letter of P-190 in doc 2 §4.1;
- B13: the attribution fixes;
- B15: the stale baseline.

**After those (b) fixes, the batch planner can brief rungs from these documents without inventing design.** The first batch can be briefed once B2's rung is written, with S1 after A1 is answered. The other (a) answers are needed before the rungs that each item names: A2 before C2 and C7, A3 before the first measurement against the stress programs, and A4 before S3 and C7. A5 blocks no rung of this work.
