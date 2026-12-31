# The rewriting of the parts of `fortress-repo`, 8 and 9 October 2026

## The days, as I read them before I opened the account

**What brought it up.** `SKILL.md` had cost the curator about four hours of comments for 8K characters, and 133K characters of the skills remained (6e826e3e, 6 October). So the coordinator had drawn a list of eight questions ("lenses") from the comments, and a writer had applied them to all of `fortress-repo` on the evening of 6 October. That pass dropped two defaults, which the coordinator put back (e023802f). On 8 October batch 11 waited for good skills, and the curator could not review every part by hand.

**The first extraction failed.** A Sonnet worker extended the list, on the coordinator's brief, to 14 lenses, 12 "moves" and 34 instructions. The curator read the page and stopped it: a single remark about the word "stop" had become a rule (b25999d6), and he was "super scared" to let a writer run on it (1ebfb7fc, 12578c57). The coordinator found the fault in its own brief: it asked for kinds of comment with examples and dates, so it got a catalogue; the purpose stood in one line, and the five tasks under it pointed elsewhere (eb2907f7).

**The second one held.** The new brief asked one question: which few principles, applied by a writer, give text that he would not need to comment on? The model was the accepted `SKILL.md` and what each comment had changed in git. The limit was one page, without history, and the worker was told not to read the failed page. A Fable worker wrote seven principles, each with its reason and a pair of texts, marked and accepted. The curator found them safe (ce278632). One part, `tests-running.md`, was rewritten as a trial, and an outline said what goes into which part.

**He read the parts on testing and building, and stalled.** He asked what "track", "compileAll", "grammar" and "entry" mean (85d98b30, 5c4d8a86, f7e02397, eb415162). Three things came of his questions:
- *The tool was mended in place of the text.* He asked why the skill explains an odd default when the runner could behave as expected (db7e650c). The suites now build first, and the caches stay unless the implementation changed (f7d948c5). Pinning the tests to one thread, which he met in the text, was called a blind spot and given up: both suites passed at four threads (291b1375, 044f0fdb).
- *Cold reads came before his reading.* He had to remind the coordinator of them (a3011980). The first found 12 passages that would send a worker wrong (816e5837). A second, after a section on the two layers of code, found all four workers' plans right (4872bdc9). Still he stalled in that same section.
- *The cold reader was questioned.* He asked why it had not raised his points, and whether he wanted too much detail (638e7fd3). Resumed and asked six open questions without hints, it answered with low to medium confidence, and said that three of its four workers would lose something without the facts (80f5a9c1 in worker a615b4d2, 604ac84b). A reader fills a gap from its own knowledge and does not notice. From then on each cold read also lists what the reader had to assume. The next one listed 20 things, nine of them harmful (5855ba7b).

**What stands in the top file.** He asked which knowledge every worker must have and which can wait for a trigger (29347461). The test: if a worker in any area would go wrong without it, it stands in `SKILL.md` (7feec5dc). So `SKILL.md` got "How a program runs". Of two passages he said: a sentence each may stay, paragraphs go to `compiler.md` (57332bd5). He then approved that section and the three parts, one by one, between 20:58 and 21:30.

**The night.** He was falling asleep, and gave the rest away with "the best version of the process that we have" (f033fa0a). He asked that his three approved parts go through the same pass too, and that Fable compare them with his versions and make a synthesis (01958ba0, f38bbd0b). Sixteen writers, one to a file, had the standing brief, the principles and the outline, and read the whole skill first; what belonged elsewhere they handed to one consolidating step. Then came three cold readers, one fixer, and the comparison: 22 agents, 4.26M tokens, 21:35 to 23:36 (ea6dd9eb). Two of the three approved parts had got worse in places and were mended. The points that would change a rule's meaning went into a note for him, each at its default (`explorations/reviews/fortress-repo-rewrite-points.md`). Batch 11 started five minutes later.

