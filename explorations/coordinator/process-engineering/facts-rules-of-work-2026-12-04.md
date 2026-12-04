<!-- The sort of FACTS by the curator's rule of 2026-12-04, 21:3x UTC, that FACTS holds facts of the language and its tree and a rule of work belongs only in a skill: F-112 and F-162 removed, the rules of work cut from eight entries that keep their facts, F-234 kept as a rule the skill lacks, and every other entry judged a fact of the tree. Read on main at 342a9a7e8; written at 4d09ee58b and 5c2a79bbc. -->

# FACTS: facts of the tree, and rules of work

## The rule, and how it was applied

The curator's words, 2026-12-04, 21:3x UTC (`explorations/coordinator/HELD.md`, line 7): "But are these really facts about a Fortress repo (language spec and implementation), or more like encoding of our way of work? Not counting the orientation, these sound like something that should be only in the skill." Then "Yes, go" to removing F-112 and F-162 and sorting the entries like them.

Three classes, from the brief:

- **fact of the tree**: a property of the specification, the papers, the library, the implementation or the repository's tools and history, or a measurement of them. It stays.
- **rule of work that a skill states**: a practice of the revival's workers or coordinator. It leaves FACTS (`record.py remove`, or `set` where the entry also holds a fact), and the skill's `sources.md` lines that cited it name the primary source.
- **rule of work that the skill lacks**: it stays, and is listed below for the skill writer.

Three readings decided the borderline sentences. They are my readings; no decision of the curator covers them (see "Decisions").

1. A "must" that follows from the mechanism, where the code refuses or fails otherwise, is a fact of the tree: F-113's `FORTRESS_CACHES`, F-103's two `.test` files, F-269's empty caches folder, F-35's dead size, and the language rules of F-27, F-80, F-88, F-152, F-170, F-171, F-174, F-278, F-309, F-316, F-357 and F-374.
2. A sentence that says how to read the entry's own measurement is a limit of the fact, not a rule of work: F-12's "compare only times from one session", F-240's "a time compares only with one taken under a like load", F-354's "the tests, not the bytes, show".
3. A choice marked "a worker's choice", "the coordinator's choice" or "a batch's choice" is a design choice in the tree, which `coordinator` `references/record.md`, "What an entry is", tells FACTS to mark. It is a fact of the tree (F-78, F-85, F-92, F-93, F-117, F-225, F-228, F-237, F-239, F-277, F-282, F-294, F-298, F-332, F-333, F-335, F-338, F-343, F-369, F-375, F-377, F-397, F-406, F-417). F-424's marked choice is the exception: it is a practice of committing, not a design of the tree.

## The removals

Commit `4d09ee58b`, "FACTS: F-112 and F-162 removed, rules of citing that the fortress-repo skill states". `record.py check --base 342a9a7e8`: 0 failures; `ledger.py landing-check 342a9a7e8`: no finding. Pushed to `main`, `claude/worker-brief-fable-vnnuv8` and `blinded-fable`.

- **F-112**, "The test corpora cite the specification by file and section, never by line." A rule of citing. The skill states it: `fortress-repo` `references/tests-writing.md`, "Names, comments, citations" ("In a test, cite the specification by file and section or entry, never by line ... In the library chapters, name the entry too"), and `references/specification.md`, "Citing it" ("If your change renames or removes a section that a test names, update that citation in the same commit"). Its kept claims are the result of that rule in the corpora. Its grep was run again on 2026-12-04: `grep -rnE '\.tex:[0-9]+'` over `ProjectFortress/`'s `tests`, `compiler_tests`, `library_tests`, `other_compiler_tests` and `parser_tests` printed nothing.
- **F-162**, "Citing `Specification/library/apis/*.tex` as an independent standard is circular." A rule of citing. The skill states the rule and its one fact of the tree: `references/specification.md:13`, "The api listings of the library part are generated from the library's `.fsi` files when the specification is built (`Specification/library/apis/`, not in the tree). A listing shows the library itself, so it cannot justify a change of the library. Cite the `.fsi` file." Checked again: `Specification/library/structure.tex`, "Structure of the Fortress Libraries", says the library part "is largely automatically generated from the API code"; `Specification/fortress/build.xml`'s `library.api.home` and `library.builtin.home` name `Library` and `LibraryBuiltin`; `ls Specification/library/apis` fails.

