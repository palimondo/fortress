# How an entry of FACTS or POSITIONS is cited, changed and followed to its history: 13 October 2026

## The days, from the sources (written before the account was opened)

**What brought it up.** FACTS and POSITIONS were being cut down, because the coordinator reads both whole at every boot. An entry was cited by its bold title, and its earlier texts were copied by hand into a history file (FACTS-history had 2.2M characters). The consolidation of the night before had renamed dozens of titles, and citations had to be updated after it. At 10:23 the curator asked for one home for each thing, with pointers in place of restatement (792e8543-fbec). At 10:27 he asked whether those pointers are keys or only text (5c4fc203-c475). The coordinator answered that a quoted title works as a key by convention, that nothing checks the pointers, and that the tool does not follow them (01235e9c-c5a2).

**The turn.** At 10:30 he asked how the coordinator would trace an entry through its history, or list the positions on a fact (7a17d545-f9cc). The honest answer was: by searching for the opening words of a title, which fails once an entry is retitled, merged or split. The gap ledger had solved this already, with permanent numbers and one tool. The coordinator proposed the same, F-87 and P-48 (1e3cf8c9-0671). He said yes at 11:05 (0e0378da-7128). At 11:41 he gave the reason in his own terms: old texts were kept because a stable identifier was needed, and with numbers the titles and contents can be rewritten freely (74e154d0-1ec3).

**From numbers to a store.** At 15:32 he went further: writing the same thing into the entry and into the history is waste. One call should write both, and the history should hold provenance (cd40be8f-ae51). At 15:51 he asked for a lookup that brings a fact and its linked positions together (58d92596-c740). He feared several times that he was over-engineering. An Opus worker designed it on the ledger's model (`process-engineering/record-store-design.md`, 92827fca83). It compared six ways, among them a database, one file per entry, and leaving the old texts to git.

He commented from 16:46 to 17:08. He took the ledger's way, "basically the same system everywhere" (52ba404a-2eab). He approved the pointer of number plus title words, and wanted no tagging system (2a7656cd-f8be). He rejected the frozen old history and wanted it rebuilt from scratch (7f00a43c-9313). He saw the work as one full garbage collection now and small incremental ones later (d246d8f0-844f). At 17:13 he handed over the night and went to a film (748b8810-bfa2). He then warned against taking the Fable review "as a holy word" (01df8cd2-4956).

**What the review changed.** The review (`record-store-review.md`, cc9424c2ae) agreed on rebuilding the history. It let the tool derive the kind of a change, and cut several queries and checks. It wanted pointers to be bare numbers. The coordinator overruled that one point, because the curator had approved the title words (22351a50-800b). One of the checks it cut was `--outside`, which would have checked every F-n and P-n in the other tracked files.

**What was built.** `tools/record.py` is the only writer (a74f5a2b73). It has `add`, `set`, `merge`, `remove`, `apply` and `check --base`. Each write needs `--from REPORT#SECTION` or `--note WHY`, and the tool stamps the time and copies the earlier line. `facts-extract.sh` stays the only reader: `F-87`, `F-87+` (with the entries linked both ways) and `history:F-87`. The 308 entries were numbered by their line, with gaps, and old titles still resolve (a88e52bf78). The texts from before are in git at `a74f5a2b7`. Nine chunks of the consolidation then ran through `apply`. `check-verbatim.py` was retired (e78ed16b00), and `fortress-repo` and the coordinator skill's `references/record.md` carry the rule.

**What broke.** In the evening 65 entries left the record for the skills. `record.py remove` refuses while another entry points to the one removed, but it does not look outside the two files. After the next boot, about 23:00, the coordinator counted the citations before it wrote batch 14's brief. The batch manual, PLAN and the review queue still cited removed entries in 66 places (70c32684-0eca). A worker repointed them: 59 to the skill section where the rule now stands, and 7 to `history:P-n`, since no skill holds those (5794791ce6; ab72cd79-96bb). It also found five citations by title alone, which a search for numbers misses. Nobody said that the check cut at 17:29 bore on this. As designed, it would not have caught it either: it asked only whether a number was ever used, not whether the entry is alive.

**How it ended.** The curator skimmed the result: "All LGTM" (97c408c6-d85c). He called the manual's cleanup a good call (27823c6f-4a1b). At 23:38 and 23:44 the coordinator wrote his two new decisions as P-146 and P-147 with `record.py add`, the first ordinary use of the tool.

**What I would tell a successor.** Cite by number, with the title's first words if the reader needs them. Write only through `record.py`. Before you remove or merge an entry, search the whole tree for its number and for its title, because the tool guards only the two record files.

## The account held against the days

The account is `episodes/10-13-record-store.yaml`. It was read whole. The neighbouring accounts were not opened, so whether another one tells what is missing here is not known.

