# The rewriting of the fortress-repo parts, 6 to 9 October, held against its account

## The days, before I opened the account

**What brought it up.** The curator had reviewed `SKILL.md` comment by comment, about four hours for 8K characters, and the parts under `references/` were some seventeen times as much. On the evening of 6 October they asked the coordinator to say what they were doing in those comments and to apply it to everything (417be005). The coordinator drew eight "lenses" from about 35 comments (6e826e3e), and one writer passed them over the whole skill. Every file came out shorter, but two defaults for a silent brief were gone, "commit your own files as you go" and "do not run the gate unless asked", although the brief forbade a change of meaning. The coordinator found and restored them (e023802f; `45aa4b793`, `0e395505f`).

**The extracted style, refused.** Batches had been wasteful, so the order was skills, then the redesign of the batch, then batch 11 (fbe62e2a). To save their hours the curator asked whether their review style could be cloned, and wanted to review the result first (63d242a6). A Sonnet worker made a profile of 14 lenses, 12 "moves" and 34 instructions. They read it on 8 October and were scared of it: incidents had become rules (the word "stop": b25999d6), it was "a pile of slogans" (9d51251f), and they gave no go (1ebfb7fc, 12578c57). The coordinator looked at its own brief and found the fault there: it had asked for kinds of comment with examples and dates, more lenses, moves beyond the text, and only last for the profile (eb2907f7).

**What the writers got in its place.** A Fable worker was asked one question: which few principles, applied by a writer, give text that the curator would not need to comment on? It worked from the accepted `SKILL.md`, the comments and what each had changed in git; it was told the failures of the first attempt and forbidden to read it. It gave seven principles on one page, each with its reason and a pair, the text marked and the text accepted. One part, `tests-running.md`, was the trial (6299bbf5, 2d16d6fc). The curator found the principles safe for every rewrite (ce278632). An outline, which the curator had felt was needed (c8d2a228), said for each part what goes in and out (3b54b13f).

**The reading of the parts on building and testing.** The curator could not judge the trial part alone and asked for building, test writing and test running together (291b1375). Their questions then did more than correct wording.
- Some turned into work on the tools, because "we should probably fix the runner" rather than write complicated instructions (db7e650c): suites at four threads and no longer one, suites that build first, caches kept when nothing changed, warm starts (f7d948c5).
- They had to ask for the cold read, which had been skipped (a3011980), and made it a step before their own reading (06f83c05). It found 12 passages that would send a worker wrong (816e5837). The container was lost at 16:50 with the fixes uncommitted, and a new writer made them again (a7870723).
- After two cold reads they still stuck in the first section: what does walk do before it runs, what is a cache entry, what does the class loader do (32e00504, 56a4da69, eb415162). They asked whether that was only their own ignorance, and had the cold reader quizzed without hints (638e7fd3). It guessed at low confidence, and by its own account three of its four workers would act wrongly or lose time. A reader asked to flag bad passages does not see what is missing, since it fills the gap itself (604ac84b). From then on a cold read also lists what the reader had to assume; the next one gave 20 such things, nine of them harmful (5855ba7b).
- So `SKILL.md` got "How a program runs", and the three parts were fitted to it. The test for what belongs in `SKILL.md`: a worker in any area would go wrong without it (7feec5dc). Short sentences stay, paragraphs go to the part (57332bd5). The curator approved the section and the three parts between 20:58 and 21:30 (78a27b6e, c30fa7e5, f35b2233, 21f1f802).

**The night.** Falling asleep, the curator let the rest run without reading it (f033fa0a, 01958ba0). Sixteen writers, one to a file, had the standing brief, the principles and the outline; one step joined their work, three cold readers and a fixer followed. The three approved parts went through the same pass, and Fable compared them with the approved versions and was to merge the best of both, not revert (f38bbd0b). Two were merged at one or two sentences, one was left. It landed at 23:36: 22 agents, 4.26M tokens (ea6dd9eb; `24af7743b`, `9a9c30d95`, `cae2a0ad5`). Batch 11 started at 23:41 with it.

**What came of it.** The curator read on in the morning of the 9th.
- They stopped at "If you fix either path, say whether the other has the same defect", fearing that it sends workers fishing (caf57d79). That sentence came in with the fixes after the cold read. Batch 11's review found no fishing, and it was narrowed (`7b3226bb2`).
- The library rule had become worse in the rewrite: "This includes an extension that only the model program needs" allowed what the curator had refused on 20 September (dcc76e6c, 6411525a). Neither the cold readers nor Fable could see it: the first had only the skill, and Fable was given only the three approved parts. The restated rule still waited for the curator's yes at the end of the 9th.
- They approved the library part with three points held (d7172e60), and broke off reading at 05:33 (48880dc8).
- The skill without `sources.md` grew from about 95K bytes at the trial to 126K after the night, though a principle says that a rewrite is not longer than what it replaces. I found no word on that in these days. The study of 10 October (`skill-effect.md`) measured 44K tokens of skill for a rung worker, and credits the skill with less relearning of how to run things, not with the fall in the batches' cost.

## The account, held against the days

The page above is as I wrote it before I opened the account. In one place the account corrects it: see "What it has better".

### What it has wrong

