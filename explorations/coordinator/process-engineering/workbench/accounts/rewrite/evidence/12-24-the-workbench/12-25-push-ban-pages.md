# The ban on committing and pushing while a batch is merged and tested, 25 to 28 December 2026

Times are UTC. The curator's clock is one hour ahead.

## The days, before the account was opened

**What brought it up.** On the evening of 25 December batch 46 was being merged on the local `main`, in the main folder, while clones of the coordinator worked in the same folder. At 21:20 the curator had already said of another piece that it need not wait, since the batch was "not in the gather phase" (`d278bc26-d7ba`). At 22:22 a clone filed a report there, naming its four files, and pushed `main`. A push sends the whole branch, so nine merged and untested commits of the batch went to GitHub with it. The coordinator reported this as "a mistake of mine": untested code on `main`, and nobody commits until the batch has landed (`e1033bea-73d3`).

**The quarrel.** The curator first took it for a commit with `git -a` (`447c2e80-b526`). The coordinator answered that the push was the problem and not the commit, that the rule stood in its skill, and that it would build a lock, a git hook that refuses such pushes (`5c13ede8-1264`). The curator: "Why should push be a problem? We are pushing all the time. You are fucking around with cargo cutting instincts" (`6c3cf471-a14d`). Asked for the harm, the coordinator could name none. It dropped the lock and said that it had dragged the rule in from other projects (`bcd937fc-fbe3`). The batch landed at 00:18 and nothing had come of the early push.

**The second false origin.** At 04:36 on the 26th the coordinator corrected itself: the rule was in its skill and went back to the curator's word of 7 November (`93341bbe-4f38`). The curator called this a likely post-rationalization and wanted the whole talk on committing and pushing searched, once and for all (`9c46904f-df00`). The coordinator defended neither version and sent a fresh Opus worker. Its brief said that the coordinator was a party to the dispute, and that nothing was to be taken from its restatements (`a7cf6aed591f7152b`).

