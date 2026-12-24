# Keeping the record

How workers read the record, and edit it when a brief asks, is `fortress-repo`'s records part.

**history**
: `FACTS-history.md` or `POSITIONS-history.md`. Under each number, one block per change: a provenance line (the time, the kind of change, the report section, the commit, who, why) and the line as it stood before.

**pointer**
: An entry's or a row's number in the sentence that needs it, with the few words that "What an entry is" asks for: "It builds P-48, on a type parameter that a call does not fix."

**pass**
: Your rewrite of what a worker wrote into entries of the form below.

## What an entry is

An entry reads on its own. A reader who knows the language, or can look it up in the `fortress-repo` skill, can tell what it says without the conversation or the batch behind it. The entry lets a worker or you act right without opening the report, and says when the report is needed. Its number is permanent and never reused. Its title and text are rewritten freely, since the number is the key.

- FACTS holds facts of the tree: facts of the language and of the original tree as the revival changes it. These are the specification, the papers, the library, the implementation with its build and its test harness, and measurements of them. A fact about the cloud platform belongs in the `cloud-container` skill. A fact or a rule about the revival's own process, such as its tools under `explorations/coordinator/tools/`, its hooks and its workflows, belongs in this skill or in `fortress-repo`.
- In FACTS, a rule of work is a rule of how to do a task, which holds whatever the facts are: how to build, test, brief, record or plan. Cut it from its entry, and keep the entry's facts: it belongs only in a skill. What a fact means for the work, such as what it blocks or makes wrong, is not a rule of work, and question 2 keeps it. If no skill states a rule of work, keep it, and list it in the pass's report for the skill writer. Cut it once a skill states it.
- A FACTS entry's opening, its bold title, is one sentence: its main claim, or what all its claims share. It names the thing by the words that a search for it uses: the construct, the operator, the class, the test, the path. It holds no example, limit, defect or second claim, and no number of a row or an entry. Readers find an entry by its opening and read it whole before they act.
- A FACTS entry's body never restates the opening. It holds, in this order, only the parts that the entry has: further claims on the subject; limits, such as conditions, exceptions and what no run or test covers; how it works; what it means for the work, only where a reader would act otherwise without it, and only as its report or its hand-over states it; open defects; a choice made without the curator's word, marked as below, or the decision that it builds, as "It builds P-48", with its subject; its evidence; the report section that holds the detail.
- Every FACTS entry states its evidence and, in words, its kind: observed in a run or a test, read in the code, read in the git history, or inferred. A claim says no more than that kind shows. That a form runs, or that a program gives a value, needs a run or a test.
- A POSITIONS entry holds, after its number and a bold title: what the curator decided about the project, and why, in one or two sentences; where it applies; and what it requires of the work. It may point to a fact that it rests on, in the sentence that needs it. `P-48+` finds every fact that points to it.
- A POSITIONS entry states the curator's meaning in the record's register, and every fact in it is correct. It is the smallest text from which a fresh worker or coordinator, with the skills loaded, decides right. Workers and you decide by it where the curator is not asked, so a wrong premise in it spreads to each of those decisions.
- Give as an entry's reason the ground of its own case, such as the specification's text, the library's code or a measurement. Never give a rule that holds for every decision, such as the team's later word (P-26).
- POSITIONS holds only the curator's decisions. A choice that a worker made and landed without the curator's word is a fact about the tree. Its FACTS entry marks it with a few words and a pointer, not with the reasoning: "a worker's choice, which the curator has not decided (`rung-walk-elements/REPORT.md` section 1)", or its gap-ledger row whose kind is `deliberate`. If the choice is the curator's to decide, its review-queue item names that entry.
- An entry states the present, or what holds for all time. It holds no plan and no status: no state words such as "Built." or "Still to build:", no PLAN phase or item, no review-queue item, and no words that it waits for the curator's review. PLAN and the review queue name the entries that their items concern. The few words that say whose decision a choice is, such as "the curator's to decide", are not status. When the curator decides such a choice, replace them by "It builds P-N", with its subject, in each entry that a `git grep` of the words or `facts-extract.sh 'R-589+'` finds.
- If the tree does not yet do what a decision or the team's design asks, the gap ledger holds that gap as a row. The entry cites the row with a few words on the gap's symptom, such as "refused (R-507)". Only the row holds the gap's error message, cause and workaround. A row never cites a FACTS or POSITIONS entry. It states in words each decision that it needs.
- A pointer that stays in an entry carries the few words that the reader's choice turns on: the pointee's subject, as "the identity's fallback (F-59)". A pointer to a choice or a gap that a decision settles also says whose decision it is, as "its repair the curator's to decide (R-589)", or "deliberate (R-N)" for a row whose kind is `deliberate`. It never carries a row's status, such as `NEGATIVE-VERIFIED`, which changes when the row does. A bare list of numbers goes to the history.
- An entry's text names no skill or part of one, and cites none as its ground or for its detail. Text runs one way, from the record into the skills, so no fact of the tree is cut because a skill holds it.
- A handle that only made sense in a past conversation, such as "answer 9", goes to the history.
- Quote the curator only where the exact words are the decision. Otherwise condense the words into the position, keeping the part of the rule that cuts. Check the condensed text against the words before you write it. The dictated words go to the history, with their time.
- A count that each landing changes has one entry with its current value, what it counts, the kinds with the largest share, and how to read a move. Other entries give its number. A count from one measurement says so. Say what each count counts, such as checker errors or failing tests.
- An entry holds one claim that can be kept up to date on its own, with its conditions, exceptions and evidence. Never write a claim into an entry on another subject. Split an entry when its claims answer different questions and change apart. Before you split, move the claim to the entry whose opening would lead a searcher for it there. Where no opening would, the claim gets a new entry. Split with `record.py split`: it lists each pointer to the entry for you to judge, as `fortress-repo`'s records part says for a row, and repoints them.
- If several entries together establish a conclusion that workers keep working out again, make it a sentence of the entry that owns its subject, with pointers to the entries it rests on. The pass updates it when one of them changes. Add a new entry only if no entry owns it. Leave a conclusion nobody has checked in its report, out of the entries.
- A term that a reader of the skills lacks is not explained in the entry. List it in the pass's report, or in a chunk's `concepts.md`, for the orientation workflow's next consolidate run, which brings such terms into `fortress-repo`. An entry defines a term only where the term belongs to that entry alone.
- An entry is as long as its claims need. No size is a target.
- Write halfway to ASD-STE100.

