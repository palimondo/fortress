<!-- The check of the clarity workflow's chunk "runtime", 2026-12-25: each of the ten rewritten entries against its sources, the cold reader's answers against the source meaning, the coverage of plan.md's claims, the re-sort's rules, and what each entry adds. Nothing was built or run but reads, greps, pdftotext and the two mechanical checks. -->

# Check of the chunk "runtime"

Read: `proposals.md`, `clean.txt`, `proposals.apply`, `cold-read.md`, `assessment.md`, `plan.md`, `concepts.md`, `resort.md`; the ten entries at the base; and for each entry the report section, code, test, row and decision that it names. C-numbers are those of `plan.md`.

## In short

- Pass: F-523 and F-625 (F-523 with one sentence to cut).
- Fidelity failures: F-524, F-584, F-593 (two), F-597, F-622 (two), F-628.
- Wording only: F-585, F-627.
- Coverage: no failure in any entry.
- The gravest: F-593's new sentence, that a getter "answers for the lowest" instance. The design says it; the code generator does something else, by reading.

## The mechanical checks

- Openings that hold `R-N`, `P-N` or `F-N`: none printed.
- `proposals.rewrite`, `proposals.add`, `splits/`, `repoint.md`: there are none, and none is needed.
- `proposals.apply` without its header, blank lines and `by:` lines is `clean.txt`, line for line.
- No line number stands in the ten entries.

---

## F-523 · reading an array element that was never written

**Fidelity: pass.** Checked at `arrays-distributed.tex` (paragraph and footnote), `memory-model.tex` "Principles", `init`'s comment in `FortressLibrary.fsi`, the report's sections 2, 3 and 7, R-1478 and review-queue item 675. That the arrays chapter's sentence also stands in the Working Draft is new in the entry and right: `Specification-1.0-frozen/advanced/parallelism-locality/arrays-distributed.tex` holds it, and so does `fortress.1.0.pdf`; the alpha and the beta do not. "Of an array that a factory makes" is the report's section 2 and still so: no factory names `PrimImmutableRR64Array`. Whose the decision is stays ("the curator's to decide").

**Comprehension.** The reader has the source meaning. His one double reading is what R-1478 is: the missing `catch`, or the whole question. The row holds the first.

**Class rule (one added sentence).** "and only the principle and the comment say that such a read raises" repeats what the three sentences before it say of the footnote, the comment and the principle. No reader decides otherwise with it. Cut it, and name the review in the same step:

> As the report below reads it, the arrays chapter asks for no check.

**Wording, small.** "with an error that no `catch` takes (R-1478)" → "with an error, and no `catch` takes it (R-1478, the error that cannot be caught)".

## F-524 · `hashCode` and `hash`

**Class fidelity.** "only two drafts declare them, `Library/incomplete/basic/Fortress.Core.fsi` and `Fortress.Standard.fsi`". "Them" is both methods. `Fortress.Core.fsi` declares both, on `Any`. `Fortress.Standard.fsi` declares only `getter hashCode(): ZZ64`, on `BooleanInterval`, and no `hash`. The old entry said less: the search "finds only the declarations in the drafts". Wording:

> In `Library/` and `ProjectFortress/LibraryBuiltin/` only a draft declares both on `Any`, `Library/incomplete/basic/Fortress.Core.fsi`; the draft `Fortress.Standard.fsi` beside it declares a `hashCode` on one other type.

The rest holds: trait `Any` in `objects.tex`, the empty `trait Any` of `AnyType.fss`, `Map`, `Set`, `IntMap` ("Map from an integer key"), the search run again.

**Comprehension: pass.** That no row is named is right: none holds the gap, and `proposals.md` lists the run that a row waits for.

## F-584 · forwarding methods in the compiled library

**Class fidelity** (an old fault, kept). "So to give each method a second form, such as one with unboxed parameters, is mostly a matter of forwarding methods". The report says half: "Forwarders are half of the code […] Each one with a flat type in its signature gets a twin", and gives as the wrong choice "an unboxed twin of a forwarder thought rare". Nothing there says "mostly". The cold reader stopped at the same word ("Half is not 'mostly'") and found two readings with different consequences. Wording, with the next clause:

> So a second form of each method, such as one with unboxed parameters, is owed to these forwarding methods too, and one that only `forwardingMethod` writes misses those of the other writers.

