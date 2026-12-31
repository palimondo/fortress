<!-- Whether a pass over the points of one matter can tie together what the compactions have split: what it reads and writes, how it came out on the clones and on the numerals against a key that was not made from the marks, how it did on nineteen cases that it had never seen, which reader and which form is best for its price, what a run over all matters would cost, find and miss, the run over the first 80 matters on 25 December (ties by kind, how many are right, the price, five finds, how a study asks for both sides of a tie, what a wrong tie would do to it), and the two matters as they come out. The trial was made on the night of 24 December 2026. For whoever builds a study on the ties, or decides about the other 181 matters. The program is .claude/skills/coordinator/scripts/annotate/across.py. -->

# One matter over many weeks

## In short

- **It works, and it is cheap.** A reader gets one sentence for each point of a matter, in the order in which they were said, and says which later point says an earlier one again, takes its place, shows that it was not kept, or finishes it. The clones, 573 points, cost 34 cents and less than two minutes.
- **The three questions have answers now** that no script could give before. What stands on a matter, and in place of what. How often the curator had to say a thing again, with what had been agreed before each time. What was agreed and not kept. The clones are at the end of this page, from the first word to today.
- **Against the key:** over the whole talk it finds 28 of the 34 times that the curator said a thing on the clones again, 8 of 10 breaks of what was agreed, 5 of them at the very place that the key names, 2 of 3 replacements and 4 of 5 of what holds today. On the numerals it finds the 3 breaks, 2 of them at that place, 2 of 3 replacements, 2 of 4 of what holds, and only 5 of 12 repetitions; there the key asks for more than the words say.
- **On nineteen cases that it had never seen,** each something agreed in one part and broken in a later one, it ties 12 to the agreement, and three more to another message of the same case. It misses four, each since the two sides stand in different matters. A second step, which holds such complaints against all rules of the curator's, finds one of these exactly and for two an older rule.
- **Right or wrong:** of 856 ties, a judge calls 66 of 100 right, 29 half right and 5 wrong. The half ones are mostly wishes that are alike and not the same.
- **One answer is weak:** what was agreed and never came to be. Of 14 such lines that I looked up in git and the record, 6 had come after all, 1 had been replaced, 4 had not come, and for 3 I couldn't tell. So that list says "nobody said that it came", and somebody has to look. It is worth it: one of the four is a question of the curator's from 28 October, which a report lists as not answered.
- **The best reader is the large one at low effort,** and it gets the sentences alone. It costs no more than the middle one, is more than twice as fast, and is wrong half as often.
- **The first 80 of 261 matters were read on 25 December.** They hold 91 of 100 of the curator's complaints and rules and of the coordinator's admissions. It gave 6,906 ties, each of them judged, for 36 dollars at list price. "The run of 25 December" has the numbers, five finds, and how a study asks for both sides of a tie.
- **The other 181 matters** can be read when somebody asks about one: that takes a minute or two and some 30 cents.

## What it reads and what it writes

**First, which topics are one matter.** There are 1,494 narrow topics, and a matter such as the clones lies in several. One session of the large reader puts them together, once: 261 matters, for 1.06 dollars. A topic may stand in more than one. The three widest topics of the clones held 46 of 100 of its points, and with this step 62 of the key's 69 messages stand in one matter. Most of the other seven are about the check for forgotten promises, which is a matter of its own.

**Then a script gathers the points of a matter:**
- those of its topics
- those whose topic is another one but which hold enough of the words that are the matter's own. The script finds these words by itself: for the clones "copies", "forking", "delegate"
- a bare "yes", or an admission, that a tie joins to a point which is in

It leaves out the coordinator's plain statements and the small steps that it told between two calls.

**The reader sees** the list, with a number, who speaks, the act and one sentence for each point, and a line wherever a new part begins. It never sees the talk. It answers with lines such as `[214, "restates", [131]]`. A script checks each number, throws out a tie within one part, since those are known, and turns the numbers into IDs. Nobody retells anything: what comes out are the points themselves.

**It writes what the marks have already,** in a lens of its own, `across`, a line for each message:

    {"id":"30c77626-cc1b","points":[{"n":1,"to":[{"id":"2cc66c7a-b33d.4","judged":"right"}]}]}

- `restates` and `replaces` mean what they mean in SCHEME.md. Only the test for `restates` is wider: a reminder, a question whether it is being done and a reproach say a wish again too.
- `to` holds the two others. A complaint or an admission leads to what had been settled and was not kept. Any other point leads to the wish or the promise that it finishes. The act of the point tells which. In 34 ties of the run the act doesn't tell, and these are left out.
- `judged` is what the judge called the tie: right, half or wrong. The wrong ones stay in the lens, so that a script can count them. `marks.py --became` leaves them out.
- `by` with the value `rules` stands on a tie that no matter showed, but only the second step, `--rules`. These are the weaker ones.
- The lens stands apart from the marks on purpose. For `marks.py --owed`, a complaint that leads to a promise refuses it, and finished work that leads to a wish means "said to be done". The first would be wrong here, and the second isn't sure enough.
- `across/matters.json` names each matter with its topics, the points that hold now, those that never came by the talk ("unchecked"), and the last point that was read.

**The commands** stand at the head of `across.py`. `--show READING MATTER` prints what holds, what was said again, what was not kept and what was replaced, and `--show READING MATTER steps` the way of a matter in order of time. `marks.py --became ID` asks from the other side: what became of this one thing, before and after, with dates and IDs. `test_across.py` tests the program on an invented talk, without a model.

## The key, and how good it is

`across-keys.json` was written and committed before the first pass ran, and without a look at the marks. It names messages, not points.

- **The clones:** two collections of the curator's words by scouts (22 and 24 December), the report on how the practice was followed, the known answer of the study of agreements, and five commits. 75 messages.
- **The numerals:** the history in `explorations/reviews/numerals-beside-typed-values-2026-12-22.md`, whose table gives each step with its minute, the post-mortem of 9 November, and the histories of P-46, P-165, P-173 and P-174. 48 messages.

I chose the numerals since they are dense in decisions, and since three reports had traced them through the transcripts by hand.

**Its faults.** Which messages belong to it, others had found, by searching for words. Which of them says which one again or breaks it, I judged myself, from the words, and I also wrote the pass. It names only some of the places where a thing had been agreed, so a tie to another promise of the same content counts as missed. In the tables the number in brackets counts those too. For the numerals it is too strict: some of its repetitions are a yes that repeats nothing in its words, as "There is no alternative here", or a complaint that a settled question is put again. That last one, of 23 December, no reading found.

**So I took a second key that I had no hand in:** the nineteen cases of the known answer of the study of agreements that begin in one part and break in another (`across-cases.json`). The text of the pass was frozen by a commit before it met them.

## The ways that I compared

All on the same points, from 22 October to 24 December: the clones with 405 points, and three matters on the numerals with 1,408. "Said again", "replaced", "not kept" and "holds" are the key's messages that a reading found. Small, middle and large are the readers by size, as everywhere in this folder.

| Reader, effort | It sees | Clones: said again of 29, replaced of 3, not kept of 10, holds of 5 | Numerals: of 11, 3, 3, 4 | Judge, of 100 ties: right, half, wrong | Dollars for 1,000 points | Seconds for a matter |
|---|---|---|---|---|---|---|
| **large, low** | **sentences** | **26, 2, 3 (5), 5** | **4, 1 (3), 1, 3** | **70, 28, 2** | **0.35** | 25 to 58 |
| the same, a second time | sentences | 23, 1 (2), 5 (7), 4 | 5, 1 (3), 2, 2 | 69, 27, 4 | 0.36 | 31 to 74 |
| large, low | sentences, also of the coordinator's plain statements: 36 of 100 more points | 24, 1 (2), 5 (8), 5 | 4, 1 (3), 2, 4 | 71, 24, 5 | 0.37 | 45 to 81 |
| large, low | the words | 24, 1 (2), 5 (7), 4 | 5, 1 (3), 1, 4 | 69, 28, 3 | 0.42 | 35 to 88 |
| large, medium | sentences | 26, 1 (2), 4 (7), 5 | 5, 1 (3), 1, 3 | 70, 26, 4 | 0.41 | 34 to 85 |
| middle, medium | sentences | 25, 1 (2), 3 (6), 5 | 5, 0 (3), 1, 2 | 62, 31, 7 | 0.39 | 68 to 141 |
| middle, low | sentences | 21, 1 (2), 4, 4 | 5, 1 (3), 2, 3 | 61, 32, 7 | 0.37 | 69 to 142 |
| middle, medium | the words | 24, 1 (2), 5, 4 | lost by a fault of the program | clones: 69, 27, 4 | 0.50 | 83 to 176 |
| middle, medium | words and sentences | 17, 1 (2), 3 (5), 4 | not read | clones: 65, 30, 5 | 0.68 | 143 |
| middle, medium | sentences, in pieces of 150 points with all before them | 22, 1 (2), 3 (5), 4 | not read | clones: 64, 32, 5 | 0.91 | 118, in three |
| small, medium | sentences | 21, 0, 0 (3), 2 | not read | clones: 64, 30, 6 | 0.13 | 408 |

