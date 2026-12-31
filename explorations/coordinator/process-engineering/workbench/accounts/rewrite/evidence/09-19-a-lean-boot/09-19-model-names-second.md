# What the repository takes in from the process records: model names, and the files of the post-mortem. 19 to 20 September 2026

## The days, from the sources (written before the account was opened)

**What brought it up.** The protocol forbade "model identifiers in any committed artifact". On 19 September a worker who gathered the open decisions before climb batch 2 searched the tree for them, found them in seven files, and proposed one commit that replaces them with alias words (`2aad855c2`, item B7). Most stood in the "models" row of the process records, which says which model did which microGPT experiment. The coordinator passed this on as a decision for the curator (ab7cc0da, 17:29). When the curator complained that they could make nothing of the list (bdae94ab), the coordinator took the item for its own housekeeping (92e1e4d1, 17:53). The curator: "What is going on with cleaning old model names out of committed files? What the fuck?" (20c26119, 17:57).

**The first settlement, and its hole.** The coordinator withdrew the cleanup (7263258f). The rule was not the curator's: it came from the harness, and it governs what Claude itself writes and pushes. It is no order to strip records that name models on purpose, since they are the only place that says which model did what. The coordinator tried to write this reading into the protocol. The harness's permission check refused it twice as "Instruction Poisoning", and the line was put back (3c859c7c, 18:08). So the old wording stayed in force, and the reading stood only in the talk.

**It came back the next morning, with the post-mortem.** The curator had asked for a post-mortem of the 19th. Its analyst built a parser, tables and analyses under `tmp/`, and also, because its brief asked for them, files with every message word for word. The first file to be committed, the brief on the array work, went to a side branch, because a batch was committing in the main tree (06de4440, 07:26). The curator corrected that: a worker's report is committed by itself, with `git add` of its file name, whatever else is dirty, and into the folder where its work lives (5044f672). The coordinator did so (`dc0bc2bd6`), and then asked about the word-for-word files, and said that the exact model identifiers in the table of agents would be turned into tier names (e412894d, 07:28).

The curator recognised the matter of the day before "resurfacing", wanted it resolved first from the record, and said of the word-for-word files that the work is public and nothing needs censoring; was the concern duplication, or space? (c0e5f85d, 07:35). The coordinator answered that there was no concern and that everything goes in (4d8488c2). The analyst's reconstruction is `model-names.md`. The coordinator then wrote the reading into POSITIONS, committed 25 files (`555cd9c87`), and still turned the identifiers into "Fable" and "Opus", also inside quoted messages (`e89699335`; 74e8071d, 07:40).

**The curator objected to both** (3fdb3a17, 07:47). On names: "it ran on Claude Opus 5, then it's Claude Opus 5 in the index. Like why are we inventing extra work here?" On files: they had expected an index, a layer above the transcripts, which are on their own branch already, and a script that pulls the full text by file and time range. The coordinator answered (57a08b59) that the tier names serve only the harness's instruction, "not yours and not mine to drop". It gave the size, 692K of 1.5 MB in four files, and recommended taking them out, since `parse.py` makes them again from the transcript.

**What was decided.** The files: out, script and tables stay, and by a force push, so that the blobs leave the history too (cd380371, 07:49). The curator added a plan: later, `main` holds only the changes to Fortress, and the exploration lives on a branch of its own. The names: the curator said no more on the alias in the index. At 08:01 (3a6040fd), on the new rule about which model workers run on, they said that the coordinator was over-generalising an old remark, made so that a script need not change when a newer Opus comes, into a rule that model versions should not be named.

**What came of it.** The rewrite had to wait until the batch landed. At 10:47 the permission check refused it. The coordinator did not try a way round: it removed the four files in an ordinary commit (`cad3dc16c`), put "an index, not a copy" and the plan for `main` into POSITIONS, and gave the curator the commands to run (b1adf835, 10:49). They were not run: the four files, about 700K, are still in the history of today's tree. The held list of that evening keeps the item (`050ae4f4c`). When a history cleanup was refused again on the 21st, the curator let it wait for the cleaner pass (c0ebd774, "Eh. OK").

**What nobody said then.**
- The alias lost something. The coordinator said that the mapping is one-to-one and stands in the README (57a08b59). The README says only that the coordinator's tier is written Fable and the workers' tier Opus. It names no version, so the tree does not say that it was Opus 5, which was the curator's point. `agents.md` even says that the transcripts "record" the model as `Opus`, which they do not.
- The records that name models on purpose were left alone, but a new record of the same kind was not. The settled reading covered "existing records", and nobody asked whether a table of which model ran which worker, or a quotation, is such a record.

**For a colleague who takes this over.** Before a cleanup, ask whose rule it serves and what the text was there for. A rule of the harness binds what we write, and it is told to the curator as that. A record made from transcripts goes in as script, tables and findings, with times as pointers. Look at sizes before the first commit, because a blob that was pushed stays: here three hours and a one-line question would have saved it.

