# The writing of the coordinator's new skill, 12 to 13 October

## The days, before the account was opened

**What brought it up.** On 10 October the coordinator proposed to rewrite its skill by the method that had worked for `fortress-repo`. The curator agreed, but wanted more from it: the skill should take in the protocol so that the protocol can be retired, and the boot, about 300K tokens, should become lighter with the same awareness (b262eef1-0187). The goals were reflected back (f6e9b448-ce0c), called "roughly the correct goals" (3bc6ccf0-d377), and extended the same morning: every kind of record gets one home (86956080-1d45), and the skill gets a core and parts loaded by mode of work (0feda601-14b8). A map found the cause of the bloat: 73 rules on how the coordinator works stood in 249 places in 10 files, because the skill had been added as one more home and no old home was retired (d8e01500-eff2, 981ab1f6-4fec).

**The wish.** On 12 October at 13:45 the curator said that an Opus worker should write the skill from scratch, "not by rewriting the previous auto-generated skill", but with the map for the failures to avoid (31696bc0-729e). The coordinator recorded it: the writer never opens the old skill, and a check against the list of kept rules and a cold read follow (763071ad-6ce9). The standing brief of the skill writer and the seven writing principles were to apply through the writer's script (cae31a85-cf26).

**What the writer should write from.** Two sorts of the rules had marked about 15 as the models' own habit, to be dropped. The curator commented on one sort and could hardly recognize a rule: it showed one-line handles, not the rules' texts (16ea13e4-054e, bb6e1e70-08f8, 4151ba49-8883). Nearly every dropped rule had a reason that the curator remembered (168b2bd4-643b). So the coordinator withdrew the dropped list. A rule stays if the failure it guards against is on record; the skill gets lighter by one home per rule, not by fewer rules; the writer works from the full texts (dfbf310c-82d5). That evening the coordinator promised that the curator would see the writer's brief before it ran (026b5c00-f071, d3ad4aff-37d2).

**Why it took another day.** The curator wanted FACTS and POSITIONS cleaned first (710e8ff3-2c12). In the night to the 13th FACTS was cut, with little gain, and a plan of the rewrite was written: 13 steps, 25 decisions with defaults (740dab2e-0009). In the morning the curator saw that the skill itself has to say what a good entry is (839ac6a2-9fa1), and that FACTS and POSITIONS should hold the project only, while all that concerns the two of them goes into the skill (04810d95-7af0). That became the skill's record part, by the way of the `fortress-repo` rewrite: comments on real text, principles, a test (ee0e38a2-c0a4, 9f88acea-4f93). Its page then mixed in the coordinator's conduct, and the curator lost the thread (3bf39b6c-568f, 876b8ad5-b13b, e9edb659-13be). One comment there set the next step: draft the skill's outline first, so that every entry that is moved out has a place to go (e0cadaf4-325d). The outline came at 16:40: a core and six parts, with a home for 41 whole entries of POSITIONS and 27 of FACTS (7e446739-11b9).

**The night.** At 17:13 the curator, off to a movie, approved everything for the night: record, coordinator skill, container skill (748b8810-bfa2). The curator wanted no Fable review; two already ran, and their ideas were not to be taken "as a holy word" (01df8cd2-4956). From here nobody asked the curator about the skill. The 25 decisions were taken at their defaults, and the writer's brief was not shown. A worker assembled the writer's task (`912228df2`). The coordinator emptied the skill's folder to its frontmatter (`860e3c666`), and the writer had a draft in ten minutes (`7b434aae5`, 19:22). Three Opus workers checked it at once:

- against the kept list: 7 losses and 10 changed meanings, among them that a result reaches the curator only in a turn's final text;
- by a trial boot: twelve of twelve questions right, four small gaps;
- by a cold read: 90 flags, mostly undefined terms, "stop" in four meanings.

One round of fixes followed (`f6bc1aa75`, 19:46): core 15.0K against the 10K asked for, whole skill 41.0K without its sources file. That is as long as the old one. Then the compaction hook was pointed at the skill's boot section (`86ec86f7c`), the moved entries left the record, the protocol became a pointer and the README the boot order (3f075a05-9da7). The coordinator closed the held points "that the skill holds", although the outline's review had asked that the curator see the list first; it said so in the morning report (`0528e963b`, d9db7058-7a3c).

**The first start.** At 22:54 the curator said "Boot up", and the session booted by the new skill, at 238K tokens; the saving came from the record, not from the skill (b6679f2e-77c4). The curator had skimmed the skill: "All LGTM" (97c408c6-d85c), and then: "the investment is paying off right from a fresh start" (27823c6f-4a1b).

**What the first hour of use showed.** Three faults came up, all in rules that the checks had passed:

- The ask form demanded "what a yes commits to and what a no costs", and also forbade a do-nothing option. The first ask had such a "no", and lacked the trade-offs between the real options (7176cccb-1f64). Both rules stood side by side in the writer's task.
- Type questions that the record's principles settle still reached the curator, who felt like "flipping a coin" (7ee153fb-5edf, 767eb128-17f9).
- The word against Fable, meant for that night's consolidation, had become a standing rule in the skill. The coordinator then gave batch 14's plan an Opus review in place of Fable's (830987d4-c486). The path was traced on the 14th: held point 7, the writer's task, the writer's sentence, the held point closed as done; nobody held the sentence against the curator's words (833d60fa-fba6).

