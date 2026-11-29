<!-- Evidence of the record-regrowth postmortem, pilot review, brief A: the curator's exact words on the links between FACTS and POSITIONS, and the tools that follow or check such links. Gathered 2026-11-29 from the coordinating session's transcript (backup parts `fe616d40-...until-2026-11-07T23-09.jsonl.parts/002.jsonl`), the comment threads of "The record's landing" and `evidence/his-words/`. Times are UTC. Not a note of the record. -->

# His words on the links between facts and decisions, and the tools

## 0. In short

- On 2026-10-22 two rules were in play, and they were never reconciled in one sentence. (a) The older rule of the skills, in force since 10-13: a FACTS entry names the decision it builds ("It builds P-48"), a decision names no fact, and `P-48+` finds the way back. (b) His acyclic-graph idea of 10:46: what waits for his review (PLAN, review queue) points at facts and decisions, and they need no backlink. At 22:16 the coordinator proposed, and at 22:19 he approved ("Skill wording changes fully agreed and approved"), a third text: a decision "may point to a fact that it rests on". The skill keeps both "the decision it builds" in a FACTS entry and this. So the record may run both ways, and it does (section 3).
- On 2026-11-24 at 17:33 he asked whether the graph should be acyclic and a fact should not point back to a decision. The coordinator said yes and put it as a clarification for the skills. He answered at 17:35 "agreed that whatever clarifications we come up with ... we should do them", in a reply that was about the tests. Nothing was changed in the skills after that.
- No tool of section 2 finds a cycle. Dangling pointers are found.

## 1. The passages, in order

Source for 10-22: `.../fe616d40-...until-2026-11-07T23-09.jsonl.parts/002.jsonl`, line numbers beside each time (0-based). Each passage is whole unless marked.

### 2026-10-13 and before: the rule that stood

Not a message of his. The coordinator's account of it at 10-22T10:58:48 and 15:59:53 (below) says the rule has been in the coordinator skill's rewrite of 10-13: "A FACTS entry names the decision it builds: 'It builds P-48.' A decision lists no FACTS entries. The query `P-48+` finds them from the decision's side." I did not find the 10-13 text itself.

### 2026-10-22T10:46:58Z (line 9944), his words

> I was leaning more towards two, but like my reasoning is we need to clarify which kind of information goes where. Like we need to go to the single home for each type of information, and we haven't probably yet crystallized our terms enough to clarify what belongs where. Like my feeling here is that we need to enforce some kind of single home and a cyclic graph type of dependencies between them. So could you try and formalize what I'm trying to say here? Like, what is the relationship between facts, positions, plan, gap, ledger? And also, if you would be rewriting the references, like I believe the shorthand with row always means row from the gap ledger, so you don't need to embiggen those references. But like I was under the impression that what was built and what is referring to different facts, for example, in what was it, P45, that it was pretty large part. It is not about like removing a single word built. I was talking about moving those statements, the status, like moving status out, positions and facts should be either timeless or describing the status quo. And after a landing, the consolidation of the record should always rewrite it to the present tense and not keep the, like we move the history to the history file, and the future needs to live outside of in a plan, I believe, or stuff with the review queue. Like anything that is awaiting my review should be there pointing to the facts or position to be reviewed, and the fact and position doesn't need to have a backlink. So that's the DAG idea that I want here to enforce, so that we have like a clear split of responsibilities between workers and coordinator, and can remove unnecessary burdens from the workers because they are part of the coordinator's job. Worker doesn't need to care about that if positions and facts are describing status quo, right? And planning the future moves is coordinator's job, and it has its own home, I believe, in the plan and in the review, etc. So I if you are not seeing the space saving, then I need to understand why. Did we really expand the definitions for the clarity so much that there is no saving in removing those parts? Or like, what am I missing? From what you wrote, it seems like soon you will create a new version of the artifact for me for the review of the consolidated positions, like in the diff form that we had. Is that correct? Or is that on your to-do list?

(He wrote "a cyclic graph"; the transcript is speech to text, and he calls it "the DAG idea" a few words later.)