**The next morning.** He read on and found what the night had not seen. "Say whether the other path has the same defect" could send workers fishing (caf57d79); the review of batch 11 found no fishing, and the sentence was narrowed (6cd763fc). `library.md` said that extensions which only the model program needs belong in the library, the very thing he had refused on 20 September (dcc76e6c); an archaeology of his words was needed, by Sonnet and then again by Opus, since the citations still did not sound like him (6411525a). The rest of `library.md` he approved (d7172e60). Late on 9 October he asked whether the skill had helped the batches (1860a962). The answer, `skill-effect.md`: agents learn less often how to run things; the lower cost comes from the new workflow, not from the skill; and an agent reads 4K to 39K tokens of parts.

**What I would tell a successor.** Ask for the reasons behind the comments, few, with pairs of texts, and never for a catalogue. Try them on one part. Let a cold reader say what it assumed, and ask it openly. When a passage is hard to explain, look first whether the tool should change. A rewrite in the night can turn a rule of the curator's into its opposite, so rules that carry his decisions need a check against his words.

---

## The account held against the days

I read the three accounts whole and judged the parts that the task gives to these days: `10-05-skill-rewrite` (all of it, with the try of 6 October), `10-05-cold-read-of-skills` (from the second read on), and `10-08-reports-into-the-skill` (its paragraph "failed"). Together they tell the days well. Nearly all that I checked holds: the numbers of findings, the sizes of the skill, the times, the faults of the first brief, and what Fable mended. Their content can stay; what follows are the gaps.

### What is lacking, the weightiest first

1. **What the night's rewrite broke, which came out from the next morning on.** The account ends with "the new text of all sixteen went in unread", as if nothing were known of the result. Two things were known by the morning of the 9th:
   - *A rule was turned against the curator's word.* Before the night `library.md` said: "Put extensions into this library itself, never into a separate library tree of our own." After it: "Put each extension into this library, outside the compiler's files. This includes an extension that only the model program needs." The curator had refused just that on 20 September (dcc76e6c). The writer of that file reported no point for the curator, although its brief asked it to name each changed meaning. The cold readers could not see it, since they had only the skill. The comparison with the old text covered only the three approved parts. The sentence stayed until 16 November (`aa37099570`), although the coordinator had proposed on the 9th to mend it at once (dcc76e6c, 9f648cbb).
   - *An approved text was changed after its approval.* The curator accepted "How a program runs" at 20:58. At 23:30 the step that mended the cold readers' findings moved a sentence from `compiler.md` into it, "say in your report whether the other has the same defect" (`9a9c30d95`). `SKILL.md` was not among the parts that Fable compared. The curator met the sentence at 04:01 and feared that it would send workers searching in the other path (caf57d79). The review of batch 11 found that no agent had gone there because of it, and the sentence was narrowed (6cd763fc, `7b3226bb2`).

   This is the most useful lesson for somebody who plans such a night: cold readers find what is unclear, and not what has become wrong. Each file needs a comparison of its rules with the old text and with the curator's decisions, and not only the files that he has read. The curator would miss it too, since most of the talk about the skill on the 9th was about these two sentences.

2. **That his questions changed the tool and not only the text.** Over "before a suite, run `ant compileAll`" he asked why the skill should explain an odd default, when the runner could behave as one expects (db7e650c). So the suites now build first, and a build keeps the caches unless the implementation changed (f7d948c5). Over the line that pins the tests to one thread he saw that the suites never ran Fortress in parallel. He had them run at four threads the same day, and both passed (291b1375, 044f0fdb). For him these were the strongest moments of the afternoon. For a successor they give a step that no account names: if a passage is hard to explain, ask first whether the thing it explains should change. The account on cold reads mentions "a change of the same day" which made a trap, and does not say that it came out of this reading.

3. **The answer to its own open question.** The account says that it "was to be seen in climb batch 11" whether the skill makes workers better. The curator asked for this on 9 October (1860a962), and `coordinator/process-engineering/skill-effect.md` answers it. Batches 8 to 10 had run with no skill at all. Afterwards agents read much less source to learn how to run things (254 calls, then 60). The tokens written fell by 15%, by the new workflow and not by the skill. An agent reads 4K to 39K tokens of its parts. A reader with the same work before them would weigh the effort of such a rewrite by these figures. One sentence and the path are enough.

