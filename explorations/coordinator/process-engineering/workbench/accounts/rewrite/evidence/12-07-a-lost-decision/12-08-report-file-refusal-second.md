# The reports of workers, 8 December 2026: who writes the file, with which tool, who commits it

## My page, written from the days before the account was opened

**What brought it up.** At about 16:20 UTC two probes, workers started with the Agent tool, had their Write of `REPORT.md` refused: "Subagents should return findings as text, not write report files". The coordinator saved a report by hand (`47890c4b99`) and had the skill writer make a rule of it: such a worker gives its whole report in its final message, and the coordinator saves it (`06a75965cd`, 16:51). The rule rested on the two refusals of that afternoon. It contradicted the bullet above it, by which a worker commits and pushes its own report. The curator was told of it in one line among three new rules (96f13ae0-f15d, 17:11).

**The curator objects.** At 19:59 the coordinator described the launch of a Fable worker, whose report was to come in its final message (0d3899e0-9c64). The curator: it should write a report to a file, the final message is a short version "for you and me", and it should commit (5e1a945b-af39, 20:04). The coordinator changed that brief at once, with the shell as the way if the Write tool refused, and named its own rule as the one overruled (457ca95c-cc38). The curator then said that workers had always written reports, that the skill must be corrected as soon as possible, and asked for limited archaeology and the root cause (a8d64485-7028, 20:11). The coordinator gave all of it to one Opus worker. The curator stopped that: gathering evidence is for Sonnet, and Opus makes the report from it (0ad7b500-6930, 20:13; done, 4d5cce71-6386).

**What was found** (30f038ee-13d1, 20:27; `process-engineering/report-file-refusal-2026-12-08.md` and the evidence file of the same name). The curator was right that workers always wrote reports, and the refusal was still not rare: 186 of 186 since 20 September. Claude Code itself refuses it, for subagents only (Agent tool and Workflow alike), by the Write tool only, for `.md` names that start with REPORT, SUMMARY, FINDINGS or ANALYSIS. 257 writes of such files through Bash all passed, and so did those of main and headless sessions. The batch workers had written by heredoc since 31 October (`7abc5c21c8`), and none had been refused since. It had looked rare because the reports arrived all the same.

**The wrong turn.** The analyst and the coordinator read the refusal as a guard set on purpose, which a Bash write "goes around". So the coordinator landed a second rule without asking: a worker with a report runs as a headless session, and a refused one must not use Bash (`6e351247cd`, `a8bb299b2e`; 40c35383-47e8, 20:42, "Your rule is in the skills"). For the batch workers, which cannot be headless, it asked again and again for a choice and recommended that the skeptic write the file from the run's log (00eb151e-281f, 40c35383-47e8, e08d8ed9-0d3e, aa67ab63-a2dd). The curator had asked only for the file, the commit and the short message.

**The decision.** 19d7a7c6-fc6d, 20:55: "We should tell workers to write the report using bash and avoid the write tools limitations. [...] You telling workers to write through bash is the correct move." The coordinator took its rule back (5a9c7e9c-d691). The new one landed four minutes later (`98e73c075d`, `37a4cd1010`; 33fe9567-640c): Bash, a heredoc with a quoted delimiter; the refusal comes from the tool and not from the permission check, so the bans on retrying do not apply; only if Bash fails too does the report go into the final message, and the coordinator saves it.

**What followed from it.**
- The curator saw that the batch script's second copy was now needless (70dc09e6-04af). Each worker also returned both full texts, for a fallback from the log. The coordinator wanted to wait until run 1 of batch 39 had landed (54e9529d-7a4d). "Why not now? We haven't launched the batch yet" (4d119921-322e, 21:39). It was removed before the launch (`346449d185`; a8b519b8-9c62, 22:00). A branch without its report is now a fault, and the rung is run again.
- The curator asked whether the sentence called "your rule" had been put into their mouth (cea357f8-224a, 21:06). It had: the headless session and the scope were the coordinator's (0140cddb-7215).
- "Whose report the record keeps" was struck as banned register (4eda2826-d560; `35815f5752`). That led to a register section in the cold-read brief (6fda8345-f033, `c5200714fb`), which is a topic of its own.

**What came of it.** The rule holds on 31 December: `coordinator`, `delegating.md` ("The worker finishes its own work, down to the push") and `fortress-repo`, `records.md`, line 7. I found no later talk that reopens it.

