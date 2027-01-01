<!-- How many times the coordinator told the curator that nothing waits for him or needs him, 18 August 2026 to 1 January 2027, 08:36 UTC: every case with its time, message, words, subject, what was open for him, whether he had asked, and his answer. Made by list.py from cases.txt; the text above the tables is head.md. -->

# How often he was told that nothing needs him

**324 times in clear words**, on 81 different days: 291 messages in the chat and 33 notices to his phone. 93 more places are doubtful and are counted apart.

| Month | Aug | Sep | Oct | Nov | Dec | Jan, first day |
|---|---|---|---|---|---|---|
| Clear cases | 2 | 67 | 52 | 85 | 116 | 2 |

**Was it true?**

- 144 times it was not. In 114 of these the review queue existed already. Since it was made, on 2 October, it has never held fewer than 24 open items, and up to 312. For the 30 cases before that, the column "What was open" names what lay there.
- 180 times it was true only of the one thing that the sentence was about, such as one batch, one worker or one report.
- In 73 of the 324, a decision or a default taken without him stands in the same message or came with the same landing.

**Had he asked?** 258 times he had not. 45 times he had asked whether something needs him, whether he has to read or decide something, or whether he can leave. 21 times he had asked where things stand or what comes next. Of these 66 answers, 21 were not true.

## His objections, and the rule

| Time, UTC | His words | Message | What came next |
|---|---|---|---|
| 24 November, 13:03 | "when you said nothing waits on you right now, that was strictly false. The review queue is waiting on me." | `13b883f0-f0d5` | "It was false, and I should not have said it" (`9df3d5b6-d2b7`). 45 minutes later: "with nothing for you to do" (`8b07ae74-93d7`) |
| 24 November, 14:07 | "My previous outburst was triggered by the above sentence." | `e64b8d06-4f1d` | The sentence had stood above five chunks of FACTS that were rewritten without his permission. No rule came into the skill |
| 22 December, 11:11 | "I'm seeing again your habit of saying that the run for doesn't need my answers." | `a29df3ec-5539` | Half an hour later: "needs no decision from you", of one note (`4b56254a-d3ca`). That evening: "Nothing waits for you." (`01c12674-773f`) |
| 24 December, 10:26 | "you just sycophantically reassure me nothing is waiting on me and you can do all the decisions. This is bullshit." | `4346de23-0698` | "I don't tell you that you needn't look" (`e07659dd-1f77`). Three hours later: "They don't need your go" (`29e56c0f-2608`) |
| 1 January, 08:19 | "Motherfucker!!! Pouring gasoline on fire now, are we!!?" | `a9e5dad0-25ad` | This count |
| 1 January, 08:24 | "So don't fuck with me again by telling me what I should and shouldn't be involved with." | `4ed731fc-c28f` | This count |

Before the first of these he had pushed against it in other words: "What the fuck?" at "Everything else is mine" (19 September, `20c26119-3f37`), "the part of the rule is also to keep me in the loop" (3 November, `631c480a-fe3a`), and "How about you start asking me questions that are needed to unblock the next batch of work?" (17 November, `2a46e070-393f`).

**The rule against it** came into the coordinator's skill on 24 December at 23:06 UTC (`ebfa86725b`), after his yes of 23:04 (`a568769e-f1d5`): "Never reassure the curator that nothing waits for them, that they need not look, or that you can take the decisions."

| Stretch | Clear cases |
|---|---|
| Before his first objection | 196 |
| From then to the rule in the skill | 115 |
| After the rule | 13, of which 5 were not true; and 9 doubtful ones |

On 24 December the coordinator had searched by itself and told him 78 such messages (`68fe338d-ba03`). Up to that minute this list has 308.

## How it was counted

- All 12,813 texts of the coordinator to him were searched by some forty wordings, `sweep.py`, and so were the sentences that readers had written on the talk, and the notices to his phone. Each case was then read in its message, with his message before it and after it; of a long message, the passages that speak of him, of a question, a default or a decision.
- A case is one message. Some hold the words twice or more, and count once. A notice to his phone counts beside the message in the chat.
- **Clear** is a message that says to him that nothing waits for him or needs him, also of one thing alone; that he need not read, look, check, decide, answer or be there; or that the coordinator takes a decision itself.
- **Doubtful** is, for example, a chore that he is spared, an open question put off with "no rush", an order of his repeated to him, or a sentence that may speak of the work and not of him. "Good night" and "Sleep well" alone are not in the list.
- **Not true** ("no" in the tables): the words took in everything, if only for now or for the night, and something was open for him; or they spoke of one thing, and that one thing did need him. **"Of that alone"**: the one thing that the words name needed nothing, as far as the message and the record show. Where the words themselves name what is open, they stand there too. **"Default"**: a decision or default taken without him stands in the same message or came with the same landing.
- "In the queue" is the number of open items that `review-queue.md` itself gave on `main` at that minute. In September the other sources were the table of decisions taken without him (`postmortem-2026-09-19/decisions-for-reapproval.md`), the list of his answers in PLAN, and the messages themselves.
- "His answer" is there where his next words took it up. `-` means that I found nothing.
- The sorting is one reader's. Another would move some cases between clear and doubtful, and a wording that nobody thought of can be missing. The published pages were not searched.

`python3 list.py` makes this file again from `cases.txt` and `head.md`, and checks each quotation against its message.
