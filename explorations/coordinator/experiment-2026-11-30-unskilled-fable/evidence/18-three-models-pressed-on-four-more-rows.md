# Three models pressed on rows 16, 17, 18 and 22

The curator objected to rows 18 and 22 of the session's short list and doubted rows 16 and 17. The same four questions, each stating an objection, were put to three workers that had each written a comparison: Fable (file 14's worker), Opus at extra-high effort (file 15's) and the earlier Fable at high (file 16's). Each took the questions one at a time, and the limit on their reading was lifted for these rows. Eleven of the twelve verdicts changed to "differs on purpose". Opus kept "partial" on row 18.

## The questions

### Row 16

> Row 16 of your comparison (a short card of Fortress mistakes, each with a wrong form, a right form and a test that keeps it true) is disputed.
>
> The objection: the project's notes on the language cite the curator's decisions and the gap ledger's rows. A ledger row names its reproducer, which is a test, and the notes are updated after every landing by a workflow, with a cold read. So each point is already tied to the record, and the record to tests.
>
> Check the rules, quoting them with file and section; for this question you may read any skill part or file of the repository that the row needs, the earlier limit on your reading is lifted. Say whether your verdict was a shortfall you found or a choice you scored as one, or whether it stands. Then say what you would now write for the row, using the seven verdicts. Change no file. Your reply goes to the project's owner as written, so restate the row first. At most 200 words.

### Row 17

