<!-- Whether the agents still open records.md of the fortress-repo skill since its rewriting of 25 December 2026, counted in the transcripts on 28 December, at the curator's question whether the router fails since then. With the script, to count again. -->

# Who opens `records.md`, before and after the rewriting

**The occasion.** On 28 December a Fable reader judged the plan of a study of the gap ledger. It loaded `fortress-repo`'s `SKILL.md`, used the ledger's queries, and never opened `records.md`, where it stands what a row is. It then proposed to file fewer gaps. The curator (`739a885a-bce2`): "Why didn't it auto load? Failure of the router after the principled rewrite?"

**The answer: partly.** The parts of a skill never load by themselves. Only `SKILL.md` does, and an agent opens a part if `SKILL.md` or its brief brings it to. From 3 November to 25 December "The parts" said: "Every task needs `records.md`, for its queries and its report." The rewriting (`91fccf8516`) left this sentence out. The coordinator's list of what the rewriting had lost named it on the same day, as "Lost, and to come back", and only a pointer to the report's items came back. The reader's brief is at fault too: it named nine files, and not this one.

**The count** (`table.txt`; one Opus version on both sides, agents whose brief doesn't name `records.md`; clones, the record's workflows and work on the skills left out)
- All: 135 of 221 opened it before, 61 %, and 25 of 55 since, 45 %.
- Those that used the ledger: 129 of 173, 75 %, and 22 of 42, 52 %. By Fisher's exact test, a difference of this size comes by chance in 8 of 1,000 cases.
- The rungs' workers: all, before and since. Their area leads them to it.
- Skeptics: 16 of 23, and 4 of 9. Workers outside a batch: 76 of 148, and 7 of 23. Each of these alone could be chance.
- Eight other parts (`parts.txt`): none fell so far. `compiler.md` rose from 41 to 55 %.

**So the router works for whoever has an area,** and `records.md` has none. The sentence that was lost was no guarantee either: 39 % did not open the part while it stood there. A cold reader said of it on 25 December that with it the reading before the first step comes to more than 26,000 words, "I would skim".

**Limits.** The transcripts on this machine, from 7 December on. "Opened" means that a call read the file, whole or in part. The jobs before and after were not the same.

**To count again:** `python3 count.py scan OUT.jsonl`, about 15 s, then `python3 count.py table OUT.jsonl`. A new text of `SKILL.md` first gets its line in `VERSIONS`.
