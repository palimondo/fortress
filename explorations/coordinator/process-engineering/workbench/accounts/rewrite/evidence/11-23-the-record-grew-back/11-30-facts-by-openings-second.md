# FACTS by its openings, 30 November to 4 December 2026

## The days, before the account was opened

**What brought it up.** FACTS had 348 entries and 441K characters, and the coordinator read it whole at a batch's landing, about 170K tokens. Every attempt to shrink it had failed. The last one, on 24 November, was reverted: shorter entries scored 32 and 33 of 36 on a test of decisions, against 35 and 36 for the old ones. On 30 November the curator asked an unskilled session why FACTS grows (5c76c187-a11e). A blind worker there suggested that only first lines be loaded. The curator saw that the entries already had a bold first sentence, and that Claude Code's own memory works by such an index (b7a7ea62-2a37). A study of 30 long entries found that the opening tells when the body is needed in 26, and that the body changes what a reader does in 19. So an opening is an index and no substitute. The curator decided: work from the openings, fetch an entry whole before use, and make one pass over all openings first (bc4dfa5c-8516).

**How it became a sorting.** The coordinator noticed that an entry with several subjects cannot have one honest opening (ab5ec915-1cdc). The curator agreed that this was the biggest fault, wanted splits and merges, wanted the old sorting map used and not a new one, and left the rules for openings to a pilot (bea83b07-20f1). On 1 December the curator put the order right: first split the ledger's rows, then the facts, then write the openings (db1993b9-c261). Splitting and opening are done in one pass for each chunk (123d8198-efd1, 308c827a-c5a7). The estimate of 15K tokens for all openings was wrong, since it counted 4 characters a token; it is about 25K (a65ddeab-eb1d).

**The form.** The curator asked whether an opening should inform or only entice, since a coordinator may take it for the whole (7f5507b5-7705). The answer that was taken: the rule to fetch closes that trap, not the opening. The opening states the main claim and nothing more, and the body has its parts in a fixed order (4ecca5ef-83ad, 4298fd40-2af2). Cut text stays in the entry's history (8abbc0df-6ae7). When the coordinator then designed new checks for the landing out of its head, the curator stopped it: find out why the existing workflows fail, correct them, prove them in a pilot, run the batch, and run the same pieces at every landing (b4bc5d41-b37a).

**The nights.** On 2 December 51 rows were split, and the rules were tried on 41 entries: 2 failures and 20 gaps, most of them about where a claim goes (b8f191d0-d3f4, 3253e3f6-15a6). On the evening of 3 December the curator gave the night to it, with Fable as judge, and added the rule that a claim which changes nothing for anybody may go (34c0ea93-d565, 04bc8f90-0936). A pilot ran twice, then eleven more chunks, each tested old against new before it landed. All twelve landed by 10:33 on 4 December (cf68d271-1bd3), after the week's limit had stopped the work for six hours.

**What the tests taught.** The one real loss came from cutting a few words that say whose a decision is, such as "the curator's to decide" beside a row. Readers of the new text then took the decision for their own or missed which work was theirs. The first judges had called this cut harmless; only the second run showed that every new reader lost the point and no old one did (`judge/R07-pilot-2.md`, section 3). Checkers also let numbers in openings pass twice, so a search by script has to find them. Round 2 put the words back and repaired most held entries (d4705f9d-4d77, bf39cd0b-d01f, cc3bdb25-3890).

**The end.** Asked whether two entries on how to cite should stay, the curator asked whether these are facts about Fortress at all (0466d550-9bcc). So rules of work left FACTS and belong only in skills. The landing's briefs got the same rules on the morning of 5 December.

**What came of it.** 332 entries, 434K characters: the file hardly shrank. The openings went from about 62K to 45K characters. The test of the whole gave 34 and 34 against 35 and 35, with no lost point traced to the new text. It cost about 54M tokens and 14M for round 2. The boot was not switched in these days, and nobody said so. On 5 December the coordinator still meant whole entries by "reading FACTS whole", and the curator had to say that the openings were the whole point (6418241e-0df6). Since then the boot reads all openings, and whole only the entries that decisions cite. The planner of batches was left out, though it chooses the facts for a briefing; that came out on 25 December (579ce972-fb2c). By the end of December FACTS had 529 entries and 991K characters, while an opening still had about 140 characters. The form of the opening held, the size of the bodies did not.

**What I would tell a successor.** Say first who reads the text and when, and switch that reader over as part of the work. Sort before you write titles. Test decisions with fresh readers on both texts, and compare the readers of each text before you call a loss a slip. Keep the words that say who decides.

## The account, held against the days

I read the account after the page above was saved, and checked its numbers, commits and test descriptions against the talk, the night's report, the judges' files and git. Nearly all of it holds. What follows is in the order of its weight.

