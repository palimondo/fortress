# The changes of the coordinator's skill on the day of climb batch 27: a second look

## The days, before I opened the account

All times are UTC on 2026-11-07. Climb batch 27 was launched at about 06:35. Its last rung started at 08:38, its gather ran from 09:35 to 10:25, and it was pushed at about 14:00.

**What brought it up.** Two rules of the curator from the early morning were for the coordinator's skill. At 05:29 the curator said what a batch takes: all work that is well defined and in no conflict, and a piece waits only if it would put the merge at risk (b922d577-e452). The coordinator put this on the held list "for the skill writer" (3c021a8b-fdec). At 05:53 the curator said that the first landing after a light boot has to load POSITIONS and FACTS whole (510b9d50-bb6d.2). The coordinator gave the skill writer only the second. That rule landed by 06:03, was rewritten because the curator called it "a clumsy tangle of spaghetti code" (b3ba21c0-d32b), and was pushed again by 06:25. The third change before the launch came from two page comments: that a branch cannot be deleted is true in the cloud container only, so the fact moved to that skill (f1841018-f6a6, 02366cc0-797d). The skill writer had thus had several tasks, and the batch rule was in none.

**How it went on.** After the compaction the coordinator listed the batch rule as still to do. The curator thought that it had landed (045d5c53-cef0). The coordinator said no, and that it could not land while the batch ran, because the skill writer edits the main tree (539f2bff-164c). The skill did say so then: from the launch to the run's end, edit no tracked file there. At 07:17 the curator answered with three things (3a5a0b18-c2a2). Why did the rule not join the other updates? A skill update should take along everything that waits on the held list. And skills had been edited during runs before: only the gather is sensitive to changes in the main tree, "AFAIK", so if the wording ties our hands without need, fix it too.

The coordinator read the batch script and found the curator right: rungs, skeptics and judges work in their own worktrees, and the gather is the first stage in the main tree. It admitted that it had not read the held list before it briefed the writer (7e5d71b5-f64e). The first two changes were committed within four minutes of the curator's message, during the run. No harm came of it.

Then the rule grew. A cold read raised 18 flags. The gravest was that a writer's task could be half done when the gather starts. The coordinator took up all 18. So the window now closed when the last rung *started*, there was a scratchpad file for held points, a clause for a held push, and a duty to name skill commits at the landing (56d2f4b5-1ecd, fc8ebcc9-fd98; `8937a5af09`).

At 10:34 the curator said that this made no sense (7cf1b19c-ee45). The coordinator explained the risk and offered three options (bf983fad-814a). The answer: "making a mountain of a molehole [...] Just let it write. It was never a problem. [...] Simplify the thing as it was before" (95ee1f72-2805). The coordinator agreed, but wanted to wait for the push. The curator: "Fix it now [...] Don't hold it for no reason" (a874fe6b-b014), and 28 seconds later: "Oh, you're saying the landing of the gate is right now. Then wait" (0b61aabc-56e0). That second message was read only after the commit `bd7efb95b0` was made, at 10:39:49. The coordinator left the commit in place, unpushed, and the batch's push carried it (7e376b65-bd8f). The post-batch review noted it as a breach of the window and found no harm.

**What came of it.**

