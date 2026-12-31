# Time from feel, 23 to 26 September: the days, then the account

## The days

**What brought it up.** On 23 September the curator compacted the coordinator at 05:24 UTC and asked for a calibration (4721d980-3f7e). In its next answer the coordinator called his usage figures "your figures yesterday morning" (66027b51-3f96). He had sent them at 03:57 that same morning (b421be82-b442), 90 minutes before. He asked what the protocol says about its orientation in time (b57a2a2a-1254). The coordinator read the clock, found that no rule existed, and offered one: a time is read from the clock and the timestamps, never inferred from a compaction or from memory (980c528b-034a). It was the second such slip at a boot. After the compaction of 18 September it had called work of the same day "yesterday", and he had remarked on it (c0f6021a-fc07). That remark was quoted in a post-mortem and never became a rule (53a73a5d-0ab3). He had been "pretty sure" that it had (4aa0d239-8651).

**One rule, written twice in six minutes.** He was angry and answered: "you just don't talk about time" (33acc0a1-9a2d). The coordinator took that literally and wrote a ban into POSITIONS (`11cabfe4ff`, 05:34) and the protocol (`fb1735b1c4`, 05:36): no "yesterday", no elapsed intervals, only the times of check-ins. He rejected it (3af04d68-67d9, 05:38). To say when a batch will probably land is fine. What he forbids is "casual remarks about time that are incorrect", such as "yesterday" for things that are minutes or hours apart. He also wanted a wording that is not lawyerly and does not make the coordinator avoid time at all costs. The second wording (`eca9e9d45e`, 05:39; 015c5d7c-63ad) stood through these days: Claude has no feel for elapsed time, and a compaction feels like a night's sleep. So an event is never placed in time from feel. Where the time matters, Claude reads the clock and the record's timestamps and says the time. Otherwise it names the event and leaves the time out. This is close to what the coordinator had offered before the ban. He did not comment on it again. Ten minutes later he took back his anger about something else, the length of the calibration (c3ffd404-d435).

**What happened to it in use.**

- *Clock times to him were good.* Check-ins came in UTC and his local time. Batch 4 was announced for 4.5 to 6.5 hours (d8c3691e-b241) and took 5 h 33 min (d25fa933-d997). When he doubted that a review had really run ("the timing shows just few minutes", 81096580-4e21), the coordinator answered from the workers' transcripts: 01:07:32 to 01:28:46 (6f56f378-231e). That is the rule at its best.
- *Elapsed time from feel went on in chat.* On 24 September it wrote "an hour ago" about its own message of 17 minutes before (909b154a-34ff, about 56fbd28a-2477), and again about a proposal of 6 minutes before (434d9474-c017, about 83593f08-6a5c). I found no sign that either of them noticed. "This morning" and "tonight" also stayed in use, mostly rightly.
- *Times written into the boot note were guessed.* From 24 to 26 September there are 18 commits that only, or mainly, put such a time right. Most were off by one to five minutes. The largest were 84 minutes (17:07 for 18:31, `319772530b`), 33 minutes (`9becf354c1`) and 28 minutes (`38c852349c`). The coordinator told him of it twice (677a39ec-29ba; b026a480-bbd1, "four times today").
- *Why it recurred.* In the calls that I opened, `date -u` stood in the same Bash call as the note's text. The text, with its time, was thus composed before the clock's answer came, and a second commit had to mend it (5d7e47d2-373b, 1190bc59-b996). In other calls the script took the time from `date` itself and put it into the text (486ba4b3-c88c on 25 September, a90c36c0-5662 on the 26th). Those needed no mending, but the habit did not hold: the last correction is of 19:59 on the 26th (`50b47a7488`). That this is the cause is my reading of the calls. Nobody said it in these days.

**What came of it.** A rule in the protocol, § 3 and the watch-list, and an entry in POSITIONS. On 27 September the protocol was rewritten and the rule shrank to "Time is read from the clock, never placed from feel" (`9e7d12c753`). For the work, two things remain. A ban spoken in anger was meant more narrowly than it was said, and the coordinator could have asked or kept its own first proposal. And knowing the rule did not stop the slips: a time was right when a command put it into the text.

## The account against the days

I read `tmp/rewrite/account/09-23-time-from-feel.yaml` after the page above was saved. The page stands as I wrote it. Where it was wrong, that is said here.