**Wording, small.** The reader cannot tell whether what `InstantiatingClassloader.forwardingMethod` writes is in the count, since stamped classes are not. It is: `CodeGen` calls it at four places. → "They are written at several places: `InstantiatingClassloader.forwardingMethod`, which `CodeGen` calls too, and in `CodeGen` `tupleElementsBridge`, …".

**A concept the reader lacked:** "stamps" (the class loader's writing of a class for one set of static arguments). `concepts.md` has it, for `compiler.md`; right.

The figures (8,379 = 10,670 − 2,291; 4,331) and the seven writers hold. The two names that climb batch 46 removes are in `proposals.md`.

## F-585 · the size of dispatch methods

**Fidelity: pass.** 34 of 115 is more than a quarter; 8 of 135; `CodeGen.openedSizeCall` does call `RTHelpers.loadClosureClass`; the inference is marked as one, as the report's G5 does; F-302 holds the limit.

**Class wording:**
- "(F-456, the compiled call at an opened size)" says the hard word again. → "(F-456, a call whose size is read off the value when it runs)".
- "So a test added to a dispatch method" reads at first as a test program. → "So a run-time test added to a dispatch method".
- "8 of 135 are" beside "more than a quarter" gives one share and one count. → "fewer than a tenth are", and in the limits "A few of these hold a `typecase`". Then both groups stand as shares, and the counts are the report's.

**Concepts the reader lacked:** "generic arm", on which the opening rests. `concepts.md` puts it in `compiler.md` beside the dispatch method; right. "Stamps", as in F-584.

## F-593 · run-time descriptors and variance

**Class fidelity 1 (the gravest of the chunk).** "Where a type has several instances of one generic above it, the one getter answers for the lowest, as the design states it by the team's rule that a unique lowest one exists." The design does say it (`05-variance.md`, 5.3), as a conclusion of its own. The code does not do it, by reading. `CodeGen.RttiClassAndInterface` takes a getter's answer from the type's own `extends` clause where the generic stands there, and else from the first direct supertrait in a hash map's order that has the generic above it. It compares no instances. So for an object that extends both `C[\Animal\]` and a `Sub[\Dog\]` below `C[\Dog\]`, the getter would answer `Animal`, and not the lowest. The entry's evidence line then says that "the general rule for the getters" was read in the code, so a reader takes the sentence for the tree's behaviour. No program meets the case today: the checker refuses two unlike instances of one generic above a type (R-850). The cold reader is blocked by this sentence too: he cannot tell when the case arises, which design is meant, and whether the code does it.

The condition is worth keeping for whoever builds the test, in its true form:

> There is one getter for each parameter of a generic. Variance would allow two instances of the generic above one type, which the checker refuses today (R-850); the design wants the lowest then (section 5.3), but the code generator takes the answer from one direct supertrait and compares no instances.

"The writers of the number" in the evidence line then becomes "the general rule for the getters and the interfaces, which instance a getter answers for, and the writers of the number, read in the code". If the fix round cuts the sentence instead, that is no loss of an old claim: `plan.md` has none like it.

For the coordinator: `05-variance.md`, 5.3, "So the descriptor's one getter for each stem answers the lowest instance", does not hold for today's code, by reading. No run can show it until R-850 is repaired.

**Class fidelity 2 (a condition is missing, in the old entry too).** The probe ran against the compiler's prelude: `run.sh` unsets `FORTRESS_LIBRARY`, `RttiProbe.java` asks `CompilerBuiltin$Number`, and the design says "The probes ran against the prelude". → "observed at `e95e207f4e`, against the compiler's prelude, for one generic with one parameter, one step above the type".

**Class wording:**
- "whether the Java class of the one type is assignable to that of the other": the reader asks whether it is the descriptor's class or that of the values. It is `javaRep`, the class or interface that stands for the type. → "asks only whether the Java class or interface that stands for the one type is assignable to the other's (`javaRep`)".
- "A test by the generic's name and its arguments, asked of the same descriptors, answers true for both" can be read as a test of the tree. → "A test by the generic's name and its arguments, written in the probe and asked of the same descriptors, answers true for both."
- The reader does not learn that the wrong answer is known and planned. → "(F-592, what a program with such a trait meets; variance at run time is future work, P-62, the curator's decision)". Without it a worker could set out to build it.
- "`CImpl[\Dog\]` as a `C[\Animal\]`": add "with `Dog` below `Animal`".

**A concept the reader lacked:** the descriptor of a type at run time, and `covariant`/`contravariant`. `concepts.md` has both; right.

The rest holds: `RTTI.runtimeSupertypeOf`, the parts of `TupleRTTI` and `ArrowRTTI`, the exception of `KindOp`, the 0 of `addKindAndNameToStaticParams` and `NamingCzar.p`, the paper's sentence.

## F-597 · a program's own integer type

**Class fidelity** (an old fault, kept). "Among them are […] and generic code with promotion." The report names two things: "Generic code over `Integral`, and the promotion of a `ZZ64` beside a `ZZ128`." In `Checks128.fss` they are apart: `c7`, `twice` over `I extends Integral[\I\]`, and `m1` to `m5`. No check is generic code that promotes. The second is already in the list as "a narrower integer beside it". → "and generic code over `Integral`".

**Class wording:**
- "before the library's general `=` was generic" blocks the reader: he cannot tell whether the count is out of date, or in which direction. → "Of 76 things that `ZZ64` does, more than half worked on both paths at `e95e207f4e`. The count was not taken again since the library's `=` began to use such a type's own `=` beside a narrower integer (below)." That it did is `tests/NumberEqualityOwnTypeWalk`; how many of the 76 change is in `proposals.md` for a worker to run.
- "A library that treats a program's type in its identities and array factories runs under walk": the reader is blocked at which library, and at "identities". → "A trial copy of the one library, whose zero, one and array factories took a program's type, ran under walk, but the compiled checker refuses it for want of two rules: …".
- "and the checker accepts it only through a hole in its check of closed traits (R-487)": "it" is the header, and what follows for the type is not said. Review-queue item 710 says it: "a repair of that check would refuse it". → "and the checker accepts this header only through a hole in its check of closed traits (R-487), so a repair of that hole would refuse the type". Whoever repairs R-487 decides by it.
- "beside any other number, F-622" has no predicate. → "what `=` answers beside any other number is in F-622".

**Checked and right:** the declaration; the rows R-436, R-1356, R-1624 and R-1625 for what each clause gives them; P-174 for the sign; P-44, the curator's; the two rules, bounded to the identities and the factories (the report's other four refusals are a missing getter); the count's removal. No live file cites 45: PLAN and item 710 cite the entry for "runs" and for the header.

