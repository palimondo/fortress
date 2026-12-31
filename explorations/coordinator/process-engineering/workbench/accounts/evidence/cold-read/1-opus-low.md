# Cold read of before.txt (two episodes)

Read: the brief, `before.txt`, `CLAUDE.md`, the `fortress-repo` skill's core. Nothing else; no term was looked up in `references/`.

## 10-12-record-consolidation

**Matter:** The coordinator reads FACTS and POSITIONS whole at every start, and they had grown so large that this was expensive. The curator wanted only text that can influence a decision to stay, with a pointer to the report for what is merely looked up. A first try, overnight, shrank FACTS only from 303K to 258K characters, and the typical entry hardly at all. The cause was the brief. The coordinator had taken the job to be removing history, but most of the bulk was detail that was still true and also stood in the reports. The curator's measure (keep the one number on which a decision rests; an example cut from 9K to four lines) was lost in retelling and never recorded. The brief gave no example and no size, listed many things to keep, and every check looked for loss, none for insufficient cutting.

**Way:**
1. The coordinator, it seems, reversed the brief (default: cut; size: 600 characters) and tried it on ten of the largest entries, 36K to 6K. The curator compared old and new.
2. A one-page definition of a good entry was written, with questions to ask of each sentence and worked examples. An earlier form, nine principles, had not shown the curator how to decide a sentence.
3. Entries that are rules of work were set aside for the skill. The rest went into nine groups. For each, a Sonnet scout listed the sources and where the detail stands, and an Opus writer rewrote from that list.
4. The size limit was on the group (600 characters times its entries), so one entry could be long if others were short.
5. Two groups were applied and tested first. The other seven writers were meant to wait but did not. A script put the old lines into the history.
6. Rules of work were removed only once a search found them in the skill.

The test was of decisions: ten situations, one fresh reader with the old entries and one with the new, a blind grader. Result: FACTS 258K to 90K, POSITIONS 103K to 34K, scores about equal. What did the work: the default to cut, a definition usable sentence by sentence, a size, and a test of decisions in place of a check for loss. In FACTS most of the reduction came from rewriting; in POSITIONS most came from moving entries out. What failed: the first brief. Limits: 14 of 308 entries tested, one reader a side; about 11.5M tokens written, which is a high price.

**Next time:** I would get the curator's measure and example into the brief in their own words; try it on a few large entries and show old beside new; give the sentence questions, a size for the group, and a list of where the detail stands; move the old text to a history file; and test decisions with blind readers. I would avoid "keep if in doubt", long lists of things to keep, and checks that look only for loss. I would also change the rule for new entries at the same time, since that was left open.

The text leaves me unable to: 
- find the definition page: `record-rule-draft.md` has no folder (`tools/record-test/` has none either, but I can guess it);
- see an example of an entry before and after, although the episode says that the missing example was a cause of the failure;
- know how to choose which entries are rules of work, beyond "an outline of the skill";
- know whether starting the seven writers early did harm;
- know whether the cut lasted.

**Could not resolve** (all unclear wording, none a language concept):
- "cut 118K and wrote 78K back": net 40K, but FACTS fell by 45K (303K to 258K). Guess: the rest was cut in another way, or the counts have different bases.
- "took 18K tokens less, some 6 percent of a start": the unit switches between characters and tokens, both written "K". Guess: K alone means characters.
- "In the talk of the evening before, an entry kept the one number ...": guess: the curator and coordinator agreed on this in conversation. Who said it is not stated.
- "The record did not hold that": "that" could be the measure or the example. Guess: both.
- "that evenness 'matters more than any size'": evenness of what? Guess: all entries cut to the same degree of detail.
- "Nine principles, tried first": guess: an earlier draft of the definition, tried before the questions, not a part of the page.
- "To the history", "Its number instead": elliptic answers. Guess: move the sentence to the history file; cite the other entry's number.
- "can a newcomer follow every word ...?": no answer is given, unlike the other questions. Guess: if not, reword it.
- "since some 240 were to stay in 145K": guess: 240 entries times 600 characters, FACTS and POSITIONS together.
- "Three waited until the skill had them": three entries, I take it, not three groups or writers.
- "In the trial" against "The first two groups got 29 of 30 ..., all nine 30, before the rules left, and the old record 28": guess: the trial is the ten entries of step 1, and the later runs used other situations. "Before the rules left" could belong to "all nine" only or to both.
- "Fable", "Opus", "Sonnet": model names, clear to me but not explained.
- "two thirds of that was line numbers ...": of the 83 percent, I take it.
- "The skills grew by only 8K": 47K of POSITIONS and 27 facts moved there, so most must have been there already or been condensed. Not said.
- "14 of 308 entries": 308 is not related to the 240 above. Guess: 308 = 240 plus the 27 and 38 that moved, roughly.
- "11.5M tokens written": guess: output tokens of all agents. Whether the test's 2.5M is included is unclear.
- "Nothing kept new entries short yet": the skill rule and the batch script's "a few lines" are set side by side without saying that they conflict. Guess: they do.
- "batch script": guess: the script that launches a climb batch's agents.