### What stands between the accounts

- The test for what belongs in the top file is told only under "failed" in the account on reports. Whoever rewrites a skill opens the account on the rewrite, and finds there only that a section was missing. The test is the rule that such a reader needs most when making an outline.
- The one afternoon and evening is told three times, each time from another side: he stalls, a section is written, he accepts. The order between them has to be put together by the reader: principles, trial, outline, three parts, first cold read, second, his stall, the six questions, the section, the third read, his approval, the night. In particular the account on the rewrite gives the outline as step 4, after the reading of the three parts. It was launched at 15:10, before them, and it was fitted to the new section afterwards.
- That the first set of fixes from the cold read was lost with the container at 16:50 and done again stands in none. It changes nothing for either reader, and may stay out.

### What is wrong or can mislead

- `10-05-skill-rewrite`, "worked": "no principle had asked for one", said of the picture of how a program runs. The second principle, as the account itself gives it, says "first the concepts, then the steps". What was missing was a check whether the concepts that a part rests on are explained anywhere at all. The account on cold reads says this rightly.
- `10-05-skill-rewrite`, "when", and the two others end on 8 October. The talk on the rewritten text went on to the morning of the 9th, and the question about its effect came late that evening. The end date helped to hide the first gap.
- Outside my part, but on these days: `10-08-reports-into-the-skill` gives as the curator's rule that "knowledge reaches a worker if it stands in the part that is loaded at that moment". Those are the coordinator's words (76632ace). The curator had doubted that naming a file makes an agent open it, and had asked for an occasion and a cheap way to read it (b9f73373, 94389008).

### What does not belong to the matter

Little. In the account on the rewrite, the discussion whether the writer of 6 October broke its brief or followed a contradiction in it takes four sentences. The contradiction is real, I found both lines in the brief, but one sentence would carry it. In the account on cold reads, the `NoSuchMethodError` trap is told down to the five commands; that a trap lay between two parts, of which each held one half, is the point.

### What the accounts have better than my page

- They say why the cold readers missed the frame, twice and clearly: a reader fills a gap from its own knowledge, and a question for unclear passages finds what the text says badly and not what it does not say.
- They give the method of the cold read so that one could repeat it: the kinds of worker, the cost of a wrong guess, the order of the findings.
- They say what the new brief asked, that a principle must explain several comments, and that the comments without a principle were to be listed. I had left that out.
- They saw that the skill did not become shorter, with sizes that I could confirm: 77K, 108K and 126K bytes without the file of sources.
- They name the contradiction in the brief of 6 October, which I had not seen.

## In the end

**Would somebody who was there find the days again?** The 8th, yes: the refusal of the catalogue, the seven principles, the stall over the part on building and the relief of the evening are all there. They would miss the two moments in which their reading changed the build and the test runs, and all of the morning of the 9th.

**What would somebody with the like work do differently because of it?** They would brief for a few reasons and not for a catalogue, and would keep the writer from reading the catalogue. They would try the principles on one part, have a cold reader list what it assumed, and plan the night with one writer to a file. But they would also trust that night too much. They would not know that it turned a rule into its opposite and changed an approved text, that nothing in the workflow could notice this, or what the rewrite brought in the end.

**Grade: 4 for the account on cold reads and for the paragraph on the top file, 3 for the account on the rewrite, 3 for the whole.** What is there is right and useful. What is missing is the outcome, and the outcome would change what the next reader does.

**What in the way it is built brought this about.** The story of the rewrite stops at the commits of the night, so "worked" and "open" were written from the state at 23:36 and not from what was known a day later. The cut by topic did the rest. The build and the test runs count as another matter, so their origin in this reading fell between the files. And the test for the top file went to the account in which it was said, not to the one whose reader needs it.
