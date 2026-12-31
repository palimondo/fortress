# The openings of FACTS, and the sorting of its entries by subject: 30 November to 4 December

## What these days were

**What brought it up.** FACTS had grown to 348 entries and 441K characters, and the coordinator read it whole at the first batch landing after each boot. Every attempt to shrink the entries had been refused or had cost right decisions. On 30 November the curator ran an experiment with a coordinator that had no skills loaded. The blind worker of that experiment, asked to defend its size limits, dropped its cap on entries and proposed instead: load only each entry's first line, fetch the body on demand (8e64d697-606f). The curator saw that every entry already had a bold first sentence, and asked whether Claude Code's own memory works in this way (b7a7ea62-2a37). It does: an index is loaded, and the topic files are read when needed (27d52bcc-e92b).

**What a first sentence can do.** A Sonnet worker labelled the sentences of 30 long entries. In 26 of them the opening told, fully or in part, when the body is needed. In 19 the body held a condition or a second claim that changes what a reader does. So an opening serves as an index and not as a substitute (27d52bcc-e92b, 0d7ba7f5-29e4). The curator decided on this ground: the coordinator works from the openings and fetches the whole entry before it acts or briefs; one pass makes the openings fit for it; the same demand goes to the writers and the cold read (bc4dfa5c-8516).

**Why sorting came with it.** An entry was born as what one task found, so it often held several subjects, and one sentence cannot honestly index four subjects (ab5ec915-1cdc). The curator wanted splitting and merging, no separate "mode" for openings, and the sorting map of 24 November recovered, not reinvented (bea83b07-20f1). They also corrected the coordinator's order: first split the ledger rows that hold several defects, then the facts, then the openings (db1993b9-c261). On 1 December the two agreed on one pass for each chunk, with the opening written last (308c827a-c5a7).

**What the sentence has to say.** The coordinator's first draft wanted the path, the main limit, a mark for open defects and search words in it. The curator disliked rules made in isolation and asked for a test on real openings (bea83b07-20f1). Their real question was how to keep the coordinator from taking the opening for the whole (7f5507b5-7705). The answer: the rule to fetch guards against that, so the opening only has to say which entry bears on the question. It states the main claim in the subject's own words and nothing more (4ecca5ef-83ad, taken in 4298fd40-2af2).

**The trials.**
- 2 December, on 41 entries, one reader: no form of the sentence made it safe to act without the body (claim alone 2 of 38, claim with its main limit 14 of 38). Added search words answered every lookup (38 against 27), but the reader who judged had written them. A letter for the path added nothing (`resort-rule-test-2026-12-02/evidence/REPORT.md`, section 3).
- Night of 4 December, the pilot of 30 entries: readers who began from the openings scored 19, 19 and 20 of 21, readers of the whole new entries 19 and 19, readers of the old 20 and 20. The mark and the main limit gained nothing, so both were dropped. Each reader had been told to fetch, and was given the entry numbers. So the trial shows that openings plus fetching lose nothing. It does not show that a reader finds the right entry among 330 openings. The judge named this as a different test (`overnight-2026-12-04/evidence/judge/R03-reader.md`, sections 1 to 3), and I found no run of it.

**The sorting itself.** The curator gave the night and its tokens to the coordinator, with Fable as judge, and added that a claim which changes nothing for anybody may go (34c0ea93-d565, 04bc8f90-0936). Thereby the test took the place of the page that they had wanted to read before the rest ran (3253e3f6-15a6). All twelve chunks landed. A second round on 4 December repaired most of what had been held back (cc3bdb25-3890). FACTS went from 348 to 332 entries and from 441K to 434K characters; the openings went from 64K to 48K bytes. On the whole of FACTS the old text scored 35 and 35 of 36, the new 34 and 34, with no lost point traced to a cut (32274a5c-807f).

**What was learned on the way.**
- The few words that say whose a decision is ("which the curator has not decided") look like filler and are not. Where they were cut, new readers took the decision for their own. In one chunk the loss did not show until a second test (bf39cd0b-d01f; `evidence/judge/R07-pilot-2.md`, section 1).
- A claim moves only to an entry whose opening would lead a searcher to it, else it gets an entry of its own. The map was right about subjects, and often wrong about what may go out.
- Where one row holds two defects, an entry that points to it can turn false when one is fixed. Four such places were found after the night (1b43fb27-0490).
- The curator asked whether F-112 and F-162 were facts at all. They were rules of our own work. Since then FACTS holds facts of the language and its tree, and rules of work go to the skills (0466d550-9bcc, 2cd9b7df-480c, 5f804d7d-e039).

**Where it stood on the evening of 4 December.** The form was in both skills and in the landing workflow. But the purpose of it all was not reached: the coordinator skill still said to read FACTS whole at a landing, and the boot read no openings. Nobody said so in the night's report or among the open asks. It came out on 5 December, when the curator noticed the size of the context (15c192df-793c). The coordinator then changed the wrong read, the 49 entries under the decisions, and took it back (2cd376aa-cc0d). Only after the curator's anger (6418241e-0df6) did the boot read all openings, and the cited entries whole (`c3e01466ef`).

**To a colleague who takes this over:** load openings to find, fetch to act. When you change a form for a purpose, change the step that uses it in the same piece of work.

---

# The two accounts held against these days

