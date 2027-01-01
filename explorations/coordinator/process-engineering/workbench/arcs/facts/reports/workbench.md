# FACTS: how we keep what we have found out about Fortress

Written from the talk between you and the coordinator. Square brackets name the sources: parts of `arc.yaml`, and messages. All dates are of 2026.

## How the file came about

You asked for a report after each exploration, so that nobody searches for the same thing twice. Soon there were so many that nobody knew what we knew, and some were wrong. On 24 August the coordinator wrote that a Fortress program cannot declare its own Σ, and later workers were told this as a verified fact. You did not believe it. A worker who had not heard the claim made such a program run in 19 minutes. [began]

On 15 September you objected that the coordinator repeated what you had both discussed before. So it made FACTS, the file of what we know about Fortress. [a-file-read-at-each-start, 7ca6ac37-3ed6]

## Why the file grew

In a batch several workers change Fortress at the same time and cannot all write into one file. So since 17 September the coordinator told each worker to hand in the fact that the change "earns". You later read this word as a condition. The workers had read it as a duty: in 288 pieces of work, none had handed in nothing. So when a repair made whole arrays print, FACTS got a fact about it, though anybody would expect that. [a-fact-for-each-change, c60274bf-42c7]

Facts also hardly ever left the file. When a gap in Fortress was closed, nobody asked whether its fact was still needed. On 24 November the coordinator named its instruction as a cause, but did not change it. A month later the file had more than doubled, to 955,000 characters. [a-fact-for-each-change, asked-whether-anybody-needs-it]

## What we tried

In September workers four times moved outdated text into a history file. Within days the batches had filled the file again with new facts, and these were not outdated. [clean-ups-by-what-is-old]

From 2 October the instruction asked the workers for a few hundred bytes for each fact. A piece of work then added some 1,500 characters to the file, where it had added 5,000 before. Six days later the batch's instructions were written anew. The new text still asked for "a few lines", but the number was gone, and the facts became longer again. You heard of this loss on 24 November. The number was not put back. You wrote that day that a long fact is no problem in itself, and that only all facts together can be too long. Later you wrote that a limit must be soft. [a-few-hundred-bytes-each, 20669c34-1651, 41d5414f-5012, 5713c0ea-260e]

In October workers shortened the whole file, from 302,000 to 90,000 characters. In a test, readers decided as well as before. But many facts could be understood only by somebody who knew the talk. So they were written anew and became longer, which you accepted. The batches also brought new facts. Six weeks later the file had 427,000 characters. [the-great-cut-of-october, entries-that-read-alone]

You wanted a workflow that repeats after each batch what had worked in October. So in November the record landing was built. It corrects what a batch has made false in our files, but it does not make FACTS smaller. Still the coordinator put it in the place of your order to clean FACTS before each batch. You learned this on 24 November. [the-record-landing, 3f9b2a73-f8b6]

On that day the coordinator had the file shortened again. It showed you a sample of the new texts, but it put five of the twelve parts into the file before you had judged the sample. You refused them, and the old text was restored. Too much meaning was lost. Some facts had been cut because the workers' skill says the same, but the skill is written from the facts. [a-cut-without-a-yes, 2eb68b05-8293, 41d5414f-5012]

On 25 December your questions led back to the instruction of September, and it was changed. A worker who found out nothing now writes "none". Another worker enters the facts. This worker asks whether somebody would go wrong without the fact, and asks again when the gap is closed. In batch 46 six old facts left the file, and only one of 15 new ones was refused. But the workers of that batch had begun with the old instruction. The next batch will be the first to start with the new one. [asked-whether-anybody-needs-it]

## How a fact reaches the one who needs it

In September workers took wrong decisions, although our files held the right answer. You proposed a briefing. The planner, who prepares a batch, lists for each worker the facts, decisions and gaps to read. [facts-by-name-in-the-briefing]

When the batch's instructions were written anew on 8 October, the planner was no longer told to list facts. Only facts about our test tools were meant to go. A worker had got 7 to 13 facts, and now got 0 to 4. You learned this on 25 December, and that night the instruction was mended. [facts-by-name-in-the-briefing, 8debdaa8-109a, 075240c7-4ad9]

From 20 October the coordinator often started without reading FACTS. It was to search the file instead, but often did not. In 398 messages you had to correct it 19 times on things that a look would have shown. When it had read FACTS and your decisions, you had to correct it only 2 times in 202. Since December it reads the first sentence of every fact at each start. [searching-in-place-of-reading, first-sentences-as-an-index]

## How orders got lost

Since October we have the clarity workflow. It compares each sentence of a fact with its source and corrects it. On 5 November the coordinator's skill was written anew, without the sentence that says when to run this workflow. The coordinator forgot the workflow until 25 December, when you sent it to search. Then the workflow found misleading sentences in 11 of 16 facts. [entries-that-read-alone, sources-read-again]

The limit for a fact's length and the facts in the briefing were lost in the same way. Whoever wrote the instruction anew did not compare it with your orders. [a-rewriting-held-against-the-orders]

## What we should do

- Before a new instruction replaces an old one, a second reader compares it with your orders. [a-rewriting-held-against-the-orders]
- What the coordinator has to read is a fixed step of its start. It seldom follows a rule to look something up. [a-step-and-not-a-rule]
- Each fact keeps its number, and only one script writes the file, so every reference still leads to its fact. [numbers-instead-of-copies]
- A claim that comes only from reading the code is first tested by a small program. [a-run-before-it-counts]
- We do not clean the whole file again while so many new facts come in. [a-clean-up-does-not-last]

## Three questions for you

1. **How shall the coordinator start after a compaction?** Its skill orders a long start: your decisions whole, the facts under them whole, and the first sentence of every other fact. On 29 and 31 December you ordered a short one: only the titles of the decisions and the first sentences of the facts. It saves some 85,000 tokens. But the coordinator may act against a decision if it knows only the title. Shall the short start become the rule? [a9765526-469f, 5c378e72-43fd, fa93023f-6476]
2. **When may a fact leave the file?** In November you said that facts record what a model would not expect. By that, the fact that whole arrays print could go. In December you said that surprise is the measure only for a chapter of the workers' skill. So this fact could stay. Today a fact leaves when its gap is closed and nobody would go wrong without it. The coordinator chose this. Do you agree? [2eb68b05-8293, 93b84af5-eac7, 97044892-6ca5]
3. **Do facts that are only about Java belong in FACTS?** One says how a coming Java version lays out arrays in memory. That holds for every Java program, but we need it to make microGPT fast. In FACTS the planner sees it. Otherwise it stands only in a report. [da25b3bb-219c]