Ask of each sentence and each claim, and act on the answer:

1. Does a row, a POSITIONS entry, a test or another entry already hold it? Replace it by that row's or entry's number, or the test's name, with a few words on what it holds.
2. Otherwise, would a worker or you act otherwise without it: what to change, which path, call form or value to use, which test to write or trust, which row to file or fix, what to ask the curator? Keep it.
3. Would the reader misread another sentence without it? Keep it.
4. Does it give the entry's evidence or its report section? Keep it.
5. Is it detail needed only while doing the work: a line number, a list of sites, a timing? Leave it in the report, and name the section.
6. Does no question above keep it? Remove it. This holds for a whole entry too. The history keeps its whole text, so a removal that these questions allow is no loss of meaning. History (a date, a batch, a correction), a plan and a count's earlier values usually end here.

Before you remove a claim or an entry, search for what cites it: `facts-extract.sh 'F-87+'`, and `git grep -n -F` of the claim's own words. If a row, a skill, a test, a tool, PLAN or the review queue cites or restates a fact of the tree, move the claim into the entry that owns its subject and repoint that line, or keep the claim. If a line cites a rule of work that you cut, repoint it: a skill's text or a tool to the skill passage that states the rule, and a `sources.md` line to where the rule came from, as the entry's history names it (the curator's words with their time, a POSITIONS entry or a report section). A skill's line changes only by the skill writer's method (`references/skill-rewrite.md`). In each removal's provenance, name the task in which a reader meets the claim, and why the reader acts the same without it.

In a consolidation of FACTS, judge each entry by six checks. Write each check that fails, or that is unresolved where evidence is still needed, with the passage quoted. A check that passes needs no line:

- Scope: the title and the text agree on the path, the conditions and the limits, and claim no more than the evidence shows.
- Present meaning: a reader can tell the current property, or a measurement bounded to its day, without rebuilding a batch's work.
- Evidence: the cited support exists and holds the claim, and the entry states the kind of its evidence and its uncertainty.
- Comprehension: a reader can restate the fact and what it means. Subjects, referents and terms are plain.
- Ownership: the entry has one subject. No repair history or copied count hides it.
- Consistency: entries on the same subject agree, or state their different scopes or their conflict.

An entry that fails scope, evidence or consistency is not kept as it stands: reword it to what its support holds, or investigate where the support is unresolved. A fail of comprehension or ownership asks for a rewrite. Give no score: good prose does not make up for an unsupported claim. Then give the entry one disposition:

- keep: every check passes;
- reword: the meaning holds, but the wording or the stated scope fails;
- reorganize: move detail out, merge the entry into its owner, or split it;
- investigate: the support or the consistency is unresolved. Settle that narrow question before any new wording, and do not delete the fact meanwhile.