1. **The points left for the curator** (`open`, and the third lesson in `outcome`). The account says: "The writers' eight points and one of the mending writer's, each left at the way that keeps things as they were, waited in a note." Both halves mislead.
   - The mender returned seven points, not one (report of `aac2bef3292c526dd`). The coordinator's note, `fortress-repo-rewrite-points.md` (`454f2bcd53`), took over only the one on the term "gate", and still holds only that. I found no message in which the curator was told of the other six. Five of them tell of rules that the mender had already changed: when the quick microGPT check runs, a defect that no gated test can show, a test that comes with no fix, who may write POSITIONS, and a wrong side that lies in another area. The sixth is a push rule on `main` under which two workers can wait for each other.
   - Not each point kept things as they were. The rule to quote each sentence of the specification that a change makes false was moved to `records.md`, and now reaches workers whom it did not reach before. The note itself says that the other option would have kept the current behaviour. The definition of the gate was changed too.
   - This matters to both readers. The account teaches that "a writer's own list of changed rules missed one". The days show a second loss that is easier to prevent: the list was made, and most of it was dropped on the way to the curator.

2. **Why there was an outline** (`course`). "The curator had asked for it, so as not to find out the new structure only while reading." The curator only had a feeling that one might be needed and was "not really sure whether this is necessary" (c8d2a228). The reason is the coordinator's, who proposed it (9c6e8778). This is small, but it puts a reason into the curator's mouth.

### What it lacks

1. **Whether it paid.** The account ends with "a study of it had just begun". The study was finished an hour after the account's last day, on 10 October at 00:55 (fc794e09, `coordinator/process-engineering/skill-effect.md`). It found that a rung worker spends 44K tokens on the skill, that agents relearned much less about how to run things, and that the fall in the batches' cost came from the new workflow and not from the skill. Somebody who plans another such rewrite, at 22 agents, asks this first. One sentence with the path would do, or a pointer to the account of that study if there is one.

2. **That the growth broke the writers' own rule.** `method` gives the principle "in no more words than before", and `outcome` gives 95K, 108K and 126K bytes and explains them by missing knowledge. It does not say that the two conflict, or that nobody raised it in those days. About half of the night's growth came after the cold reads, when one agent was told to fix every finding of high or medium confidence and every harmful assumption. So the lesson is within reach and not drawn: a cold read that asks what is missing makes a text grow, and nothing in this process pushed back.

3. **The lost container.** At 16:50 the machine was lost with the fixes of the first cold read, which were not committed, and a new writer made them again (a7870723). Somebody who was there remembers that afternoon by it. For the other reader it is worth half a sentence: a writer's edits are committed as they land.

### What it has that is not of these days' matter

Nothing that should go. The last paragraph of `course`, on what the curator had meant about extensions in September, goes one step past the rewriting, but it shows how far the new sentence had strayed.

### What it has better than my page

- **The sentence on the other path.** I had written that it came in with the fixes after the cold read. It is older. It stood in `compiler.md`, and the mender moved it into the section that the curator had accepted hours before. The account has this right, and it is the better lesson: a sentence that was harmless in one part reaches every worker once it stands in `SKILL.md`.
- **The conclusion on the process.** Cold readers have only the new text, and the comparison with the old text covered three files of sixteen, not even `SKILL.md`. I had seen only that Fable did not get the library part.
- **`method` and `test`.** They say what the writers were given and how a cold read is run, fully enough to do both again. I checked them against the script of the run and the reports, and they agree.
- **The quiz of the cold reader** is told with its cause and its result, and leads to the right sentence: a question for unclear passages does not find what the text never says.

I checked the figures that I could: 22 agents; 3.9M tokens written (the coordinator's message says 4.26M; the transcripts give 3.7M written to the cache and 0.23M of output); the sizes in bytes; the 8K of the new part; the 12 and 16 findings; the 20 assumptions and nine harmful ones; the thousand words. They hold. I did not find the source of one claim in `test`, that one finding "had rested on an error in the skill itself".

### Would somebody who was there find the days again?

Yes. The refused catalogue, the one question that replaced it, the trial, the hour in the first section, the quiz, the approvals, the night and the two sentences of the morning are all there, in their order and with their causes. They would miss the lost container. They would not learn that six points of the mender never reached the curator, which they did not know then either.

### What would somebody with the like work do differently because of it?

- They would ask for a few principles with reasons and pairs of texts, and not for a catalogue of comments, and try them on one part.
- They would ask a cold reader what it had to assume.
- They would compare every rewritten file with its old text, and not only the approved ones.

They would not be warned to carry a worker's whole list of changed rules to the curator, and they would not know what the rewrite earned or what its growth cost.

### Grade: 4

The account is true to the days and useful. Three places need a change, and each is a sentence or two: the points in `open`, the result of the study, and the growth against the writers' own rule. The reason for the outline should go back to the coordinator.

**What in its build brought this about.** The points were told from the coordinator's note and not from the mender's own report, although the account names that worker; the note had already lost six of seven. The study fell out because the account stops at its last day and calls the matter open, though the answer came within the hour. The conflict between the principle and the growth is not seen because one stands in `method` and the other in `outcome`, and no sentence joins them. One thing makes it harder to read than it need be: `course` runs to ten paragraphs without a break, and the title's "the night turned a rule round" says little to somebody who was not there.