**What I would tell a successor.** Before a tool's error becomes a rule, count it in the transcripts and look for how the work got past it before; the batch script had the answer for five weeks. Keep what the curator said apart from the means that you add, and ask about the means. A refusal by a tool's own limit is not a refusal of permission, and here the curator decided that Bash is right.

## The account held against the days

I checked the account against the messages, the commits, the analysis, the scout's evidence and the cold reader's report. I found no wrong fact in it. What it lacks is small, except for the first point.

**What it lacks or leaves out of date**

1. **The open point of the cold reader was settled later, and the account does not say so.** Under `open` it tells that a worker of the Agent tool is told by Claude Code, before its brief, to write no report files, and that the coordinator declined a sentence on it. Since 25 December (`91fccf8516`) `fortress-repo`, `references/records.md`, line 7, has such a sentence: Claude Code "can also tell you in words to write none. Both are limits of the tool, and the curator wants the report written." A reader who was not there would take the gap as still open and might propose the sentence again. One sentence repairs this.
2. **It does not say where the rule stands now.** `outcome` gives "the rule at the end of the day, in both project skills". The skills were written anew on 25 December. The way of writing is now in `records.md`, line 7, and the duty to write, commit and push in `delegating.md`, "The worker finishes its own work, down to the push". The rule itself is unchanged. A reader who has just been refused is best served by the place, and `docs` names only the three reports.
3. **The curator's deciding words are only retold.** "We should tell workers to write the report using bash and avoid the write tools limitations" (19d7a7c6-fc6d) is one short sentence. It is the authority for writing past the refusal, and the coordinator had just presented its own words as the curator's. Quoted, it would let a later reader see what was decided and what was added. Somebody who was there would also know the evening by it.
4. **The change of wording has no cause.** `commits` has "the Bash rule and its last wording", but not that the curator struck "whose report the record keeps" as banned register (4eda2826-d560), and that the cold-read brief got a section on register from it (6fda8345-f033, `c5200714fb`). That is another topic, so half a sentence is enough, or nothing if another account tells it.

**What it has that is not of these days' matter:** nothing that disturbs. The curator's reason that committing is menial work was given that same afternoon about another change. It belongs here, because it shows that the rule of 16:51 went against what the curator was saying in those very hours.

**What it has better than my page**

- It ties in that reason (03a47434-31ae, 0c93528b-1952). My page missed it.
- It tells of the sign that was overrun: the cold read of the first rule met the contradiction with the probes folder, and the rule was widened to forbid the file there too (`979ac74797`). It also says what a cold read cannot find, namely that the curator never asked for a rule. Both help the next coordinator more than the bare course does.
- It says that none of the 186 refused workers then wrote the file with Bash, so a worker must be told beforehand. That is the practical core. It is also more exact than what the curator was told at 20:27, that the workers "went around it without saying so" (30f038ee-13d1): the 257 Bash writes were not made after a refusal. The account uses the right version without saying that the message was wrong.
- It tells how the scout found the condition, by also counting the cases that went through. That can be used again for any refusal of a tool.
- It notes that the Fable worker was told three different things within an hour. The calls at 20:05, 20:32 and 20:55 confirm it.

**What stood between the parts and is told in none:** this is the only account that I was given for these days, so I can name nothing beyond point 4.

## Conclusion

**Would somebody who was there find the days again?** Yes. The two wrong rules, the split between Sonnet and Opus, the refusal of the headless way, "your rule", and "why not now" are all there, with their reasons and in nearly the right order. They would miss only the curator's own words.

**What would somebody with the like work do differently because of it?** They would tell each worker beforehand to write its report with a Bash heredoc. When a tool refuses something, they would count all cases in the transcripts, the passed ones too, and look for how earlier work got by, before they make a rule. They would ask before they add a means of their own to a wish of the curator's. The last two lessons lie inside the story and are not said outright, so a hurried reader may take only the first.

**Grade: 4.** It is correct and useful as it stands. Points 1 and 2 should be repaired, and point 3 is worth a line.

**What in the way it is built brought the shortfalls about.** It ends with its day: `outcome` is "at the end of the day", and `open` was left as it stood that evening, with no look at the present skills. And `course` is one unbroken paragraph that holds four turns (the first rule, the investigation, the second rule, the batch script). There the lessons sink into the telling, and a reader who looks for one turn has to read all of it. Paragraphs at these turns would be enough.