- **What it sees makes no difference that I can measure.** Two readings of the same reader differ as much as two forms do. So the sentences are enough, and they are the shortest.
- **The size does.** The middle reader thinks three times as much for the same result, so the large one costs the same and is quicker. Over the sixteen matters of the next section 5 of 100 of its ties are wrong, and 9 of the middle one's.
- **The small reader** finds the reminders, and hardly anything of what took the place of what. That is what the step `again` had shown as well.
- **Two readings of the same reader agree on 70 of 100 ties,** and on 82 of 100 that this message says something again, or shows something as not kept. A second reading adds a fifth, for twice the price. I'd leave it.
- **A whole other way fell away before any reader was asked:** a script picks the earlier points that are nearest by their words, and a reader judges the pairs. For ties that the judge had called right, the earlier point, or one that says the same, was among the first ten for 60 of 100 repetitions, and for 30 of 100 of what was replaced or not kept. The clones show why. "The forking coordinator idea", "a copy of yourself" and "Look it up in your clone" share no word.

**After these readings I changed the question in two places,** from what I had seen in the clones and the numerals: that a yes to a new wording replaces the old one, and that a settled thing which is treated as open was not kept. With that text I read the cases.

## The nineteen cases

From the known answer of the study of agreements, 15 to 24 December. For each I read the matter that holds most of both its sides, sixteen matters in all, for 2.30 dollars.

| What it found | Cases |
|---|---|
| The message that shows the break leads to the agreement, as not kept | 7: the lenses on the marks, a go for all runs, requirements first, the small integer types now, suites only at the end, the card of a run, the check of promises |
| It leads to the agreement, as the same thing said again | 5: parallel workflows, the full batch, the probe before the plan, four workers, the instructions out of the script |
| It leads to another message of the same case | 3: no test first for clean-ups, one equal sign, a direction and no law |
| Nothing | 4: the caches by the team's design, weights and no pinning, only a serious issue stops a batch, only obvious repairs |

- **The four misses have one cause.** Their two sides stand in different matters, so no reader ever saw them together. A decision such as "structures are built to the team's whole design" is broken in a matter about caches, and nothing in its words says so.
- **"Said again" in place of "not kept"** costs little. `--show` puts what had been agreed beside each repetition, by script.
- **The large reader at medium effort and the middle one** found the same cases, but for one or two, and no others.

**So there is one step more, `--rules`.** Every complaint of the curator's and every admission of the coordinator's that no matter has tied to anything is held against all rules that the curator had given by then, whatever they were about. I tried it once, on 150 of them, 99 of these from the nineteen cases, for 25 cents.
- It finds the third miss exactly: "Between runs, only a serious problem should be brought to the curator and stop the run" (`73c28f12-3678.11`).
- For two others it finds an older rule of the same content that the key hadn't known. For the deleted files, "every needed idea taken from the prelude before it is deleted" (`8ba64aaa-17f2.14`, 11 December). For the caches, "the work to follow the original designers' intent as much as possible" (`3ff1fa3c-81c6.4`, 23 October).
- The judge calls 59 of 100 of its ties right, 35 half right and 6 wrong. The half ones lead to a rule so wide that much breaks it, such as "check against the record".
- **This proves less than the table above.** I wrote the question after I had seen the four misses, and its example speaks of a cache.

## What a run over all matters would take

The grouping into matters is done and can be used (`across-matters.json`): 1,494 narrow topics in 261 matters. `across.json` beside it has the settings. The plan below comes from the program (`--plan`). It puts first what adds the most complaints, rules and admissions for its length.

| Matters read | Points in them | Dollars | Of 100 complaints, rules and admissions, they hold |
|---|---|---|---|
| the first 40 | 32,000 | 11.30 | 72 |
| the first 60 | 47,000 | 16.90 | 84 |
| **the first 80** | **60,000** | **21.60** | **91** |
| the first 100 | 72,000 | 25.80 | 95 |
| all 261 | 159,000 | 57.40 | 100 |
| `--rules`, after them | some 4,600 complaints and admissions against 1,776 rules, in 31 questions | about 9, reckoned from the one question of 150 that was asked | |

- **The price is measured:** 34 to 41 cents for 1,000 points, over the large reader's readings of matters of 179 to 1,596 points. The talk has 59,500 points. 44,000 of them can carry a tie, and each stands in 3.6 matters on average.
- **The time:** a matter takes 30 to 105 seconds. With 14 sessions at once all 261 take about 25 minutes, the first 80 about 8.
- **Long matters are less sure.** Six have more than 1,400 points, the go for a launch 2,346. I have measured none above 1,600, and the numerals in one list of 1,596 points got no more ties than in three lists of 1,400 together. The setting `own` cuts a matter into pieces that each have all before them, for more than twice the price.
- **What was spent on this trial:** 21.80 dollars at list price, 2.70 of them for the judge.

## What it would find, and what not

**It would find,** for each matter: what holds, and in place of what; each wish that came back, with all its dates and what had been promised in between; each promise that was shown as broken. It knows more than the key did. On 22 November the curator found a call of a getter in the numerals, although that had been settled on 9 November; the pass ties the two, and the key had left them out.

**It would miss:**
- **what is broken in another matter than the one in which it was agreed,** where no rule of the curator's says it: without `--rules` that was 4 of the 19 cases, with it 1
- **what stands in no point,** or only in one of the coordinator's plain statements
- **a wish that a short reply settles,** if its own part had no tie for it: "There is no alternative here."
- **whether something came.** The talk seldom says it, and a landing is told under another matter. Below, in the two lists of what never came, stands beside each line what I found. An agent with git at hand has to go through such a list.

**It would have false ones:** 5 of 100 ties by the judge. I read 32 of its verdicts beside the words and would call some of the wrong ones right, since a bare "Yes" told the judge too little. More than a quarter are matters of view.

## The run of 25 December

A reviewer had advised the first 80 matters, then `--rules`, then the judge over every tie, and the coordinator took that. It ran from 01:20 to 01:46 UTC, eight sessions at once, over what was said before 25 December, 00:00 UTC. No answer was lost.

| Step | Sessions | Dollars | Tokens read, written |
|---|---|---|---|
| 80 matters, 60,109 points | 80 | 19.20 | 2.47M, 0.47M |
| `--rules`: 4,851 complaints and admissions against 1,776 rules | 33 | 8.03 | 1.54M, 0.09M |
| the judge over all ties | 175 | 8.64 | 1.65M, 0.10M |
| **together** | **288** | **35.87** | **5.67M, 0.66M** |

**The ties, by kind.** A tie that two matters show counts once.

| Kind | Ties | Right | Half | Wrong | Of 100: right, half, wrong |
|---|---|---|---|---|---|
| said again | 2,778 | 1,705 | 964 | 109 | 61, 35, 4 |
| took its place | 516 | 286 | 177 | 53 | 55, 34, 10 |
| not kept | 560 | 342 | 169 | 49 | 61, 30, 9 |
| finished | 644 | 450 | 169 | 25 | 70, 26, 4 |
| **from the matters** | **4,498** | **2,783** | **1,479** | **236** | **62, 33, 5** |
| not kept, from `--rules` | 2,408 | 1,212 | 971 | 225 | 50, 40, 9 |