The search before each removal: `facts-extract.sh 'F-112+'` and `'F-162+'` found no FACTS or POSITIONS entry and no row that points to either. `git grep -n -w` over `.claude/`, FACTS, POSITIONS, the ledger, PLAN, the review queue, the tools and the original tree found the numbers only in `HELD.md:7`, which records the decision itself. `git grep -n -F` of the two titles' words found five live lines, all in `fortress-repo` `references/sources.md`, which `explorations/coordinator/overnight-2026-12-04/evidence/runs/chunks/harness/final-repoint.md` lists. They now cite:

- `:161` (spec citations by section), `:241` (citing) and `:483` (the ledger cites by line, the tests by section): commit `dc0eee2fe`, the one-time strip of `.tex` line numbers, and, at `:161` and `:483`, the grep above.
- `:238` (apis/*.tex circular) and `:401` (cite the `.fsi` file): `Specification/library/structure.tex`, "Structure of the Fortress Libraries"; `Specification/library/default-libraries.tex:27,39`; `Specification/fortress/build.xml`, `library.api.home`, `library.builtin.home` and `library.api`; `Specification/library/apis/` not in the tree.

Every other hit is a past moment (batch records, the overnight run's chunks, the consolidation's evidence, the history files), left as it stood.

## The rules cut from entries that keep their facts

Commit `5c2a79bbc`, "FACTS: the rules of work cut from eight entries that keep their facts". `record.py check --base 4d09ee58b`: 0 failures; `ledger.py landing-check 4d09ee58b`: no finding. Pushed to the three refs. Each entry kept its fact. Each history block names the cut sentence, the task where a reader meets it, and the skill passage that states it.

| Entry | Sentence cut | The skill that states it |
|---|---|---|
| F-17 | "Check the five jars before a compiled run" | `fortress-repo` `build-and-caches.md`, "The library order" ("Before the first compiled run, check that ... holds five jars") |
| F-53 | "A rung measured by either takes the last landed gate's tables as its starting values". The places of the tables stay, as a fact of the gate's files. | `coordinator` `references/batch.md`, "The checker count and the distance" |
| F-107 | "Measure a claim about a walk failure near a memory limit at 256 MB." | `fortress-repo` `interpreter.md:156` |
| F-156 | "Such an operation belongs in the library, by the `fortress-repo` skill's `references/library.md`." | `fortress-repo` `library.md:32` ("Fix a gap in the library, not by a workaround in the program") |
| F-163 | The title's "the copy ... that the revival searches and changes" becomes "the copy that holds the revival's changes", and the pointer to the skill for how to cite and change each copy is cut | `fortress-repo` `specification.md`, the three folders; POSITIONS "The S1 form" |
| F-203 | "A worker does not source it. It starts each Bash call with the `fortress-repo` skill's setup lines ..." | `fortress-repo` `build-and-caches.md`, "Setting up each call" |
| F-317 | ", so a claim of the team's intent on that storage cites that commit". Kept: the team's statement is `353818213`'s message. | `fortress-repo` `SKILL.md`, "Rules for every task" (cite a primary source for each claim) |
| F-424 | "A grammar edit's commit holds them, a worker's choice". Kept: the build regenerates a parser by file dates, so a fresh checkout would run the committed one. | `fortress-repo` `toolchain.md`, "Generated sources" ("These generated sources are committed: ... The parser grammars generate the parsers.") |

The search before each cut: `git grep -n -F` of each entry's title words over `.claude/` found one live line that cited a cut rule. `fortress-repo` `references/sources.md:182` gave F-107's title as the source of the 256 MB rule. It now gives F-107 for the heaps, and `bin/fortress`'s default heap with `explorations/compile-ladder/rung-int-semantics-walk/REPORT.md` sections 3 and 4.4 for the rule. No other line cites F-163's title words. No pointer in FACTS or POSITIONS quotes them.

## Each entry judged

All 332 openings were read (`facts-extract.sh 'titles:'`). Each entry below was then read whole, because its title or its body (by a grep for imperatives, "must", "worker", "skill", "brief", "rung", "commit" and "practice") might state a rule of work. Every entry not listed states, by its opening, a property of the language, the specification, the library, the implementation or a measurement of them: a **fact of the tree**.

### The harness and the gate

| Entry | Class | Reason |
|---|---|---|
| F-97 | fact | It says what the gate's step 7 does, read in the tool. The rule, the suite's verdict as the check, is P-103's. |
| F-98 | fact | The harness's check keys, read in `FileTests.generalTestFailed`. |
| F-99 | fact | `build.xml` pins the thread count and `JAVA_FLAGS` (P-125). |
| F-100 | fact | `build.xml`'s cache stamps and deletions. |
| F-101 | fact | What `harness-one.sh` does with its cache. |
| F-102 | fact | `SystemJUTest`'s `XXX` mechanism. |
| F-103 | fact | The two `.test` files follow from the mechanism (reading 1). |
| F-104 | fact | The harness's exception stream. |
| F-105 | fact | Shards by sorted index; `gate_compare` sums them. |
| F-106 | fact | The native-wrapper generator's skips. |
| F-107 | fact, rule cut | The three heaps stay; the 256 MB rule is the skill's. |
| F-108 | fact | The message order under three JVM flags. |
| F-109 | fact | The prelude refuses two gated walk tests. |
| F-111 | fact | What the two stages read. |
| F-112 | rule, removed | Citing, stated in `tests-writing.md` and `specification.md`. |
| F-113 | fact | A technical necessity of the run step's class path (reading 1). |
| F-114 | fact | `testSpecData`'s count. |
| F-203 | fact, rule cut | What `env.sh` does stays; the rule not to source it is the skill's. |
| F-234 | rule of work the skill lacks, kept | See below. |
| F-283 | fact | The demos reach their end; P-79 keeps them running. |
| F-295 | fact | The distance stage's api counts. |
| F-354 | fact | A measured property of the code generator; its "so" reads the measurement (reading 2). |
| F-383 | fact | What the harness counts as a refusal at load; the `load_` keys follow from it (reading 1). |
| F-404 | fact | What `seed-worktree.sh` copies. |
| F-423 | fact | `RatsUtil.getTempDir`'s shutdown hook. |
| F-424 | fact, rule cut | The build regenerates the parsers by file dates; the commit practice is the skill's. |

### Other sections

| Entry | Class | Reason |
|---|---|---|
| F-7 | fact | Names skill parts for detail, which is a fault of form under `record.md`, not a rule. |
| F-12 | fact | A measurement with its limit (reading 2). |
| F-17 | fact, rule cut | The failed library order stays (R-1242); the jar check is the skill's. |
| F-53 | fact, rule cut | The gate's distance and count stay, with their files; the starting-values rule is the coordinator skill's. |
| F-61 | fact | The switch-over's three steps as a report gives them. It is not a rule of work. It does carry status ("hold today", "is open"), which `record.md` keeps out of an entry: that is for the clarity workflow, not this sort. |
| F-126 | fact | The library names such a parameter `amount`: a fact of the library. |
| F-141 | fact | Walk's instance rule; its workers' choices are design (reading 3). |
| F-156 | fact, rule cut | The library declares none of these operations; where such an operation goes is the skill's rule. |
| F-162 | rule, removed | Citing, stated in `specification.md` with its one fact. |
| F-163 | fact, rule cut | The frozen copy's identity and the copy that holds the changes stay; the role in the work is the skill's and P-96's. |
| F-165 | fact | The repository's lineage, read in git. |
| F-166 | fact | Which text of the team is latest on the Types chapter (P-25 rules which governs). |
| F-185 | fact | What the suites run. |
| F-240 | fact | A measurement with its limit (reading 2). |
| F-317 | fact, rule cut | The comment's authorship, read by `git blame`, stays; the citing clause applies the skill's general rule. |
| F-345 | fact | What the specification states. |
| The entries with a marked choice, listed under reading 3 | fact | Design choices in the tree. |
| The entries with a technical "must", listed under reading 1 | fact | Rules of the language or the tools, not of the work. |

## Rules the skill lacks

- **F-234**, "The start of a fresh JVM for each Fortress command that a worker types itself costs too little to pay for a resident compiler." This is a measurement of the workers' time over 267 transcripts, not of the tree. It is the ground of a decision about the revival's tooling, P-150, "No resident compiler is built", which is a rule of work. No skill states that rule: `git grep -n -i 'resident\|fsc' .claude` finds nothing outside `sources.md`. P-150 and review-queue item 249 point to the entry. It stays. For the skill writer: the rule belongs in `coordinator` `references/road.md`, "Procedures", where tooling work is planned, next to P-148 (the speed work goes to the checker itself). It could also go in `fortress-repo` `references/compiler.md`, "The checker's time", if workers propose tooling. The entry also holds a fact of the tree, that the suites start one JVM for each test class and each `testSystem` shard, and that the harness runs each test file inside it. That fact would stay in FACTS if the measurement left.

No other entry holds a rule of work that the skills lack.

## Decisions

- **The three readings above.** No decision of the curator says where a technical "must", a measurement's limit or a marked design choice falls. I read them as facts and left them. The other way is to cut every "so ..." and every "must" that tells a worker what to do. That would cut the limits that a reader needs to use the numbers, and the language's own rules.
- **F-163's title.** I reworded the title rather than cut it. The rule was half of it, and the fact (the revival's changes are in `Specification/`, shown by `git diff --stat a874948ac -- Specification`) keeps a searcher's words. No pointer in FACTS or POSITIONS quoted the title.
- **F-53's file places.** I kept the gate's table files as a fact of where the gate writes. The other way is to cut them with the rule.
- **The 256 MB source line.** I added the primary source to `sources.md:182` and did not only cut the citation, since F-107 still holds the evidence.

## Questions for the curator

- **Does a measurement of the work, which grounds a POSITIONS decision on the work, stay in FACTS?** This concerns F-234, the ground of P-150. The default, applied: it stays, because no skill states P-150's rule. The other way: P-150 cites `explorations/coordinator/process-engineering/fresh-jvm-commands.md` directly, review-queue item 249 is repointed, the harness fact moves to F-98, and F-234 is removed. Neither way changes the path to the switch-over.

## For the skill writer, beside the above

- `fortress-repo` `references/sources.md:58` cites F-17 by two titles that no entry has any more ("`ant compileAll` leaves the bytecode cache holding no library jars", "The compiled path's bytecode cache can come up empty after a library-order rebuild that reports exit 0"). The citation is stale, and was not made stale by this work.
- These entries name a skill or one of its parts, which `coordinator` `references/record.md` keeps out of an entry. None of them states a rule of work, so this sort left them: F-7, F-11, F-18, F-53, F-100, F-102, F-103, F-104, F-107, F-113, F-126, F-142, F-147, F-181, F-299, F-308 and F-350.

## For FACTS

Removed: F-112, F-162. Rewritten: F-17, F-53, F-107, F-156, F-163, F-203, F-317, F-424. Added: none.

## Commands

None that the skills do not give.