**1. "In the talk the rule held" is wrong, and it is the account's main conclusion.** It stands in the title ("kept the talk right"), in the course, and in the outcome ("The rule was enough for what is said to the curator"). It is true that no wrong "yesterday" came up again. But three other placements from feel went to the curator, and nobody put them right:

- 24 September, 01:38 UTC: "what I said an hour ago" (909b154a-34ff). It had said it at 01:21, 17 minutes before (56fbd28a-2477).
- 24 September, 06:45 UTC: "I proposed the handover and boot-note gardening an hour ago" (434d9474-c017). The proposal was of 06:39, 6 minutes before (83593f08-6a5c).
- 25 September, 21:31 UTC: "the two size probes you stopped on Wednesday" (3122bf4b-22bf). They were stopped on the 24th, a Thursday (cdd92abc-25c1, a0081bc2-afa4). My own page lacks this one.

These are the kind of remark that the rule forbids: minutes told as an hour. For a reader who was not there this matters most, because the account tells them that knowing the rule is enough in chat and that only the note needs a command. The days show that knowing it was not enough in either place. What the days do support is narrower: launches, landings and check-ins, for which it looked at the clock, were given rightly. The curator's silence shows only that he did not object.

**2. The method covers the time of writing, and one correction shows its limit, which the account leaves out.** The account says of the entries whose time a command put in: "None of these times had to be put right." That holds for the inserted times. But the entry of 12:24 on 26 September (3ebeed28) had its own time inserted and still held a second time typed from feel: Astra's limit "resets about 16:00 UTC". Fourteen seconds later that was put right from the curator's message (`9954e34bc2`, "from the record, not from feel"). The account's list of commits lacks this one. It would be the best example for the method's last paragraph, which says that the time of another event stands in the transcript, but gives no case and no command for looking it up. `workbench.py --grep 'WORDS' --short` finds it.

**3. Smaller.** The account says that the eighteenth correction lies "inside another commit" and does not say in which, so nobody can look it up. Its list has 17 commits.

**What I checked and found right.** The 90 minutes behind "yesterday morning"; the two wordings and the times between them; the three largest errors, 28, 33 and 84 minutes, all behind the clock; that each correction followed within 20 seconds; the two false "clock read at the commit"; the uncorrected 16:41 in `8a83030679`; the three wrong times after the compaction on the evening of the 26th. I counted 42 commands that name the boot note and take the time from the clock, against the account's 41 entries, which is no difference that matters.

**What it has better than my page.**

- It saw that the curator's own condition, "when you have no idea what it is", came between the two commits of the ban and did not get into the rule. That explains the wrong first wording better than my remark about his anger.
- It shows that inserting the time was in use on the morning of 24 September, before the first typed error, and was lost again and again, mostly at compactions, because no summary carried it. I had its first use on the 25th, which was wrong.
- It gives the command itself. My page only describes it.
- It has the sizes of the errors right. I wrote that most were off by one to five minutes, and passed over one of 8 and one of 14.

## The three answers

**Would somebody who was there find the days again?** Yes. The slip, the ban, its refusal and the row of corrections in the boot note are all there, in order and at the right weight. The curator's anger is missing, which is no loss for the work. The curator would perhaps object to one sentence, that the talk was right from then on.

**What would somebody with the like work do differently?** They would let the command put the time into a note, and would not take a `date -u` in front of a typed time for a reading of the clock. They would also check a rule made from an angry sentence against its condition before writing it down. But in chat they would trust themselves, because the account says that the rule was enough there. They should instead look up the time stamp before they write "an hour ago" or name a weekday, or leave it out.

**Grade: 4.** The course, the method and the evidence are sound. One false conclusion has to be changed, in three places: the title, the paragraph that begins "In the talk the rule held", and the last paragraph of the outcome. The three cases above belong there, with `9954e34bc2` in the method.

**What in its build brought this about.** The account is built on a contrast, talk right and note wrong. For the note there was a trail to count, since the corrections are commits. For the talk there is none, because nobody corrected it. It seems to have been tested by the word of the first slip, "yesterday", and by whether the curator complained. That is my inference from its wording. A search for "ago" and for the names of weekdays, held against the time stamps, finds the three cases.