- **It came out a little weaker than the trial,** which had 66, 29 and 5, and 59, 35 and 6 for `--rules`. The reviewer had expected that for `--rules`, since its text was written after the trial's misses.
- **The longest matters are not worse.** The two with 2,344 and 1,494 points were judged first: 71, 27, 2.
- **Older talk is not worse from the matters,** 66 of 100 right in August and 61 in September. From `--rules` it is 60 in August, 51 in September and 45 in October.
- **The judge is the large reader too,** not a person. It saw the words of both sides, and the reader only the sentences.

**Five finds.** I read the messages that are named here in their own words. The numbers go by the ties that were judged right.

1. **Costs in tokens, not dollars.** "Talk to me in tokens. I don't know what those dollar numbers are", the curator said on 27 September, 07:26 UTC (`563adba0-81bc.1`). A minute later the coordinator promised it (`2cc66c7a-b33d.4`), and its skill says it to this day. On 24 December, 23:50, the curator had to ask: "What's up with the dollar prices?" (`30c77626-cc1b.1`). 88 days lie between.
2. **Its own words as the curator's.** On 13 October, 16:03 UTC, the curator wanted the coordinator's proposals marked as its own (`876b8ad5-b13b.2`). 38 later messages show that this wasn't kept, the first eight hours after it (`767eb128-17f9.2`), the last on 24 December, 19:22 (`7ebf2b99-b245.4`). By these ties no other rule was broken as often. I read all 38: some are about the same case, and five or six are a stretch, so there are some 25 occasions.
3. **A rule of the curator's was turned round without them, and came back twice.** "Each worker should execute the step and verify results and commit" (23 August, 05:57, `77cec7f0-5fc4.3`). On 17 September, 02:10, the coordinator decided "One Opus worker per rung, without commit rights" (`20343664-6358.3`). On 26 September, 01:52, the curator asked for it anew as a standing protocol (`8b21b13a-f0e7.1`), with a yes from the coordinator. On 24 November, 15:10, it admits that it had written "commit nothing" into that day's briefs, "my own addition" (`2e92c03e-d5c7.2`).
4. **A rule that names its own cause of failure, and fails.** "So the rule has to be mechanical, read the clock before writing any time, because the feel will always be there" (12 October, 17:06, `d67a7bb2-abb4.2`). At least ten later points show a time written from feel again, the last on 14 December, 19:45 (`75853145-9c69.7`). It had been in the protocol since 23 September (`015c5d7c-63ad.1`).
5. **Delegating is no wish of December.** "use delegation to workers for keep your session context for high level coordination work" is from 22 August, 00:17 (`78a34778-6120.8`), four days after the talk began. The ties lead from there through some 42 messages of the curator's to 22 December, 10:41: "Were **you** doing this and not delegating it to them?!?" (`6909f524-dea4.1`). So long a chain may hold a neighbouring wish or two.

**Where it lies.** The lens `across` stands in the workbench on trial, on this machine only. Whether it becomes permanent, the curator decides. The answers, `ties-across.json`, `verdicts.json` and the logs are in `/home/user/fortress-across-run/`. In the ties file the matters stand by name, and what `--rules` found under `rules`.

**Both sides of a tie:** `marks.py --became ID` prints all that is tied to a point, before and after it, with the date, the ID and the words of each. Ties that were judged wrong are left out, and "(not sure)" stands at the half ones and at what hangs on them. In a script:

    M = Marks('annotations'); ties, matters = M.across
    for word, point, sure in became(M, M.points['2cc66c7a-b33d.4'], ties): ...

**The commands of the run,** with A for `.claude/skills/coordinator/scripts/annotate` and R for this folder. `across.json` has its settings: the folder, eight sessions at once, a limit of 50 dollars over all steps, the judge's too.

    python3 $A/across.py $R/across.json --with small=haiku middle=sonnet large=opus
    cp $R/across-matters.json /home/user/fortress-across-run/matters.json          the grouping that was paid for
    python3 $A/across.py $R/across.json --plan                      no session: the matters in order, with the price up to each
    python3 $A/across.py $R/across.json --read across 1             then --show: one matter to look at
    python3 $A/across.py $R/across.json --read across 80
    flock /home/user/fortress-transcripts-blinded/.backup.lock python3 $A/across.py $R/across.json --store across /home/user/fortress-transcripts-blinded/workbench
    python3 $A/across.py $R/across.json --rules across
    python3 $R/across_judge.py $R/across.json across --matters 'NAME' 'NAME'          the longest ones first
    python3 $R/across_judge.py $R/across.json across
    and --store once more, with the verdicts

- **To read more matters:** `--read across 'NAME'`, the judge, `--store`. What was read or judged is not asked again. The limit of 50 dollars leaves 14, so for more than some forty matters raise it first. `--rules` was asked once and isn't run again: its ties stay, and more matters only add to them.
- **After a stop** the same command goes on: every answer is kept.
- **The settings read the talk up to 25 December, 00:00 UTC,** so that new talk doesn't change a question. For newer talk, change `to`.
- **`--store` writes the lens whole each time.**

**What a wrong tie would do to a study that builds on it.** The shares are in the table above.

| Tie | What a study would then say |
|---|---|
| said again | The curator had to say this once more than they did. It spreads: one wrong tie joins two wishes, and both counts become the sum. The half ones are the larger part, a wish that is alike and not the same |
| took its place | A rule that still holds is gone. This does the most harm, since somebody would leave it out of a brief |
| not kept | The coordinator broke a promise that it kept, or another one than the study says. From `--rules` it is mostly a rule so wide that much breaks it |
| finished | A wish is done that is still open, and nobody looks at it again. So these ties don't enter `--owed` |

And ties are missing: of 19 known breaks the matters showed 15. So from these ties nobody can tell that a thing was said only once, or always kept.

**What follows for the scripts of the studies:**
- A tie is a case to look at, never a number by itself. A script gives both IDs and the words of both sides, as `marks.py --became` does, and the study's reader judges.
- A count is given as "at least" and with its share of doubtful ones. "25 times" for the clones holds a few that say something near it.
- Nothing is left out of a brief because a tie says that it was replaced, before somebody has read the later point.
- The lens stays apart from the marks. A script that takes its `to` for a `to` of the marks closes or refuses things wrongly.
- What stands under "holds" is a reader's choice of at most fifteen points, on the day of the reading. It is no list of rules in force.

**The list "agreed and never came" may not be shown to anybody unchecked.** Six of 14 lines were wrong when I looked them up, since a landing is told elsewhere or not at all. So `--show` leaves it out. `--show READING MATTER unchecked` prints it, with that warning on top. An agent goes through it with git and the record, and only what it found goes on, as in the two lists below.

## What is open

- **The names of the matters** come from one session. Another one would cut them otherwise. I haven't tried how much.
- **`again` and this pass overlap.** Within a part `again` stays, since this pass leaves such ties out.
- **New talk.** `--matters` puts new topics to the matters that are there, and `"goes on": true` asks about the new points alone. That costs nearly as much as reading the matter whole, 17 cents where the whole costs 21, since the reader has to look back over all of it. So it pays once a week, or when somebody asks, and not after each compaction.
- **34 ties fall away** when they are stored, since the act of their point doesn't tell whether something was finished or not kept. They stand in the ties file.
- **How sure the judge is,** nobody has measured. A second go over some hundred ties would tell.
- **Of the queries of `marks.py` only `--became` reads the new lens.** `--owed` could show "said again on …" and "not kept" from it. `--context` could leave out what was replaced, also over the parts.
- **A point can stand under "what holds" though a tie says that something took its place,** as `fd5cf032-6fd4.12` below. The two come from the same answer, and nobody has them agree.
- **The grouping of the older topics put the talk about long texts to the clones.** It makes a group of its own there, so it costs a little and disturbs nothing.

# The two matters, as they come out

These are the program's lines from the reading of 25 December, 00:50 UTC, over all that is marked: 18 August to the night of 24 December. The sentences are the readers' own on each point, not the curator's words; the ID leads to the words (`workbench.py ID`). Times are UTC. "Again, 5 of 25" is the fifth of 25 times. The two lists of what never came by the talk are looked up: the bold sentences are mine, from git and the record.

## The clones

