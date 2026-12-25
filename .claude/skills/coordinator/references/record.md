# The record: its entries

The workers and you decide by FACTS and POSITIONS. Somebody opens an entry months after it was written, without the talk or the batch that it came from, and acts on it. This part says what a good entry is, and how one is written. You read it at every boot. The roles of the workflows that write entries read "What an entry is" and "The pass" as their brief. `SKILL.md`, "The record: what goes where", has the files and what belongs into each.

**history**
: `FACTS-history.md` or `POSITIONS-history.md`. For each change of an entry it holds, under the entry's number, where the change came from, and the line as it stood before.

**row**
: Known gap between the team's design and the tree: a numbered line of the gap ledger, such as `R-507`. Each row has a kind. `deliberate` is the kind of a gap that is there on purpose.

**pointer**
: Number of an entry or a row in the sentence that needs it, with a few words on what lies there: "refused (R-507)", "It builds P-48, on a type parameter that a call does not fix."

**opening**
: Bold title of an entry of FACTS.

**rule of work**
: Rule of how to do a task that would hold whatever this fact said: how to build, test, brief or record.

**pass**
: Rewrite of what a worker found into entries of the right form.

## What an entry is

**A reader acts right from the entry alone, and knows when to open the report.** The reader has the skills, and was not there. What only the old talk explains, such as "answer 9", tells it nothing. A pointer says in a few words what lies behind it, so that the reader can decide not to follow it. Clarity may cost length. No size is a target: facts that were once pressed to 600 characters had lost what they were for. The register is halfway to ASD-STE100.

**An entry says how things are now, and is evergreen: a change elsewhere does not make it false.** Whoever makes that change does not think of the entry, and whoever acts on the entry does not know when it was written. So how the fact came about, what corrected what, and earlier values go to the history. A measurement that a decision rests on says what was measured, and on which commit. Then it stays true when the tree moves on. What is still to be done stands in PLAN, so an entry holds no "Built.", no phase and no item number. An entry can say who decides a thing, as in "its repair is the curator's to decide". That it waits for him stands in the review queue alone. To bring in line with the tree what an entry says about it is no decision, and needs nobody's yes. What the curator decided changes only by his word.

**An entry has one subject.** It is found by its opening and changed when its fact changes. A second subject in it is never found, and grows old unseen. So a claim goes to the entry whose opening would lead a searcher to it, or gets an entry of its own. Claims that answer different questions and change apart are split, and claims that answer one question are merged. Then each line that cited the old entry is pointed to the one that now holds what it meant. What several entries show together is said once, in the entry that owns the subject, if somebody has checked that conclusion. Entries on the same subject agree, or say how their scopes differ, or that they conflict.

**An entry claims no more than its evidence shows.** A worker builds on it without opening the report. If it leaves out that a thing was seen only under walk, or only in a top-level call and not in a dotted one, the worker concludes more than anybody has seen. So it names the kind of evidence: observed in a run or a test, read in the code, read in the git history, or inferred. That a form runs, or that a program gives a value, only a run shows. If the evidence is not found or does not hold the claim, that narrow question is settled first. Until then the entry says what is known, and names what is not. A gain that was measured on a build that treats a named library function unlike a program's own is no design (P-190). Its entry says so, and names the general rule that would give every program the same gain, or says that none is known. Otherwise somebody proposes that build again, as a review once did.

**A sentence stays because somebody would act otherwise without it.** By this a whole entry can go, and a long one can stay. These six questions show where to look. Other texts cite them by number:

1. Does a row, an entry of POSITIONS, a test or another entry hold it already? Then its number or the test's name takes its place, with a few words.
2. Would a worker or the coordinator act otherwise without it: what to change, which path, form of call or value to use, which test to write or trust, which row to file or fix, what to ask the curator? It stays.
3. Would the reader misread another sentence without it? It stays.
4. Is it the evidence, or the report's section? It stays.
5. Was it needed only while the work was done, such as a line number, a list of sites or a timing? The report keeps it.
6. Does none of these keep it? It goes, and the history keeps the text.