**What it lacks**

1. **It does not say that the trap was never tested.** The curator's worry of 1 December was that a coordinator reads the opening and does not look further (7f5507b5-7705). The coordinator promised to measure just that: "does the reader fetch when the body would change the answer?" (4ecca5ef-83ad). In the trial the three readers of openings were told to fetch each entry whole before acting, so the trial could not show it. The account gives the fact ("as it had been told") and then concludes that mark and limit "had gained nothing". Under "What the test did not try" it names only the search among 330 openings. A reader who plans another index would take the danger for settled. One sentence there mends it.

2. **The rule about what belongs in FACTS at all is missing.** On the evening of 4 December the curator asked of F-112 and F-162 whether they are facts about Fortress or rules of our work (0466d550-9bcc). The coordinator had just recommended to keep them. Both left, eight more entries lost a rule of work, and the rule went into both skills the same evening. This is a decision of the curator's on the sorting, it came out of the night's own questions, and somebody who was there would look for it. If another account tells it, a pointer is enough; I did not look at the others.

3. **The end of the story is missing, and the open point reads as if it still stood.** "No step read the openings" is true for 4 December. On the next day the coordinator first made the boot read too little, then took that back, then explained that "reading FACTS whole" means whole texts, until the curator said that the openings had been the whole point (6418241e-0df6). The boot was changed that day (c3e01466ef). The planner of batches, who picks the facts for a briefing, got the openings only after 25 December (579ce972-fb2c, badc47b350). These are later days, so a clause is enough: when it was mended, and that the planner was forgotten. Without it a reader months later believes in a gap that is closed, and misses the best lesson, which is to name every reader of a text before it is rebuilt for reading.

4. **The price of not waiting for the second trial is not drawn.** The account says that the other eleven groups ran beside the second trial "to use the night". The second trial is what showed that the words on whose decision it is must stay. By then the others were written without that rule, and the first two had landed. So seven landed entries had lost the words, others were held for it, and a good part of the second round's 13.7M tokens repaired this. The account has both halves, in "course" and in "test", but does not join them.

5. **The curator's rule on method is missing.** When the coordinator designed new checks for the landing without reading the existing ones, the curator demanded: find why the existing workflows fail, correct them, prove them in a pilot, run the batch, and run the same pieces at every landing (b4bc5d41-b37a). The night followed this order. It weighs less here, since it was said of the orientation and the landing, and may stand in another account.

**What is wrong in it**

- The openings did not end at "some 47K" characters. That was the state after the twelve groups. After the second round, for which the account gives 332 entries and 434K characters, they had 45K. Nobody would act otherwise for it, but the three numbers should be of one moment.
- Step 5 says that an entry whose new text fails keeps its old one "and the rest of its group lands". Entries that had taken or given claims to each other were held together, seven of them in one case. Somebody who follows the step as written could lose a claim, against step 4's own rule.

**What it has that is not of these days' matter.** Nothing that disturbs. The last paragraph of "open", on rows with two defects, is at the edge, but the curator raised it that morning as a question about FACTS.

**What it has better than my page**

- The method as five steps, with F-59 and F-374 as examples. My page only tells that there was a form.
- How the test was made: situations written from the old text before the new one existed, aimed at what was to be cut, two readers for each text, a grader who does not know which is which. That can be repeated from the account.
- The three stages by which the harm of the cut words came out, and the reader who concluded that widening "is in my power". This is the strongest passage.
- The trial of the rules on 41 entries with what it showed about the old map, and the four forms of an opening with their numbers and the warning that the best one is an upper limit.
- That the false sentences came in through the checker's own proposals.

**The three things at the end**

*Would somebody who was there find the days again?* Yes. The question to the outside worker, the bold sentences, the order that the curator put right, the trap, "to the report", the night with Fable, and the words on whose decision it is are all there, in their order and with the right person for each. They would miss the evening of 4 December, when the rules of work left FACTS.

*What would somebody with the like work do differently because of it?* They would sort before writing titles, ask of each sentence which decision needs it, number the claims, let two fresh readers decide from each text, and compare the readers by text before calling a loss a slip. They would keep the words that say who decides. They would also check at the end whether anybody reads the new form. They would not learn that the fetching itself is untested, nor to wait for the trial's second result before running the rest.

*Grade: 4.* It is accurate, it can be used, and it needs a few sentences and not a new build.

*What in its build brought the shortfalls about.* The account is cut into matter, course, method, test and outcome. Each part is good by itself, but a cause in one part and its price in another are not brought together (points 1 and 4). "Open" is written from the evening of the last day, without a look at what became of it (point 3). And the story follows the night's report closely, whose figures and questions were written before the second round and before the evening's talk (point 2 and the 47K).