## The account held against the days (written after the page above was saved)

The account was `tmp/rewrite/account/09-19-model-names.yaml`. Each difference was looked up at its message or commit.

### What it has wrong, or leaves so that it misleads

1. **It leaves the main question open for a reason that does not hold.** Under `open` it says of the version in new records: "The curator had asked for it, and Claude Code's instruction stood against it." But the curator asked for "Claude Opus 5" (3fdb3a17), which is a version's name. The instruction, as the account's own `matter` puts it, is about the identifier, the string that the API uses. Both could have been met by writing "Claude Opus 5" in the table. The coordinator said so itself later, on 12 October: "It's about the API identifier strings only [...]. Version names like Fable 5.1 or Opus 5.5 are fine" (3bd21ace). On 20 September neither side noticed it, and the coordinator answered as if the two excluded each other (57a08b59). That is the turning point of the episode, and the account passes the mistake on instead of naming it. A reader with a table of workers before them would conclude that the version may not be written, and lose it again. My own page missed this too before I looked it up.

2. **"The entry in POSITIONS and the line in the protocol stayed as they were" is misleading.** It follows the curator's remark of 08:01, which was about protocol section 5, on which model workers run on. That passage was rewritten the same evening (`a0924cd6c2`, 23:02), with the curator's correction in it: the remark on the alias "meant only that the script need not change when a newer Opus arrives". What stayed was another line, the one on identifiers in section 4. As it stands, the account tells the curator that a correction was ignored which was carried out within the day.

3. **The section on what the short names lost mixes what is still damaged with what was gone after three hours.** The four versions that became "Opus 4", and the price list from a manual, stood in the word-for-word file `_prior/user-messages.md`, which was deleted at 10:49. No "Opus 4" is left in the folder. Fable 5 and Fable 5.1 fell together in that list too, while the workers of 19 September that ran on Fable all ran on 5.1. What remains is in `agents.md`: 25 lines that say "Fable" or "Opus" without a version, and the sentence that the transcripts record the model "as `Opus`", which is false. That is the whole of the lasting loss, and it is the part that a reader can still repair.

4. **The exception in the handover note is told as if it held.** The note, `explorations/microgpt-run-b-handover.md`, says that model names stand in the records' header row because the comparison is the point, and then: "Pavol has not yet confirmed that exception to the no-model-names rule, so flag it when reporting." So the question had been waiting for the curator before 19 September. The account says only that nobody brought the exception up.

### What it lacks

5. **The size that stayed behind.** It says that the four copies are still in the history, but not that they are about 700K, nor that the plan for a clean `main` is where the matter waits. On the 21st a second history cleanup was refused, and the curator let it wait for that pass (c0ebd774). It changes little, except that somebody who meets the blobs learns that they are known.

It lacks nothing else that would change something for either reader.

### What it has better than my page

- **How the cleanup began.** My page lets the worker find the identifiers and propose the cleanup. In truth the coordinator had already replaced one in FACTS at midday, offered two more files, got no answer, and put the item into the worker's brief (6e3e8cd6, `ea1b769928`, the brief of aef9778326af29c52). "An offer without an answer had thus become a task in about five hours" is the best sentence of the account, and it is borne out. So is its remark that the change in FACTS was never undone.
- **The sentence in POSITIONS that the curator had not said**, that Claude names a model by its tier. My page says only that the reading was entered. The entry carries this sentence among the curator's decisions, and it became the rule.
- **The question about the copies.** The account shows that it failed because it gave neither purpose nor size, and that the curator decided at once when both were there. My page has the facts, but not this connection.
- **The two refusals side by side.** After the first, the coordinator made the same change with another tool; after the second it stopped and handed the commands over.

### What is not of these days' matter

Nothing that has to go. The passage on how a report is committed while a batch runs is about another rule, but it came up in the same messages, and it is short.

## Judgement

**Would somebody who was there find the days again?** Yes. The order is right, both objections of the curator's are there with their reasons, and it goes further back than the talk that one remembers. They would stop at one place, the claim that their correction of 08:01 changed nothing.

**What would somebody with the like work do differently?** They would ask whose rule it is before they offer a cleanup, would not take silence for a yes, would put purpose, size and a proposal into a question, and would commit an index with its script instead of a copy. These four are worth the account. On the names it would send them wrong: they would leave out the version, though the version's name is allowed and was asked for.

**Grade: 4.** Items 1 and 2 have to be mended, 3 and 4 should be. The rest can stand.

**What in the way it is built brought this about.** The section `open` takes the end of the talk for the state of the matter: the coordinator's last answer on the names is repeated there as a fact, though the account had defined the word "identifier" exactly enough to refute it. The commit of the same evening lies outside the messages that the account cites, so "stayed as they were" was not checked against the log. And `lost_by_the_short_names` was read off the commands that ran, not off the files that are left.