"The first" is `11-30-facts-by-openings.yaml`, of which only the part up to 4 December is judged here. "The second" is `12-03-facts-sorted-by-subject.yaml`. I read only these two, so what I call missing may stand in another account, above all the split of the ledger rows.

## What they lack, the weightiest first

1. **The openings were never tested for what they are for, and the first account does not say so.** It reports the trial of 4 December as if it had tested an index. In that trial each question already quoted the few entries that it needed, by number and opening, with the command that prints the rest (`tools/record-test/fill.py`, option `--openings`). No reader had to find an entry among 330. The judge called this "a different test" (`R03-reader.md`, section 3), and I found no run of it. The account also gives "in all 38 with the words for a search" without its limit: the same worker had written those words, knowing each entry, and called the count an upper bound. Somebody who builds the next index would take finding for proven, and it is the open question.

2. **The rule by which a claim gets its place is missing from the second account, whose subject is the sorting.** A claim moves only to an entry whose opening would lead a searcher to it, and otherwise gets an entry of its own. The first judge drew this from the case of F-59, where the map put a claim under an entry in which nobody would look for it (`R03-reader.md`, section 2). F-422 came out of it. This rule ties the sorting to the openings. The account says only that the map gave "a place for each" claim, and that the map was wrong for 12 of 41 entries.

3. **The second account does not say that its purpose was still unmet.** It begins with "The coordinator was to read FACTS by the openings" and ends with other open points. On 4 December the coordinator skill still said to read the whole text at a landing. The switch was the seventh and last step of the plan (`record-consolidation-plan.md`, "The order he set"), and neither the night's report nor its ten questions to the curator name it. Only the first account tells that nothing read the openings, and it does not say that the step had been planned and then dropped out of sight. That is the lesson for like work: the last step of a plan, the one that uses the result, belongs in the report of what is open.

4. **How the form was found is told as a result, without the question behind it.** On 1 December the curator asked whether an opening should inform or only entice, and feared that the coordinator would take it for the whole (7f5507b5-7705). The answer was that the rule to fetch closes this trap, so the opening needs to say only which entry matters (4ecca5ef-83ad). The first account has the rule, but not that it answered this fear. The curator would miss this conversation most. A stranger who doubts the bare form would not see what was weighed.

5. **The order was the curator's correction.** The first account says "So the rows of the gap ledger were split first". The coordinator had advised to write the openings first and to split rows only as they came up. The curator showed why that cannot work (db1993b9-c261, da2fc9f3-6b51).

6. **An entry that points to a row with two defects turns false when one of them is fixed.** The curator asked about this on the morning after the night (8598b5aa-7e02), and four such places were found (1b43fb27-0490). The rule of one defect a row then went into the tool. Neither account has it, though it is the reason for splitting rows before facts.

7. **Why the two earlier tries at shorter entries had failed** is left out of the first account. The readers of the shortened entries decided worse (32 and 33 of 36, against 35 and 36), and the curator refused the form. The second account gives the scores, but only as a comparison at its end.

## What stood between the two and is told in none

The first account goes from the experiment to the finished form, and the second begins on 3 December. Between them lie the talk of 1 December, in which the rules of the re-sort were agreed point by point, and the night of 2 December, in which 51 rows were split and the map was refreshed. Each account uses results of these two days without saying where they come from. The second says that "the map of November" was brought up to date and that rules were tested on 41 entries, but not whose rules these were: the curator had taken them on 1 December (4298fd40-2af2).

## What does not belong to these days

The first account's `first_try`, `done`, `worked` and `open` tell of 5 and 6 December. They are outside my part. The last two are about the size of the boot as a whole, such as the held list, and not about openings.

## What they have wrong

I found no false number and no false event in what I checked: the scores, the sizes, the two runs of the trial, the held entries, the two openings with numbers, the two false sentences.

## What they have better than my page

- The second gives the seven conditions, the steps, and the rule that a claim may stand twice and never nowhere. With these somebody could run such a consolidation again. My page only says that it was done.
- It tells how a lost point first passed for a slip of the reader, and why two readers for each text were needed to see the cut behind it.
- It has the two false sentences that came in through the checker's own proposals, and that a script finds a number in an opening where a checking agent let it pass. I had left out both.
- It gives the cost, and that the limit of the week stopped the runs without harm.
- The first tells plainly where the number 600 came from, and why cutting was not the way.

## The three questions

**Would somebody who was there find the days again?** Mostly. The coordinator would know the night of 4 December at once. The curator would know the experiment and the idea, but would miss their own part on 30 November and 1 December: the fear of the trap, the corrected order, the refusal of rules made without examples.

**What would somebody with the like work do differently?** They would keep the opening to one claim, make fetching the rule, trace each lost point over two readers, keep the words on whose a decision is, and source every proposed sentence. They would not know that finding an entry by its opening is untested, nor by what rule a claim finds its place. After the second account alone they could again finish the rewriting and forget the step that uses it.

**Grade: 4** for the two together; 4 for the first in its part, and 4 for the second. They are true and usable, and the points 1 to 3 can be mended in a few sentences.

**What in the way they are built brought the gaps about.** One matter was cut in two by its product, the boot here and the record there, so what joins them fell between: the rule of place, the dropped last step, the talk of 1 December. The fields ask for method and result, and so a question of the curator's turns into a rule without its reason. The field `test` stands only in the second account. The first has its trials inside `method`, where nothing asks what a trial did not test.