**From the first word to today, in three sentences.** From 22 August on the curator asked 25 times that the coordinator hand its digging to workers, and six times it was promised. On 19 December they had the idea of the clone: the coordinator splits itself, and only the answer comes back. They have had to say that 17 times more in six days, eight of these after the promise to do it "without being told", which was shown as broken eight times in the two days after it.

573 points of 84 parts, from 19 Aug 01:55 `508b0faa-e070.9` to 25 Dec 00:21 `351de2c7-b911.1`.

#### What holds

- 23 Sep 05:27 `66027b51-3f96.2`, coordinator: Fable is kept for coordination and judgement; workers run on Opus; Fable workers need consent.
- 23 Sep 06:11 `ca7a0e8b-61d1.2`, coordinator: The turn-by-turn feedback rule is now in the protocol.
- 23 Sep 06:13 `61e14581-a6d4.10`, curator: The curator wants the restate-and-hold process formalized in the protocol.
- 10 Oct 06:15 `25560889-e7d0.7`, coordinator: Judges' briefs on a type rule must now name the late sources.
- 28 Oct 06:41 `fd5cf032-6fd4.12`, curator: The curator wants heavy delegation: Opus for reasoning, Sonnet for digging up exact words.
- 2 Nov 07:33 `e7ee53b2-bf22.2`, curator: The coordinator must always load delegating after a light boot.
- 3 Nov 06:10 `e87fc993-df15.12`, curator: After landing, the coordinator only needs to read what changed; full positions are for planning.
- 1 Dec 23:44 `13b59ebc-c98a.1`, curator: The curator wants the coordinator to save its context and delegate planning, reviewing, implementing and verifying.
- 24 Dec 10:41 `75178ae3-8d5a.2`, coordinator: From now on copies get only the short prompt to finish the ask and report.
- 24 Dec 11:59 `585e9a71-72f4.2`, curator: The curator wants reading the record kept exempt, since decisions need that context.
- 24 Dec 12:13 `8c4e3ebb-9420.1`, curator: The curator agrees this is the idea and accepts the new skill and hook wording.
  - in place of 22 Dec 12:29 `4ff831ca-4d92.1`, curator: The curator approves draft 200 on when the coordinator sends a copy of itself.
  - in place of 24 Dec 07:31 `f8d98fcd-5a9b.4`, coordinator: New rule: one quick look per question, then a copy does the rest.
  - in place of 24 Dec 12:02 `1e1a2174-a3c7.1`, coordinator: The size-based hook, with the record exempt, is tested and switched on.
- 24 Dec 12:26 `51e02497-f5e1.1`, coordinator: The hook keyword is renamed to no-clone, tested and live.
- 24 Dec 12:28 `98d371c7-66d2.1`, coordinator: The word clone replaces copy, and the clone's prompt now starts with it.
  - in place of 24 Dec 10:41 `776a5446-c482.3`, curator: Wants the copy's prompt reduced to: you are a copy, finish, inform.
- 24 Dec 16:13 `f3f21ca4-2866.6`, coordinator: Everything about the batch goes to clones, except the launch itself.
- 24 Dec 16:13 `f3f21ca4-2866.7`, coordinator: For questions needing reading, the coordinator answers first and a clone brings the rest.

#### What was agreed or promised, and no later point says that it came

- 20 Sep 08:01 `35825f76-3f7f.6`, coordinator: Understood: a later session extracts coordinator and architect skills. **It came: the coordinator skill.**
- 28 Oct 10:42 `24198fb3-7849.1`, coordinator: The delegation decline is parked on the held list until after the recovery. **It did not come. The report of that post-mortem lists the question as "not answered".**
- 24 Dec 06:35 `9cf10151-bea4.4`, coordinator: The copy will add a launch check that fails a batch without its own description. **It came: `429081cb4e`.**
- 24 Dec 06:35 `9cf10151-bea4.3`, coordinator: The copy will write the batch naming practice into the coordinator skill. **It came: `b081383a09`.**
- 23 Dec 09:16 `c695d03c-93d6.13`, coordinator: The copy review practice goes into the tooling talk, beside the quote hook. **It did not come: no skill has it.**
- 8 Nov 23:26 `990d805b-194a.3`, coordinator: The repair will stop forking at an efficient chunk, its size measured when microGPT is timed. **It came in another form: the grain knob of climb batch 41 (F-506, P-186).**
- 10 Dec 17:19 `f94193df-d606.3`, coordinator: The coordinator will copy rung M's declarations into the 7 ladder programs after the record update. **Another plan took its place on the same day (`f945e57c-4f70.2`).**

#### 48 steps: The curator faults the coordinator for compacting often, apparently from failing to delegate