### 2026-10-22T10:51:08Z (line 10008), the coordinator's model that he answered (cut after the first rule and the order list; the full text is in the transcript)

> **Pointers go one way only.** A home may name only homes lower in this list, and entries inside one home may name each other:
> 1. The team's sources and the evidence: tests and reports.
> 2. POSITIONS. They name only sources, evidence and other decisions.
> 3. Ledger rows. A row names the decisions it is a gap against, and its evidence.
> 4. FACTS. An entry names the rows, decisions and evidence it rests on.
> 5. PLAN and the review queue. They name anything above them.
> 6. Histories, the boot note and the held list. They name anything.
>
> The order follows how often things change. A pointer is cheap to keep only if its target changes less often than the entry holding it. [...]
> Backlinks are computed, not written. The query `P-46+` already prints the FACTS entries that name P-46; it would also print the rows that name it. [...]
> - POSITIONS' pointers to FACTS go too, in 30 entries. Where a decision's reason is a measurement, it names the report, which is evidence.
> - **Enforcement:** `record.py check` flags any pointer that goes the wrong way.

### 2026-10-22T10:56:34Z (line 10058), his words

> I read only the opening part, and I disagree with the placement of positions. I believe positions below belong after the facts, before the plan, because I am referring positions are about decisions I make about the ledger and facts. So that ends me in the same situation we are in right now, which is specifically about trying to remove references from positions out. I don't know, like, we need a critical review here. I will still need to read the rest of your reply, which was pretty good, long, so I just wanted to jump in that maybe I made a mistake. What I don't want to end up with now is like another consolidation pass over all positions. I thought we will be just scraping things out of them and not rewriting them wholesale again. So I am a bit worried by the formulation you proposed here. So so positions naming only sources, evidence, and other decisions. Like sources, you mean source code or specification, etc. And evidence would then be stuff from team sources and evidence tests and reports. Like, have you read the full skill about record keeping? I think like you spun this from your first impression of what these words might mean, but you didn't fully grasp what record keeping is. Read about the record in the Fortress repo and how coordinator is currently doing the work, because I think you made a tabula rasa proposal from incorrect assumptions. I'm not sure whether I should read the rest of the long reply.

### 2026-10-22T10:58:48Z (line 10099), the coordinator

> You're right, and you can skip the rest of that reply. [...]
> **What the record's rules already say**
> - **Present tense only.** [...]
> - **One home for decisions.** POSITIONS holds each of your decisions in one place, and everything else points there.
> - **"What is built" already has a home in FACTS.** A FACTS entry names the decision it builds.
> - **Backlinks are computed, not written.** A POSITIONS entry lists no FACTS entries, because the query `P-48+` finds them.
> - **A fact may name its defect's row.**
> [...]
> **The ordering, after a critical look**
> - You're right that a decision is about facts and gaps.
> - Inside the worker's record (FACTS, POSITIONS, the ledger), every entry is present tense, and each landing's pass checks related entries anyway. Links there can stay as the existing rules have them, and no strict order is needed.
> - The order that matters sits between two layers: the worker's record: FACTS, POSITIONS, the ledger; the coordinator's record: PLAN, the review queue, the histories, the boot note, the held list.
> - The coordinator's record names entries in the worker's record, and never the other way round. [...]

### 2026-10-22T11:04:09Z (line 10111), his words