**1. It lacks the failure of that same evening, and the lesson in it.** This is the weightiest point. `worked` says that 62 entries left the record, "each with a note on where its rule now stands". That is true of the history. But the documents that cite the entries were left behind. At `5794791ce6^`, 66 of the 139 numbers cited in the batch manual, PLAN and the review queue named an entry that was gone: 20 of 29, 31 of 59 and 15 of 51 (counted again for this page). The coordinator found this by a count at about 23:00, before it briefed batch 14, and a worker repaired it (70c32684-0eca, ab72cd79-96bb, 5794791ce6). The curator named the cleanup of the manual with approval (27823c6f-4a1b). The topic is how an entry is cited, changed and followed, and this is the one place where the new way failed on its first day.
   - For the reader who was there, the last act of the episode is missing.
   - For the reader who was not, the practical rule is missing: before an entry is removed or merged, search the whole tree for its number and for its title.

**2. It leads the reader to trust the tool further than it reaches.** Method 4 says that a call "that leaves a pointer to nothing" is refused. The tool of that day looked only at pointers inside FACTS and POSITIONS. The account does not say so. Together with "none checked that a pointer leads anywhere" in `wrong`, a reader concludes that dangling citations are solved. One clause would put it right: "a pointer in the two files".

**3. "Two checks that nobody would need" is wrong for one of them.** Method 6 gives this as the review's result. One of the checks cut was `--outside`, which was to look at the numbers cited in all other tracked files. Five and a half hours later exactly those citations were broken. In fairness, the check as designed asked only whether a number had ever been used, so it would not have caught a removed entry. But the review saw the place where a check was needed and closed it, and "nobody would need" turns that into a success.

**4. `open` names the lesser gap.** It says only that nothing in the tool keeps an entry short. That was a decision (the 600 characters are a check, not a cap), and not something left open. What was open on that evening is point 1.

**5. The count of entries that left is not the final one.** 62 left by 20:01, and three more (P-135, F-210, F-219) at 20:13 (b67abe3d26), once their rules had been written into the skills. The three were held back because a search did not find their rules in the skills. That practice, to remove an entry only after its rule is found in its new home, is worth more to a later worker than the number, and the account does not tell it.

**6. The curator's part is thinner than it was.** Two things are missing that somebody who was there would look for:
   - The picture by which the curator understood the work: one full garbage collection now, small incremental ones after each batch (d246d8f0-844f). It also tells a successor how the tool is meant to be used from then on.
   - The curator's repeated worry about over-engineering, which set the size of the design.

**What it has that is not of these days' matter.** Nothing that disturbs. The share of old texts tied to an entry (572 of 959, 62 of 328, 53 besides the 334) is more than either reader needs, though the sum is right. The space would serve point 1 better.

**What it has better than my page.**
   - The reasons in `wrong`: 56 of 209 titles changed in one night, and 16 false titles that had been kept because citations hung on them. The second is the best single argument for numbers, and my page does not have it. The map of 10 October supports it (`coordinator-shape.md`, line 340).
   - The trap in the search by title, which would have stopped working once a number stood before the title.
   - The order of the steps: build on a copy, then number everything in one commit by script, before any other change.
   - `not_taken`, with a reason for each way refused. Somebody who thinks of a database or YAML is answered there.
   - The commands, exact enough to use.

I checked these of its statements at the sources and found them right: the 1,681 citations, the 56 of 209 titles, the 16 titles, the six ways, the curator's choice of the ledger's way, the words beside the number kept against the review, the rebuilt history, and the reasons in `not_taken`.

## The three things

**Would somebody who was there find the days again?** Yes, up to about 20:00. The question, the ledger as the model, the design, the review and the numbering are all there and in the right order. They would miss the evening's 66 broken citations and the cleanup.

**What would somebody with the like work do differently because of it?** They would give entries permanent numbers, let one tool write entry and history together, look first for a system that the project already has, and number everything in one commit before the other changes. All of that is good. They would not search the other documents before removing an entry, and could repeat the failure, because the account tells them that the tool refuses a pointer to nothing.

**Grade: 4.** It is sound, usable and nearly free of errors. It needs three small changes and no rewriting: the 66 citations and their rule in `worked` or `open`, the reach of the refusal in method 4, and the words on the two checks in method 6.

**What in its build brought the gaps about.** The likeliest cause is where its sources end. Its commits stop at e78ed16b00 (20:23) and its workers at the removal of the entries. The cleanup came after a compaction and a new boot, in a message that is mostly about batch 14, so a search by episode or by the words of the design would pass it by. The field `worked` also asks for what succeeded, and no field asks what the new way broke. So a success was written there whose other half was a failure.
