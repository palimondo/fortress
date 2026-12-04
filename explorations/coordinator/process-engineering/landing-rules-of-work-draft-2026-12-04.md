<!-- Draft words for the record-landing workflow's sort, entries and check briefs, so that a landing writes no rule of work into FACTS and files no gap-ledger row known only by reading the code; for the curator's yes, not applied. -->

# The landing briefs: rules of work and rows known only by reading

Two rules of the curator, 2026-12-04 (`explorations/coordinator/HELD.md`, "Held in chat (2026-12-04)", 21:3x and 21:4x):

- FACTS holds facts of the tree. A rule of how the revival's workers or the coordinator work belongs only in a skill. His rule of 2026-11-24, that a skill holding a rule is no ground to cut a fact, protects facts of the tree only.
- A gap-ledger row known only by reading the code is not filed as known. A worker runs a reproducer first.

Each draft below gives its place, the old words around it, and the new words. Paths are under `explorations/coordinator/tools/record-landing/`. The same rules landed in `coordinator` `references/record.md`, "What an entry is", in `fortress-repo` `references/records.md`, and in `record-clarity/resort.md`; the drafts use their words.

## 1. `sort.md`

### 1a. A rule of work is routed to a skill

Place: "What decides a line", a new bullet after the bullet that begins "A clause that the batch or its review owes the record".

Old words around it:

> - A clause that the batch or its review owes the record goes to the entry that owns its question, found by the same search, or to a new entry where none does. The entry that the review names is its home only when it owns that question.
> - Check the skill in the same way.

New bullet, between them:

> - FACTS holds facts of the tree: facts of the language and of the original tree as the revival changes it, that is the specification, the papers, the library, the implementation with its build and its test harness, and measurements of them. A fact about the cloud platform, or about the revival's own tools, hooks and workflows, has a skill for its home, never an entry: route it as a rule of work below. A rule of work is a rule of how to do a task, which holds whatever the facts are, and no entry is its home. What a fact means for the work, such as what it blocks or makes wrong, is not a rule of work, and stays in its entry by question 2 of "What an entry is". Put each rule of work that the batch, its review or a draft entry states in "For the coordinator", one rule to a change: its home is the skill passage that states it, or the skill part where it belongs, and its ground the rule's words and where they stand. Where an entry that the batch added or changed holds a rule of work that a skill states, its change of kind "the pass" cuts it.

### 1b. A row known only by reading goes to a worker

Place: "What decides a line", the bullet "The gather closes rows."

Old words:

> - The gather closes rows. A change closes no row, and `ledger.py landing-check` must stay clean.

New words:

> - The gather closes rows. A change closes no row, and `ledger.py landing-check` must stay clean.
> - A row is filed only for a defect that a run shows: a test, a probe, or a command with its output, also where no program can observe the defect. A defect that the batch or its review knows only by reading the code gets no row from the landing. Put it in "For the coordinator", one defect to a change, with the code that shows it: a worker runs a reproducer before the row is filed. A row that the batch opened with no run behind it gets the same change.

### 1c. "For the coordinator" names both

Place: the paragraph after the list, which begins "End `owed.md` with a section".

Old words:

> These are the skill sentences that the batch made false (the review's part on them, and each passage that your check of the skill found), the entries for the orientation update, a fault of the batch script or its manual, and any change to the boot note or the held list, which are the coordinator's.

New words:

> These are the skill sentences that the batch made false (the review's part on them, and each passage that your check of the skill found), each rule of work and the skill passage for it, each defect for a worker to reproduce, the entries for the orientation update, a fault of the batch script or its manual, and any change to the boot note or the held list, which are the coordinator's.

## 2. `entries.md`

### 2a. The writer writes no rule of work

Place: "Bounds, new evidence and length", the bullet that begins "A cut loses nothing".

Old words:

> The report section that the entry names is the entry's source and holds the detail already, so it is no home for a cut. No claim is cut because the skill holds it, or should. A term that "What an entry is" keeps out of an entry goes to your report's section "Terms".

New words:

> The report section that the entry names is the entry's source and holds the detail already, so it is no home for a cut. No fact of the tree is cut because the skill holds it, or should. A rule of work, a rule of how to do a task that holds whatever the facts are, is not a fact of the tree: write none into an entry. What a fact means for the work, such as what it blocks or makes wrong, is not a rule of work. Where an entry that you write holds one that a skill states, cut it. Where no skill states it, keep it, and list it in your report's section "For the skill writer". A term that "What an entry is" keeps out of an entry goes to your report's section "Terms".

### 2b. The writer files no row known only by reading

Place: "What stays as it is", after the bullet "A row's status. The gather closes rows; you close none."

New bullet:

> - A defect that its ground shows only by reading the code. Write no row for it, and no rewrite that makes a row state it as run. List it in your report's section "For a worker to run", with the code that shows it: a worker runs a reproducer before the row is filed.

### 2c. The report's sections

Place: "Your files, in the run's folder", the bullet on `entries-report.md`.

Old words:

> Then five sections under these headings, word for word, since the later stages find them by their headings: `## Not in owed.md`, each change that you made and that `owed.md` lacks (above); `## For the skill writer`, each passage of the `fortress-repo` skill that an entry of yours makes false or that the cold reader found in conflict with one, one passage a line, its path and line first, then the false words and the entry or row;

New words:

> Then six sections under these headings, word for word, since the later stages find them by their headings: `## Not in owed.md`, each change that you made and that `owed.md` lacks (above); `## For the skill writer`, each passage of the `fortress-repo` skill that an entry of yours makes false or that the cold reader found in conflict with one, one passage a line, its path and line first, then the false words and the entry or row; and each rule of work that an entry holds and no skill states, with the entry; `## For a worker to run`, each defect known only by reading (above);

The rest of the sentence stays: `## Terms`, `## Decisions not taken`, `## Questions for the curator`, and "A section with nothing in it holds "None."".

## 3. `check.md`

### 3a. The checker flags a rule of work

Place: "The six classes", the bullet **direction**.

Old words:

> - **direction**: pointers run one way, as "What an entry is" says. An entry that names a skill, or a part or a section of one, in its text, its Source or its Detail fails. So do a row that names an entry, and an entry that restates a row's message, cause or workaround where the row's number and a few words would do.

New words:

> - **direction**: pointers run one way, as "What an entry is" says. An entry that names a skill, or a part or a section of one, in its text, its Source or its Detail fails. So do a row that names an entry, and an entry that restates a row's message, cause or workaround where the row's number and a few words would do. So does an entry that the round wrote with a rule of work, a rule of how to do a task that holds whatever the facts are: a rule that the round added, or one that a skill states and the round kept. What a fact means for the work, such as what it blocks or makes wrong, is no rule of work, and does not fail.

## Points for the coordinator

- The second rule is drafted for the sort and the entries writer, as the held line names. The checker has no line for it. If the curator wants the checker to flag a row filed from reading alone, the words would go into **fidelity**, beside the sentence on `rows.rewrite`.
- 2c adds a sixth section to `entries-report.md`. The stages that read that report by its headings (`checks.sh`, the judge, and the coordinator's own reading of the landing) would need to read `## For a worker to run` too. That was not checked here.
- The rows that a batch opens are written by its gather, not by the landing. 1b only routes such a row. The gather's own brief is outside this draft.