- 22 Aug 00:17 `78a34778-6120.7`, curator: The curator faults the coordinator for compacting often, apparently from failing to delegate. *(first said, and 24 times after it)*
- 22 Aug 00:26 `ed0ffa89-bb6d.15`, coordinator: The coordinator will delegate bulk reads, sweeps and verification to workers. *(first said, and 5 times after it)*
- 24 Aug 20:55 `4d532739-1e97.1`, coordinator: The coordinator agrees to delegate and to conserve tokens. *(again, 2 of 6; shown as not kept 3 times, from 28 Aug 16:59 to 19 Sep 07:17)*
- 27 Aug 05:21 `99dae8eb-b8c3.5`, curator: The curator wants Fable tokens kept for high-level coordination and taste-requiring judgement calls. *(again, 2 of 25)*
- 28 Aug 16:59 `aa74c968-5ea2.5`, coordinator: The coordinator admits credits went on coordination overhead, including a wasteful publish cycle. *(not kept: 24 Aug 20:55 `4d532739-1e97.1`)*
- 19 Sep 06:56 `39adc1a3-5802.2`, curator: The curator wants repository exploration given to workers to save the coordinator's Fable tokens. *(again, 3 of 25; not kept: 24 Aug 20:55 `4d532739-1e97.1`)*
- 19 Sep 07:17 `b1c7e6a8-134d.3`, coordinator: The coordinator admits the STM and numeric-tower tracing should have gone to a worker. *(not kept: 24 Aug 20:55 `4d532739-1e97.1`)*
- 19 Sep 07:17 `bc371fb7-b0d2.3`, coordinator: Repository exploration will go to workers; the coordinator's own calls stay at coordination level. *(again, 3 of 6; shown as not kept on 28 Oct 10:39)*
- 20 Sep 05:57 `701065ba-0458.9`, curator: The curator wants the coordinator to delegate to workers as much as possible to protect its context. *(again, 4 of 25)*
- 20 Oct 06:02 `21608b78-2a34.1`, curator: The curator asks whether the coordinator delegates enough work to workers. *(again, 5 of 25)*
- 27 Oct 07:13 `7d577551-3c32.1`, curator: The curator wants the coordinator to delegate to workers and keep its context for high-level work. *(again, 6 of 25)*
- 28 Oct 06:41 `fd5cf032-6fd4.11`, curator: The curator wants the coordinator to guard its context window strictly. *(again, 7 of 25)*
- 28 Oct 06:41 `fd5cf032-6fd4.12`, curator: The curator wants heavy delegation: Opus for reasoning, Sonnet for digging up exact words. *(held until 10 Nov 05:41; **holds**)*
- 28 Oct 06:42 `2fb1beef-6319.6`, coordinator: The coordinator will delegate digging and record writing to workers and keep its context for decisions. *(again, 4 of 6; shown as not kept 2 times, from 3 Nov 18:03 to 3 Nov 18:06)*
- 28 Oct 07:26 `c029e74d-1739.19`, curator: The coordinator must keep its head clear, brief workers clearly and get back well-shaped answers. *(again, 8 of 25)*
- 28 Oct 07:37 `9a2ff971-c2a5.14`, curator: Opus workers at extra high effort must digest large reports into summaries and relevant quotes. *(again, 9 of 25)*
- 28 Oct 10:39 `92a2c7fd-f6af.9`, curator: The coordinator should delegate and take briefings instead of filling its context with minutiae. *(again, 10 of 25)*
- 28 Oct 10:39 `92a2c7fd-f6af.10`, curator: The curator finds the coordinator delegates less than before and does too much work itself. *(not kept: 19 Sep 07:17 `bc371fb7-b0d2.3`)*
- 29 Oct 21:05 `822f1227-f09b.13`, curator: The curator asks whether the coordinator knows how to protect its context by delegating. *(again, 11 of 25)*
- 3 Nov 18:03 `bd86cd2c-5df4.2`, curator: The curator asks why the coordinator is not delegating summaries to workers more aggressively. *(again, 12 of 25; not kept: 28 Oct 06:42 `2fb1beef-6319.6`)*
- 3 Nov 18:06 `2f7fb63e-cf0e.2`, coordinator: The coordinator admits reading the docket and admission note itself was the wrong trade. *(not kept: 28 Oct 06:42 `2fb1beef-6319.6`)*
- 3 Nov 18:06 `2f7fb63e-cf0e.3`, coordinator: The coordinator will read only boot items and worker reports, delegating other questions. *(again, 5 of 6; shown as not kept on 24 Nov 09:21)*
- 8 Nov 14:21 `6882e3e7-79fe.8`, curator: The curator wants the coordinator not to fill much of its own context while recovering. *(again, 13 of 25; held until 8 Nov 15:01)*
- 8 Nov 15:01 `4ee64b19-3b65.8`, curator: The curator wants the coordinator to fetch everything and hold the full context itself. *(in place of 8 Nov 14:21 `6882e3e7-79fe.8`)*
- 10 Nov 05:41 `9c8d929d-ff41.9`, curator: The curator wants Fable at low reasoning effort for tasks that would normally go to Sonnet. *(in place of 28 Oct 06:41 `fd5cf032-6fd4.12`)*
- 24 Nov 09:20 `0fa0bba0-0701.6`, curator: The curator wants the digging delegated heavily to the Opus worker and scouts' reports. *(again, 14 of 25)*
- 24 Nov 09:21 `470ff9ec-7a34.1`, curator: The curator asks why the coordinator's context is at 400K and whether it delegated properly. *(again, 15 of 25; not kept: 3 Nov 18:06 `2f7fb63e-cf0e.3`)*
- 24 Nov 12:56 `984c8447-65a5.2`, curator: The curator asks whether the coordinator is delegating properly. *(again, 16 of 25)*
- 1 Dec 23:44 `13b59ebc-c98a.1`, curator: The curator wants the coordinator to save its context and delegate planning, reviewing, implementing and verifying. *(again, 17 of 25; **holds**)*
- 1 Dec 23:44 `6b263263-e459.8`, coordinator: The coordinator will delegate all planning, reviewing, building and verifying to workers. *(again, 6 of 6; shown as not kept 13 times, from 14 Dec 14:19 to 22 Dec 07:44)*
- 14 Dec 14:19 `51f34bad-9fd1.1`, curator: The curator asks why the coordinator investigates itself instead of delegating to a worker. *(again, 18 of 25; not kept: 1 Dec 23:44 `6b263263-e459.8`)*
- 14 Dec 14:20 `9e2691de-f30f.3`, coordinator: The coordinator admits the SR-9907 search belonged in the worker's brief. *(not kept: 1 Dec 23:44 `6b263263-e459.8`)*
- 15 Dec 15:52 `12df3c1f-5d4a.1`, curator: The curator finds the coordinator doing exploration reading itself. *(again, 19 of 25; not kept: 1 Dec 23:44 `6b263263-e459.8`)*
- 15 Dec 15:53 `25565511-9c27.1`, coordinator: The coordinator admits the reading should have gone to a scout. *(not kept: 1 Dec 23:44 `6b263263-e459.8`)*
- 18 Dec 00:56 `1fdde465-2a87.11`, curator: The curator found the explanation of how context reached 500K again utterly unsatisfying. *(again, 20 of 25)*
- 18 Dec 00:56 `1fdde465-2a87.12`, curator: The curator wants the scout to find where the coordinator failed to delegate and wasted context. *(not kept: 1 Dec 23:44 `6b263263-e459.8`)*
- 18 Dec 01:01 `303c527a-373a.5`, coordinator: The coordinator admits searching the transcript itself instead of sending a scout. *(not kept: 1 Dec 23:44 `6b263263-e459.8`)*
- 18 Dec 01:01 `303c527a-373a.7`, coordinator: The coordinator admits reading, checking and counting far more itself than needed. *(not kept: 1 Dec 23:44 `6b263263-e459.8`)*
- 18 Dec 01:01 `303c527a-373a.9`, coordinator: The coordinator admits it again read the 6 November messages itself this session. *(not kept: 1 Dec 23:44 `6b263263-e459.8`)*
- 18 Dec 01:11 `41aafcd3-4842.5`, curator: The curator wants the last session's delegation mistakes not repeated. *(again, 21 of 25)*
- 19 Dec 10:45 `73c28f12-3678.15`, curator: The curator suggests delegating transcript digging and archival to cheaper Sonnet workers. *(again, 22 of 25)*
- 22 Dec 06:40 `8e408d28-3e45.3`, curator: The curator faults the coordinator for investigating itself instead of delegating as coordinator. *(again, 23 of 25; not kept: 1 Dec 23:44 `6b263263-e459.8`)*
- 22 Dec 06:41 `51a3b0a8-c630.4`, coordinator: The coordinator admits it should have delegated the rehearsal, disk scan and checker numbers. *(not kept: 1 Dec 23:44 `6b263263-e459.8`)*
- 22 Dec 07:38 `eb24051c-13c5.2`, curator: The curator faults the coordinator's context being half full after few turns. *(again, 24 of 25)*
- 22 Dec 07:38 `663d7271-5f7b.2`, coordinator: The coordinator admits about 125K went on reading it should have delegated. *(not kept: 1 Dec 23:44 `6b263263-e459.8`)*
- 22 Dec 07:43 `ea38e1e4-274d.1`, curator: The curator wants the coordinator's own token-wasting digging curbed. *(again, 25 of 25)*
- 22 Dec 07:43 `ea38e1e4-274d.2`, curator: The curator says this violates the skill's process and is a new Opus 5.6 regression. *(not kept: 1 Dec 23:44 `6b263263-e459.8`)*
- 22 Dec 07:44 `e291de5b-fde3.1`, coordinator: The coordinator admits it broke an existing delegation rule. *(not kept: 1 Dec 23:44 `6b263263-e459.8`)*

#### 42 steps: The coordinator could fork itself for longer tasks and take back only the result, saving its context

