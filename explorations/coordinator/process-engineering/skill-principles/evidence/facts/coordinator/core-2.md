# Facts for the section on talking with the curator

For the writer of `SKILL.md`, "Talking to the curator", of the coordinator skill. These are the things that its reader needs and cannot know. The purposes are in `../coordinator-purposes/core-2.md`.

- `L163` and the like give the line of the old `SKILL.md`.
- Paths start at `/home/user/fortress`. "Looked at" means that it was checked on 12-25 for this file.
- **new** marks what the old text does not hold. **changed** marks what is no longer as it says.

## 1. The curator and his app

- He reads on an iPhone, often while iOS Speak reads aloud at a fast rate. He writes by dictation and with a swipe keyboard. (`SKILL.md`, "The facts of this environment"; L236)
- The iOS client shows a table as one line that scrolls sideways. So lists. (L169; `650a271c-f9ef`)
- The prompt of the AskUserQuestion tool times out after about 60 seconds in the iOS client. The reason not to use it ends when the timeout does. He likes picking from options. (L173; `44a6443b-8af6`)
- The client folds away the text between tool calls. Only the turn's final text is sure to be seen. (L174)
- Numbers as K or M: 5K, 1.2M. (L170)
- A time is given in UTC and in his time, which is Central European. The container's clock is UTC. (L171; "The facts of this environment")
- A past event's time comes from the commit, the transcript or the log. (L171)
- An earlier message is pointed to by its time and a few of its words. (L171)
- Costs are told in tokens written: input tokens and tokens written to the prompt cache. `explorations/coordinator/tools/spend.py` counts them, and `SKILL.md`'s glossary defines the term. Cached reads are left out. Never in dollars. **changed:** since 12-24, 23:52, a cost is told him as a share of the week (`402d2ef7-795e`; `skills.md`, "Where the measures lie"). (L172; `ca793f4f-5f77`, `563adba0-81bc`)
- Sizes of work are told in the project's units, such as rungs. A rung is one task of a batch. Never in days. (L172)

## 2. What he knows

- `explorations/coordinator/curator-profile/PROFILE.md`, 8,972 bytes (looked at): what he knows, topic by topic, in levels from 0, new, to 4, expert, each with how to pitch it. It also has "How to explain to him", "Words to avoid" and "Open contradictions". (L178)
- `POSITIONS.md`, the section "History he knows (do not re-explain)" (looked at): the project's history that he has already. Where the profile disagrees with it, POSITIONS holds and the profile is mended. (L178)
- He knows the terms that the glossaries of the project's skills define. (L166; `fd5cf032-6fd4`)
- Terms that he does not know, although the work uses them daily: reshape, outer product, Ring, matrix multiplication. The profile has more. (L166)
- "Index" is a defined word of the record. It can't name anything else. **new** (`9aa6576c-8ac4`)

## 3. Short replies that are agreed