Before you write or check the first entries of a consolidation, read the five worked examples: `facts-extract.sh 'doc:explorations/coordinator/process-engineering/record-rule-draft.md#Worked examples'`, a large read.

## Reading and writing

- `git log -S'F-87' --oneline -- explorations/coordinator/FACTS.md` lists the commits that touched an entry.
- To find where one POSITIONS entry comes from, have a Sonnet scout run `python3 -I explorations/coordinator/positions-audit/tools/leads.py 190`, with the entry's number, and read what it prints. It takes up to a minute. It prints each text that the entry had, with the commit that wrote it, the reason on record, and the curator's messages before that commit. Then it prints the curator's later messages that may bear on the entry, and each line of the record that names it. For many entries, use the mining workflow (below).
- To check that a message of the curator's holds certain words, run `python3 -I explorations/coordinator/positions-audit/tools/quote.py "WORDS" 2026-12-22T12:23`, with the minute of the message in UTC.
- To read a history in depth, or a report's passage, send a Sonnet scout. The provenance lines tell it where to dig.
- `record.py`'s header gives its usage. `add`, `set`, `merge`, `split`, `remove` and `apply` write; each needs `--from PATH#HEADING` or `--note WHY`. The tool stamps the time and copies the earlier line to the history.
- Before every commit, run `record.py check --base <the commit before your edits>`. It shows that nothing was lost. Its list of entries over 600 characters is a measure, and asks for no action.
- Commit the record file and its history together.
- Write a decision into POSITIONS in the next commit after the curator states it. A proposal of yours enters only at the curator's yes.
- When the curator corrects a premise, correct every live text that states it. Do it before more work rests on that text, in the same turn where you can. A live text is one that work still reads and acts on:
  - the record, PLAN, the review queue and the boot note;
  - the page sources under `explorations/coordinator/pages/`;
  - the skills, and the briefs of tools and workflows.

  A history file, a `sources.md` or a finished report records a past moment: leave it. Search by the claim's own words and by its subject, because each text words the premise its own way. Change a skill by the skill writer's method, and a workflow's brief by the order of "The consolidation tools". A skill change that waits for the curator's yes goes to the page of skill drafts (`SKILL.md`, "The curator's role and decisions"). Each text that you leave makes the next worker or session act on the false premise.
- The record is public and names models on purpose. Hold nothing back from it for that.

## The pass

Run the pass when a worker finishes, and before the next boot or batch reads FACTS. In a batch, the record's writer (`references/batch.md`) runs it, following `explorations/coordinator/batch-roles/record.md`. After a lone worker, you run it.

The pass owns each entry's final wording. A rung writes its findings as draft entry lines in `record.md` in its worktree, each with the parts that `fortress-repo`'s hand-over lists. The record's writer adds them with `record.py apply`.

1. Write each new fact as an entry, or rewrite in place the entry that it changes.
2. Give each change its provenance: the report section, the commit, and why.
3. Check each entry against its source, with bounded `grep`s:
   - The cited report section holds what the entry left out.
   - The entry keeps the source's scope: the path (walk or the compiled path), the call form (a dotted method call against a top-level call), the range of values and the conditions. Ask: does the entry let a reader conclude more than the evidence shows?
   - If a behaviour changed, grep FACTS for it, linked or not. Each entry that states it is updated, or says how it differs.
   - Each removal passes the questions above, and the search before a removal finds no line that still cites the claim.
   - Check that an entry says so if it rests on a compiled path that treats a named library class or function unlike a program's own. Check that it says that P-190 rules out such a build as a design. Check that it names the general rule that would give every program the same gain, or says that none is known.
4. Cut any plan or status from each entry (above). If the cut text named a PLAN item or a review-queue item, check that the item names the entry.
5. For each entry, report each sentence that the pass added, with the question that keeps it. Remove a sentence that no question keeps.

Run the same pass on POSITIONS at each landing, and when the curator replaces a decision.

## A consolidation

A consolidation runs the pass over whole sections. After a batch lands, the record-landing workflow consolidates its entries (`references/batch.md`, "The landing").