- What a batch takes: in `batch.md` since 07:21.
- The main tree: "until the gather starts, commit in the main tree as usual, by named paths, and push at once. From the gather's start until the batch's push, change nothing there."
- The held list is read before each task for the skill writer that has its own cold read. The coordinator had widened this from the curator's "curator triggered", so it waited as draft 32 for a yes. It landed at 23:29 after "Read all. LGTM" (761870a5-4a17; `c612214922`).
- Two more rules came out of the landing. A held push goes out if the review finds nothing against it (fe9b7824-ac1c, draft 33, landed with 32). A model's name in a commit's footer is no defect (4c754391-09d4, in `fortress-repo`, pushed at 16:49 once the record landing's own skill writer was done).

**What I would tell a colleague.** Before you say that something cannot be done during a batch, look at which stage runs and what it touches. The skill's sentence was wider than its reason. The rule of 2026-10-20 came from one real accident: a commit of the boot note took a rung's change out of the gather's index. That lies inside the gather, so the simple rule covers it. The coordinator had looked this accident up at 07:18, and named it to the curator in none of its messages of that day. (The curator had heard of it on 20 October, d561c919-fb12. This bracket and the words "of that day" I added after reading the account, since my first wording said "never".) A cold read's flags are also no orders: each was sensible alone, and together they made a rule that the curator threw out. "As it was before" meant the practice, since the older text was stricter still. The lesson did not hold by itself: on 24 December the coordinator again left the main tree alone although no gather ran (dd1fd387-325b), and today's text closes the tree only from the gather's start to the gather's own push.

## The account against the days

I checked the account's statements against the talk, the commits, the batch's record and its post-batch review. I found nothing wrong in it. What follows is about what it leaves out.

**1. The rule that it quotes is no longer the rule, and the account does not say so.** Under `rule` stand the words that landed at 10:39 on 7 November: change nothing in the main tree "from the gather's start until the batch's push". Since 28 December (`9507654c8f`) the tree is closed for the gather alone, about 40 minutes. On 7 November the two differed by hours: the gather ended at 10:25 and the push came at about 14:00. The narrowing rests on the curator's words of this very episode, "Only gather phase of the landing is sensitive", which `references/sources.md` of the coordinator's skill cites for it. A reader who was not there and follows the quoted words keeps the tree closed too long. That is the fault that the episode is about. It came back on 24 December, when the coordinator left the main tree alone although no gather ran, and the curator was angry (dd1fd387-325b). One sentence would do: the words held until 28 December, and today's stand in `references/batch.md`, "While it runs".

**2. It tells four of the day's changes and is silent on two others.** (The four: what a batch takes, the landing after a light boot, the main tree, the reading of the held list.) The topic is what went into the coordinator's skill on that day. Two changes are missing:

- The refusal to delete a branch was moved to the `cloud-container` skill before the launch, because a rule that is true in one environment only stood in skills that are loaded everywhere (f1841018-f6a6, 02366cc0-797d).
- The rule that a held push goes out after a clean review (fe9b7824-ac1c) was draft 33. The curator approved it with the same "Read all. LGTM", and it landed in the same commit `c612214922`. The account speaks of "the draft", as if there had been one.

Somebody who was there will miss them. For the reader who was not there the loss is small if other accounts tell them, which I could not check, since I was to leave those alone. Then a pointer is enough.

**3. It does not say why the curator found the long rule senseless.** The account says that the curator "could not make sense of it". The message says more (7cf1b19c-ee45): the curator was thinking of the skill writer that runs after the landing, and that one never meets the gather. The text meant another one, the writer that the coordinator starts during a run. The coordinator's first answer was to separate the two (bf983fad-814a). The lesson for whoever words such a rule is small but useful: the skill had one name for two workers at two times. Half a sentence would hold it.

**4. A small thing in the wording.** "So the bullet went back to the plain form" speaks of a bullet that was not introduced; "the rule" would do.

**What it has better than mine.**

- It has the curator's question at 06:43, whether the skill was fully updated, and the "yes" that did not mention the waiting rule (e6171a28-6e74, 3aa4143b-4fc9). This probably explains why the curator believed that the rule had landed. I had passed over it.
- It tells the accident of 20 October in full, with its commit, and says exactly how the ban went further than the harm.
- It sees that the landing rule had been overloaded by its cold read in the same way an hour earlier. So the overloading was a pattern of the day and no single slip.
- It says what became of the two added pieces of work, and what the rule on a batch's content says after its cold read.
- Its section `open` puts the best question of the episode: has what a cold read names ever happened, and is closing it worth the words? It also says honestly that the gap is still there.

Nothing in it is foreign to these days' matter.

## Three things at the end

**Would somebody who was there find the days again?** Yes. The order of events, the turning points and the reasons on both sides are right, down to the 28 seconds between "do it now" and "then wait". They would miss the curator's sharpness, which the account tells as plain refusals, and the two changes named under point 2.

**What would somebody with the like work before them do differently?** They would read the held list before they brief the skill writer. Before they call the main tree closed, they would look at which stage of the batch runs. They would weigh each flag of a cold read before they add text for it. And if asked whether a skill is up to date, they would also name what still waits. But if they take the quoted words as the rule of today, they close the tree for longer than they need to.

**Grade: 4.** It is correct, clear and useful. It needs the sentence on today's rule, and a word on the changes that it leaves out.

**What in the way it is built brought this about.** The field `rule` holds the words "as they stood at the end" of the episode, and there is no field for what became of them later. So a quotation that was right on its day reads like a rule in force. The missing changes come from the account's choice of one thread, the rule forgotten on the held list and what followed from it. The thread makes it readable, but nothing in the account says that the day held more.