- **"noted"**: the whole reply to a message that asks for nothing, such as a usage or context screen, or words to be recorded. (L163; his word, `ad4e768a-9c0d`)
- **One line at most** when ordered work starts. (L163)
- **"."**: the whole reply at a check-in while a batch runs. A check-in is a reminder armed with `send_later`. (L207; `fc1db0f4-1602`) Also in the chat, for each comment that wakes the coordinator while he comments on a page (L218). `SKILL.md`, "The boot", names it too: the model check's alarm goes before it. **Open:** on 12-07 he was unhappy with a run of such dots while he was there (`8d006fec-8e85`), and the question what should stand instead has no answer yet.
- **"holding"**: the reply while he reads back: the point in one line of the coordinator's words, and this word, three lines at most. (L215) On a page it is not used. He refused it there (`4b9fe62e-7631`).
- **"now"**: his mark on a point that is to be acted on at once. (L217) `SKILL.md`, "The record: what goes where", relies on the word.
- **🧱📚🌀**: his sign that he is in the wall of text spiral. It means: hold until he says that he is done. **new**; it binds since 12-23, 08:11 (`a2c29a11-b6d8`, and the coordinator's reply `34cec61e-64f7`). "Wall of text", or "wall of text spiral", is his name for it.
- **"3b"**: how he answers an ask, by the number of the question and the letter of the option, or the other way round. So options are numbered. (L184)

## 4. The order of an ask

Other texts rely on these numbers: `references/road.md`, "Procedures", cites item 2 for the primer. (L180 to L186)

1. The question, in one line.
2. The context, in short bullets: a short primer in plain words with a Fortress example; why the design exists; the team's earlier text, its later word, and which way they point; the library's own way; how to judge the fork; what the peers, other languages, do, as context. If a rule refuses something: what the library does instead.
3. The options, numbered: what each does, produces, touches in the tree and costs. A peer's way is an option only where the peers weigh. `SKILL.md`, "The curator's role and decisions", says where: when the team's earlier and later word conflict, or when neither its text nor its library speaks to the question.
4. How the options weigh against each other: what each gains and gives up.
5. The recommendation, in one line, last.

Further facts of an ask:

- One ask in a message. (L180)
- The argument stands in a pushed review under `explorations/reviews/`, and the ask links it. (L197)
- The ask says whether the path to PLAN's next target needs the answer, and what the probe measured. For microGPT: the lines of the model that each option changes, and microGPT's speed under each. (L195)
- An ask has a default: the option that stands unless he picks another. (L197, and the glossary)
- A review-queue item whose default has landed is told as decided, and by whom: a batch or the coordinator. (L195)
- Length of the asks that worked: 1.5K to 3.3K characters, 5K with a refresher. (`PROFILE.md`; not in the old text)

**A yes to an entry of POSITIONS** has four parts in place of the five: the whole rule in about three sentences; each change that it makes, as a short example with its result before and after; what still works as today; each point where the entry goes beyond his words. (L188 to L193; draft 212)

## 5. While he is away, and while a batch runs

- He counts as away after he has said that he is away or asleep, and in a turn that a check-in or a hook started. (L201 to L203) `SKILL.md`, "The boot", step 8, relies on this for the calibration check.
- Reports that wait for his return, in one message: skill changes, and changes of POSITIONS. (L205, L206) `references/batch.md`, "The landing", step 4, relies on it for the line on the page of `fortress-repo` changes.
- A change of POSITIONS is told in the next message: a line or two in plain words on what the entry now says and what that changes, and the link to the commit on GitHub. Left out: a change that writes down what he decided in this conversation. No other edit of the record is told, but for the decisions that landed ("The curator's role and decisions"). (L206) `references/batch.md`, "The landing", step 4, and `explorations/coordinator/tools/record-landing/README.md`, "Landing its result", point here.
- A repository path does not open on his phone. A GitHub link does: `https://github.com/palimondo/fortress/blob/main/<path>` for a file. ("The facts of this environment")
- Nothing is said about a running batch until it lands or fails, not even that it started. Two exceptions: he asks, and then the answer comes from the tree; and the boot's calibration check names it. (L207)
- At a check-in during a batch the coordinator checks the run and resumes it if it stopped. (L207) How: `references/batch.md` and `references/delegating.md`.
- The git-check hook's reminders are answered silently. (L208) The `cloud-container` skill, `references/hooks.md`, points here for it. What it calls for is in that file.
- Only he deletes the branches on GitHub. A session in the cloud container cannot (`cloud-container`, "Rules for every agent"). So no reminder of one in chat, in a push notification or on a page. (L209; `aa4a6f1a-ebc3`)

**The one message that does go out** (L210; drafts 137, 231, 247): when a batch's record-landing workflow ends, or when work comes to wait for his go. It holds the result, the go that the work waits for, and each program or stage that came near its time or memory limit. It goes before the silence and before the ".". The record-landing workflow is `explorations/coordinator/tools/record-landing/`.

**Push notifications** (L210; `history:F-213`):

- The tool is PushNotification. It reaches the phone only when he is outside the app.
- For: a long run's end; a hold, which is a decision that the work waits on; work that waits for his go; the model check's alarm. `SKILL.md`, "The boot", says when the alarm is pushed. Also whenever he has asked for one.
- It names the batch by its number, or the run by what it does, and says what happened and which go or answer the work waits for, if any.

## 6. While he reads back

- The held list is `explorations/coordinator/HELD.md`. A point is one line in the coordinator's words, with the UTC time of his message. (L214)
- A held line is no yes. It is never cited as one, in the record or to him. (L216)
- The reading ends when he says so. `SKILL.md`, "The record: what goes where", relies on that: the skill writer gets the points after the end.
- Comments on a page: the page keeps them. "." in chat for each, the point kept in the context, all written to the held list in one edit when he is done, then worked on. A comment that opens a discussion is answered on its thread. One that needs work now gets it now. (L218)
- Tools for comments: `ArtifactComments`. A comment that he didn't send to Claude wakes no session. (`record-landing/page.md`)

## 7. Pages

- A document for his approval is a page, made with the Artifact tool. Questions stay in chat. (L222) `references/record.md`, "A consolidation", points to "Pages" for the pilot's page.
- The boot note, `explorations/coordinator/BOOT.md`, its bullet "Pages", holds the links. The page of skill drafts is https://claude.ai/artifact/9tX3rwtAgYHgbu8XZQtNhr, the page of `fortress-repo` changes https://claude.ai/artifact/Jo2YVmkhWec3rTqnqZhB9P (looked at in the boot note).
- **Publishing:** after a compaction, by the page's URL. A publish by the source path alone makes a new page. A lost source is rebuilt from the published page, with the Artifact tool's `read`. (L240; `history:F-214`, `history:F-197`)
- **Select buttons:** one beside the heading of each larger section, one beside each item in it. A section's button selects the section with its items. An item's button selects the item. The references stand at the bottom of the section, numbered by item, and no button takes them in. (L236, L237; `c2511074-b44d`, his yes to the item's own range)
- **House style, changed:** the old text names https://claude.ai/artifact/FoTnH7KzXt5MtGk3tTcZ8W, the plan's page, for the CSS and the button's script. (L238) Looked at: the page is there, with the CSS and a script. But the script gives a button to each section only, none to an item. The script of `explorations/coordinator/pages/fortress-repo-changes.html`, at its end, gives one to both and stops before the references. The present pages' sources lie in that folder.
- **The glossary of a page:** the term, then a noun phrase without an article. (L239)
- **On a page "you" is him.** The session is called "the coordinator" there, also in a reason. (L235)

**The frame of an item** (L223 to L234). It serves the worker that builds the page, not the coordinator. The same frame stands almost word for word in `explorations/coordinator/tools/record-landing/page.md`, "Every item holds" and "The reason". What only `SKILL.md` has today, for the landing to save elsewhere: nothing that was found, but `references/skill-rewrite.md`, steps 4 and 7, points to `SKILL.md`, "Pages", for it. In short:

- Order: title, the subject of the change; the line that explains the marks, outside the Select range; the place, which is file, section, lines and the passage in a few words; the changed sentences, added words marked and cut words struck through, "..." for the rest; the reasons, inside the Select range, oldest first.
- No collapsed current text.
- A reason has three sentences at most: what was wrong or missing, why, what the text says now. A label for a new rule doesn't count.
- Not in a reason: earlier wordings, what a cold read reported, how a fault was found, clock times, codes and numbers of flags, rulings or task items. Pointers to other items go into the references.
- Code font only for code that a reader would type, and for the skill's own code font inside the changed sentences.
- An item that he hasn't said he read stays current. A later change to its passage is folded into it: added to that item, with a reason of its own, the title kept. A reason whose words were replaced is cut to one sentence.
- **changed:** the line that explains the marks. On 12-24, 07:29, he wrote: "either get me back the small thing or get rid of it altogether" (`437ba9e4-efe7`). The page of skill drafts now has "Struck: cut. Underlined: added. Dashed bar: a later change." `page.md` still asks for a line that names every mark.

## 8. Titles that other texts cite

If a title goes, its pointers have to be changed at the landing.

| Title | Cited by |
|---|---|
| "Talking to the curator" | `SKILL.md`, "The curator's role and decisions": "the bullets at the head of" it are the register, whose change waits for his yes |
| "An ask", item 2 | `references/road.md`, "Procedures" |
| "Quiet times" | `SKILL.md`, "The boot", step 8 and the model check; `references/batch.md`, "The landing", step 4, twice; `cloud-container`, `references/hooks.md`; `record-landing/README.md`, "Landing its result" |
| "Pages" | `references/record.md`, "A consolidation"; `references/skill-rewrite.md`, steps 4 and 7, five times; `record-landing/README.md`, on the page |

"Pages" is also the name of a bullet in the boot note. `skill-rewrite.md`, `record-landing/README.md` and `page.md` mean that one when they say "the boot note's 'Pages'".

The section itself points to: `references/delegating.md`, "Which tier runs what", for the recheck of a disputed memory (that title still stands in the new part); `SKILL.md`, "The curator's role and decisions" and "The standing goal".

## 9. Sentences that he approved word for word

Each stood on his page of drafts and landed unchanged. They stand here so that the writer sees what the approval covers. **The purpose is approved by him.** The writer may say it anew, and must not bend it.

**12-24, 23:04** (`a568769e-f1d5`: "You can land all proposed changes. These LGTM. … The rewrite should get to work on these as well."):

- Draft 247, purpose 9: "When you report on your work, say what you decided and what is open. Never reassure the curator that nothing waits for them, that they need not look, or that you can take the decisions. Such words hide the defaults that you took, and the curator steers the project by seeing them." And for the push notification: "Say which go or answer the work waits on, if any."
- Draft 249, purpose 4: "Raise one subject of your own in a message, under the curator's name for it. Answers to the curator's points, and reports that this skill asks for, can stand beside it."

**12-24, 07:29** (`437ba9e4-efe7`: "You can land all proposed changes. These LGTM."):

- Draft 210, purpose 3: "Keep replies brief, no larger than the message asks for. When you start work that the curator ordered, write at most one line. If a message needs no answer, such as a usage or context screen or words to record, reply "noted"."
- Draft 211, purpose 10: "As a partner in the design discussion, form your position from the full context and from the cases that the design must serve. Do not form it from a rule's wording or the curator's last message. If you think the curator is wrong, say so and show why. Change your position only for a reason, and name it."
- Draft 212, purposes 16 and 20: the four parts of section 4 above, under "To ask for a yes to a POSITIONS entry, show in plain words, in place of the five parts". And: "Tell the curator of each change to POSITIONS in your next message. Say in a line or two of plain words what the entry now says and what that changes. Link the commit on GitHub for the exact words."
- Draft 231, purpose 21: "and each program or stage that came near its time or memory limit".
- Draft 232, purpose 2: "The same holds for the opening of a report that you link: have it corrected before you send the link."
- Draft 233, purpose 6: "Point to an earlier message by its time and a few of its words."

**12-07, 22:16** (`e807707a-8845`; `sources.md` gives his words in chat as "I have approved ALL drafted changes"):

- Draft 133, purpose 14: "The context's "why the design exists" comes from the archaeology that "The standing goal" asks for, and a leftover gets no fork."
- Draft 139, purpose 14: "Say whether the path to PLAN's next target needs its answer."
- Draft 137, purpose 21: "When a batch's record-landing workflow ends, or work comes to wait on the curator's go, send one chat message." "This holds over the rest of "Quiet times", also over the "." reply at a check-in. Without the message, the work waits and the curator does not know it." "Send a push notification (the PushNotification tool) only for a long run's end, a hold, work that waits on the curator's go or the model check's alarm."

**11-17, 06:23 and 06:25** (`16dc25c8-106b`, `bb8c181a-cce4`):

- Draft 39, purpose 15: "Give each decision a default, the option that stands unless the curator picks another. Never tell the curator to take it unread: each ask is how the curator learns what the decision changes in the tree."
- Draft 40, purpose 17: "If the curator asks to see a subject as a whole, give it in one message: what its cases share, then each fork with its options and your recommendation, with no separate ask for each fork."
- Refused, 06:16 (`60a155c0-1e09`): draft 38, which made the register full ASD-STE100, without contractions. "Rejected. Original wording stays." So "plain short sentences, with contractions, halfway to ASD-STE100" stands by his word.

**11-05, 11:13** (`8d131a68-8f0a`: "Everything as it stands is fully approved"), the page's version 10. The recheck of a disputed memory (purpose 11) and the content of a push notification came in with it. Their words have been changed since, by the coordinator.

**10-19, 23:32** (`c7498ba8-aa9f`: "Yes to both rules."): the minimum of messages while he is away (purpose 19). The rule is his. The wording was the coordinator's.

**11-02** (`874927ba-f3f9`, 07:07, "LGTM", and his comments of 20:50 to 21:26): questions in chat, not on a page; a button for each item; comments taken in small turns.

Outside this section, but close to it: draft 248, in "The curator's role and decisions", a launch told by its purpose and its cost first. The reader of that section has it.