## 09-19-boot-size

**Matter:** The boot, what the coordinator reads after each compaction, rose from 124K to 310K tokens in nine days, driven by FACTS. The curator accepts a large boot, about 125K tokens, so as not to be the project's memory, but holds that a fuller context makes the model work worse. The cause was inflow: each landed batch added about 14 KB, because every rung's worker wrote its whole finding into FACTS as well as into its report, and the rule in force allowed any length. The consolidation before each batch folded new text in, and mostly made the file larger.

**Way:** Six cuts by different methods:
- 19 and 20 September: whole outdated entries moved to a history file, with a script to prove that nothing else changed. Large effect, but it works only while outdated entries are there.
- 24 September: 19 entries condensed, sections arranged by area. 100 to 79 KB.
- 29 September: "when unsure, keep it", no size. Almost nothing, 333 to 326 KB.
- 30 September: Fable rewrote the files as what is true now. POSITIONS shrank well, FACTS little, since its entries were nearly all current. That showed the question to be scope: what belongs in FACTS and what in the report.
- 2 October: the brief named what stays, what goes and a size, for the 65 entries from rungs. The largest cut, 92 KB.
- The same day the source was bounded: the batch script now asks for a few hundred bytes, and the merging stage cuts what is longer.

No September cut held for more than some days. No cut was tested for its effect on decisions.

**Next time:** I would first measure what comes in and bound it where it is written, then cut once with a brief that names what stays, what goes to the report, and a size. I would move outdated entries out whole with a script. I would avoid "when unsure, keep", a brief without a size, and a cut of history when the entries are current. I would not propose again, without new reasons, a fixed token target for the boot, INDEX out of the boot, or a second agent that answers from the record.

The text leaves me unable to: find the briefs, the batch script or the history file (none has a path); say whether the bound on new entries worked; or reduce INDEX, which is named as open with no idea for it.

**Could not resolve** (all unclear wording, none a language concept):
- "cut six times": counting the dates gives 19, 20, 24, 29, 30 September and 2 October, so six if 19 and 20 count apart. The last paragraph, "the source", is then no cut, though it stands under `cuts`.
- "no rule bounded an entry before the last cut" (title): the rule came on the same day as the last cut. Guess: with it.
- "accepted 125K tokens for that": the subject is the curator, but the sentence's grammar makes one search for it.
- "The rule asked for no less": guess: the rule itself asked for full length. It can be misread as "asked for nothing smaller".
- "workers with probes 98, the coordinator 44": KB each, I take it.
- "sorting out": guess: removing whole outdated entries.
- "108 to 53" a day after "102 to 71": the file must have grown by 37 KB in one day. Not explained.
- "a target, 100 lines, and the file ended at 100": lines, beside sizes in KB. "So much goes only while old entries stand in the file": guess: this method is exhausted once the outdated entries are gone.
- "By the rules on file": which rules? Guess: those that the record already held on what FACTS keeps.
- "the curator had refused one": a size. It is not said why, nor what changed by 2 October, when a size was used. `not_taken` says that token targets were refused for relevance and fidelity; I guess that this is the same refusal, and that a size for each entry was acceptable.
- "in the curator's picture an optimized build beside the debug build of the history": guess: the current files are lean, the history keeps everything.
- "the course of counts": guess: how a count changed over time.
- "scope and not provenance": guess: which detail belongs, not where it came from or how old it is.
- "open rows": guess: rows of the gap ledger not yet repaired.
- "the skeptic's story": "skeptic" is not in the skill's core. Guess: an agent that tries to refute a rung's result.
- "326", then "328" KB a day later, and "284", then "311" two days later: guess: growth between cuts.
- "250K tokens and not 285K": guess: 285K is what the boot would have been without the last cut.

## Across the two

- One gives sizes in K characters, the other in KB, and both also in K tokens, so comparing them takes care.
- The first episode does not mention the second. Read together, FACTS was 219 KB on 2 October and 303K on 12 October, so the bound at the source of 2 October did not hold. Neither text says so, and a reader of the second alone could think it had solved the problem.
