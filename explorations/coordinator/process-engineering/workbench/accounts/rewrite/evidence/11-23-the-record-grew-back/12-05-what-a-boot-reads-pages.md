# What a boot reads, and how large it is: 5 to 7 December 2026

## The days, read before the account

**Where it stood.** Since 17 November the boot printed whole the FACTS entries that POSITIONS cites (49 by now), and then POSITIONS. The curator had asked for that in a page comment (d6c8d9a7, 11-17 06:14): without those facts the positions "are not grounded". A script, `positions-facts.sh`, did it. All of FACTS, every entry whole, was read once more at the first batch landing after a boot, about 110K tokens. In the night of 4 December FACTS was rewritten so that each entry's bold opening states its main claim and can stand alone.

**5 December, the size brings it up.** The curator saw 285K in the context "shortly after compaction" and asked whether the compressed FACTS were not being loaded by their openings (15c192df, 09:23). The coordinator said no, gave a rough list of the parts, and proposed to read only the openings of the 49 cited entries, 2K tokens in place of 35K (cca6f58c). It called this a change that needs no yes. It was written, read cold and landed within six minutes (5e335f6f8). The proposal shrank the grounding, which was the one part that the curator had asked to have whole, and it left out the other 280 entries, which were what the question was about.

At 11:10 the curator doubted it (af85e8c2): they recalled an argument that the caveats of these facts are needed for the full meaning of the positions, and asked whether a test would be worth its cost. The coordinator now looked up the rule's source, found the comment of 17 November, admitted that it had not checked before, and reverted (2cd376aa, fff9c360b). It advised against the test: about 1M tokens, to save 33K a boot.

The revert went too far the other way. "Reading FACTS whole" at a landing stayed the whole text of every entry, and the coordinator said that nothing used the openings (76b7a96d, 11:24), though the curator had just asked about exactly that (9eb4de7f). At 13:08 the curator, angry, stated the rule (6418241e): the rewrite had cost millions of tokens so that the openings could be read as the compressed FACTS. So every boot reads all openings, the entries that ground the positions are read in full, and "reading FACTS whole" means the set of openings. It was to land before the compaction.

It landed within eight minutes (3c8b240c8, c3e01466e, 9c3c9299e; report cd3e4161): `positions-facts.sh --boot`, about 120K characters. The separate whole read at a landing was struck. An entry is printed whole before it is used. The full boot stays, at the curator's word only. The cold read (acedc7119b54daa34) saved the change. The slices of 40,000 bytes were over what the Bash tool shows, so the coordinator would have seen about 7K of 119K characters and believed the step done; and the script's own hint named the wrong mode. The slices went to 28,000 bytes, five in all. The cold read also saw that the boot note still ordered a light boot without step 1; that was corrected (34bc27841).

**6 December, 260K all the same.** After the first boot in the new form the curator asked why the context was at 260K again (7410c301, 23:49). This time the coordinator measured it from the transcript (ebf95d65). About 108K was there before the boot's first step (system prompt, tools, summary, files attached again), and had been 98K to 108K since 30 November. The boot was about 150K: FACTS 42K, POSITIONS 43K, the two skills 19K, three parts of step 6 19K, the held list 12K, the rest 11K. So the new form made the boot's read of FACTS a little larger (35K to 42K), and its gain lies at the landing, where 110K fell away. Two cuts were proposed: clear the held list of addressed lines (an estimated 10K, no rule changed), and load the three parts only when their work starts (19K, a rule).

The first was done at once. An Opus worker held each of the 71 points against the skills, the record and the commits, with orders to edit nothing and to ask whether a passage holds a rule's meaning and not only its topic (brief of a9b695ce25d8abb24; `held-audit-2026-12-07.md`, 64d9dda55): 37 addressed, 22 in part, 12 open. The coordinator removed the 37 (9a6d8e580): 39K to 18K characters, about 5K tokens and not the 10K (abddb888). Shortening the 22 was left, since those lines record the curator's words. The audit noted that some advice of the audit of 24 November had never been carried out.

**7 December.** The curator did not answer on either cut. The next boots ended at 236K (after a /clear, 02:15) and 254K (17:47, with a hung run repaired in between). The list was at 21K characters again by that evening.

**What came of it.** The boot's form of FACTS held. The second cut was not taken up in these days; on 8 December the curator asked for the opposite order, the record's parts loaded before the record is read (935587ac), so two of the three parts moved to the front of the boot. The held list was back at 45K characters by 15 December: the clearing was a single act, and nothing made it recur.

**What I would tell a colleague.** Before you cut a step of the boot, find who asked for it and why. When the curator asks "aren't you loading X", ask what X was made for. Measure the context's parts before proposing a cut; over 100K of it is not the boot's. Run a boot script through the tool that will show it. A line leaves the held list only on evidence, and the clearing has to recur.

## The account, held against the days

Read together: the part of `11-30-facts-by-openings.yaml` on 5 and 6 December (`first_try`, `done`, `worked`, `open`), and `12-06-held-list-again.yaml`. I judged the rest of the first account only where it bears on these days. One thing in my own page above was corrected after I had read the accounts: the first change took six minutes to land, not four.

### What falls short, the weightiest first

1. **The result of the new boot is told without its gain.** `worked` says "In part", and that the boot itself did not get smaller, since the openings came on top. That is true (35K before, 42K after, for FACTS). But the same commit, c3e01466e, struck the separate read of all of FACTS, every entry whole, that the skill asked for at the first batch landing after a boot: about 110K tokens by the coordinator's count (76b7a96d). That is where the change paid. The account comes near it in one sentence of `first_try` ("Where the skill tells the coordinator to read FACTS whole, as for a landing, it means all openings since then"), which reads as a new meaning of a word and not as a read that fell away. A reader who was not there concludes that the openings cost 7K a boot and saved nothing, and could undo them for that reason.

