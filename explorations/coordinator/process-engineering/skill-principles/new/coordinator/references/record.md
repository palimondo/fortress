# The record: its entries

The workers and you decide by FACTS and POSITIONS. Somebody opens an entry months after it was written, without the talk or the batch that it came from, and acts on it. This part says what a good entry is, and how one is written. You read it at every boot. The roles of the workflows that write entries read "What an entry is" and "The pass" as their brief. `SKILL.md`, "The record: what goes where", has the files and what belongs into each.

**history**
: `FACTS-history.md` or `POSITIONS-history.md`. For each change of an entry it holds, under the entry's number, where the change came from, and the line as it stood before.

**row**
: Known gap between the team's design and the tree: a numbered line of the gap ledger, such as `R-507`.

**pointer**
: Number of an entry or a row in the sentence that needs it, with a few words on what lies there: "refused (R-507)", "It builds P-48, on a type parameter that a call does not fix."

**opening**
: Bold title of an entry of FACTS.

**rule of work**
: Rule of how to do a task, whatever the facts are: how to build, test, brief or record.

**pass**
: Rewrite of what a worker found into entries of the right form.

## What an entry is

**A reader acts right from the entry alone, and knows when to open the report.** The reader knows the language and has the skills, and was not there. What only the old talk explains, such as "answer 9", tells it nothing. A pointer says in a few words what lies behind it, so that the reader can decide not to follow it. Clarity may cost length. No size is a target: facts that were once pressed to 600 characters had lost what they were for. The register is halfway to ASD-STE100.

**An entry says how things are now.** Whoever acts on it does not know when it was written, and should not have to search it for the part that holds today. So how the fact came about, what corrected what, and earlier values go to the history. What is still to be done, and that something waits for the curator's look, stand in PLAN and the review queue. An entry holds no "Built.", no phase and no item number. "Its repair the curator's to decide" is a fact and may stand. To bring an entry in line with the tree is no decision, and needs nobody's yes.

**An entry has one subject.** It is found by its opening and changed when its fact changes. A second subject in it is never found, and grows old unseen. So a claim goes to the entry whose opening would lead a searcher to it, or gets an entry of its own. An entry whose claims answer different questions and change apart is split, after each claim has found the entry that owns it, and everybody who cited it learns which half they meant. Entries that answer one question are merged. What several entries show together is said once, in the entry that owns the subject, if somebody has checked that conclusion. Entries on the same subject agree, or say how their scopes differ, or that they conflict.

**An entry claims no more than its evidence shows.** A worker builds on it without opening the report. If it leaves out that a thing was seen only under walk, or only in a top-level call and not in a dotted one, the worker concludes more than anybody has seen. So it names the kind of evidence: observed in a run or a test, read in the code, read in the git history, or inferred. That a form runs, or that a program gives a value, only a run shows. If the evidence is not found or does not hold the claim, that narrow question is settled first. Until then the entry neither stays as it was nor goes. One case has a decision behind it: a gain that was measured on a build that treats a named library function unlike a program's own is no design (P-190). The entry says so, and names the general rule that would give every program the same gain, or says that none is known. Otherwise somebody proposes that build again, as a review once did.

**A sentence stays because somebody would act otherwise without it.** The test cuts both ways. It is no reason to shorten, and it lets a whole entry go. These six questions work it out. Other texts cite them by number:

1. Does a row, an entry of POSITIONS, a test or another entry hold it already? Then its number or the test's name takes its place, with a few words.
2. Would a worker or the coordinator act otherwise without it: what to change, which path, form of call or value to use, which test to write or trust, which row to file or fix, what to ask the curator? It stays.
3. Would the reader misread another sentence without it? It stays.
4. Is it the evidence, or the report's section? It stays.
5. Was it needed only while the work was done, such as a line number, a list of sites or a timing? The report keeps it.
6. Does none of these keep it? It goes, and the history keeps the text.

**Before a claim or an entry goes, look who relies on it.** Run `facts-extract.sh 'F-87+'`, and `git grep -n -F` with the claim's own words. If a row, a skill, a test, a tool, PLAN or the review queue cites or restates it, it changes something for somebody. Then it moves to the entry that owns its subject, and the line that cites it is pointed there, or it stays. The note of a removal names the task in which a reader would meet the claim, and why the reader acts the same without it.

**Pointers run one way,** from entries to rows and from the skills to the entries. A gap's message, cause and workaround stand in its row alone. A row cites no entry, and says in words each decision that it needs. An entry names no skill, neither as its ground nor for the detail, and no fact is cut because a skill holds it. A rule of work has its place in a skill, so it is cut from an entry, and its facts stay. If no skill has the rule yet, it stays and goes on the list for the skill writer in the pass's report. A line that cited a rule that was cut is pointed to the skill's passage.

### An entry of FACTS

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

