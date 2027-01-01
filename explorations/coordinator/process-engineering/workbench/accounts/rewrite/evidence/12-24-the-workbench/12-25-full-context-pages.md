# Full context, 25 December 2026: the days first, then the account

## 1. What the day was (written before the account was opened)

**What brought it up.** For months the curator had been saying that the coordinator gets worse when its context is full, his "dumb zone" (for example `2e733651-7fdd` on 26 September, `fcf4ab7b-4784` on 23 December). On 19 December he had described the worry at length, at 501K, and had asked for a review of it (`2fc9b2cc-4752`). The coordinator had answered that it can't judge its own decline but the data can: count rebukes and faults by context size (`66d2936a-ffee`). Nobody had done it. By 24 December the worry stood as a fact in the coordinator skill, as the reason for clones: "because deep in a full one you follow instructions worse". The coordinator also said it of itself that evening: "a full context, where most of my mistakes happen" (`ded303f3-0d7f`).

Shortly after midnight the two were preparing a compaction. The coordinator reported from the probe session's talk that newer versions of Claude Code compact near 400K by themselves, while this session's older one does so at 784K. Its boot alone takes some 230K (`fae7e2f1-4c9a`, 00:10). The curator answered: check the documentation for the reason why they lowered the default, "I guess my dumb zone accusations are vindicated?" (`5b2593c6-0111`, 00:15).

**How it went on.** The coordinator read the documentation: the reason given is cost. Performance is named once, in general, and nothing says that the model gets worse above 400K. So that neither proves him right nor contradicts him. It saw that the question could now be counted, since 400 judged mistakes from 15 to 24 December lay there with their message IDs, and the workbench knows how full the context was at each message. It sent a fresh worker, not a clone, and told it to take no side, to find the place of the mistake and not of his reaction, to choose the right denominator, to separate fullness from late hours and harder subjects, and to use the older talk as a second look (`b0bcfd81-4b4f`; brief of `a0942f23e1140db15`). It held back the setting that would fix 1M in the repository until the count was in.

Meanwhile the curator drew his own conclusion, which doesn't hang on the count: he would prefer a smaller context from the boot on, by consolidating the record further in levels, "Problem for later" (`dde175db-f87b`). That went on the held list (`1cc0fdb637`).

**What the count found** (15 minutes of work, filed in `5502269118`, `process-engineering/full-context-2026-12-25/REPORT.md`; told to him in `87343478-9e5f`, 00:32). About one in three of the turns that answer him holds a mistake that somebody named, level from about 250K to the automatic compaction at 785K. The older talk (3,443 turns) makes this fairly sure: no rise of more than some 8 points in 100 between 350K and 750K fits it. The nine judged days alone would still allow a rise from 34 to 50, and today's model has too few turns. The turns after a compaction were no better than those before it. The boot turn is the worst, 44 to 49 in 100. An earlier hint, that acting without his yes piles up in a full context, did not hold in the older talk.

**What it can't say.** Mistakes that nobody named, such as shallow thinking, aren't in it. Nothing can be said about less than 250K, so it is no argument against a smaller boot. One sign points his way: since 15 December his faults outweigh his yeses more as the context fills. The older talk doesn't show it. A proper test, the same questions to copies of one session at three sizes, is sketched in the report and not planned.

**What came of it.** The coordinator saw no reason in quality to compact near 400K. The curator never answered this result; it stood again in the morning brief (`7a944587-ccee`). When the skills were rewritten that night, the clone rule lost its reason "you follow instructions worse" and now gives the room in the context and what a compaction loses (`f74e6609-ef74`, 02:24; `references/sources.md`). The rule itself stayed. In the afternoon the trace of the boot's history used the count: "a full context costs us room more than it costs quality" (`4b6ff496-db11`). It added that the 400K limit didn't act on this session, which had stood at 659K on the newer version, for a reason not known. I found no entry for the 1M in `.claude/settings.json`. The curator went on using the phrase (31 December, at 564K, `1ffdcf07-a977`), so the count did not settle it for him.

## 2. The account held against the day

I checked the account's numbers against the report and its statements against the messages. I found no false number. What falls short is mostly what it leaves out, the weightiest first.

**What it lacks**