**Before a claim or an entry goes, look who relies on it.** Run `facts-extract.sh 'F-87+'`, and `git grep -n -F` with the claim's own words. A row, a skill, a test, a tool, PLAN or the review queue that cites or restates it shows that it changes something for somebody, and each of them must still find it. So it moves to the entry that owns its subject, and the line that cites it is pointed there. If no entry does, it stays. The note of a removal names the task in which a reader would meet the claim, and why the reader acts the same without it.

**Pointers run one way:** from PLAN, the review queue and the skills to the entries, from the entries to the rows, and from the rows to the specification. So a landing can change the plan without touching a fact. A gap's message, cause and workaround stand in its row alone. A row cites no entry, and says in words each decision that it needs. An entry names no skill, neither as its ground nor for the detail. No fact is cut because a skill holds it, since the skill is checked against the fact. A rule of work belongs in a skill, and its facts stay in the entry. It leaves the entry only when a skill has it. A skill's text or a tool that cited it is then pointed to the skill's passage, and a line of a `sources.md` to where the rule came from, as the entry's history names it.

### An entry of FACTS

FACTS is about the specification, the papers, the library, the implementation with its build and its test harness, and measurements of them. A fact about the cloud platform belongs in the `cloud-container` skill. A fact or a rule about the revival's own process, such as its tools under `explorations/coordinator/tools/`, its hooks and its workflows, belongs in the `coordinator` skill or in `fortress-repo`.

An entry is one line: `- F-87 **Title.** Text.` The number is permanent and never used again. The title and the text are free to change.

The opening is there to be found, and the boot shows nothing else of most entries. So it is one sentence with the main claim, or what all the claims share, in the words that a search would use: the construct, the operator, the class, the test, the path. It has no example, limit, defect or second claim, and no number of a row or an entry.

The body does not repeat the opening. It has these parts, in this order, and only those that the entry needs:

1. further claims on the subject;
2. limits: conditions, exceptions, what no run or test covers;
3. how it works;
4. what it means for the work, where a reader would act otherwise without it, and as the report or the hand-over states it;
5. open defects;
6. a choice made without the curator's word, or the decision that it builds;
7. its evidence and the kind of it;
8. the report's section that holds the detail.

- A default of a worker's turns into a decision of the curator's when nobody marks it. So a choice that a worker landed is written as a fact about the tree, with the words "a worker's choice, which the curator has not decided", and the report's section, or the ledger row whose kind is `deliberate`. If the choice is the curator's to decide, its review-queue item names that entry. When he decides, "It builds P-48", with its subject, takes the place of these words in each entry that has them. `git grep` of the words finds these, and so does `facts-extract.sh 'R-589+'` if they cite the row.
- A pointer to a row gives the symptom and never the row's status, such as `NEGATIVE-VERIFIED`. If the gap is there on purpose, or a decision settles it, the pointer says so too: "deliberate (R-N)", "its repair the curator's to decide (R-589)". A bare list of numbers goes to the history.
- A count that each landing changes stands in one entry, with what it counts, the kinds with the largest share, and how to read a move. The others point there. A count that was taken once says so.
- A term that a reader of the skills would lack is not explained in the entry. The pass lists it. A term that belongs to one entry alone is defined there.

### An entry of POSITIONS

**From it a fresh worker or coordinator, with the skills loaded, decides as the curator would, and it holds no more than that takes.** In one or two sentences it says what he decided and why, and then where it holds and what it asks of the work. His meaning counts, not his voice: his exact words stand there only where they are the decision. His dictated words go to the history, with their time.

- The reason is the ground of this very case: a passage of the specification, the library's code, a measurement. A rule that holds for every decision, such as the team's later word (P-26), explains none of them.
- If the tree does not do yet what the decision asks, that gap is a row of the ledger, and the entry points to it with a few words on the symptom. Otherwise a worker takes the decision for what the tree does.
- It may point to a fact that it rests on, in the sentence that needs it. `facts-extract.sh 'P-48+'` finds every fact that points to it.
- POSITIONS holds only the curator's decisions, and no detail of the implementation that somebody added to them. Such a detail once blocked a rung.

