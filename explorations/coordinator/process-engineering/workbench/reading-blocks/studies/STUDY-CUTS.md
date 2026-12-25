<!-- The scripts that cut the ground for three studies out of the marked conversation (the coordinator's mistakes, what was agreed and what became of it, how the curator works), mended after their first trial on 15 to 24 December 2026. What had kept the known cases out, counted by cause; what was changed; the proof on days that no trial had seen; the size of each cut over the whole conversation and how it is divided; for each study the plan of its run over everything with shares, answers, judges and price. No run has started. Written 25 December 2026, for the coordinator and for whoever runs or mends the studies. -->

# The cuts for the three studies

## In short

- **The scripts had lost the places, not the marks.** Of the known cases that were missing, most were marked. The scripts had cut their words short to fit one agent's 250,000 characters.
- **Now nothing of the curator's falls away.** Every message of theirs stands in the cut: whole where something went wrong, in one line elsewhere. The size is no longer pressed into one agent. A cut is divided into shares.
- **On unseen days it holds.** Of 59 mistakes known word for word, 48 now stand whole with what was wrong, and one is missing; before it was 27 and 22. Of 45 broken agreements, 39 stand in one share with what broke them, and none is missing; before it was 19 and 16. Of 127 messages in twelve episodes, 121 stand whole; before it was 36.
- **The price is size.** For the nine days of the trial the mistakes take 709,000 characters, where they had 249,000.
- **What no script can do** is say which agreement a fault breaks. So the agreements get a step in which a reader pairs them, and then a cut of the pairs alone.
- **All three runs over the whole conversation** come to about 110 dollars at list price. None has started.

## 1. What kept the known cases out

The three judges counted 11 misses among the mistakes, 11 among the agreements and 4 among the moves and episodes. I went through each in the marks and in the old cut. For three of the mistakes, M13, M22 and M49, my cause differs from the judge's.

**The mistakes, 11 misses:**

| Cause | Cases |
|---|---|
| A rule of the script: a no that goes back to a question was dropped | 1: M12 |
| Words cut short: a message showed three of its points at most, a line in a list 80 characters | 5: M13, M14, M22, M25, M37 |
| A mark missing: no point at all, or a correction worded as a wish and without `negative` | 3: M44; M48, M49 |
| The place stood there whole, and the thinker passed it over | 2: M27, M45 |

**The agreements, 11 misses:**

| Cause | Cases |
|---|---|
| Each fault went to one agreement alone, the likeliest, and only above a fixed score. Ties and topics were taken from the one point and not from its message | 7: 2, 5, 10, 15, 16, 22, 24 |
| The coordinator's own promise or decision didn't count as an agreement | 2: 20, 21 |
| The admission was cut to a line | 1: 11 |
| The objection came after the last mark | 1: 1 |

Beneath the first two lies a thing that no mark says: which agreement a fault breaks.

**The way of working, 4 misses:** one move, and all three episodes as wholes. No message lacked a mark. Of 83 messages of the curator's in these episodes 16 stood whole; the others were a cut sentence or a bare word for the move. Two rules did it: no matter was to take more than an eighth of the room, and a matter fell apart above 16 messages. Beneath them again a missing mark: that one episode carries on another. The three episodes lay in 15 pieces.

**A stricter count.** A judge calls a case found if the answer names it. A script can only count whether the telling words stand in the cut. By that measure the old cut held the curator's words for 42 of the 67 mistakes, and for 26 of them also what was wrong. Of the 25 others, 23 were lost by cutting and 2 have no mark. So the old cut had lost more than the judges saw. The thinkers found a part of it all the same, by my reading through the coordinator's admissions.

**What this says about the marks** stands in `SCHEME.md`, section 9, items 13 to 18. The weightiest: on days that the instruction was not tried on, only 26 of 54 known mistakes have a fault marked on their words. A calm reproach, such as "are they recorded with these points as well", counts as a mere question. That is why the cut may leave out no message.

## 2. What was changed

`cuts.py` holds what the three share. The head of each script says how to call it.

- **The unit is the message,** not the point. Its faults stand together, with every place that they go back to.
- **The curator's words stand whole** up to 2,000 characters. Of a longer message the sentences of the points that matter stand whole, and the marking reader's sentences say what else is in it. Admissions stand whole too.
- **Where words are cut, the gloss stands beside them.** The old scripts didn't use the glosses.
- **What only led to an admission counts,** and so does a no to a question or an offer, with its name.
- **All other messages of the curator's stand between,** a short one in its words, a longer one in glosses.
- **"In hand" is taken at the act itself,** and not at the text that told of it later.
- **What was said before on the matter** is looked for over the whole conversation, by ties, topic, episode, rare words and time. The coordinator's promises and decisions count, and also what the curator merely said.
- **The agreements go in two steps** (section 5).
- **Episodes are joined** by ties, by a shared topic within 20 hours and by a main topic that both have, up to 60 messages of the curator's. The matters that still hang together name each other.
- `coverage.py` counts how many cases of a key stand in a cut. `keys/` holds nine keys; the first line of each says where it comes from. `check_forms.py` runs the new scripts.

## 3. The proof

"Whole" means that one block holds the case: the words that show the fault with what was wrong, or the agreement with its departure. "In one share" means that both stand in one agent's text, but apart. The old scripts ran on the same days, with 250,000 characters for each stretch of nine to eighteen days, as in the trial.

**The mistakes,** where the key has the words:

| Key | Cases | | whole | one share | the fault alone | missing |
|---|---|---|---|---|---|---|
| seen, 15 to 24 December | 67 | before | 26 | 8 | 8 | 25 |
| | | now | 52 | 7 | 8 | 0 |
| unseen, 8 November and 14 December | 54 | before | 26 | 2 | 8 | 18 |
| | | now | 43 | 8 | 2 | 1 |
| fresh, 27 and 28 September | 5 | before | 1 | 0 | 0 | 4 |
| | | now | 5 | 0 | 0 | 0 |

**The mistakes,** where the key names the message alone. Counted is whether it stands whole; the others stand there cut:

| Key | Messages | before | now |
|---|---|---|---|
| unseen, 28 October to 16 November | 89 | 13 | 78 |
| fresh, 18 August to 16 October | 57 | 5 | 49 |

**The agreements.** "Whole" is here: the script names the true agreement beside the departure. "Apart": both are in the cut, in two shares:

| Key | Cases | | whole | one share | apart | one side alone | missing |
|---|---|---|---|---|---|---|---|
| seen, 15 to 24 December | 24 | before | 9 | 8 | 0 | 3 | 4 |
| | | now | 16 | 4 | 4 | 0 | 0 |
| unseen, 6 November to 15 December | 25 | before | 4 | 6 | 0 | 4 | 11 |
| | | now | 14 | 10 | 1 | 0 | 0 |
| fresh, 20 September to 24 November | 20 | before | 3 | 6 | 2 | 4 | 5 |
| | | now | 8 | 7 | 5 | 0 | 0 |

**The episodes,** by the curator's messages in them:

| Key | Episodes, messages | | whole in the cut | the most of each episode in one block |
|---|---|---|---|---|
| seen, 16 to 23 December | 3, 83 | before | 16 | 11 |
| | | now | 81 | 70 |
| unseen, 6 November to 14 December | 10, 96 | before | 30 | 24 |
| | | now | 91 | 80 |
| fresh, 20 to 29 October | 2, 31 | before | 6 | 2 |
| | | now | 30 | 24 |

**How far this proves it.**

- The *seen* cases are those that the scripts were mended on, so they prove nothing.
- The *unseen* ones had no part in any trial. I did look at their misses once while mending. From that look come two rules: that no message of the curator's is left out, and that mere words can hold an agreement.
- The *fresh* ones were written down when the scripts were done, and nothing that they measure was changed afterwards. They are the real proof. They come from earlier studies that didn't know the marks: the profile of the curator, the lens "failures", and three post-mortems.
- That a place stands in the cut doesn't mean that an agent sees it. In the trial the thinker passed over 2 of the 26 mistakes that stood there whole.

**What is still missing.**

- *Mistakes:* of ten cases the fault stands there and what was wrong doesn't. In eight of them that is a piece of work, in two a text to which the curator's message doesn't lead. One case more has its words only in a gloss, in the middle of a long message.
- *Agreements:* the script names the true one among its eight candidates in about half of the cases, 32 of 67. For the rest the reader has to see it in the lines above. In the ten cases where the two lie in different shares it can't.
- *Episodes:* eight of 210 messages. They lie in small matters that were left out, or in the cut part of a long message.

## 4. The sizes, and how they are divided

The whole conversation that readers had marked by 00:43 UTC on 25 December: 250 parts from 18 August on, 11.4 million characters of talk, 2.25 of them the curator's in 4,877 messages.

| Cut | Characters | Of the talk | Shares | What it holds |
|---|---|---|---|---|
| mistakes | 5.16 million | 45 % | 25 | 2,949 occasions, and all other messages of the curator's in a line |
| pairs of the agreements | 6.07 million | 53 % | 34 | 2,582 departures, and the rest of the talk in 10,689 lines |
| cases of the agreements | about 3 million | 26 % | about 14 | 8,000 characters for a case. How many there are, the pairs will say; reckoned with 350 and 40 for comparison |
| way of working | 6.91 million | 60 % | 35 | 162 matters with 4,567 messages of the curator's |

- **One share is one session** without tools, with at most 240,000 characters, about 57,000 tokens. The trial's thinkers held as much, and the shares can be made smaller with one option.
- **The mistakes and the pairs are divided by time.** Then a rule and its breach a day later mostly lie in one share, and a kind of mistake can be seen to come back. A border goes to the longest pause in the last fifth of a share.
- **The cases of the agreements are divided by topic,** so that one agent sees all that became of the same wish over the months.
- **The ways of working are divided by matters,** none of which is split. A matter names those that it is tied to in other shares.
- **The shares are put together by IDs.** An agent answers with lines, and each line names messages. A script joins them, checks them, and adds what it knows itself: how full the context was, the day, the model. No agent has to remember another's share.

## 5. The plan of each run

What holds for all three:

- **Sessions** through `sessions.py` and `marker.py`: no tools, no settings, an ID of their own. The share goes in with the question. An answer whose form or IDs fail is asked for once more.
- **A script checks every answer:** the ID stands in the share, the quoted words stand in the message, no numbered occasion is left without a line.
- **The reader is chosen by a trial, not by its price.** Two shares of each study that hold many keys go to the middle and to the large reader, once in shares of 240,000 characters and once in halves: 36 sessions, about 12 dollars. The one that finds more of the keys reads the whole. The prices below are for the large one; the middle one takes half.
- **The judge never made the cut and never read the shares.** Its first number comes from `coverage.py` and the keys, by script: how many known cases did the lines name? Its second is precision: it looks up a sample of the lines in the talk.
- **What a run finds goes into the workbench as a lens on trial,** tied to the marks by their IDs. It repeats no words that stand there.

### The mistakes

1. **Read** (25 sessions). Each gets one share of `mistakes.py`. It answers with a line for each mistake: the ID of the message that shows it, at most twelve of its words, the ID of the words or work that were wrong, the kind, what happened in one sentence, the ID of a rule or word that had stood against it before, the number of an earlier occasion with the same mistake, and how sure it is. Each occasion without a mistake gets a line too: a change of mind, a new wish, no fault of the coordinator's, too little to tell. The kinds are the twelve that the pilot of the failures found (the lens `failure-kinds`). A mistake that fits none says so.
2. **Join** (script). One lens, `corrections`. The script adds how full the context was, the calls before, the week and the model, and counts each kind by month for each hundred messages. It sets the date of each rule in the skill's history beside the kind that it was made against.
3. **Kinds** (one session for each kind with ten mistakes or more, about ten). It gets all lines of the kind, twenty of its occasions whole, spread over the months, and the rules against it with their dates. It answers: is this one kind, what stood before each, did it get rarer after a rule, at most three causes, each with what would refute it.
4. **The rest** is the plan of `../../failures/README.md` from its step 5 on: what knowledge had been in hand, the attack on the causes by the words and by the numbers, the page. These steps stand.

**Who judges:** by script the 272 known mistakes of five keys. Then one session looks up 60 lines, drawn by chance over the months, in the talk: is it a mistake, is it the coordinator's, is the kind right?

### The agreements

1. **Pair** (34 sessions). Each gets one share of `agreements.py`. For each departure it answers: the IDs of the messages where that was agreed, or "none", or "elsewhere" with a few words for what it seems to break. The likeliest agreements stand below each departure, and all that was agreed in these days stands above it.
2. **Look elsewhere** (script, then one to three sessions). For each "elsewhere" the script searches the whole conversation by the reader's words and puts the fifteen likeliest before a session. This is for the rules that were broken weeks later: in the proof ten of 69.
3. **Cut the cases** (script, `agreements.py --answers`). What hangs on one agreement stands together: the words agreed and what they answered, the promises since, the passages of the briefs, the commits, the cuts of the context, the departures. 40 agreements that nobody found broken come in the same form for comparison. The trial had none, so its percentages meant little.
4. **Read the cases** (about 14 sessions). A line for each: what was agreed, what became of it, the first step at which it was lost (the coordinator's reply itself, the launch, the brief, the plan, the worker, the landing, the record, the chat alone, a cut of the context, or not lost), the ID, brief or commit that shows this, what fell away, and how sure it is.
5. **Put together** (one session). It gets all lines, the counts by script and the ten clearest cases whole. It answers which step loses most, what the broken ones have that the others lack, and what would have caught it.

**Who judges:** by script the 69 known agreements of three keys, for the pairs. Then one session holds 30 of the lost steps against the briefs and the talk; there the briefs have to be whole.

### The way of working

1. **Read** (35 sessions). Each gets one share of `way.py`. It says for each matter first whether it is a design, a fault, both or neither. Then a line for each move of the curator's: the ID, the move in a few words of its own, the ID or the words that set it off, what it left in hand, and whether the coordinator already had what the move asked for. At the end: how it opened, how it ended, and which other matter it carries on. The reader gets no list of moves: the nine that earlier studies found are the judge's.
2. **Join** (one session, then a script). The session sorts the moves of all shares into at most twelve kinds, as `failures.py` does with mistakes. The script makes one of the matters that name each other. It counts which move follows which, what sets each off, and both by month and by design and fault.
3. **Find the pattern** (one session, then a second one that attacks it). It gets the counts, all lines of the design and fault matters, and six matters whole that the first readers found clearest, from different months. It has to say what is firm and what is not, and name the first move that the coordinator could have made in each of the six.
4. **Try it.** The test that the curator asked for is in `../../evidence/index-2026-12-24/PLAN-OF-THE-INDEX.md`: six real moments at which the coordinator put a thing to them. It isn't part of this price.

**Who judges:** the three episodes of the first key, the ten of the second and the two of the third, by script for the messages named, and by one session with the yardstick of the known answer: whole episodes, what opens them, the step from the case to the class.

### The price

At list price, by what the sessions of tonight's reading paid: the large reader 4 dollars for a million tokens in and 20 out, the middle one 2 and 10. A share of 240,000 characters is reckoned as 57,000 tokens, and an answer with its thinking as 15,000 to 20,000. That length is an assumption: the thinkers of the trial wrote 34,000 to 44,000 with a report on top.

| | Reading | The steps after it | The judge | Together |
|---|---|---|---|---|
| Trial of the readers, for all three | 36 sessions, 12 | | | 12 |
| The mistakes | 25 sessions, 15 | kinds 5; the later steps of the failures' plan about 20, by its own estimate of 3.5 million tokens | 2 | 42 |
| The agreements | 34 sessions, 16 | elsewhere 1, cases 9, putting together 2 | 3 | 31 |
| The way of working | 35 sessions, 19 | sorting 2, pattern and attack 3 | 2 | 26 |

Together about 110 dollars. If the middle reader proves as good for the readings, it is about 85.

With fourteen sessions at once a reading takes about ten minutes, by the seconds that tonight's sessions took for what they wrote. The three can run side by side.

## 6. What is open

- **Not written yet:** the three questions as a prompt, the program that asks them and checks the answers, the search of "look elsewhere", and the join into the lenses. The scripts for the cuts, the cases and the counting against the keys are done.
- **The pairs may come from elsewhere.** A second worker tries tonight to tie a topic's points together over many weeks (`wip/topics-across`). If that pass says what repeats or breaks what, step 1 of the agreements shrinks to what it leaves open.
- **The cuts are large.** The mistakes take 45 of 100 characters of the talk that they cover. The largest part that could go is what had stood before each occasion. I tried to drop the weaker ones that lie more than two days back. It saved some 7 of 100, and in 3 of 17 fresh cases the agreement no longer stood beside its departure. So I took it back.
- **Which matters are design or troubleshooting** no mark says. The readers of step 1 say it, and that could become a mark.
- **A fault that nobody named** stands in none of these cuts as a fault.

## How to repeat it

    cd explorations/coordinator/process-engineering/workbench/reading-blocks/studies
    python3 mistakes/mistakes.py --out DIR
    python3 agreements/agreements.py --out DIR
    python3 briefs.py DIR/briefs.json
    python3 agreements/agreements.py --out DIR --answers LINES.jsonl --briefs DIR/briefs.json --held 40
    python3 way-of-working/way.py --out DIR
    python3 coverage.py keys/mistakes-early.json DIR/mistakes-*.md --misses
    python3 coverage.py keys/way-fresh.json DIR/way-*.md --steps --misses

With `--from` and `--to` a script takes a stretch of time. DIR is a scratch folder: the cuts hold the talk itself, so they stay out of the repository.