1. **What the count changed.** The account ends at "it saw no reason in this to compact near 400K". But the worry had stood in the coordinator skill as a fact, as the reason for clones: "because deep in a full one you follow instructions worse". Two hours after the count, the rewritten skill gave another reason, the room in the context and what a compaction loses, and the coordinator told the curator so (`f74e6609-ef74`; `.claude/skills/coordinator/references/sources.md`, line 14). That is the one lasting effect of the day. Somebody who was not there doesn't learn from the account that the rule on clones stands without this reason, and could put the old reason back. The account's own `kind` line says "claim without a look", and nothing in its text shows which claim that was.
2. **That the coordinator had believed it too.** An hour before the question it wrote, as a plain fact, "a full context, where most of my mistakes happen" (`ded303f3-0d7f`). In the account only the curator holds the belief. So the lesson that reaches furthest is missing: both had acted on an unmeasured cause for months, and the count took 15 minutes once the judged cases and the workbench were there.
3. **Where the idea of counting came from.** The curator had asked for such a review on 19 December, at 501K (`2fc9b2cc-4752`), and the coordinator had proposed this very count then (`66d2936a-ffee`). The account lets it arise from the version of Claude Code alone. Somebody who was there would miss this.
4. **The curator's own conclusion.** While the count ran they said that they would prefer a smaller context from the boot on, by consolidating the record in levels, for later (`dde175db-f87b`, held list `1cc0fdb637`). The account says rightly that the count can't speak about less than 250K, but not that this was the very thing the curator wanted. A reader could take the count as an argument against a smaller boot.
5. **How it was left with the curator.** They never answered the result, and on 31 December they again compacted for the "dumb zone", at 564K (`1ffdcf07-a977`). The next coordinator should know that the matter is not settled between them.
6. **The setting.** The coordinator had offered to fix 1M in the repository's settings and held it back until the count was in (`b0bcfd81-4b4f`). I found no such entry in `.claude/settings.json`, and no later word on it. That same afternoon the session stood at 659K on the newer version and nothing had been cut, for a reason not known (`4b6ff496-db11`). The account leaves "compacts near 400K tokens by itself" standing as a plain fact, so its reader would expect a cut that did not come.

**What is weaker than it should be**

- **The sign that points the curator's way** is given as "94 of 100 over 700K" without its size: it is 15 of 16 turns. The caution about chance follows, but a reader weighs 94 of 100 otherwise when they know that.
- **The proper test** is named and not helped along. The report says what it would take (about 95 questions for each size to show a rise of 20 points, about 370 for a rise of 10), and that the same scripts could tell a rise of 10 points for today's model after about 40 more such days of marked talk, at no extra cost. The second is what somebody months later can use, and the account doesn't say it.
- **"Took that as a sign that they had been right"** is a little firmer than the curator was. They wrote "I guess my dumb zone accusations are vindicated?", with a question mark.

**What is not of this matter:** nothing. The account keeps to its question.

**What it has better than my page**

- The method, in steps that can be used again for another count: what a turn is, why only turns that answer the curator count, that the mistake is placed where it was made, and what is held fixed. My page only names these.
- The finding that rules in hand and not used became no more frequent in a fuller context. It bears most directly on the coordinator's work, and my page lacks it.
- The possible hiding of a rise, if the curator reads less closely late in a context.

## 3. Verdict

**Would somebody who was there find the day again?** The question, the count and its result, yes. The day, only in part: the worry of 19 December, the sentence in the skill that fell, the wish for a smaller boot and the curator's silence on the result are missing.

**What would somebody with the like work do differently because of it?** They would not compact or clear in the hope of fewer mistakes, and they would not repeat the count for the range from 250K to 785K. Whoever counts something else from the talk gets a sound method. They would not learn that a full context still costs room, which is the reason that remained for clones, nor that the curator's wish for a smaller boot is untouched by the count.

**Grade: 3.** It is correct and clear, and it reports the study well. It needs its consequence and its ending.

**What in its build brought that about:** it is a summary of the report and not of the episode. Its `from` lines rest on four messages between 00:10 and 00:32, and its phase is only 104. So it begins with the message that set off the count and ends with the message that told the result. What lay before (19 December, the sentence in the skill) and what followed (02:24, 16:17, 31 December) fell outside. The fields `matter`, `method`, `worked` and `open` also have no place that asks what was changed because of the finding. The long `method` and the statistics in `worked` take the room in which that could stand.