They were mended on 14 October at 11:43 (`cb9213556`, 6d122083-c895).

**What I would tell a successor.** Writing from scratch out of full rule texts worked, and quickly, because the inputs had been prepared for days. The check against the kept list earned its cost: a cold reader cannot see what is missing. But all three checks compared the text with the brief. None compared a new rule with the scope of the words it came from, none looked for two rules that contradict each other in use, and the one person who could have seen it had been promised the brief and got a finished skill.

## The account, held against the days

The course, the figures, the commits and the workers were checked against the talk, the workers' reports and git. I found nothing that is plainly wrong. The differences below are gaps, and one place where a thing is told as smaller than it was.

**What it lacks, weightiest first**

1. **The Fable line did harm, and the account tells it as a possibility.** Under `open` it says that the line "reaches further than the word behind it", and stops there. In fact the coordinator acted on the line within two hours: it gave batch 14's plan an Opus review in place of the Fable review, and gave the curator's own words as the reason. The curator stopped it at 00:19 on 14 October: "Not a blanket waiver of Fable review for batches!" (830987d4-c486, 15a93d96-df24). At 05:29 the curator found the sentence in the skill and asked where it came from, and the coordinator traced it (054103be-307f, 833d60fa-fba6). For the one who was there, this is the moment remembered from the new skill. For the one who was not, it is the best reason in the whole episode to hold a new rule against the scope of the words it came from. As it stands, a reader takes it for a loose end.
2. **It doesn't say that the loose ends were tied up.** Both `open` rules were mended on 14 October at 11:43 (`cb9213556`, 6d122083-c895): the yes and no left the ask form, and the Fable line was limited to record consolidation. A reader months later will look for faults that are gone. One sentence would do, even if the episode ends on the 13th.
3. **Two of the three faults of the first use are told, not the third.** An hour after the ask form, the curator was given a type question that the record's principles already settled, and called the choice "flipping a coin" (7ee153fb-5edf). The curator held this too for the skill (42d5d100-f3c3). The new skill said which decisions reach the curator, and this was the largest change of its first tuning. It is just after the end that the task sets, so this weighs less than the first two.
4. **Why the rules stood in so many places is missing.** The account says "in several files at once". The days had measured it: 73 rules in 249 places in 10 files (981ab1f6-4fec), because the first skill had been added as one more home and no old home was retired (d8e01500-eff2). Of 46 copies traced, 23 were moves that left the old copy standing (b06809a1-2552). This is what gives the fifth point under `method` its weight: clearing the old homes is not tidying at the end, it is the cure.
5. **One part of the skill was not written that night from the list.** The part on keeping the record had been drafted, tried on real entries and commented by the curator through the whole of 13 October (ee0e38a2-c0a4, 9f88acea-4f93), and the writer condensed it. The account never mentions this, so that day seems to hold only an outline. Another account may tell it; a sentence that points there would be enough.

**What it has wrong or bent**

- Nothing in the facts. One stress is off: "The writer and the checks had been faithful to the list" is true of the clash of the two rules. It is not true of the Fable line, where the writer dropped "of this night's work" and the condition was already missing from the held list. The account does say where the limit was lost, but in another section, so the two faults don't stand together as what they are: two things that no check looked for.

**What is not of these days' matter**

- Little. The sentence that INDEX is still read whole, and that its form was left to the curator, belongs to the size of the boot. It does no harm.

**What it has better than my page**

- It shows exactly where the limit of the Fable word was lost: the coordinator's reply still said "tonight", the held list did not. I had the path only from the held list on.
- It tells what the outline's review by Fable was good for: three rules without a home, three project decisions that would have left, and a gap of five steps in which no file read at a start would have held the rules. I had only noted that the curator wanted no such review. This corrects a one-sided picture.
- It says that the check was made against the full texts and not only the list, and that this is how the seven losses came out, since all 40 listed rules were there. That is the most useful finding for the next rewrite, and I had it only in half.
- It says honestly that the twelve right answers were graded by the coordinator, not blind, and that the planned comparison with a start by the old files was never made. I had missed both.
- It says that the 25 decisions were never gone through one by one, and why.

## The three things

**Would somebody who was there find the days again?** Yes. The wish to write from scratch, the handles that nobody could judge, the outline that the curator asked for, the trust on the evening of the movie, the three checks and the first ask that went wrong are all there, in their order and with their reasons. What they would miss is the moment when the Fable review was nearly skipped, and a trace of how tired and lost the curator was on the 13th before giving the work out of hand. "Did not want to check each step by hand any more" is all that is left of it.

**What would somebody with the like work do differently because of it?** They would give the writer sources and no summaries, forbid the old text, name a home for every entry before anything is cut, and clear an old home only after a search has found the rule in the new one. They would have the draft held against the full texts and not only against the list, and they would look for rules that clash. They would probably not add the one check whose lack cost the most: each new rule against the scope of the words behind it. The account names that fault as an open remainder and draws nothing from it.

**Grade: 4.** It is accurate, clear to someone who was not there, and it tells the working method so that it can be used again. To reach 5 it needs the first two points above, about three sentences.

**What in its build brought the shortfall about.** The sections end with `open`, which holds the state on the last day. A fault that showed itself after midnight falls between two stools there: it is told as a remainder, not as something that happened, and what became of it has no place at all. The two faults of the same kind are also parted, one under `outcome` and one under `open`, so the lesson that they share is said for one and left out for the other.