> Yes, to the scrape and then the report, and you can start then on the skills, revival, orientation, consolidation after that. I think we are in a good shape now. Like, we have a plan and we are doing the cleanup. [...] (the rest is an unrelated question on the ledger's lint)

### 2026-10-22T15:59:05Z (line 11636), his words

> Wait, so you are saying that the facts are pointing at positions? Wasn't it supposed to be the... other way around, because positions are decisions about the gaps and facts? Like, I'm having a whiplash. Are we going back and forth on the same thing? Do you need to perform some scout archaeology? Is this what the rewrite did? Or is it just the last cleanup that is reversing it incorrectly? I am now confused.

### 2026-10-22T15:59:53Z (line 11644), the coordinator

> No, the record isn't going back and forth. My words were, and I'm sorry for the whiplash. [...]
> **What the record says, unchanged since the coordinator skill's rewrite on 10-13**
> - A FACTS entry names the decision it builds: "It builds P-48."
> - A decision lists no FACTS entries. The query `P-48+` finds them from the decision's side.
> - The worker skill says: POSITIONS holds each of your decisions in one place, and everything else points there.
> - A decision may name the ledger rows of its gaps, and the one entry that holds a count, such as the distance.
> **What the entries do today:** 75 of 208 facts name a decision. 16 of 81 decisions name a row. 24 decisions also name a fact, mostly a count or the measurement behind a reason.
> [...] **So it is an open question: which way should a decision and its facts point?** [...] Options: 1. Keep the written rule [a fact names the decision it builds; a decision lists no facts, except a count]. 2. Your model of 10:55: decisions name the facts and rows they decide about, and facts name no decision. [...] I recommend option 1.

### 2026-10-22T16:03:34Z (line 11654), his words

> Oh my god, you are 579k of in your context window. I feel like you are deep in the dumb zone. Run the archaeology for what I said. We went back and forth. You suggested one thing. I told you to go and read the record. And then we decided on it, but I still think you are whiplashing. So I'm not going to approve anything unless we settle this. Go where I asked for acyclic graph.

### 2026-10-22T16:04:45Z (line 11673), the coordinator

> I went back to the session transcript. This was settled at 11:04 UTC, and I re-asked it by mistake. You weren't wrong. [...]
> - **10:46:58, the acyclic graph:** [quotes him] So the graph you asked for runs from PLAN and the review queue into FACTS and POSITIONS, with no pointers back. [...]
> After reading the record skill, I answered at about 11:00: Your one-way rule holds between my files and the record: PLAN and the queue name entries, and entries never name them. Inside FACTS, POSITIONS and the ledger, the record's own rule stays, written there since 10-13: a fact names the decision it builds; a decision lists no facts, and the query `P-48+` finds them; a decision may name the ledger rows of its gaps.
> You said yes to that. [...]

### 2026-10-22T16:10:42Z (line 11694), his words

> Okay, give me the glossary of terms, like what is row, what is queue, what is position, what is fact, what is like, and then tell me where these things reside in the record and show me the rules for a cyclic directed graph, directed acyclic graph, like what may point at what using the short words we've established. And if I approve this, this probably needs to go into the record keeping part of the skill so that it, we are all clear in what goes where, under what circumstances, which pointer directions are allowed and which are disallowed. So brief me, show me the rules, and then I'll go and review the thing and I'll come back to you in between.

### 2026-10-22T16:11:27Z (line 11697), the coordinator (the pointer part)

> **What may point at what.** Each layer may point only at the layers above it in this list. Entries in the same home may name each other.
> 1. **Evidence** (sources, reports) points at nothing in the record.
> 2. **Rows** point at evidence and at other rows.
> 3. **Decisions** point at rows (the gaps they leave, as "row N: few words"), at other decisions, and at evidence for their reasons.
> 4. **Facts** point at the decisions they build, at rows, at other facts, and at their evidence.
> 5. **PLAN items and queue items** point at anything above.
> 6. **Histories, the boot note and the held list** point at anything above.
> **Not allowed**
> - A decision, fact or row names a PLAN item, a queue item, or "waits for his review".
> - A decision names a fact, because facts get merged and split at landings. F-246 was merged into F-259 today.
> - A row names a decision or a fact.
> - An entry holds history (a date, a batch, a correction) or future work.
> - The way back is never written. It is found by search: the query `P-48+` lists the facts that name a decision.
> [...] **If you approve:** the skill writer puts this glossary and these rules into the record parts [...]. `record.py check` and `ledger.py landing-check` then flag every pointer that goes the wrong way.

(Order of layers here: evidence, rows, decisions, facts, PLAN. Facts above decisions in the sense that a fact may name a decision. This is the acyclic order of 10-22: facts to decisions to rows to evidence.)

### 2026-10-22T16:14:27Z (line 11714), his words (about length and terms)

> It is horribly long. And like, are you using the terminology as it's defining our skills currently? [...] Your job now is to apply the ASD-STE-100 to a most concise explanation of the record keeping. Go!

### 2026-10-22T16:14:53Z (line 11728), the coordinator (the pointer part)

> **Pointers**
> - A FACTS entry points to the POSITIONS entry it builds. **Now.**
> - A POSITIONS entry points to no FACTS entry; the query `P-48+` finds them. **Now.**
> - A POSITIONS entry points to the rows of its gaps. **Now.**
> - PLAN items and review queue items point to entries. Entries never point to them. **Now** (since today).
> - A POSITIONS entry no longer points to a count's FACTS entry; it states the count in words. **New**: the count rule allows it today.
> - A row points to no entry. **New.**
> [...] The two **new** rules need your yes.

### 2026-10-22T22:11:15Z (line 12372), the coordinator

> [...] **Still waiting for your word:** the two rule changes for the skill. One is my proposal that a worker's landed choice is a fact in FACTS. The other is the pointer rule, that a decision may point to the fact it rests on. [...]

### 2026-10-22T22:16:25Z (line 12524), the coordinator

> **1. A decision may point to a fact.**
> - Now: "A POSITIONS entry holds, after its number and a bold title: what the curator decided about the project, and why, in one or two sentences; where it applies; and what it requires of the work. It lists no FACTS entries: `P-48+` finds them."
> - New: the same first sentence, then: "It may point to a fact that it rests on, in the sentence that needs it. `P-48+` finds every fact that points to it."
> [...] The one-way rule stays as it is: PLAN and the review queue point to entries and rows, and no entry points back to them.

### 2026-10-22T22:19:08Z (line 12528), his words

> Update the artifact to faithfully reflect the changes landed on the record, so that I can review later with the nice diffs, when I am bored.
>
> Skill wording changes fully agreed and approved.

(Today's `references/record.md` of the coordinator skill, line 18 and 19, reads as the "New" text of 22:16, and still asks a FACTS entry for "the decision it builds, by number and subject".)

### 2026-10-28T22:19:09Z (his-words `words-b2-until-11-07.md`, message 170), his words

> Regarding the pilot results. I think the positions contain too much detail and references which should be the historical record and not in the position writing which should be kept timeless and referencing the FACTS on record where needed. Do you see the difference in form between the landed consolidation and the new revisions from foundations review?

### 2026-10-29T09:12:17Z (message 201), his words (cut by the scout where marked)

> [...] The position's history will be regrounded in facts so that when we look the reasons for a specific decision next time, we will land on the correct facts from the record, from the repository's history. [...]

### 2026-11-08T14:27Z (`words-c-from-11-07.md`, #99), his words, on the lookup tool

> Well, you may give me the link, but I was hoping then you will read that consolidated report and we will have a high-level discussion. And you will then fetch the relevant positions with their history and make a synthesis. Facts and positions, I meant, that are relevant from this. So let the Scout or Opus synthesis get you all the relevant facts and positions for this as well, so that you can then use our fact extract script to get the full context for your thinking.

### 2026-11-24T13:41 (page-comments / `words-c`, #881 region), his words, on facts and the skill (not on facts and decisions)

> This one creates a cyclical, this rewrite creates a cyclical dependency. Facts can never cite skill. Parts from the facts are being encoded into the skill for workers to be able to effectively work in this repository. It can never be a ground for reducing what's written in the fact.

(13:53: "Why you created a circular dependency in there during the rewrite?"; 14:03: "you keep misunderstanding the relationship between facts and the skill.")

### 2026-11-24T17:01 to 17:04, page "The record's landing", thread 836c9823, his words and the coordinator's

His, 17:01:

> I think here we need more nuance. The last word, the last sentence. Then a coordinator that follows the pointers gives a worker the same knowledge as before. Like, what gave you the impression that it's coordinator's job to follow those links? It is also worker's job to follow them. Of course, coordinator needs to follow them if it's briefing somebody. It needs to have the full context that is needed for the job, and it's its job to correctly state the citations necessary for a briefing of a worker, so that it can decide how deep to chase the pointers, for example. But we should already have in the Fortress repo skill, like the worker from the briefing gets the pointers to facts and positions, so that we do not repeat the same things in the briefings, so that we do not write them unnecessarily, like, so that we save tokens on copy-pasting stuff. We are transferring the knowledge by pointers, and whoever needs it reads it using scripts from the record. That's why we have the tooling built on top of the record, right?

Coordinator, 17:04:

> Right, and the sentence was wrong. The delegation part of the coordinator skill says the same as this comment: a brief gives a worker "the entries that it needs, by number", and names the query tool that prints an entry with its linked entries. The point now reads: nothing is lost, because knowledge passes by pointers and not by copies. A brief gives a worker the numbers of the entries that it needs. The worker reads them from the record with the record's query tool, and follows their pointers as deep as its task needs. The coordinator follows them too when it decides which entries a brief must name.

### 2026-11-24T17:25 to 17:35, same page, thread caa9acbe, section 2, the three exchanges

Coordinator, 17:28 (the two points of section 9):

> 2. The decision that an entry builds. The definition asks an entry to name it, as in "It builds P-45". The rule of 2026-10-22 says that pointers run from a decision to its facts and not back. The coordinator would drop that clause from the definition.

(The coordinator's wording here, "pointers run from a decision to its facts and not back", is the opposite of its own words of 10-22T16:11 and 16:14, where a fact names the decision it builds. See section 0.)

His, 17:33:

> Is there like an entry that points that way with the pointer and fact, position and fact? You just want to state I don't know what you are saying. Like, there is a rule about, so we want the graph of the record to be acyclic, right? But if there is a position that is built into some code change, which then implements the given fact, what does it then say? Like, should it, if we build something that the position requested, the position would be amended with a pointer to the fact that implements it or something like that, and you want it stricken that the fact can point back to a position. That is the clarification you are suggesting here? That makes sense if I understood you correctly.

Coordinator, 17:33:

> Yes, that is it exactly. An example from the record today. The decision on sizes, P-40, says that the checker refuses a size beyond `NN32`, and names the fact that holds how: F-140. And F-140 says "It builds P-40". So the decision points to the fact, and the fact points back. That is a circle.
> What the coordinator suggests:
> - The pointer from the decision to the fact stays.
> - When a batch builds what a decision asked for, the landing adds to the decision a pointer to the fact that holds what is built.
> - The sentence "It builds P-40" leaves the fact, and the skill's list of what an entry can hold loses "the decision it builds".
> Nothing is lost, since the query on a decision prints every fact that it names. Section 9, point 3 now says this with the same example.

His, 17:35:

> agreed that whatever clarifications we come up with inside this that need to go back to the skill, we should do them. So you were saying the part with the test should be adjusted in the Fortress repo skill. I'm all for it.

Coordinator, 17:35:

> Noted. The coordinator collects each clarification for the skills as this reading goes on, and makes them when the reading is done, with the old and the new words shown. So far there are two [...]: 1. The parts of an entry are what it can hold, each where it serves the reader. Where a test guards the fact, the entry names that one test, not a list. 2. A fact does not point back at the decision that it builds. The decision points to the fact.

Note on the 17:35 yes: his sentence is general ("whatever clarifications ... need to go back to the skill, we should do them") but its second half names only "the part with the test". The pointer clarification (2) was not answered by name. Whether the skills were changed after: the coordinator skill's `references/record.md` still holds "the decision it builds" at line 18 on 2026-11-29 (checked).

### The curator's words of 2026-11-29

In the brief only, not found in a transcript by me: "We said that those links between facts and positions should be acyclic, and then we compensate for this using tools by having a script that completes the lookup. I believe we already have such cross-linking check somewhere."

### Not found

- No passage of his with the words "completes the lookup", "cross-link", "points back" or "back-link" before 11-29. His words of the idea are "backlink" (10-22T10:46:58) and "acyclic graph" (10-22T16:03:34, 16:10:42).
- The scouts' `HIS-WORDS.md` 2.6 says "A decision in POSITIONS points to the facts that it rests on." That is the coordinator's rule of 22:16, which he approved at 22:19. His own 10:46 words only say that what awaits his review points at facts and decisions, and that a fact and a decision need no backlink.
- Not searched: the other sessions' transcripts for dates before 10-08 and 11-09 to 11-23 (the scouts of `evidence/his-words/` covered them, and the word search of `his-words/*` found nothing else on the topic).

## 2. The tools

All paths from `explorations/coordinator/`.

### `tools/facts-extract.sh` (a wrapper of `tools/facts-extract.py`)

- Header, `facts-extract.sh:2`: "Print a rung's briefing, or any slice of the record ...".
- Usage, `facts-extract.py:70-72`: "`F-87, P-48` the entry of that number in FACTS.md or POSITIONS.md. `F-87+` the entry, then each entry it points to and each entry that points to it, each once, one level."
- The same query serves `P-48+` (the number regex takes F or P: `facts-extract.py:279-285`).
- Code, `facts-extract.py:305-325`: `out` is each pointer of the entry's own line (`record_tool.pointers(e.line)`, 309-310), live or gone; `into` is each other entry whose line names the key (312-315), found by scanning every entry of both files. So the reverse direction is computed at query time. The line `where` prints "points to N (...), pointed to by M (...)" and, for a pointer to an entry that is gone, "points to no live X" (325).
- Direction: both, for any entry, F or P. For a decision, "points to" lists the facts the decision names, and "pointed to by" lists the facts that name the decision.
- `--check` (`facts-extract.py:122-124`): one line per query, what it matches, size; exit 1 unless each query matches exactly one place. It does not check the links.
- Outputs today (HEAD `cbb90b3fcb`):

```
$ facts-extract.sh --check 'P-48+'
P-48+   POSITIONS.md:47, The one library and the compiled checker; points to 3 (P-74, P-49, P-46), pointed to by 9 (F-59, F-78, F-84, F-265, F-141, F-228, F-173, F-271, F-273)  [19922 bytes]
Total: 1 part prints 20964 bytes, about 8700 tokens.
$ facts-extract.sh --check 'P-45+'
P-45+   POSITIONS.md:44, The one library and the compiled checker; points to 2 (F-75, F-26), pointed to by 6 (F-50, F-77, F-408, F-174, P-46, P-152)  [15466 bytes]
Total: 1 part prints 16467 bytes, about 6900 tokens.
```

  P-45 names F-75 and F-26, and F-75 and F-26 are not in its "pointed to by" list, so no cycle there. P-48 names no fact, and nine facts name it.
- The query `F-87+` (and the title queries) is the only item here that prints a decision's facts when the fact names the decision, and a fact's decision when the decision names it.

### `tools/positions-facts.sh`

- Header, line 2: "Print the FACTS.md entries that POSITIONS.md cites, each whole, in the order of their numbers, in the parts of facts-extract.sh: the coordinator's first read at a boot, before POSITIONS.md whole, so that the decisions are read with the facts that they rest on".
- Code, lines 12-13: `grep -oE ... 'F-[0-9]+'` over POSITIONS.md, then `facts-extract.sh` on those numbers.
- Direction: decision to fact only (a fact that names a decision, and that no decision names, is not printed). Follows no fact pointers and checks nothing.

### `tools/record.py`

- Header, lines 9-17: "A pointer is another entry's number in the sentence that needs it, alone (`It builds P-48.`) or with the first words of the target's title in quotes ...; when an entry is retitled, the tool rewrites them in every entry that points to it, in the same call."
- `pointers(line)`, lines 259-262: the pointers of one line. The regex `POINTER`, line 132: `F-n` or `P-n`, any direction, any file.
- `check`, `cmd_check` line 1288 and `check` line 1177; usage text, lines 91-98: "check fails on: ... a pointer to no live entry, or quoted words that do not open the target's title". The code: lines 1243-1247. Direction: all pointers of all entries; F and P alike. It has no rule on which file may point to which, and no cycle search (`grep -n -i cycl tools/record.py` finds nothing).
- Repointing: `merge N --into M` (lines 61-63, "every pointer to N made a pointer to M"; code `follow()` and the loop at 804-821): scans every entry and rewrites each pointer to a merged entry to its target, with refreshed title words. It follows no direction either, so a merge of two facts repoints the decisions that name them as well as the facts. `remove N` is refused while a pointer to it remains (line 64; the check at 875 "points to X, which is no live entry"). A retitle rewrites the quoted words in every pointing entry (code from 826).
- Dangling: yes, at write time (875) and in `check` (1246).

### `tools/ledger.py landing-check`

- Header, lines 113-: "the checks of a landing that need no reading ... on the ledger and on BASE..REV". Findings: `template` (ledger lint and `check --base`), `xxx-gone` (an XXX test deleted while open rows name it), `commit-says-fixed`, `subject-names-row`, and (`records_disagree`, 1206-) a FACTS or POSITIONS entry changed since BASE that states a row's status otherwise than the ledger.
- Code: `cmd_landing_check`, lines 1237-1258.
- Direction: FACTS and POSITIONS to ledger rows (by "row N" in the text, regex `ROWS` at 1108). It reads no F-to-P or P-to-F pointer. No cycle search, no dangling-pointer search among entries.

### `check-index.sh`

- Header, lines 2-7: "Checks explorations/coordinator/INDEX.md against the tree: which standalone notes are missing a line, which lines name a file that is gone, ... and which paths named in a line's prose no longer resolve."
- Code: lines 29-44 (missing, stale, dangling paths). It links INDEX.md to files. It reads no F- or P- number. Not a check of FACTS and POSITIONS.

### The two questions

1. Does any tool list, for a decision, the facts that build it without the fact naming the decision? No. `P-48+` finds a fact only if the fact's line names the decision (`facts-extract.py:312-315`), or if the decision's line names the fact (309-310). `positions-facts.sh` lists the facts that the decision names. A fact that builds a decision and names it in neither direction is found by no tool, and no tool says that one is missing. The only tool that "completes the lookup" is the reverse scan of `P-48+` (and `F-87+`), and it completes a link that is written on one side.
2. Does any check find a cycle or a dangling pointer? A dangling pointer: yes, `record.py check` (and each write) fails on a pointer to no live entry; `facts-extract.sh F-87+` prints "points to no live X" without failing. A cycle: no. No tool has a cycle search or a rule on pointer direction between FACTS and POSITIONS (searched `tools/*.py`, `tools/*.sh`, `check-index.sh` for "cycl", "acyclic", "DAG": only `batch-measures.py`, which counts refusal cycles of agents). The coordinator's words of 10-22T10:51 and 16:11 ("`record.py check` ... flag every pointer that goes the wrong way") promised it. It was not built. The skills (`.claude/skills/coordinator/references/record.md`, `.claude/skills/fortress-repo/references/records.md`) contain no sentence on a cycle either; grep "acyclic|cycle|backlink" finds none.

## 3. The numbers today (HEAD `cbb90b3fcb`, 2026-11-29)

Counted with a script that reads `explorations/coordinator/FACTS.md` and `POSITIONS.md`, entry lines `- F-n ` and `- P-n `, and takes each `F-n` or `P-n` in the text after the entry's own number (the regex of `record.py:132`).

| | count |
|---|---|
| FACTS entries | 339 |
| POSITIONS entries | 107 |
| FACTS entries that name a decision (`P-n`) | 119 |
| of them, with the words "builds P-n" | 45 (the others name it in another way, such as "bears on P-n") |
| pairs fact to decision | 167 |
| POSITIONS entries that name a fact (`F-n`) | 39 |
| pairs decision to fact | 59 |
| pairs that point both ways (F names P and P names that F) | 28 |
| pointers to an entry that is not live, F to P and P to F | 0 and 0 |

So 28 of the 59 pointers from a decision to a fact have the fact pointing back (a circle of two). A cycle through three or more entries was not searched for.
