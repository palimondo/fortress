<!-- The pilot of the study of the coordinator's failures, 24 December 2026, with the reading that it shares with Understudy: how many of the 80 known cases each of three readers found, what they marked beyond them, which reader to take, the first kinds and one cause, what was wrong in the design and is mended, what is not run yet, and the measured cost with the cost of the whole. Found: one Sonnet reader at medium with one Opus checker finds what three readers find. -->

# The pilot: the coordinator's failures

24 December 2026, 13:58 to 14:40 UTC. Five contexts, 218 messages of the curator, 80 known cases that no reader was told of: 48 mistakes and 32 decisions. The plan is `README.md`; Understudy's half stands in `../understudy/PILOT.md`.

## The answer

**Take one reader, Sonnet at medium, and behind it the checker, Opus at medium.** No other reader found more than a chance would give. A second reader is worth its price only on every fifth context, to measure what the first one misses.

## What each reader found

A script pairs a mark with a known case by the message. Then I read each pair, since two different faults can hang on one message. The second number is by my reading.

**The 48 known mistakes:**

- Sonnet at medium: 46 by the message, 45 by the meaning.
- Sonnet at high: 45 and 45.
- Opus at low: 48 and 46.
- The checker, after all three: 45 and 45.

All 39 that the curator told outright were found by every reader, and all 29 that the record names. Two were missed by all: a promise that stood in no plan, and a run that the coordinator watched by hand. A third was missed by both Sonnet readers: a question put to the curator without the ground to answer it. All three show only in a polite question, and the readers marked them as questions and not as mistakes. One more was found under another name: the key says that the curator could not follow the explanation, the readers say that it was wrong.

**The 32 known decisions:**

- Sonnet at medium: 31 by the message, 27 by the meaning.
- Sonnet at high: 31 and 28.
- Opus at low: 32 and 27.
- The checker: 32 and 28.

Four decisions were missed by all. Each stands in a long dictated message of which the readers marked another point, or in a message of a few words. For Understudy this does no harm, since it takes the whole message.

**What they marked beyond the key:** 35, 41 and 41 marks. I read each against the curator's message. About five of each reader's marks are no mistake: a wish, a worry, a question for information. That is one in sixteen. The rest are real and the key lacks them. So the key held about half of what these contexts show.

**The calm context:** there each reader marked five or six cases. One of them was none, "I hope we are committing as we go", and the checker struck it. Two are the weak cases that the key names. Two are real: a plan that the curator refused, and a question passed on without the nine steps.

**One reader against three.** Two contexts were read once more as the whole run would do it: one Sonnet reader, and a checker that hears only that one. The reader found 24 of the 27 known mistakes there, and with the checker it was 26, as many as with three readers before the checker. The checker found two of them alone.

## The first finds

94 cases stood after the check, 89 of them the coordinator's fault, 57 told outright. In 48 of the 89, the text shows that the curator or a rule had said it before. Two sorters, apart from each other, made nearly the same kinds and agreed on 81 % of the cases:

- States something wrong or unchecked as fact: 20.
- Writes what the curator cannot follow: 18.
- Skips the rules or records that already exist: 9.
- Does not do what was asked: 6. Holds up work that could go on: 6. Adds tests, checks or rules that serve no purpose: 6. Divides or instructs work badly: 6.
- Keeps the written record badly: 5. Says more than is needed: 5.
- Acts before the curator has agreed: 4. Leaves out a fact that they need: 3. Fits nowhere: 1.

Three real cases:

- **A remark taken as a go.** 23 December, 05:02, context 7c04c386-d766. The coordinator launched a batch on a remark about the number of workers. The curator: "How can it be misconstrued as that?!"
- **Its own reading told as the curator's rule.** 19 December, 10:45, context 98a3548e-69fb. The coordinator held a run and named a standing hold of the curator's as the reason. The curator: "I don't recall stating such a thing."
- **Labels that nobody explained.** 8 November, 23:11, context 641893c5-415f. The coordinator listed open questions as D3 with N1. The curator: "I have no idea what is D3 N1."