- 19 Dec 10:45 `73c28f12-3678.3`, curator: The coordinator could fork itself for longer tasks and take back only the result, saving its context. *(first said, and 17 times after it)*
- 22 Dec 07:47 `60964714-deff.1`, curator: The curator suggests using the forking coordinator idea. *(again, 2 of 18)*
- 22 Dec 07:47 `22c0567c-467c.7`, coordinator: The coordinator will follow the new reading rule from now on. *(shown as not kept on 22 Dec 10:41)*
- 22 Dec 07:50 `1f8172a2-21ef.4`, coordinator: The rule lets the coordinator itself read passages before asking the curator to decide. *(held until 22 Dec 07:51)*
- 22 Dec 07:51 `5cf87993-8b97.1`, curator: The curator meant that a copy of the coordinator does longer research first and hands back the answer. *(again, 3 of 18; in place of 22 Dec 07:50 `1f8172a2-21ef.4`)*
- 22 Dec 08:02 `60b79dd8-740a.13`, coordinator: The coordinator will answer from what it knows and send a copy of itself for longer research. *(first said, and 2 times after it; shown as not kept 2 times, from 22 Dec 11:14 to 22 Dec 11:15)*
- 22 Dec 10:38 `a448ca9b-8fe8.2`, curator: The curator asks whether the coordinator sent a copy of itself. *(again, 4 of 18)*
- 22 Dec 10:41 `6909f524-dea4.1`, curator: The curator asks whether the coordinator filed the workers' results itself instead of delegating. *(again, 5 of 18; not kept: 22 Dec 07:47 `22c0567c-467c.7`)*
- 22 Dec 11:01 `a90c7b48-5340.9`, coordinator: The coordinator will send a copy of itself when an answer needs longer research. *(again, 2 of 3)*
- 22 Dec 11:14 `57120f38-5c75.1`, curator: The curator asks whether the coordinator sent a copy of itself for the last request. *(again, 6 of 18)*
- 22 Dec 11:14 `57120f38-5c75.2`, curator: The curator says the coordinator should have used a copy to answer the item 709 request. *(not kept: 22 Dec 08:02 `60b79dd8-740a.13`)*
- 22 Dec 11:15 `111180be-46c7.2`, coordinator: The coordinator admits it should have sent a copy for item 709 instead of searching itself. *(not kept: 22 Dec 08:02 `60b79dd8-740a.13`)*
- 22 Dec 11:15 `111180be-46c7.3`, coordinator: The coordinator will send a copy before its first search next time. *(first said, and 2 times after it)*
- 22 Dec 11:23 `93f59531-6940.6`, coordinator: The coordinator will send the copy before its first search. *(again, 2 of 3; shown as not kept 2 times, from 22 Dec 15:27 to 22 Dec 15:27)*
- 22 Dec 11:34 `fd4070f2-61f0.6`, curator: The curator wants the coordinator to learn to have copies do the work and return only answers. *(again, 7 of 18)*
- 22 Dec 12:29 `4ff831ca-4d92.1`, curator: The curator approves draft 200 on when the coordinator sends a copy of itself. *(held until 24 Dec 12:13)*
- 22 Dec 15:27 `d3cc16f8-71bc.1`, curator: The curator asks why the coordinator did not send a copy of itself to do the check. *(again, 8 of 18; not kept: 22 Dec 11:23 `93f59531-6940.6`)*
- 22 Dec 15:27 `aed88c94-deda.1`, coordinator: The coordinator admits it had no good reason and mistook a note for a question. *(not kept: 22 Dec 11:23 `93f59531-6940.6`)*
- 22 Dec 15:27 `aed88c94-deda.3`, coordinator: The skill says to send the copy before the first search; one quick look stays the coordinator's. *(first said, and 2 times after it)*
- 22 Dec 16:28 `602cafea-ec9b.1`, curator: The curator wants the boot hook to tell the coordinator to fork copies unprompted. *(again, 9 of 18)*
- 22 Dec 16:33 `ba744b4a-85d7.4`, curator: The curator wants a good coordinator that forks copies of itself without being told. *(again, 10 of 18)*
- 22 Dec 16:33 `d255fe6b-a222.1`, coordinator: The coordinator will send a copy before its first search without being told. *(again, 3 of 3; shown as not kept 8 times, from 23 Dec 16:45 to 24 Dec 10:38)*
- 23 Dec 03:00 `0da4cbeb-a1cb.1`, curator: The curator asks whether the coordinator has delegated to copies of itself to save context. *(again, 11 of 18)*
- 23 Dec 16:45 `640e47a0-8acc.1`, curator: The curator asks whether the coordinator should have handed that work to a copy of itself. *(again, 12 of 18; not kept: 22 Dec 16:33 `d255fe6b-a222.1`)*
- 23 Dec 16:45 `a07ed4a6-bab7.2`, coordinator: The coordinator admits it should have answered first and let a copy write the instructions and notes. *(not kept: 22 Dec 16:33 `d255fe6b-a222.1`)*
- 23 Dec 17:01 `32180523-2c5a.2`, curator: The curator asks whether that reading should have been done by a copy. *(again, 13 of 18; not kept: 22 Dec 16:33 `d255fe6b-a222.1`)*
- 23 Dec 17:01 `32180523-2c5a.3`, curator: The curator says the coordinator reads too much text and only needed the answer. *(not kept: 22 Dec 16:33 `d255fe6b-a222.1`)*
- 23 Dec 17:01 `96da2d33-189a.3`, coordinator: The coordinator admits it took a second look where a copy was due. *(not kept: 22 Dec 16:33 `d255fe6b-a222.1`)*
- 23 Dec 18:39 `121058b4-8aad.2`, curator: The curator wants the coordinator to use a copy of itself for longer searches. *(again, 14 of 18)*
- 24 Dec 06:59 `0730d2e6-3da2.3`, coordinator: Review: the coordinator followed the copy rule only partly, searching itself 21 times. *(not kept: 22 Dec 16:33 `d255fe6b-a222.1`)*
- 24 Dec 06:59 `0730d2e6-3da2.4`, coordinator: The coordinator admits its mistake of taking one quick look after another instead of sending copies. *(not kept: 22 Dec 16:33 `d255fe6b-a222.1`)*
- 24 Dec 06:59 `0730d2e6-3da2.5`, coordinator: The coordinator will take only one quick look per question. *(again, 2 of 3)*
- 24 Dec 07:31 `f8d98fcd-5a9b.4`, coordinator: New rule: one quick look per question, then a copy does the rest. *(again, 3 of 3; held until 24 Dec 12:13)*
- 24 Dec 08:34 `eb17d127-d39a.2`, curator: The curator asks whether the coordinator has been sending copies of itself. *(again, 15 of 18)*
- 24 Dec 10:38 `92efee4f-2ea9.1`, curator: The curator asks how often the coordinator sent a copy to keep its context clean. *(again, 16 of 18)*
- 24 Dec 10:38 `2992a0cd-9191.3`, coordinator: The coordinator admits its delegation rule failed again, though it was in context. *(not kept: 22 Dec 16:33 `d255fe6b-a222.1`)*
- 24 Dec 12:02 `1e1a2174-a3c7.1`, coordinator: The size-based hook, with the record exempt, is tested and switched on. *(held until 24 Dec 12:13)*
- 24 Dec 12:13 `8c4e3ebb-9420.1`, curator: The curator agrees this is the idea and accepts the new skill and hook wording. *(in place of 22 Dec 12:29 `4ff831ca-4d92.1`; in place of 24 Dec 07:31 `f8d98fcd-5a9b.4`; in place of 24 Dec 12:02 `1e1a2174-a3c7.1`; shown as not kept 2 times, from 24 Dec 16:12 to 24 Dec 16:13; **holds**)*
- 24 Dec 13:33 `8881daa4-a7c4.10`, curator: The curator wants the coordinator to clone itself for this longer preparation. *(again, 17 of 18)*
- 24 Dec 16:12 `917a06b9-38b2.3`, curator: The curator asks whether the coordinator delegates too little to its clone. *(again, 18 of 18; not kept: 24 Dec 12:13 `8c4e3ebb-9420.1`)*
- 24 Dec 16:13 `f3f21ca4-2866.2`, coordinator: The coordinator admits it did not delegate enough. *(not kept: 24 Dec 12:13 `8c4e3ebb-9420.1`)*
- 24 Dec 16:13 `f3f21ca4-2866.7`, coordinator: For questions needing reading, the coordinator answers first and a clone brings the rest. *(again, 3 of 3; **holds**)*

#### 5 steps: One option, recommended, is to take INDEX out of the boot and read it when needed

- 30 Sep 11:50 `0eda9ce1-8134.4`, coordinator: One option, recommended, is to take INDEX out of the boot and read it when needed. *(held until 30 Sep 12:01)*
- 30 Sep 12:01 `b88eb4b5-6647.1`, curator: The curator rejects taking INDEX out of the boot. *(in place of 30 Sep 11:50 `0eda9ce1-8134.4`)*
- 30 Sep 12:01 `b88eb4b5-6647.4`, curator: The curator wants FACTS, POSITIONS and INDEX all still loaded at boot. *(held until 3 Nov 06:10)*
- 3 Nov 06:10 `e87fc993-df15.12`, curator: After landing, the coordinator only needs to read what changed; full positions are for planning. *(**holds**)*
- 3 Nov 06:10 `e87fc993-df15.3`, curator: Full positions and facts are needed only when planning the next batch. *(in place of 30 Sep 12:01 `b88eb4b5-6647.4`)*

#### 5 steps: Proposal: a script counts the coordinator's reading and warns past 20K characters

- 22 Dec 07:44 `e291de5b-fde3.5`, coordinator: Proposal: a script counts the coordinator's reading and warns past 20K characters. *(held until 22 Dec 07:47)*
- 22 Dec 07:47 `22c0567c-467c.4`, coordinator: The reading check stays and tells the coordinator to fork past 20K characters. *(in place of 22 Dec 07:44 `e291de5b-fde3.5`; held until 22 Dec 07:47)*
- 22 Dec 07:47 `22c0567c-467c.9`, coordinator: The coordinator offers a script triggering on too much reading and every ten curator messages. *(first said, and 2 times after it; in place of 22 Dec 07:47 `22c0567c-467c.4`)*
- 22 Dec 07:50 `1f8172a2-21ef.5`, coordinator: The reading-count and self-check script is not built; the coordinator will build it on request. *(again, 2 of 3)*
- 22 Dec 10:56 `87484462-a454.3`, coordinator: A hook could count what the coordinator reads itself and tell it to delegate past 20K. *(again, 3 of 3)*