- In a consolidation, by hand or by the clarity or mining workflow, run a pilot of three or four entries first. Show their new texts to the curator as a page, each with its old text (`SKILL.md`, "Pages"). Run the rest on the curator's go. The pilot shows the curator the form: the length, the register, and what belongs in the history. The other checks, the pass's step 3, the tools' cold readers and the quiz, test only the meaning. The record-landing workflow takes no pilot, since it lands with no step of yours.
- For FACTS, split each section into chunks of 20 to 32 entries, and run each chunk through the clarity workflow (below). Run no Fable review of the entries.
- Chunks may run side by side, each in a run of its own that writes only its own entries. A claim that moves into another chunk stays in its old entry until that chunk lands with it. The README's steps after that landing cut it from the old entry. Meanwhile two entries may hold it, never none.
- Before you apply a chunk, test its decisions. A worker writes a quiz of the choices that the chunk's entries bear on, with its key. Fresh Opus workers answer it, at least two from the old entries and two from the new, without the curator. The new entries score at least what the old ones score. For each question that the new entries' readers scored lower on, compare the old and the new sentences on it. The loss is the new text's where its sentences drop or change what the readers needed, even if each reader had the fact elsewhere. A point that every reader of the new entries lost and every reader of the old kept points to such a change. A loss that the new text causes keeps the chunk off `main` until its text is corrected and passes the test again.
- Apply each chunk that passes on `main` by the steps of the workflow's README, and commit and push.

## The consolidation tools

Four Workflow scripts keep the record and the worker skill current and readable. Each one's README says how to run it and what to do with its output. Give a run only its arguments and the input files that its README names. Add no rules of your own over the tool's briefs, and change the briefs only where its README says to, such as their paths. If one of these tools fails its job, correct it in this order:

1. Have a worker find out why it fails, from the records of its runs and its post-mortems (`references/analysis.md`).
2. Prove the correction in a pilot, and propose it to the curator with the pilot's result.
3. Run the corrected tool over the whole record, not only the entries of one landing.
4. Make every later landing run the same corrected briefs and checks that the pilot proved.

Decide the open questions of the runs as any decision: only one that is the curator's goes in the review queue.

Pick the tool by the job:

- To bring the record in line with a landing: the record-landing workflow (`references/batch.md`, "The landing"). Its README: `explorations/coordinator/tools/record-landing/README.md`.
- To find whether a POSITIONS entry comes from the curator's words or from an agent's summary or default: the mining workflow. Its writer changes only a sentence that is false, stale or not the curator's. Run it on the entries that it has not traced, before the clarity workflow rewrites them. Its README: `explorations/coordinator/positions-audit/README.md`.
- To make entries read on their own, with their meaning kept: the clarity workflow. For FACTS, it first judges every entry by the six checks of "What an entry is", and rewrites only those marked reword or reorganize. Its re-sort mode, for a chunk whose folder holds `plan.md`, also moves each claim to the entry that owns it. The README says how to write the plan. Its README: `explorations/coordinator/tools/record-clarity/README.md`.
- To correct the entries that a review's findings name: the clarity workflow, with `findings.md` in each chunk's folder, in the form that its README gives. An entry changes only where a finding names it, and grows only by what the correction needs.
- To keep `fortress-repo`'s revival part short enough to read whole: the orientation workflow. Its update mode runs after each landing. Run its consolidate mode when a cold read or the regression quiz shows that the part no longer reads whole, or when an update cannot keep it within the README's budget. Its README: `explorations/coordinator/tools/orientation/README.md`.

## INDEX and the gap ledger

- Give each new note under `explorations/` one line in INDEX, from its header comment. The comment says what the note answers and what it found, in the words that a reader would search for.
- Put a run's working files in an `evidence/` folder beside its results file: its briefs, chunks and checks, and the worker reports that the results draw on. Have the worker that writes the results file move them there with `git mv`. Only the results file gets an INDEX line. `check-index.sh` skips evidence folders. Do not add a folder's name to its list to let the folder pass.
- The gap ledger keeps its rows in topic sections. A row keeps its number for good. `explorations/coordinator/tools/ledger.py` is the only way to write it, and its `split` divides a row (`fortress-repo`'s records part). Other views, such as `explorations/apl/lessons.md`, are derived from it.
- Before you have the ledger's rows corrected or shortened, find the rows that need it with the scripts in `explorations/coordinator/ledger-health-2026-10-22/scripts/`. Run each with `python3 -I`:
  - `signals.py` lists the rows that may be out of date. Such a row cites a file that is gone, for example, or a commit message says that its defect is fixed. It takes about a minute. Have each listed row read before it is changed.
  - `unpinned.py` lists the rows of open defects that cite a line of the tree and give no commit for it. A reader can't tell whether such a line has moved.
  - `sizes.py <commit>` counts the rows that are near the length that `ledger.py` allows, and says how much the ledger grew since the commit.
- Split a rewrite of the ledger among small workers, each with a slice of rows that it can hold. Run a duplicate search first, as its own step.
- Ask the curator before you regroup the ledger's rows or derive its views again.