## The pass

**Whoever keeps the record owns the final words, and checks them at the source.** A worker knows what it saw, and writes that down as a draft. Somebody who sees the whole record makes it an entry, before anybody reads FACTS to act on it. In a batch that is the record's writer, by `explorations/coordinator/batch-roles/record.md`, and after a landing the record-landing workflow. After a single worker outside a batch, it is the coordinator or a clone. A new fact then has to be true and in the right section when it is filed. Its form comes from the clarity workflow, which the coordinator runs after each record landing (`references/batch.md`, "The landing", step 6). That run takes only new facts, so an entry that is changed outside a batch gets its form at once. Opus words the entries, since Fable writes in shorthand.

1. Read the report, and not only the draft.
2. Set the draft against it: the path, walk or the compiled one; the form of call, dotted or top-level; the range of values; the conditions. Bring it into the form above. When a behaviour has changed, each entry that states it is wrong from then on, also one that nobody linked. So search by the subject.
3. Before you remove a claim or an entry, make the search that "What an entry is" gives.
4. If a cut text named an item of PLAN or the review queue, see that the item names the entry.
5. Report each sentence that you added, with the question that keeps it, for whoever judges the pass; the rules of work that no skill has yet, for the skill writer; and the terms that a reader would lack, for the orientation workflow, which brings them into `fortress-repo`.

## Reading and writing

A script without a path lies in `explorations/coordinator/tools/`.

- `facts-extract.sh QUERY ...` prints from the record, in parts of at most 28,000 bytes (`--part N`). `'F-87'`, `'P-48'` and `'R-307'` print one whole. `'F-87+'` adds what it cites and every line that cites it. `'history:F-87'` prints its history. `'index:WORDS'` prints the lines of INDEX that hold every word, the newest ten. `fortress-repo`'s `references/records.md` has the other queries.
- A rule can stand in the `SKILL.md` or a part of any skill, and past runs and messages in two backup branches and the live transcript, which `workbench.py` reads (`references/analysis.md`). Search all of them before you say that a thing is missing.
- `record.py` is the only way to write FACTS and POSITIONS: `add`, `set`, `merge`, `split`, `remove`, `apply`, and `note`, which adds to the history alone. Each takes the source, `--from PATH#HEADING` or `--note WHY`. The tool commits nothing. Its header gives the usage.
- Before each commit, `record.py check --base COMMIT`, with the commit before your edits, shows that nothing was lost. Its list of entries over 600 characters is a measure and asks for nothing. The file and its history go into one commit.
- Where a decision comes from: `python3 -I explorations/coordinator/positions-audit/tools/leads.py 190` prints each text that P-190 had, with its commit and reason, the curator's messages around each, and each line that names it. It is long, so a Sonnet scout reads it. `python3 -I explorations/coordinator/positions-audit/tools/quote.py "WORDS" 2026-12-22T12:23` says whether a message of his in that minute holds the words.
- After a write to POSITIONS, the held list or the boot note, a hook asks you to read his messages on the subject again before the line stands (`.claude/hooks/curator-words-reminder.sh`).
- The record is public, and names models on purpose. Nothing of anybody's health, home or family goes into it, also when it stood in the talk.

## INDEX and the gap ledger

**INDEX stays something that one can search.** A report is found by its line. The line says what the note answers and what it found, in the words that somebody would search for: ``- `PATH`: `` and the note's header comment. A study has one line, for its result. The worker that writes the results moves the files that they were made from into an `evidence/` folder beside them, with `git mv`. `explorations/coordinator/check-index.sh` skips such folders. If it complains about working files, move them. It has a list of other folders that it skips, and a name added there only hides the files.

**The ledger** has one gap to a row. It is written only with `ledger.py` (`fortress-repo`, `references/records.md`).

To rewrite, trace or sort entries or rows, a few or all: `references/consolidation.md`.