## F-622 · `=` between two numbers of the library

**Class fidelity 1.** "Any other two values compare by `SEQV`." Read as it stands, it holds for two strings or two lists, which have an `=` of their own. The source speaks of the general `=` alone: "The library's general `=` now compares two numbers […] by their exact values […] and any other two values by `SEQV`"; P-165 has it so too. The cold reader found both readings. → "The general `=` compares any other two values by `SEQV`."

**Class fidelity 2.** "Compiled, for two integers of different types it took some twenty times as long as the `=` of one type". The condition is dropped: the report's figures are of a `ZZ64` and a `ZZ32` **typed `Any`** (105 ms against 5), and of a `ZZ64` and an `RR64` typed `Any` (700). At their own types a `ZZ64` and a `ZZ32` convert and never reach the general `=`, as the entry itself says. The reader asks exactly this: is `zz32 = zz64` slow in a loop? → "Compiled, the general `=` took some twenty times as long as the `=` of one type for two integers of different types typed `Any`, and over a hundred times for an integer and a float."

**Class wording:**
- "A generic Euclid's `if b = 0` ends, compiled, at …" blocks the reader. → "So generic code over `I extends Integral[\I\]` can ask `b = 0`: Euclid's algorithm written so ends, compiled, at `ZZ`, `ZZ64` and `ZZ32`."
- "though `n.asRR64 = x` is true for them": `n` and `x` have no introduction, and stand again in `n + x` and `(n, x)`. → "the `ZZ64` `n` of 2^53 + 1 does not equal the `RR64` `x` of 2^53, though `n.asRR64 = x` is true".
- "That holds at the ten pairs": the subject is the general `=`. → "The general `=` runs at the ten pairs …, and compiled also where a static type hides one of two numbers of different types."
- "It builds P-165": the nearest subject is a timing. → "This `=` builds P-165, …".
- The general `=` has no form in the entry that owns it, and F-597's reader lacked it. → at its first mention "the library's general `=`, `opr =[\T\](a: T, b: T)`". It belongs to this entry; F-597 then needs no word on it.