#### 4 steps: The rule must tell the coordinator to always load delegating, so it never does the work itself

- 2 Nov 07:02 `9ef32d5e-ad53.1`, curator: The rule must tell the coordinator to always load delegating, so it never does the work itself. *(first said, and 3 times after it)*
- 2 Nov 07:27 `0af02bda-98f3.2`, curator: The text should say the coordinator always loads delegating, so it remembers not to do the work. *(again, 2 of 4)*
- 2 Nov 07:33 `e7ee53b2-bf22.2`, curator: The coordinator must always load delegating after a light boot. *(again, 3 of 4; **holds**)*
- 7 Dec 22:32 `5329ad9b-670b.2`, curator: The curator finds the new text reads as guidance for briefs, not as delegating the work to workers. *(again, 4 of 4)*

#### 4 steps: Forks suit work needing the coordinator's context; context-free digging is cheaper on a Sonnet scout

- 19 Dec 10:47 `512305b8-a7ae.7`, coordinator: Forks suit work needing the coordinator's context; context-free digging is cheaper on a Sonnet scout. *(first said, and once after it)*
- 22 Dec 07:44 `e291de5b-fde3.4`, coordinator: Proposal: one rule to answer at once, delegate the reading, read at most 20K characters. *(held until 22 Dec 07:47)*
- 22 Dec 07:47 `22c0567c-467c.3`, coordinator: New rule: fresh workers for standalone reading, forks for reading that needs the conversation. *(again, 2 of 2; in place of 22 Dec 07:44 `e291de5b-fde3.4`; held until 22 Dec 07:52)*
- 22 Dec 07:52 `3187e1b5-d15e.5`, coordinator: The curator's simpler self-copy rule is now in the coordinator skill. *(in place of 22 Dec 07:47 `22c0567c-467c.3`)*

#### 3 steps: The curator rejects the hook change that stops reading the record

- 24 Dec 11:59 `585e9a71-72f4.1`, curator: The curator rejects the hook change that stops reading the record. *(in place of 24 Dec 11:58 `174773da-7a47.2`)*
- 24 Dec 11:59 `585e9a71-72f4.2`, curator: The curator wants reading the record kept exempt, since decisions need that context. *(**holds**)*
- 24 Dec 11:59 `143e0a95-7fce.2`, coordinator: The copy makes record reading never stopped and never counted, at any size. *(in place of 24 Dec 11:58 `174773da-7a47.2`)*

Left out here: a group of 18 steps on long texts, two of three steps on the notes before a compaction and on the effort of a worker, and what stands by itself. `across.py ARGS.json --show f 'Sending copies and delegating to protect context' steps` prints them.

## The numerals

1596 points of 94 parts, from 23 Aug 05:57 `77cec7f0-5fc4.2` to 24 Dec 13:29 `29e56c0f-2608.3`.

#### What holds

- 28 Sep 19:06 `ddf8b39f-7a2e.2`, curator: The curator accepts Fable's rule for which version runs when conversions meet overloading.
- 9 Nov 15:39 `dbcd3885-38bf.4`, coordinator: Numerals exist only at compile time, with four static parameters; IntLiteral and FloatLiteral go.
  - in place of 8 Nov 22:33 `2d924509-9d75.4`, coordinator: The Draft's passage stands, except that the four numbers are fields, not static parameters.
  - in place of 9 Nov 08:54 `9f4f42f2-5995.3`, coordinator: The two numeral types are plain value objects with Fortress fields, not traits.
- 9 Nov 15:39 `dbcd3885-38bf.6`, coordinator: A custom type's generic coercion lets the compiler emit its constructor with constants, built once.
- 9 Nov 15:39 `dbcd3885-38bf.9`, coordinator: Expressions made only of numerals fold exactly first, then convert or default.
- 23 Nov 12:47 `9a1f8aec-1d65.2`, curator: The curator wants the coercion body to be pure compile-time computation with no method invocations.
- 8 Dec 16:24 `63e9ff56-de2c.3`, curator: A numeral too big for the type that should hold it should be a static error.
  - in place of 10 Nov 12:47 `e15b9e7c-e819.3`, coordinator: A too-large radix-point numeral becomes Infinity silently where untyped, pending the curator's review.
- 10 Dec 15:47 `28112f1b-3e79.4`, coordinator: The coordinator restates the rule: walk and checker accept short form or matching long form only.
- 20 Dec 11:02 `e2f9ee27-69b6.10`, coordinator: The curator's decision that NN32 converts automatically into RR64 is withdrawn, since z + u would be refused.
  - in place of 29 Sep 14:10 `292854de-7c81.3`, curator: The curator wants a direct conversion wherever the value fits, so NN32 converts into RR64.
- 20 Dec 11:02 `e2f9ee27-69b6.11`, coordinator: The 8- and 16-bit integer types convert automatically into RR64 only.
  - in place of 19 Dec 21:26 `00e01efe-61eb.5`, coordinator: The small integer rung leaves out automatic conversions into RR32 and RR64.
- 22 Dec 19:17 `646a5916-118b.4`, coordinator: With no value beside it, a numeral picks the most specific declaration that takes it.
- 22 Dec 19:29 `2f2f1f8e-f3ac.3`, coordinator: A numeral takes the type beside it, else the declared type, else the machine default.
- 23 Dec 21:30 `8e463bed-fff7.7`, coordinator: `n SEQV 7` is true for a ZZ64 7, following the curator's rule for numerals.
- 23 Dec 21:30 `8e463bed-fff7.9`, coordinator: `=` between an integer and a float of unrelated types compares the exact values.
- 24 Dec 00:15 `82c24bae-51ae.8`, coordinator: The general equality stays; only its handling of two different number types changes.
- 24 Dec 03:09 `2db0ebc9-a767.7`, coordinator: Less-than across number types stays an error until a later batch.

#### What was agreed or promised, and no later point says that it came

- 24 Nov 07:22 `5248225f-29c2.3`, coordinator: After the code check, a post-mortem covers every touch point that pulled away. **I found none.**
- 8 Dec 07:35 `32007f35-2bce.4`, coordinator: The coordinator holds the case on the held list for analysis as a judgement failure. **I couldn't tell.**
- 23 Nov 12:55 `21a4667b-938a.1`, coordinator: The coordinator will write the curator's words into P-174 once the main tree is free. **It came: P-174 was rewritten on 23 November at 14:33.**
- 23 Nov 12:43 `80e1c6f4-b4b0.3`, coordinator: Float-to-integer rounding will give `ZZ` instead of `ZZ64` in a rung after the switch-over. **It did not come yet: row 330 is open.**
- 10 Nov 16:39 `168b0f2a-b0cc.1`, coordinator: The typeset view will become LaTeX converted to SVG at full fidelity. **I couldn't tell.**
- 9 Nov 13:45 `edca252f-d2f6.10`, coordinator: After the stop is released, the coordinator will question the Fable reviewer with the result. **I couldn't tell.**
- 8 Dec 16:26 `05c25b95-b7b0.5`, coordinator: The open numeral defect R-980 gets a line in the plan beside the numerals work. **It came: row 980 is fixed.**

#### 25 steps: The curator approves giving the one library IntLiteral and teaching walk to use it

