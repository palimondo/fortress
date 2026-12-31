# What the coordinator reads at a boot, and which skill parts are loaded: 16 and 17 November 2026

## The days, before the account was opened

Times are UTC.

**What brought it up.** On 16 November at 00:20 the curator had the session compacted at 696K tokens and asked for a light boot (6db38b4c, e51fe12b). A light boot left FACTS, POSITIONS and INDEX unread; its safeguard was to search the record before every statement. The coordinator, on Fable 5.2, then put a settled matter to the curator as an open question, the two names of each built-in number type (d50da9d8, 4479ed08). It told the curator that no message of theirs had ordered it, on a scout's search that had not reached far enough (e304b81f, 7c47452f, 5f440e07). It put off writing the decision down until the batch landed (1cb8fcfb).

**The question about the parts.** At 01:38 the curator asked which parts of the coordinator skill were in context (3cb017cc), and at 01:40 whether the coordinator felt no need to load others by the router's instructions (bea4ee25). The coordinator had answered "So what now?", sent scouts, handled a machine restart and recorded decisions without the part for any of these. It then read them, and the part on the record at once changed what it did: the decision went into POSITIONS as P-178 (ecf526db). The curator called the two unread parts on the record critical errors, to be held for analysis (aad78ff5), and added a second question: do briefs that name parts keep a worker from loading the others it needs (51976f3f)?

**It went on with the parts loaded.** The coordinator passed on a worker's claim that streams, arrays, Boolean, Char and String were undecided (d0736b33, be51bbf9), handed the curator's own position back as its proposal (efd2d247), and planned a new probe on strings although six reports on INDEX held that work (29a7a508, 04bf2911). Asked whether the record lacked the information or was not being read, it said the second; one agreement of 6 November had really been lost (4334c3a4, 3be592a4). The curator ordered a post-mortem, to become a skill update before the next batch (94e7d955).

**The full boot was no way out.** At 12:29 the coordinator booted in full, on its own advice (1e793b9c). It took the context from 132K to 563K, about 430K tokens (c5778954, 9f7f0ced). The coordinator had guessed less than half.

**The analysis.** The curator doubted that stricter wording helps (ec84a2d4), and chose Fable for the analysis against the coordinator's advice (276c9297). Its report is `explorations/coordinator/postmortem-2026-11-16-light-boot/ANALYSIS.md`; findings in 6f3d05db, again in plainer words in b57b31b8.
- No model loaded the parts reliably at the first act of a kind of work: Opus 5.5 33 of 192, Fable 5.1 24 of 101, Fable 5.2 15 of 46.
- What a fixed step names is loaded: the part on delegating went from 12 of 28 to 22 of 25 once the boot named it.
- That night the boot note held a closed list of what to read, with two parts. The coordinator read those two and stopped, with the router in context.
- Corrections that a search would have settled: 19 in 398 messages with FACTS and POSITIONS unread, 2 in 202 with both read. POSITIONS alone was not measured.
- Workers read a named part in 68 of 100 cases, a needed but unnamed one in 21 of 100 if others were named, in 30 of 100 if none was.
- The reminder hook of 10 November showed no effect.

**The decisions.** The coordinator recommended four hooks. At 20:41 the curator refused: no hooks for everything, use the router; and everything that is read keeps growing (806253a9). The coordinator said that it could not promise the router would hold, and that a step named by the boot does (a85cc7cc). The held list was cut from 143K to 63K characters (148f86d0). At 22:47 the curator named the form themselves: the record parts of both skills, the delegating part, POSITIONS whole, FACTS and INDEX searched (4398634f). At 22:49 they had the parts that the harness had put back after the compaction loaded again; one copy was an older version (0335994b, f814f5c5). At 22:53 they made this form the default: "option 1." (a48daa38, e94cf1b6). It is in the skill since 23:03 (`8b16560989`, `a0535eb9a8`), and the compaction hook's message no longer lists files (`0294473cf8`).

**The correction of the form.** On 17 November at 06:14 the curator wrote on the page of skill drafts that the decisions were now read without the facts that they refer to, and asked for a script that prints those facts first (d6c8d9a7). `positions-facts.sh` prints 47 facts, about 29K tokens; the boot runs it before POSITIONS (55bc63be, `7546299f04`, `3acbb2cce2`). The boots of 10:26, 15:26 and 17:48 that day ran it. The curator also had a review held for later of how instructions are spread between `SKILL.md` and the parts (16dc25c8).

**The last word on it.** At 09:02 the curator asked whether the lighter boot was to blame for one more settled question put as open (441e68d1). It was a stale line in PLAN, which the boot does read, and no search before the statement (43633a0b). So the new form did not end that error.

**What stayed open.** Nothing in the skill followed from the finding on briefs. On 24 November the coordinator, after a summary of its own that described the light boot wrongly, skipped the facts again (378b48f0, a2649160).

## The account held against the days

I read `tmp/rewrite/account/11-16-boot-and-skill-parts.yaml` after the page above was saved. I checked its less obvious statements in the transcript, in the analysis and in git: the four boots of 17 November, the parts read between them, the two briefs, the postponed reading of FACTS, the review of the evening of 17 November. I found no false statement of an event or a number. One sentence gives a one-sided picture (point 1).