2. **The curator's question of 5 December is cut to its first half.** The account has the curator ask "why a boot takes 285K tokens". The message (15c192df) goes on: "Aren't you loading the new Compressed FACTS" by its openings? So the purpose was named in the first message, and the coordinator missed it three times: in its proposal, after the revert, and in its answer to 9eb4de7f, where the curator asked about it again. In the account the curator seems to give the purpose only at the end. The lesson is lost with it: the answer to the whole day stood in the first question. Somebody who was there would notice this.
   The 285K was also no boot's size. The context had been open for more than eleven hours, and the boot of the evening before had ended at 237K (`--at 31855eb7`). The curator took it for the size shortly after the compaction, the coordinator did not correct that, and the account repeats it as a fact.

3. **Why the wrong change could land is told only in half.** The account says well that the coordinator had not looked where the rule came from. It leaves out that the coordinator called the change one that needs no yes, and that it was in force within six minutes. A cold read passed it "with no problems", since a cold read checks the words of a change and not whether it breaks an order of the curator's. That is what somebody with the like work before them has to know: a cold read is no guard here, only the search for the rule's source is.

4. **`matter` dates the shorter boot wrongly.** It says that a full boot took 590K on 24 November and that "the shorter boot in use since then" read the decisions and the 49 cited entries. That boot is of 16 and 17 November (8b1656098, 7546299f0), a week earlier, by the curator's comment of 17 November, which the same account names in `first_try`. On 24 November a full boot was taken beside it. As told, the account contradicts itself, and the order of 17 November seems to come before the boot that it was made for.

5. **The test that was weighed and refused is missing.** The curator asked whether a test on data would be worth its cost (af85e8c2). The answer was a design (fresh readers with openings or whole entries, questions where a fact's limit decides), its price of about 1M tokens, and the ground against it: 33K saved a boot is less than one wrong decision costs (2cd376aa). The next person who wants to cut the cited entries will ask the same. One sentence would do.

6. **The flaw that the cold read found is told too mildly.** "A part would have been missed" stands for about 7K of 119K characters seen, with the step believed done. The same read found that the script's hint led to the wrong mode, and that the boot note still ordered a light boot without the new step. For somebody who builds a script for the boot these are the useful details: try it through the tool that will show it, and look for other texts that order the boot.

7. **In the account of the held list, the saving is not held against its estimate, nor against the whole.** The coordinator had promised about 10K tokens and got about 5K (ebf95d65, abddb888). The list was 12K of 260K, so the clearing could not answer the curator's question by itself. The account gives the 5K and leaves the reader to think that it settled the matter.

8. **Small errors in the account of the held list.** The list stood at 39K characters, not 38K, when it was cut (39,199 at 5f691c34c; the 38K is of the night to 4 December), and at 14.5K after the clean-up of 24 November, not 13K. Its `docs` path is right today; the file was moved on 23 December. Nobody would act otherwise for any of this.

### What stood between the two and is told in neither

Both accounts start from one message (7410c301) and one answer (ebf95d65), and each takes its own part. What falls between them is the answer as a whole. More than 100K of the context is there before the boot begins, 98K to 108K after every compaction since 30 November, and no cut of the record or the skills reaches it. The first account gives the 108K but not that it was steady, nor that it bounds what any cut can win. Neither says that the coordinator answered from an estimate on the 5th and from a measurement on the 6th, and that only the second led to a sensible choice between cuts. Neither says that the curator gave no answer on the two cuts. The second account says nothing of the other cut, and the first says of the held list only that the coordinator began with it.

### What the accounts have that is not of these days' matter

Nothing that disturbs. The long `method` of the first account belongs to 30 November to 4 December. It is needed here all the same, since it says why the openings can stand for the entries only as an index.

### What they have better than my page

- The first account says in one line what the wrong change did: it cut the only part of FACTS that the boot did read. That is clearer than mine.
- It carries the rule with its ground: the opening is an index and no substitute, and the safety lies in printing an entry whole before acting on it. My page has the rule without the evidence.
- The second account explains why the list grew: 18K to 37K characters in two days of reading, 30 November and 1 December, each remark held and not answered. I checked it against the sizes in git, and it is right. My page does not have it, and it is the best thing in the account.
- It also names the cause that lasts: the work that carried a point out did not touch the list, and no step looked at it from time to time. The list was at 45K characters again by 15 December, so this `open` was the right warning.
- Its `method` can be used as it stands for the next clearing.

### The three things

**Would somebody who was there find the days again?** The 6th and 7th, yes, in the account of the held list. The 5th in its outline: the wrong cut, the memory of an older argument, the revert, the second mistake, the rule. The curator would miss that they had named the openings in their first question, and that they had to say it three times.

**What would somebody with the like work do differently?** They would look for the source of a boot rule before changing it, keep the cited entries whole, and clear the held list by a worker who gives evidence for each line. They would not learn that the gain of the openings lies at the landing, that a cold read does not guard against breaking an order, what a test would cost, or that over 100K of the context is out of reach of any cut.

**Grade: 3** for the two together. By itself the account of the held list is a 4, and the part on 5 and 6 December in the other a 3.

**What in the way it is built brought this about.** The matter was cut by its object, the openings here and the list there, while the days had one question: why is the context so full after a boot. So the measurement that answers it was split between two files. In the first account the 5th stands in a field named `first_try`, as a detour before `done`, inside an account whose weight lies on the days before. That leaves room for the outcome and little for how the misunderstanding ran on. And `worked` asks only whether the boot got smaller, so the read that fell away at the landing had no field to stand in.