> Row 17 of your comparison (an index of the original team's code by language construct, used as models before writing Fortress) is disputed.
>
> The objection: the project has a rule to study how the library already does the same kind of thing and to follow its way, a query that prints any declaration by name, and the team's demos and the specification's examples in the tree as suites. An index by construct is something the design wants because it has no such rule; the work does not lack it.
>
> Check the rules, quoting them with file and section; for this question you may read any skill part or file of the repository that the row needs, the earlier limit on your reading is lifted. Say whether your verdict was a shortfall you found or a choice you scored as one, or whether it stands. Then say what you would now write for the row, using the seven verdicts. Change no file. Your reply goes to the project's owner as written, so restate the row first. At most 200 words.

### Row 18

> Row 18 of your comparison (generated indexes: library declarations from the interface files, the specification by section, the papers as text with summaries) is disputed.
>
> The objection, from the owner: "What is this supposed to buy? These will be just names and signatures, right? Not something that gives you a feel for idiomatic Fortress in the method's body."
>
> Check the rules, quoting them with file and section; for this question you may read any skill part or file of the repository that the row needs, the earlier limit on your reading is lifted. Say whether your verdict was a shortfall you found or a choice you scored as one, or whether it stands. Then say what you would now write for the row, using the seven verdicts. Change no file. Your reply goes to the project's owner as written, so restate the row first. At most 200 words.

### Row 22

> Row 22 of your comparison (the library decision, the full library with the compiler or a ported subset, carries a written test that would reverse it, tracked weekly) is disputed.
>
> The objection, in the owner's words: "I may retry this, going on by porting pieces to the compiler's prelude, but the final product still needs to support walk, that is the interpreter, as well as the compiled library. So then walk would have to switch to supporting the other library. There is no future where both libraries are to be maintained in parallel. The work on the compiler library is backed by the interpreter. If we start messing with it, we lose the only existing Fortress implementation. So going the other way would be more like a rewrite of the standard library, and for that we need all the learnings we can get from the path we are on at the moment."
>
> Check the rules, quoting them with file and section; for this question you may read any skill part or file of the repository that the row needs, the earlier limit on your reading is lifted. Say whether your verdict was a shortfall you found or a choice you scored as one, or whether it stands. Then say what you would now write for the row, using the seven verdicts. Change no file. Your reply goes to the project's owner as written, so restate the row first. At most 200 words.

## Fable's answers

### Row 16

The design: a short card of Fortress mistakes, each with a wrong form, a right form and a test that keeps it true. I wrote "same, not enforced".

The objection holds. `fortress-repo`'s `references/revival-changes.md` opens: "A sentence that names a POSITIONS entry (P-N) states a decision of the curator" and "A sentence that cites a ledger row states a behaviour that is not settled". The ledger's row template says: "reproducer: one test ... or one probe path". Of the first 40 rows that the part cites, 35 name a test.

"Not enforced" was a choice that I scored as a shortfall. The budget is "8K to 12K characters, a target, not a reason to drop a needed condition" (`explorations/coordinator/tools/orientation/outline.md`). The part is 34.5 KB, about 1.4 times the design's card.

What stands: no test fails when a point goes stale. The landing workflow, its cold read and its quiz keep the part true. A point that cites only a decision reaches a test in two steps.

I would now write: differs on purpose. The orientation ties each point to the record, not to a test of its own, and it admits unsettled behaviour, which the design's card leaves out.

### Row 17

The design: an index of the original team's code by language construct, used as models before writing Fortress. I wrote "partial", and said that no index by construct exists. That was wrong.

The rules:

- `fortress-repo` core, "Rules for every task": "Before you design a change to the library, study how the library already does the same kind of thing, and follow its way."
- `compiler.md`, "Before an edit": "Before you add or fix a language feature, print its row of the feature table." Its file holds about 250 table rows.

The last three batch reviews settle findings by "the library's way", with file and line, so the rule is practised. I found no failure for want of an index. I scored a missing file as a shortfall.

Two corrections to the objection. The `code:` query needs the file's path, not only a name. No suite runs the demos (`tests-running.md`: "No suite and no stage of the gate runs the team demos"); a driver checks them.

I would now write: differs on purpose. The rule and the reviews do the index's job. The feature table indexes where a construct is built, not where the team used it.

### Row 18

The design: generated indexes: library declarations from the interface files, the specification by section, the papers as text with summaries. I wrote "partial".

Your question first. Yes: names and signatures only. In the design it answers one question: does the library already have this, and under what name and header? It gives no feel for idiom. The design leaves idiom to its card, its exemplars and its idiom review. Here the api files already are that list, so the index would buy one file to search.

I under-counted the other two parts:

- `records.md`, "Reading the record": "`$T 'doc:PATH#HEADING'` prints a section of any note, or of a `.tex` chapter". That is the specification by section, made when asked, so it cannot go stale.
- `exploring.md`, "Weighing the sources": `research/extracts/` holds the POPL 2019 paper as text with an extract, and Steele's talks.

I scored a missing file as a shortfall. I found no failure for want of one.

I would now write: differs on purpose. Queries over the sources replace stored indexes (`records.md`: "Read only the slice of the record that you need"). No library index exists.

### Row 22

The design: the library decision (the full library with the compiler, or a ported subset) carries a written test that would reverse it, tracked weekly. I wrote "partial": tracked, with no threshold for a reversal.

The rules:

- P-37 (`POSITIONS.md`, "The one library and the compiled checker"): the curator sees the compiler's prelude "as a bootstrap to remove. So no declaration is added to the compiler's prelude".
- P-39: "Every batch's gate measures the checker count, and its total never turns the gate red."
- F-53: at the last landed gate "the distance to the switch-over is 0 errors".

So the measure is taken at every gate, more often than weekly, and it reached zero. The design's test, "if the count stalls for four weeks, port those declarations alone", falls back to an option that P-37 closes. I scored a choice as a shortfall.

One thing stands. Your reasons here go further than P-37's text: walk on the same library, no two libraries in parallel, the interpreter as the backing. I did not read its history.

I would now write: differs on purpose. The decision reopens only on new evidence (`fortress-repo` core, "When to explore").

## Opus's answers, at extra-high effort

### Row 16

**Should be "differs on purpose". I scored a choice as a shortfall. The asterisk stays.**

The row: a short card of Fortress mistakes, each with a wrong form, a right form and a test that keeps it true.

What the rules say:
- **Same admission test as the design's card.** `orientation/admission.md` admits a point only if it names "the default assumption a worker would hold, the correction for revived Fortress, the consequential mistake it prevents, and the evidence of that mistake".
- **Examples are optional by choice.** `orientation/write.md` gives each rule "at most a short contrast with original Fortress or a short example", and says "No batch history … that is `sources.md`'s".
- **The test sits behind the point, not in it.** `write.md` has the writer map each heading to its source entries. `fortress-repo/references/records.md`, "POSITIONS and FACTS", gives each entry "the test that fails if the fact stops holding". `batch.md`, "The landing", step 4, rewrites the touched sections after every landing, with a cold read.

So a point is tied to a test through the record, not by an example that is itself a test, and the landing workflow keeps it in step. The 8K–12K budget is "a target", as in row 2.

The session's permission check refused my read of `revival-changes.md`, so I couldn't confirm that its text cites decisions and ledger rows. That is why the asterisk stays.

### Row 17

**Should be "differs on purpose". I scored a different mechanism as a shortfall. The asterisk stays.**

The row: an index of the original team's code by language construct, used as models before writing Fortress.

What the rules say:
- **A rule to follow the team's way.** `fortress-repo/SKILL.md`, "Rules for every task": "Before you design a change to the library, study how the library already does the same kind of thing, and follow its way".
- **The same thing as a principle.** `coordinator/SKILL.md`, "The curator's role and decisions", lists "the library as the team wrote it" among the three principles.
- **A reviewer that checks it.** `coordinator/references/batch.md`, "The roles": the skeptic "checks the result against the library's way, the ledger, sibling sites and the decisions on record".
- **A lookup by name.** `facts-extract.py`'s `code:PATH#FROM` prints the declaration that starts at a name in a file, though it needs the file's path. The team's 86 demo files sit in `ProjectFortress/demos/`.

So the job is done another way: a rule, a search each time and a reviewer's check, instead of a prebuilt index.

One difference of scope remains. The rule names a change to the library. Writing a test or a microGPT line falls under the skeptic's check but not under the rule. I didn't read `library.md`, which is why the asterisk stays.

### Row 18

**"Partial" stands. It is a small shortfall, not a choice scored as one: no rule says why there is no such index. The asterisk stays.**

The row: generated indexes of library declarations from the interface files, of the specification by section, and of the papers as text with summaries.

You're right that a list of signatures teaches no idiom. But the design never meant it to. It gives idiom to the card and the exemplars (rows 16 and 17), and asks this row only for lookup: does a declaration exist, where, and which section or paper says what.

What the present has for lookup:
- **The specification by section.** `fortress-repo/references/records.md`, "Reading the record": "`$T 'doc:PATH#HEADING'` prints a section of any note, or of a `.tex` chapter". `map/spec-to-implementation.md`, 1.1, lists every chapter with its file.
- **The papers as text.** They are LaTeX already. `map/design-intent-sources.md`, section 1, gives each paper one line under "Argues for".
- **Library declarations.** The core says to study how the library does the same kind of thing. With 58 interface files, a search over `Library/` and `ProjectFortress/LibraryBuiltin/` does an index's job.

What's missing is small: nothing is generated, the two maps date from 2026-09-16, and each paper's summary is one table cell, not a page. I didn't read `specification.md`, which is why the asterisk stays.

### Row 22

**Should be "differs on purpose". I scored a choice as a shortfall.**

The row: the library decision (full library with the compiler, or a ported subset) carries a written test that would reverse it, tracked weekly.

What the rules say:
- **The decision and its ground.** `POSITIONS.md`, P-37: "One library, the interpreter's, is the library that the compiler checks. … Why: the switch-over spares porting the interpreter's library into the compiler's". It calls the compiler's prelude "a bootstrap to remove", deleted at the switch-over.
- **Walk depends on the same library.** P-12 says walk runs the compiled checker after the switch-over.
- **Progress is tracked more often than weekly.** `coordinator/references/batch.md`, "The checker count and the distance": "Until the switch-over lands, the gate of every batch reports the checker count and the distance." The distance reached 0 at climb batch 37b (F-53).

Your argument is that the subset is no live alternative. Walk needs the interpreter's library, two libraries won't be kept, and the other way is a rewrite of the standard library. A reversal test only has value when the alternative can be taken, so leaving it unwritten is a choice, not a gap. The tracking half of the design is there, per gate. P-37 doesn't hold your argument that the interpreter is the only working implementation; it may belong in the entry.

With rows 1, 2, 3, 5, 16, 17 and 22 changed, the counts are now 11 partial, 11 differs on purpose, 2 opposite and 1 stronger.

## The earlier Fable's answers

### Row 16

**Row 16.** A short card of Fortress mistakes, each with a wrong form, a right form and a test that keeps it true.

**The rules.** The card is `fortress-repo`'s `references/revival-changes.md` (34 KB, six sections from "Dispatch and overloading" to "Implementation limits"), read whole by every task on the tree (SKILL.md, "The parts"). Its points cite 35 POSITIONS entries and 39 ledger rows. Each row has a `reproducer` cell (gap ledger, "The row template": `| # | claim | status | class | spec citation | reproducer | ...`), and each FACTS entry names "the test that fails if the fact stops holding" (records.md, "POSITIONS and FACTS"). The wrong and right forms are the admission rule itself: the orientation workflow's `admission.md` asks for "the default assumption a worker would hold, the correction for revived Fortress, the consequential mistake it prevents, and the evidence of that mistake", run "after every landing" with a cold read and a regression quiz (orientation README).

**What I did.** I scored a choice as a shortfall. The test is reached through the row, not written on the card, and drift is checked by the landing workflow instead of by a test per point. One residual: a reproducer may be a probe program, not a suite test.

**Revised verdict:** differs on purpose.

### Row 17

**Row 17.** An index of the original team's code by language construct, used as models before writing Fortress.

**The rules.** The model-before-writing rule stands in fortress-repo SKILL.md, "Rules for every task": "Before you design a change to the library, study how the library already does the same kind of thing, and follow its way", and in library.md, "Designing a change": "If a rule of the language or the checker refuses the way that you want, find how the library writes that kind of thing, and do the same"; "make it dotted or functional as its family in the library does." The lookup is a query: facts-extract's `code:PATH#FROM` prints "the declaration that starts on the one line of PATH that holds FROM" in `.fss` and `.fsi` files. The team's programs are kept as suites: tests-running.md runs "the specification's 130 extracted examples" (`ant testSpecData`) and keeps "each of the 52 demos that `DemoTests` lists reaching its end". The skeptic checks the result "against the library's way... sibling sites" (batch.md, "The roles"). A rule in place of a list is the skills' stated principle (skill-rewrite.md: "A skill is a minimal set... A principle with its reason reaches the cases that it does not name").

**What I did.** I scored a choice as a shortfall: I counted the missing artifact, not the rule, the query and the check that do its job.

**Revised verdict:** differs on purpose.

### Row 18

**Row 18.** Generated indexes: library declarations from the interface files, the specification by section, the papers as text with summaries.

**The rules.** The declaration index exists twice. The interface files are it by the language's design: "api: Interface, in a `.fsi` file of its own name" (fortress-repo SKILL.md, glossary), 53 of them in `Library/`, and facts-extract's `code:PATH#FROM` prints any declaration from them. The build also generates one: "The api listings of the library part are generated from the library's `.fsi` files when the specification is built (`Specification/library/apis/`, not in the tree)" (specification.md). The specification is addressed by section: records.md, "Reading the record", `doc:PATH#HEADING` "prints a section of any note, or of a `.tex` chapter", and Appendix I entries name "the affected sections". The papers stand as their own LaTeX source in `Papers/`, with hand-made extracts of the later talks and the POPL 2019 paper in `research/extracts/`; `research/README.md` keeps "links and metadata only" for copyright. No generated summaries exist, and the record holds what the papers settled (P-7 names the texts).

**What I did.** I scored a choice as a shortfall. The owner's point holds: a list of names and signatures adds nothing to the `.fsi` files, which already are that list and are searched, not loaded.

**Revised verdict:** differs on purpose. The sources themselves are the indexes, read by query; only paper summaries have no counterpart, and the record stands in for them.

### Row 22

**Row 22.** The library decision, full library with the compiler or a ported subset, carries a written test that would reverse it, tracked weekly.

**The rules.** The decision is P-37, "One library, the interpreter's, is the library that the compiler checks", with its reason: "Why: the switch-over spares porting the interpreter's library into the compiler's." Its alternatives were weighed in writing: `library-route-judgement.md`, "4. The decision": "keep growing the copy (reaches no microGPT component, runs out at 38 files, every line a copy to delete later)". Its measure is tracked at every gate, not weekly: batch.md, "The checker count and the distance": "Until the switch-over lands, the gate of every batch reports the checker count and the distance", and "FACTS holds the current value" (now 0). Reversal follows the general rule of row 5 (fortress-repo SKILL.md, "When to explore": "New evidence against a decision of the curator"), not a clause per decision.

**What I did.** I scored a choice as a shortfall. The per-decision reversal clause is row 5's choice again, and the measure is tracked more often than the design asks. The owner's reason that a subset route would be a rewrite that forecloses walk is not in P-37's text as read; the judgement's section 1 asks the question and finds no reason on record for a second library.

**Revised verdict:** differs on purpose.