**Checked and right:** the prelude's refusal (`EqRefused`); "narrowest type" (P-165, F-324); two floats at `RR64` (`equalNumbers`); the infinities, the NaN, the ten pairs, 2^53 + 1 and Euclid, all asserted by `NumberMixedEqualityWalk`; the two ways of an own `=` (`NumberEqualityOwnTypeWalk`, `OwnEquals.fss`); R-1016 with the curator's acceptance; R-1437; 21 and 140 times. P-209's reader loses no condition. `SEQV` is defined in `revival-changes.md`, "`=`", which the reader did not open: no concept is owed.

## F-625 · object expressions

**Fidelity: pass. Comprehension: pass.** `DesugarerVisitor.forObjectExpr`, F-654 (the name's form), F-442 and R-375 hold what the pointers say. The compiled half and the switch are R-375's and stand as pointers, against the plan's "every claim stays" and by the rule; `proposals.md` says so.

## F-627 · the prototype of a component store

**Fidelity: pass.** Checked at `component-system.sh`, the patch, the report's 3.6 and its history (January 2012), and R-1033, R-1223, R-1224, R-1225.

**Class wording:**
- "`bin/fortress` has no command to upgrade (R-1033), to extract or to install, which has no script either (R-1223), or to constrain or to hide, whose script is empty (R-1224), and it builds no compound component (R-1225)" takes two readings: do the relative clauses hold for one verb or for both? → "`bin/fortress` has no command to upgrade (R-1033), to extract or install (R-1223), or to constrain or hide (R-1224), and it builds no compound component (R-1225). In the scripts, `install` is missing, and `fhide` is an empty file."
- "the folder of code to run has room for one class of a name" → "the folder from which a program runs can hold only one class file of a name".
- "the study reads the names of `HygienicRenamer` as made for this gap (F-628, its unfinished rule)" → "by the report, the names that `HygienicRenamer` was to give would have closed this gap (F-628, its unfinished rule)".
- "turns a commented block of … on again" → "brings back a block of … that is commented out".

**A concept the reader lacked:** the compound component and its parts. Only this entry and F-628 use it, and this entry owns the subject, so a few words here serve better than a skill part: "link components into a compound component, one component that holds the others". The specification calls the parts constituents (`basic/components/basic.tex`, "Link").

## F-628 · `HygienicRenamer`

**Class fidelity.** "The rule is unfinished: a name declared without its api's name, as a component writes its own declarations, comes back unchanged where it is declared and renamed where it is used". It bounds the fault to the unqualified name, so a reader takes the other form for right. The probe shows it wrong as well: `Greeter.greet: at a declaration Gary?Ralph?greet, at a use Gary?Greeter?greet` (`renamer.txt`). Whoever repairs only the first form still has names that do not match. The writer's note in `proposals.md` names this output and draws nothing from it. The sentence is also too wide on its other side: a name that `Gary` exports is not renamed at a use (`replaceAtUse`), as the sentence before it says. Wording:

> The rule is unfinished: where a name is declared, it does not give the new name that it gives where the name is used, so the two would not match. A name declared without its api's name, as a component writes its own declarations, comes back unchanged, and `Greeter.greet` becomes `Gary?Ralph?greet`. Operators are left as they are.

**Class wording:**
- The reader asks how the names were observed if `walk` applies no rule. → "Evidence: the names that the two methods give when a program asks them, and the unchanged tree, observed at `54323c51ee` …".
- "Its `walk`" → "Its method `walk`", since the record's walk is the interpreter.
- "a compound component `Gary`" → "a component `Gary` that holds other components", which carries the concept without F-627.

The three cases of the rule hold by the code (`replaceAtDecl`, `replaceAtUse`) and the report's 3.1.

---

## Coverage

Each claim number of `plan.md` was looked up at the place that `proposals.md` gives.

| entry | claims | kept | pointer to the row or entry that holds it | removed, and the removal's test |
|---|---|---|---|---|
| F-523 | C1–C9 | C1–C5, C6 (verdict, with whose the decision is), C7, C8 (kinds of evidence), C9 | – | the days, the PDFs' lines, the unknown authors: P-26 asks for the later text, and the years give it. Pass |
| F-524 | C1–C6 | all | – | the properties and the remark on hash tables: in the specification's trait, which the entry names. `weight`, `balancedAdd`, `SkipList`'s comment: no decision; PLAN holds the last. Pass |
| F-584 | C1–C7 | all | – | the second jar (part of C6). Pass |
| F-585 | C1–C11 | C1, C2 and C4 as shares, C5–C11 | – | C3, the largest sizes and medians, the second jar: the share decides. Pass |
| F-593 | C1–C7 | all | – | line numbers. Pass |
| F-597 | C1–C11 | C1–C5, C7–C11 | C6 (F-622); the symptoms of C4 (R-1624) | the count 45, the eleven and seven lines: no live file cites them. Pass |
| F-622 | C1–C9, C11–C13 | all of these | – | C10, the 23 places: no live file cites it; who changes the general `=` compiles the library. Pass |
| F-625 | C1–C6 | C1–C3, C5, C6 | C4 and the compiled half of C1 (R-375) | – |
| F-627 | C1–C8 | all | the gaps of C4 beside R-1223 and R-1224 | "two weeks later" (part of C5). Pass |
| F-628 | C1–C7 | all; C2 and C3 corrected | – | – |

No failure of class coverage. The words that say whose a decision is stand in F-523 (R-1478), F-597 (P-44) and F-622 (P-165, R-1016). The live files that cite an entry of the chunk (PLAN, review-queue item 710, P-209, F-131, F-280, F-324, `sources.md`, the orientation's `key.md`) still find what they cite it for.

## Rule

- One failure: F-523's added clause, above.
- Openings: each is one sentence with the entry's own claim, no number, no limit. F-593's and F-625's have two halves that one subject joins; they pass.
- No line number, no state word, no skill named, no rule of work, no row's message or workaround.
- `key.md:231`, "unless it declares an `=` (F-622)": listed rightly in `concepts.md`; the line stands as quoted.

## What the text adds

Characters of the entry's line, old and new.

| entry | old | new | added sentences or clauses, their source, and the test |
|---|---|---|---|
| F-523 | 1,882 | 1,621 | "of an array that a factory makes" (report, section 2): keeps, a scope. "Both stand in the Working Draft": keeps, P-26. "only the principle and the comment say …" (section 3): **fails**, a repetition |
| F-524 | 1,036 | 769 | "no program that calls the two was run": keeps, the kind of evidence. "over integer keys" (`IntMap.fss`): keeps, the choice of a key |
| F-584 | 1,140 | 1,122 | none |
| F-585 | 1,321 | 1,495 | the second kind of method that makes the counted call (code, F-456): keeps, bounds the share. "is inferred from their sizes" (G5): keeps |
| F-593 | 1,281 | 2,147 | the exception for operator parameters (code): keeps, for who builds the test. The lowest instance: **says more than its source**, above. "for one generic with one parameter, one step above the type": keeps, a condition. F-592's pointer: keeps |
| F-597 | 2,013 | 2,060 | "before the library's general `=` was generic": keeps in other words, above. "which the curator keeps closed": keeps, whose the decision is |
| F-622 | 2,045 | 2,689 | the prelude's refusal (the review's section 12): keeps, a path's limit. The two ways of an own `=`: keep, they correct a clause that was too wide. "It builds P-165": keeps. "which the curator accepts until walk runs the checker" (R-1016, P-209): keeps |
| F-625 | 732 | 698 | F-654's pointer: keeps, since who builds the compiled pass must form such a name without a folder |
| F-627 | 1,048 | 1,500 | what `linker/` took over and what not (3.6): keeps, it bears the claim that `linker/` is no successor. The operation at each row: keeps. F-628's pointer: keeps |
| F-628 | 786 | 1,192 | the three cases of the rule (code, 3.1): keep, for who finishes it. The kinds of evidence: keep |
| sum | 13,284 | 15,293 | |

## Concepts

`concepts.md` names the right terms and homes, with two changes:
- the general `=`: its form belongs in F-622, which owns it (above); the skill part can still have the word.
- compound component: a few words in F-627, not "nowhere".

"Opens a value to its size" (F-585) needs no home: the gloss of F-456 above says it.