- 27 Sep 09:53 `f975173f-c5eb.1`, curator: The curator approves giving the one library IntLiteral and teaching walk to use it. *(held until 8 Nov 22:33)*
- 8 Nov 12:48 `789bfd03-0e11.1`, curator: The curator chooses option 1(a) for float numerals. *(held until 8 Nov 22:33)*
- 8 Nov 21:27 `b9c27d83-3491.2`, curator: The curator says the coercion must be declared with a type that the specification defines. *(first said, and 7 times after it)*
- 8 Nov 22:19 `8e46c2a7-c3c2.2`, curator: The coercion shall be just a call of the type's constructor with the parser's constants. *(first said, and 7 times after it)*
- 8 Nov 22:20 `ec623862-137e.4`, coordinator: The four numbers travel to coerce as one value with four fields, the library's FloatLiteral. *(held until 8 Nov 22:33)*
- 8 Nov 22:33 `e28a7ec3-d973.3`, curator: The curator wants the Draft's original numeral types used in place of IntLiteral and FloatLiteral. *(again, 2 of 8; in place of 27 Sep 09:53 `f975173f-c5eb.1`; in place of 8 Nov 12:48 `789bfd03-0e11.1`; in place of 8 Nov 22:20 `ec623862-137e.4`)*
- 8 Nov 22:33 `2d924509-9d75.1`, coordinator: The coordinator agrees to use the Draft's numeral type names. *(shown as not kept 2 times, from 9 Nov 13:54 to 9 Nov 15:00)*
- 8 Nov 23:02 `40f07843-aebc.3`, curator: The curator's coercion is a new design: a call to an initializer that consumes the numeral's fields. *(again, 2 of 8)*
- 9 Nov 08:54 `9f4f42f2-5995.9`, coordinator: The getters of the four numbers are named as the library names getters. *(held until 9 Nov 15:39)*
- 9 Nov 13:20 `bb9ecbf0-b178.1`, curator: The curator denies ever giving up the Working Draft's static-parameter form. *(again, 3 of 8)*
- 9 Nov 13:22 `0e9c53b6-2bc8.1`, curator: The curator rejects the reading that the coercion uses getters on a numeral value. *(again, 3 of 8)*
- 9 Nov 13:54 `397ff3cd-d04d.6`, curator: Batch 29 built numerals with an asFloat method, not the curator's design using the team's static numerals. *(again, 4 of 8; not kept: 8 Nov 22:33 `2d924509-9d75.1`)*
- 9 Nov 14:18 `bd80ec65-f20f.12`, curator: The curator wants the numerals rebuilt as he intended them. *(again, 5 of 8)*
- 9 Nov 15:00 `0a97a2f4-8ed6.5`, coordinator: The design turned when the coordinator called static parameters useless and recorded fields as decided. *(not kept: 8 Nov 22:33 `2d924509-9d75.1`)*
- 9 Nov 15:38 `d217bfa8-9df9.5`, curator: The curator wants the design built from the specification's original words, which he knows only secondhand. *(again, 6 of 8)*
- 9 Nov 15:38 `d217bfa8-9df9.6`, curator: Coercion is no run-time call but an interface through which the compiler hands a type the source parameters. *(again, 4 of 8)*
- 9 Nov 15:39 `dbcd3885-38bf.12`, coordinator: The design has no run-time numeral object, getters, run-time coercion or prelude IntLiteral. *(in place of 8 Nov 22:20 `ec623862-137e.4`; in place of 9 Nov 08:54 `9f4f42f2-5995.9`; shown as not kept 2 times, from 22 Nov 06:49 to 23 Nov 12:47)*
- 9 Nov 19:00 `61ff260e-1364.2`, curator: The curator gives his go for the repair batch that fixes the static numerals. *(again, 7 of 8)*
- 10 Nov 03:58 `09d7a3f6-5360.1`, coordinator: The static numeral design is built on walk and compiled paths and has landed. *(finishes 9 Nov 14:18 `bd80ec65-f20f.12`)*
- 10 Nov 06:37 `eff7ddf1-0e54.12`, curator: A design with fields and getters contradicts the curator's repeated compile-time-only statement. *(again, 5 of 8)*
- 22 Nov 06:49 `a96733b5-2807.1`, curator: The curator finds v.asZZ32 in the numeral coercion wrong and unlike what was discussed. *(again, 6 of 8; not kept: 9 Nov 15:39 `dbcd3885-38bf.12`)*
- 22 Nov 07:30 `f06fd317-8c6a.2`, curator: The curator asks to confirm that compile-time numeral types should have no operations like asFloat. *(again, 7 of 8)*
- 23 Nov 12:40 `03867625-53da.2`, curator: The curator wants numeral coercions to stick to the specification's words and examples. *(again, 8 of 8)*
- 23 Nov 12:47 `9a1f8aec-1d65.2`, curator: The curator wants the coercion body to be pure compile-time computation with no method invocations. *(again, 8 of 8; **holds**)*
- 23 Nov 12:47 `51969fad-40a1.1`, coordinator: The coordinator admits it was wrong to defend a getter call in the coercion body. *(not kept: 9 Nov 15:39 `dbcd3885-38bf.12`)*

#### 7 steps: The curator wants the `0` typed to match the other operand, without retyping it as `NN32`

- 10 Nov 11:29 `1c3ce9ec-178e.3`, curator: The curator wants the `0` typed to match the other operand, without retyping it as `NN32`. *(first said, and 2 times after it)*
- 16 Nov 06:57 `0b448e53-f259.1`, curator: The curator approves the rule that a numeral leaves its default type only for subtypes. *(held until 22 Dec 11:54)*
- 22 Dec 11:54 `e1de52c4-813f.5`, curator: A numeral compared with a ZZ64 variable must be ZZ64, so no conversion is needed. *(again, 2 of 3)*
- 22 Dec 11:54 `e1de52c4-813f.7`, curator: A numeral paired with a value of known type must always take that type. *(in place of 16 Nov 06:57 `0b448e53-f259.1`; shown as not kept on 22 Dec 18:56)*
- 22 Dec 12:02 `2a7e1a3b-eed4.3`, curator: Staying within the same type must win, with coercion only where it is needed. *(again, 3 of 3)*
- 22 Dec 18:56 `6b18bbdc-afa0.3`, coordinator: The coordinator admits it asked him to approve a rule he had already given three times. *(not kept: 22 Dec 11:54 `e1de52c4-813f.7`)*
- 22 Dec 20:05 `6274f20f-3ea8.2`, curator: The curator fully accepts the coordinator's wording of the numeral position. *(in place of 16 Nov 06:57 `0b448e53-f259.1`)*

#### 3 steps: The curator leans to QQ and NN as the default types when no type is declared

- 8 Nov 22:31 `bb8e400e-e52a.1`, curator: The curator leans to QQ and NN as the default types when no type is declared. *(held until 8 Nov 22:40)*
- 8 Nov 22:40 `2c890662-3e18.1`, curator: The curator chooses machine types as defaults where no type is declared. *(first said, and once after it; in place of 8 Nov 22:31 `bb8e400e-e52a.1`)*
- 22 Dec 11:54 `e1de52c4-813f.6`, curator: The default-type rule for numerals must apply only to untyped declarations assigned a numeral. *(again, 2 of 2)*

#### 3 steps: The Draft's passage stands, except that the four numbers are fields, not static parameters

- 8 Nov 22:33 `2d924509-9d75.4`, coordinator: The Draft's passage stands, except that the four numbers are fields, not static parameters. *(held until 9 Nov 15:39)*
- 9 Nov 08:54 `9f4f42f2-5995.3`, coordinator: The two numeral types are plain value objects with Fortress fields, not traits. *(held until 9 Nov 15:39)*
- 9 Nov 15:39 `dbcd3885-38bf.4`, coordinator: Numerals exist only at compile time, with four static parameters; IntLiteral and FloatLiteral go. *(in place of 8 Nov 22:33 `2d924509-9d75.4`; in place of 9 Nov 08:54 `9f4f42f2-5995.3`; **holds**)*

#### 3 steps: Item 712, a numeral takes the typed neighbour's type and 74 mixed = go, awaits a yes

- 22 Dec 14:02 `8fd4f8f0-8e83.2`, coordinator: Item 712, a numeral takes the typed neighbour's type and 74 mixed = go, awaits a yes. *(first said, and once after it)*
- 22 Dec 18:09 `01e5eee0-cd0b.5`, coordinator: The coordinator asks for a yes before building that a numeral takes its neighbouring value's type. *(again, 2 of 2; finishes 22 Dec 18:05 `79ef6b02-3a8e.4`; held until 22 Dec 18:56)*
- 22 Dec 18:56 `6b18bbdc-afa0.4`, coordinator: The coordinator takes the curator's numeral rule as already decided. *(in place of 22 Dec 18:09 `01e5eee0-cd0b.5`)*

Left out here: 22 smaller groups on the work around the numerals, such as probes, reviews and the post-mortem, and what stands by itself.
