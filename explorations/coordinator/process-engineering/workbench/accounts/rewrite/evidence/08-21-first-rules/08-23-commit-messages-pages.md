# The commit messages of the clean series, 23 August 2026

## My page, written before I opened the account

**What it was about.** The coordinator's workers were rebuilding the upgrade of the toolchain (JDK 8 to 25, Scala, ASM) as a clean series of commits on the branch `clean-ladder`. It was to replace `main` and be read as a historical exhibit. The workers wrote test times, plan step names and "re-apply of SHA" notes into each commit message.

**What brought it up.** In the morning the curator had commits squashed three times over as they saw them on GitHub: two spec commits that "should have been one" (fa11b6f6-3e75), and a fixup of the `.gitignore`, with "non need to track history of omissions" (482ca594-e7a8). In the same message they announced one last pass over all messages before the branch is renamed to `main`, because they are "full of irrelevant process notes". The workers were to go on as they did. The coordinator put the pass into the checklist as step C2 (e4c8db06-5a09).

**The tags were forgotten.** Tags for each step had been agreed on 21 August (822d6085-b3b4, 70a4b1b4-9cb6, a53411a9-59bf) and stood in the README plan, but not in the checklist. When the last step was green (e32968a9-c8f6), the coordinator offered only the message pass and the rename. The curator recalled the tags themself, said that they come after the rewriting since they point at hashes, and asked for the new messages as a document for review, and whether steps should be merged (37219f2b-c3f7).

**Three revisions.**
1. Revision 1 (d6c2b132fc; 15 rewritten messages, about 3,970 words; 21 commits to 19) took out timings and step names, but kept a paragraph on the test result in each message. It came as a path in the repository. The curator was on the phone: "You need to present it" (09df7b68-b68c). The protocol already said so. It was then published as a page.
2. The curator gave the reader to write for: somebody who examines the repository as a historic exhibit, wants to see what was changed, and nothing of the process (6a239e87-2ce2). Revision 2 (c50820244e, about 3,340 words) moved every test record into the tags' messages. But it was still long, and the curator said: "you think you are writing books"; essentials of what happened and why; nineteen commits are too many; why are there empty commits? (992976d5-f400). The coordinator proposed five merges and dropping the two empty commits, which gives 14 (c40abfcf-b05b).
3. On the way to revision 3 (e722de2b6f): `ladder/*` became `modernization/*`, since "ladder" is an internal name (e15f5fb7-5312, 6203a250-9a14). Bodies are no longer broken at 72 characters, which had been habit and looked broken on the phone (a92c4972-7b24, 3acfdb3d-1a82). The migration of 2018 is named nowhere, after two rewordings had missed that point (5e277818-9e0c, 50829f27-91ea). The curator was angry that agreed things got lost at compactions, so the coordinator wrote the settled points into the proposal (15184110-dba4, 0400fcb7-ac1b). A question put only as "19→14" and "E5" was not understood and had to be asked again in full (228d40f7-0f7b, bdd1944a-0c17). The curator agreed to the merges, on condition of reading the result (1ce06cf4-e006).

**The last reading.** Twice the curator objected to a passage, the coordinator reworded it, and the curator then asked whether it belongs there at all; each time it was deleted. First the sentence on `\providecommand`, which explained what the code shows (15f7a021-6a16, ebcc35cd-073f, 674ba0e2-61cd). Then the paragraph on jars in the Scala 2.13 commit, which retold the diff and a checksum check and held no "why" (a070ed65-7323, 77c6bdb6-2129, 4e11099a-f7c5). Otherwise "the compressed descriptions are generally excellent". A question about the same macros led to a real fix: Steele's arrows in place of invented labels, folded into the spec commit (e9ac1788-033d to 16ee76bf-fb9c).

**What came of it.** Approved at 17:25 (bfdb02f8-b43b), replayed and force-pushed by 17:31: 14 commits, about 2,100 words in all, tip `8332bd34fa`. The diff from the old tip shows only the four files whose change was approved (94449d5a-1169). In the evening the curator was startled that `jdk11`, `jdk17` and `jdk21` point at one commit (b94fb48e-7b61). It had stood in the page's table and in the message on revision 3, but not in the chat list of names which the curator remembered (47f5d585-fe93, cda7a387-c203). After an explanation they found it good and took the oversight on themself (8629e1b4-d27a). The container cannot push tags, so a script was left for the curator. The eight tags were made on 2 October and are on GitHub. I found `clean-ladder` still as a branch of its own, and its tip is not in `main`.

**What I would tell a successor.** Write for the reader of the history: what changed and why. Test records go into the tag. What the diff shows is left out. If the curator stumbles over a sentence, ask first whether it is needed, and only then how to word it. Show the whole result on a page, and say consequences such as shared tags in the chat too.