- A choice that a worker landed is a fact about the tree, and no decision of the curator's. The words for it are "a worker's choice, which the curator has not decided", with the report's section, or the ledger row whose kind is `deliberate`. Without them, defaults turn into his decisions. If the choice is the curator's to decide, its review-queue item names that entry. When he decides, "It builds P-48", with its subject, takes their place in each entry that `git grep` of the words or `facts-extract.sh 'R-589+'` finds.
- A count that each landing changes stands in one entry, with what it counts, the kinds with the largest share, and how to read a move. The others point there. A count that was taken once says so.
- A pointer to a row gives the symptom and never the row's status, such as `NEGATIVE-VERIFIED`. A bare list of numbers goes to the history.
- A term that a reader of the skills would lack goes into the pass's report, and the orientation workflow brings it into `fortress-repo`. A term that belongs to one entry alone is defined there.

### An entry of POSITIONS

**It is the smallest text from which a fresh worker or coordinator, with the skills loaded, decides as the curator would.** In one or two sentences it says what he decided and why, and then where it holds and what it asks of the work. His meaning counts, not his voice: his exact words stand there only where they are the decision. His dictated words go to the history, with their time.

- The reason is the ground of this very case: a passage of the specification, the library's code, a measurement. A rule that holds for every decision, such as the team's later word (P-26), explains none of them.
- It may point to a fact that it rests on, in the sentence that needs it. `facts-extract.sh 'P-48+'` finds every fact that points to it.
- POSITIONS holds only the curator's decisions, and no detail of the implementation that somebody added to them. Such a detail once blocked a rung.

## The pass

**Whoever keeps the record owns the final words, and checks them at the source.** A worker knows what it saw, and writes that down as a draft. Somebody who sees the whole record makes it an entry, before anybody reads FACTS to act on it: before the next boot or batch. After a single worker outside a batch, that is you or a clone of yours. In a batch it is the record's writer, by `explorations/coordinator/batch-roles/record.md`, and after a landing the record-landing workflow.

1. Read the report, and not only the draft.
2. Set the draft against it: the path, walk or the compiled one; the form of call, dotted or top-level; the range of values; the conditions. Bring it into the form above. When a behaviour has changed, each entry that states it is wrong from then on, also one that nobody linked. So search by the subject.
3. Before you remove a claim or an entry, make the search that "What an entry is" gives.
4. If a cut text named an item of PLAN or the review queue, see that the item names the entry.
5. Report each sentence that you added, with the question that keeps it, the rules of work for the skill writer, and the terms that a reader would lack.

## Reading and writing

A script without a path lies in `explorations/coordinator/tools/`.

- `facts-extract.sh QUERY ...` prints from the record, in parts of at most 28,000 bytes (`--part N`). `'F-87'`, `'P-48'` and `'R-307'` print one whole. `'F-87+'` adds what it cites and every line that cites it. `'history:F-87'` prints its history. `'index:WORDS'` prints the lines of INDEX that hold every word, the newest ten. `fortress-repo`'s `references/records.md` has the other queries.
- To say that a rule is in no skill, search the `SKILL.md` and the parts of every skill. For past runs and messages, use `workbench.py`, which reads both backup branches and the live transcript (`references/analysis.md`).
- `record.py` is the only way to write FACTS and POSITIONS: `add`, `set`, `merge`, `split`, `remove`, `apply`, and `note`, which adds to the history alone. Each takes the source, `--from PATH#HEADING` or `--note WHY`. The tool commits nothing. Its header gives the usage.
- Before each commit, `record.py check --base COMMIT`, with the commit before your edits, shows that nothing was lost. Its list of entries over 600 characters is a measure and asks for nothing. The file and its history go into one commit.
- Where a decision comes from: `python3 -I explorations/coordinator/positions-audit/tools/leads.py 190` prints each text that P-190 had, with its commit and reason, the curator's messages around each, and each line that names it. It is long, so a Sonnet scout reads it. `python3 -I explorations/coordinator/positions-audit/tools/quote.py "WORDS" 2026-12-22T12:23` says whether a message of his in that minute holds the words.
- After a write to POSITIONS, the held list or the boot note, a hook asks you to read his messages on the subject again before the line stands (`.claude/hooks/curator-words-reminder.sh`).
- Opus writes what goes into the record. The repository is public, so nothing of anybody's health, home or family goes into it, also when it stood in the talk.

## INDEX and the gap ledger

**INDEX stays something that one can search.** A report is found by its line. The line says what the note answers and what it found, in the words that somebody would search for: ``- `PATH`: `` and the note's header comment. A study has one line, for its result. The worker that writes the results moves the files that they were made from into an `evidence/` folder beside them, with `git mv`. `explorations/coordinator/check-index.sh` skips such folders. If it complains about working files, move them, and leave its list of folders as it is.

**The ledger** has one gap to a row. It is written only with `ledger.py` (`fortress-repo`, `references/records.md`).

To rewrite, trace or sort many entries or rows: `references/consolidation.md`.