### What it lacks or has wrong, the weightiest first

1. **The curator's suspicion of the model is answered on one side only.** The account says that "the counts gave no reason to change the model: Fable 5.2 loaded and searched no less than the others". The analysis also counted the curator's corrections of the coordinator's conduct, and the account leaves that count out: in 100 messages 12 under Fable 5.1, 18 under Opus 5.5 and 18 under Fable 5.2. Of Fable 5.2's 23 corrections, 19 fell on 16 November. The samples of the last two were thin, and Fable 5.2 itself had judged which messages were corrections (b57b31b8, results 5 and "About the model"). The sentence in the account is the coordinator's own conclusion (276f65ab), spoken by the model under suspicion. Somebody who was there remembers the count. Somebody who was not would take the question as settled.

2. **It does not say what the night was about.** The account says only that the coordinator "had just put to them as open what they had settled before". The matter was the two names of each built-in number type (`ZZ32` and `Int`, `RR64` and `Float`), and the decision that was put off became P-178. The curator had to ask three times until a scout found the agreement of 6 November (4479ed08, c5821341, 7c47452f). By this the night is remembered and by this it can be searched. Half a sentence would do.

3. **The curator's central question and its answer are missing.** At 02:10 the curator asked whether the record lacked the information or was not being read (4334c3a4). The coordinator answered: it holds it, and I did not read it; one agreement was lost, and the size of the context was not the cause (3be592a4). The account has two pieces of this, the coordinator's notes taken for the record and, far below, the lost words. It does not have the plain answer, which is what a later coordinator most needs: in this case the remedy was reading, not writing more down.

4. **The growth of what is read is missing.** When the curator refused the hooks, the same message said that everything grows and nothing gets cut: the held list, the skills, the ledger (806253a9). The held list was almost half of the evening's light boot. It was cut within ten minutes from 143K to 63K characters, by a worker's sort and a sample checked by the coordinator (148f86d0). The analysis explains the 430K tokens in the same way: the files of the full boot had grown 2.7 times in a month. The account gives the 430K with no cause. The reader then learns that the full boot was too dear, but not that any form of the boot becomes so if nobody cuts the files.

5. **One stretch in which the general rule held is left out.** In the evening of 16 November, after the curator's refusal, the coordinator read the parts on rewriting a skill, on planning and on batches, each before its work (calls at 22:54, 22:59 and 23:05). The account goes straight to 17 November, where unnamed parts "stayed mostly unread". Its conclusion stands, but the evening belongs beside it: the rule held for some hours after a rebuke and faded after the next compaction.

6. **The outcome is told as if it were today's rule.** "The skill's section 'The boot' has POSITIONS whole ..." is in the present tense. The section was changed again on 5 and 26 December, and the boot now reads the openings of all facts too. The past tense would keep a reader from booting by the account.

### What it has that is not of these days' matter

Nothing of weight. The review of the evening of 17 November that an earlier one had largely covered is a neighbouring matter, but it shows the same fault after the remedy, so it earns its place.

### What it has better than my page

- It follows the remedy to its effect. The named parts were read in all four boots of 17 November; the part on commits was read in none of the four stretches, although the boot note had named it for part of that day. I checked this in the calls, and it is right. My page only says that the later boots ran the script.
- It has the case of the morning of 16 November, the curator's yes to choices that workers had landed (9f735ca3, 6620723c). I had left it out.
- It says that a loaded part is not yet a followed one, and that the question which began the night was older than the light boot. Both keep a reader from the too simple lesson "read more at the boot".
- It has the workers of the batches, whose briefs name each part in its step: 62 percent of the needed parts read, and 91 percent since 8 November. This is the most useful number for whoever writes a brief.
- It explains how each count was made and where it is weak, and it keeps apart what was measured and what was not.
- It tells what the fresh reader's test of the new section brought to light.

### Between this account and its neighbours

I was given one account and opened no other. The cut of the held list may stand in another one. If so, a pointer here is enough.

## The three answers

**Would somebody who was there find the days again?** Yes, in their course: the question at 01:38, the faults that went on, the full boot that filled the context, the refused hooks, the curator's own form of the boot, the facts before the decisions. They would miss the number types, the question "are you just not reading", and how far the curator's trust had fallen. The account keeps of that only that the curator "suspected the model".

**What would somebody with the like work do differently?** They would make a needed reading a named step at a fixed moment, and not sharpen a general rule. They would keep no second list of what to read beside the skill. They would try a proposed check on past exchanges before building it. In a brief they would name each needed part in the step that needs it, or at least know that naming some keeps the worker from others. They would not expect that a loaded rule is followed. That is a good yield. They would not learn to watch the growth of the files, and they would think the question of the model more settled than it was.

**Grade: 4.** It is accurate, it can be followed without the talk, and it is useful. Points 1 to 4 can be mended with a sentence or two each.

**What in its build brought the gaps about.** The account is built around the finding "a named step is read, a general rule is not", and what does not serve this finding fell out: the subject of the night, the growth of the files, the rates of correction. The model question stands as the last paragraph of `result`, in the coordinator's summary and not from the table of the analysis. `course` tells of the faults by their kind, as the analysis sorted them, and so their subjects are lost. Since `outcome` describes a text that lives on, it slipped into the present tense.