## The account held against these days

The account is `episodes/08-23-commit-messages.yaml`. It tells the rewriting of the messages truly and in the right order. I checked its figures against the three versions of `c2-proposal.md`, and they fit. The four points below are in order of weight.

**1. Its end is out of date, and a reader would be misled.** Under `open`, two things are "left for the curator to do": to push the tags, and to rename the branch to `main`. The curator pushed the eight tags on 2 October (fb94990c-5aaa). The branch was never renamed: work went on that same evening on the old line, and `origin/main` still descends from it. `explorations/coordinator/lineage.md` and the correction at the head of `c2-proposal.md` say so. Somebody who was not there would look for the 14 commits in the history of `main` and not find them, or remind the curator of tags that exist. The account should say that the series stands on `clean-ladder`, tip `8332bd34fa`, and is not the project's history.

**2. The tags are nearly missing, though they made two of the day's incidents.** The account has one sentence: the test results went into the messages of eight tags. It lacks the following:
- The tags had been agreed on 21 August, and the coordinator left them out of the checklist. The curator had to recall them after the coordinator had called the series complete but for the messages and the rename (37219f2b-c3f7). They come after the rewriting, since it changes every hash.
- "Ladder" in their names was a private word that an outside reader could not decode, so they became `modernization/*` (e15f5fb7-5312, 6203a250-9a14). This is the same lesson as that of the messages.
- After the force-push the curator was startled that three tags point at one commit: "What?!?" (b94fb48e-7b61). Joining two commits had brought it about. The coordinator had said it on the page and in the message on revision 3, but an earlier chat list gave eight names and no commits, and the curator remembered that list. In the end they found it good (8629e1b4-d27a).

Somebody who was there would miss this evening. Somebody with the like work would learn from it to show the effect of a merge on the tags beside the question about the merge.

**3. The title says too much about the cause.** "Only a limit on the length halved them" fits the total, 30,000 to 15,000 characters. But the same step brought 19 messages down to 14. By the account's own numbers a message shrank on average from about 1,600 characters to about 1,100, which is a third. The curator also set no measure: they said "trim it to the essential descriptions of what happened and why it happened" and "keep it short" (992976d5-f400). A reader who takes the title as the lesson would put a number of words into a brief. What worked was the question what a passage tells the reader, together with fewer commits. `method` 4 tells this correctly, so only the title and the word "limit" need mending.

**4. Two smaller things of the review are missing.**
- The curator had to say twice that the migration of 2018 is not to be named. The coordinator first reworded the mention (45c9628d-6506), and the curator answered "You don't seem to be getting this" (5e277818-9e0c). It is the same fault as the two in `method` 5, wording mended where the matter should go, and it makes that point stronger.
- The coordinator asked for approval with "19→14" and "E5 content change", and the curator could not tell what was being asked (228d40f7-0f7b). Asked again with each pair and its reason, it was answered at once (1ce06cf4-e006). For somebody who prepares such a review this is useful.

**What it has better than my page.**
- It finds the cause: the plan itself had the rule that messages "carry the full reasoning (they are the project log)", and the plan for the new series added the test results. I had only seen that the workers wrote such messages. I checked the rule in both plans at `d9ee1a3ddb`, and the briefs of the two workers that it names. This is the most useful part for a successor, because it says where to put the remedy.
- It says that the rule for the next commit message went into no standing text. That still holds: `committing.md` in the `fortress-repo` skill asks for the reason of a change, but says nothing of leaving out the process, nor of line breaks.
- It gives the size at each step, which shows what each remark of the curator's brought about.

**Nothing in it is foreign to these days.** The changes in four files are told in one short paragraph, which is enough for this topic.

## Three things at the end

**Would somebody who was there find the days again?** Yes for the messages: the phone, the exhibit's reader, the "books", the jars paragraph are all there. Not for the tags, neither the forgotten step nor the startled evening.

**What would somebody with the like work do differently?** They would decide before the work starts where the record of the work goes, and keep it out of the messages. They would write for a named reader, show the full text on a page that a phone can read, and ask of a criticised sentence first whether it is needed. They would not learn to keep the tags on the checklist, or to show what a merge does to them. They could also take the branch for the project's history.

**Grade: 4.** The core is right, its cause is found, and it can be used. It needs a current ending, a short passage on the tags, and a title that does not rest on a limit.

**What in the way it is built brought this about.** The account is built round one fault, process notes in messages, with `wrong`, `why` and `method` all serving it. The tags are another thread of the same review, so they appear only as the place where the test results went. `open` was written as things stood on the evening of 23 August and was not held against what came later. The title had to put the whole story into one cause, and so it dropped the part that the merging of commits had in it.