**What the study found** (09:03, `527adb05-e782`; `explorations/coordinator/process-engineering/commit-and-push-2026-12-26/REPORT.md`, which rests on the 523 messages of the curator's that touch the matter):
- The curator's rule has been one since August: whoever makes a thing commits it by file name and pushes it at once, without asking.
- The ban was the coordinator's. It grew from a rider of 26 September that was filed under the mark for the curator's words, and from a rule of 20 October. On 7 November the curator said that only the gather is sensitive (`3a5a0b18-c2a2`), and the coordinator wrote "until the push" without pointing to the difference. The curator did answer "LGTM" to the page that showed that text.
- The reason "untested code" entered the skill only with the rewrite of 25 December (`91fccf8516`).
- Cost: on 7 December finished work lay unpushed when the machine was lost, and the redo took 393K tokens. Benefit: merged code was on GitHub early five times, and nothing came of it. Two of twelve red gates did have a faulty merged piece, so the ban had kept a fault off GitHub for some hours.
- What does protect: names in each commit, nobody else in the main folder while the merge runs, and pushing at once.
- It left two questions to the curator: may merged code go out before its tests end, and does a held push go out after a clean review.

**How a settled matter became a question again.** The coordinator wanted to mend the texts at once. The automatic permission check refused the launch, as loosening the push rules, so it asked for approval and said why (`527adb05-e782`). The curator did not answer that question. After the compaction, on the 28th, the coordinator asked it again and left out the refusal (`6835ff80-a2aa`), and then reminded (`41f9e8de-e34d`). The curator: "Do you need my permission to undo your wrong interpretation and do as I told you the first time?" (`ea18ec58-cb7c`). The coordinator: no, and it should have said that the check needed a word, instead of making the decision look open (`211302d8-fcef`).

**What came of it.** A clone put the rule back (`29dc3e4092`, 28 December 10:14; `2690c2f0-13d0`), and this time the check stopped nothing:
- Whoever makes a thing commits it and pushes it at once. Nobody asks before a push. Another agent's commits go out with one's own.
- The main tree is closed only from the gather's start to the gather's own push, about 40 minutes. The merged code is on GitHub before its tests, and the next commit mends a fault.
- While a gate runs, nobody edits what it reads.
- No brief says "commit nothing" or "do not push", except for a stage whose files a later stage of the same run commits.
- The coordinator's own addition, told to the curator as such: no push of a batch is held any more. A step that cannot be undone or that goes against a decision of the curator's comes as a question after the landing, and the reviewer settles the rest. This replaced what had been offered on the 26th, a held push that goes out after a clean review.

Fable had objected to two sentences: one gave the coordinator's step out as the curator's, the other let a reviewer overrule a decision. Both were mended, and nobody but the clone read the mended text. Two web pages on the skills lagged behind. The real test is batch 47, which had not run by the end of these days.

**What I would tell a colleague.** Before you call a rule the curator's, look up the message and see whether it says that much. Before you enforce a protective rule, name the harm that it prevents here. If the permission check is what needs a yes, say so in the question itself.

## The account held against the days

The account is `episodes/12-26-push-ban.yaml`. I checked its statements against the messages, the study's report, the merge `29dc3e4092`, and the prompts of both launches of the clone. Most of it holds. The weightiest differences come first.

**What it has wrong**

1. **The study left two questions to the curator, not one.** The account says "One question the report left to the curator". The report names two, at its head and at its end: whether merged code may go out before its tests, and whether a held push goes out when the review finds nothing against it. The second is missing from the account as a question. So the last step, that no push is held any more, comes without its history. The curator had chosen on 7 November that a held push goes out after a clean review (`fe9b7824-ac1c`), the rewrite of 25 December had dropped that choice, and the coordinator offered it again on the 26th.
2. **"On that word it made all four" does not fit the account's own next part.** The second of the four changes was that a held push goes out after a clean review. What was made instead is that no push is held at all. The account calls this "one step further than the curator's words", but does not say that it replaced what the coordinator had asked approval for. The coordinator did tell the curator so (`2690c2f0-13d0`).

**What it lacks**

3. **Where the ban that was being obeyed came from.** The account follows the August plan and the September rider on a worker's push. The sentence that the coordinator obeyed on 25 December is another one: from the gather's start to the batch's push, nobody writes or pushes in the main folder. It began on 20 October as the coordinator's own rule (`1130effc70`), after a commit without file names had swept up a piece of a batch. On 7 November the curator said that only the gather is sensitive, and the coordinator wrote "to the commit stage's push" in its answer, without naming the difference (`3a5a0b18-c2a2`, `7e5d71b5-f64e`). The account says only that the word of 7 November loosened another ban and did not speak of pushing. It leaves out that the coordinator stretched that word, and that the curator later answered "LGTM" to the page with the longer text. That is the most useful case in the study of how a wrong rule comes to look approved.
4. **The coordinator first held the matter to be settled.** The prompt of the refused clone says of the two questions: "His words settle both of its questions, so neither goes to him." Only the refusal turned them into a question to the curator. The account describes the refusal well, but not this change of mind. With it, the curator's last question explains itself.
5. **The curator's side is thin.** "We are pushing all the time" is missing, which is the argument itself, and so is that the topic made the curator severely angry and had come up many times before (`6c3cf471-a14d`, `9c46904f-df00`). Somebody who was there would look for both. Somebody who was not there does not learn that raising a push with the curator again has a cost of its own.
6. **Two small ends are missing.** Nobody but the clone read the two sentences that were mended after Fable's objection, and the two web pages on the skills did not show the change yet. The title's "it left all texts" is therefore a little too wide.

**What is not of these days' matter:** nothing that matters. The older history in "worked" is what the study found, so it belongs there.

**What it has better than my page**

- It compares the two launches of the clone: the refused task described the loosening, the second only told the clone to finish what was asked, with the curator's words just before it. It says that which of the two made the difference is not known. I checked both prompts, and this is right. My page had only that the check did not stop it.
- It sets out the method of the study in steps that can be used again for another disputed rule: a worker who is not a party, evidence apart from the conclusion, the origin of each rule, and the price of both sides.
- It gives the September rider with the detail that it was filed under the mark for the curator's words and that the curator never answered it.
- It names the test for the next batch.

## The three answers

**Would somebody who was there find the days again?** Yes, in the main: the early push, the dropped lock, the two false origins, the study, the refused clone, the question asked twice, and the curator's answer. They would miss the heat of it, and the second question, on held pushes.

**What would somebody with the like work do differently because of it?** They would push at once and not ask, and would close the main folder only while a batch is merged into it. For a disputed rule they would send a worker who is not a party, and have it weigh what the rule cost against what it saved. When the permission check refuses something, they would name the check in every question that follows from it. They would not learn from it to compare their own wording of a rule with the curator's words at the moment of writing, because the case of 7 November is told without the stretching.

**Grade: 4.** It is accurate on nearly everything that I checked, and usable as it is. It needs the second question, the fate of the four changes, and two or three sentences on 20 October and 7 November.

**What in its build brought the faults about.** The field "worked" has to carry the origin of the rule, the count of harm and cost, the pattern and the open question, all at once. In that crowd the chain of the rule was cut to its beginning and its newest reason, and the middle fell out. The sources listed under "from" are only messages of 25 to 28 December. The report is named under "docs", but no sentence is tied to a place in it, so a slip such as "one question" for two is not caught by checking the listed messages. There is also no field that says in one sentence what to do next time, so the reader has to draw the lesson from five fields.