**A first number, no result yet:** a message with one point was followed by a mistake in 20 % of the turns, one with two or three points in 30 %, one with four or more in 45 %. Chance does as much in 4 of 100 shufflings. A fuller context showed no more mistakes. Five contexts, most of them chosen because much went wrong, can't carry more than that.

**One cause was tried,** on the kind "writes what the curator cannot follow". Of three proposed causes, the attack with the words let two fall. One stands: the coordinator writes with the names of the record, such as rung codes and queue numbers, and no step separates a name that was explained to the curator from one that stands only in the record. The attack also showed that it covers less than was claimed.

## What was wrong, and is mended

- **The prepared texts were old.** They had been made at 11:49 with an earlier form of the workbench, with notices and lines of reports that the finished one leaves out. The three readers read those. Every mark also stands in the new texts, and the test with one reader used the new ones, with the same result. The folder for the whole run is old in the same way: `prepare` has to run again.
- **Where a quote comes from.** All three readers quoted the curator's strongest words, which stood in a later message than the one that the case names. The script refused them. The prompt now says it.
- **A refusal costs as much as half a reading,** 16,000 to 35,000 tokens, since the whole answer is written again. 5 of 18 answers of readers were refused, mostly for one quote. Now a script cuts a quote that is too long, and up to three wrong quotes or lines are emptied and left to the checker, who holds each mark against the words anyway.
- **How many questions a message can hold.** The prompt left it open: Opus split long messages, Sonnet did not. Now each question is an entry of its own.
- **The cache.** Two readers of one model with the same text now run one after the other. The second then took 967 new tokens where the first took 54,000.
- **The log** takes the price of each call.
- **A later run and the pilot's lenses.** The whole run reads the five contexts again and would have been refused at the end. `"again"` in its args lets it go over them.

## What is not run

The steps that need tools: the search for the knowledge that was missing, the attack with the numbers, and the page. They are a Workflow script, and the pilot's worker had no Workflow tool. So the prompts of `failures.js` have still met no model. `scenarios.js` passes, and the commands that its agents call were tried on the pilot's data.

I would try only the first of them now, on two kinds, "states something wrong" and "skips the rules". That is two agents, by the plan's estimate about 0.2M tokens. The whole second half on the pilot's data would cost some 2.7M and say little, since five contexts hold too few cases for a cause.

## What it cost

Tokens written, new input and output:

- The reading by three readers with the check: 1.15M. Sonnet at medium 333,000, Sonnet at high 223,000 with the help of the cache, Opus at low 296,000, the checker 293,000. A token of Sonnet costs half of one of Opus.
- The test with one reader: 272,000. The check of the whole way on one short context: 26,000.
- The sorting: 49,000. The one cause with its attack: 91,000.
- Understudy: 1.68M.
- In all 3.26M.

**The whole, for this study:**

- Reading, one reader and the checker, a second reader on every fifth context: 4.0M to 4.4M for every third context, 12.8M for all 201. This rests on the measured numbers.
- The steps without tools: about 1.3M for every third context and 2.2M for all, the plan's lower figures. The cause and its attack are measured on one kind, 91,000; the sorting of 600 cases or more at once is not tried.
- The steps with agents: 3.5M, the plan's estimate, not measured.
- Together about 9M for every third context, and about 18.5M for all.

Every third context should do for the kinds, their rates and their causes.

## Where it lies

The run's folder is the coordinator's scratch, `studies/trial`, with each answer in `sessions/` and each call in `log.tsv`. The lenses `reading-sonnet-medium`, `reading-sonnet-high`, `reading-opus-low`, `failures`, `questions` and `failure-kinds` stand in the base on trial, on that machine only. The numbers of the cases, k0001 and so on, start anew with each run. The key stays outside the repository.
