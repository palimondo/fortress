# The days as the talk and the tree show them

Topic: what the two outside runs had left behind besides their programs, and the gap ledger on the evening of 8 September 2026. Written before the account was opened.

**What brought it up.** Three efforts had by then written microGPT in Fortress: the coordinator's own, a run by a Fable session that could not see our work ("blinded"), and Astra's, by another vendor's model. At 18:21 the curator had the blinded run's result brought into our tree and reviewed (`d39b3be9-12f8`). The reviews compared programs and articles. At 18:41, with that review still running, they asked for something else (`fc0ac720-7f15`): what did the runs leave besides the source and the report, can we go through it and add the new finds to our ledger, or must we read transcripts for it? "I want to extract that knowledge from them." They offered to get lost files out of Astra's container themselves. They also asked why the blinded run had used no workers: our instructions, or its choice?

**The answer, after 48 seconds of looking** (`fed8f302-068a`). The blinded run had left notes, a table of 15 gaps, 40 probes with the failures kept, and a command log, because its brief demanded them; no transcript was needed. Its brief had allowed delegation, and it chose to work alone. Astra's branch was incomplete: its `.gitignore` named an archive of early logs that was not on the branch. The coordinator proposed one worker, after the review, to merge the three sources into one ledger, with a mark on each row for how it is known, and no row without its reproducer run again. It waited for a go.

**The go** came at 19:14 (`f6a01c8c-e251`), with the news that Astra had now published the archive of 171 files. Astra had also corrected itself: it has no session transcripts, only logs, metadata, notes and source snapshots. The coordinator imported the tree with the archive unpacked (`81c1687790`) and launched an Opus worker at 19:16 (`4af1bfad-6b53`, `f1e538f1-6587`). Its brief named every source file, the order of authority (specification, library, source, probes), the columns and the marks, and said "No row enters on hearsay".

**The curator's objection.** In the same message they quoted one of the finds, that a subscript followed by `^` or by another subscript loses its argument. They did not understand it, but remembered that Fortress leaves some precedence undefined on purpose. Was this not an expectation from other languages? The coordinator checked the grammar and answered that the rule is for infix operators, and that `x[i][j]`, `x[i]^2` and `f()[i]` are all unambiguous, so the interpreter is at fault. Since that was only a reading, it told the worker to settle it from the grammar, the parser and a probe.

**A side note on fairness.** At 19:17 the curator passed on that Astra had been told to keep runs short, not to use a small model (`e10747b2-4411`). The blinded run had the same limit and checked the real model of 4,192 parameters; Astra chose a made-up one of 228. This went into the comparison as a note (`8be87655c7`), and the verdict stood.

**What came of it**, at 19:41 (`b206501a-5b21`, `b9c8ee33e5`): `explorations/fortress-gap-ledger.md` with 83 rows, a list of disagreements resolved, and a worklist ordered by rows closed.
- The objection was half right. `x[i][j]` and `x[i]^2` are a defect of the interpreter, and a worse one than anybody had reported: `m[3,7]^2` silently computes `(m[7])^2`. But `f()[i]` is a static error by the specification's own rule, so there the coordinator's answer of 19:16 was wrong, and it said so only as "too loose".
- Running the claims again changed some. Two were retired as false: the blinded run's that `do … end` cannot be a comprehension body (which the coordinator had passed to the curator as a fact at 18:42), and our own that the library can never call a user's `+`.
- One stayed contested (row 83, `nat`-generic functions across an API): the blinded run had kept no reproducer, only a time in its transcript.
- 54 rows were found by our work alone, 12 by the blinded run alone, none by Astra alone.

**Afterwards.** The next morning the two new runs' gap lists were to go in by the same rule. The curator then said that what they wanted kept above all was the process of exploration, the breadcrumbs, and that they doubted that strict re-verification paid off (`0e2a14da-3aef`, 9 September 06:33). The form of the ledger, with rows for what works beside rows for what fails, was the coordinator's own and was argued over until December. Rows 1 to 3 are fixed today (`f8b05668e`); row 4 stands as a design limit.

**What I would tell a successor.** Ask of a finished run what it learned, not only what it made. A run whose brief asks for a gap table, kept failures and a log can be mined the same evening. Run each claim again before it enters. And when the curator doubts a find, take it to the specification, case by case: neighbouring forms can have opposite verdicts.

# The account held against the days

I read the account after the page above was saved, and checked its statements in the talk, the merge worker's brief, the first ledger (`b9c8ee33e5`), its log, and the two runs' trees. I found nothing in it that is wrong. What follows are omissions, the weightiest first.

**What it lacks**

1. **Whose form this was.** "Method" gives the worker's seven rules as if they were settled practice. The sources show that the curator asked for one ledger of what the runs had learned, and that the columns, the marks and the classes were the coordinator's own, written into the brief. The curator was told of citation, reproducer, mark, finder and retired rows only after the launch (`f1e538f1-6587`), and of rows for things that work only in the final count (`b206501a-5b21`). That is the part with consequences: 20 of the 83 rows say that something works, and the curator objected to such rows later and had them closed on 28 December (`2a5d8ef7-bffb`, `94df3e10-4eee`). Somebody who was not there could copy rule 3, "It works, and ran", into a new list and repeat this. One sentence is enough: the form was the coordinator's, and nobody had asked for rows on what works.

2. **What each source yielded.** The account spends a paragraph on getting Astra's archive of 171 files, and never says what came of it. By the ledger's "found by" column, 54 rows come from the project's own work alone, 12 from the blinded run alone, and none from Astra alone; Astra is named in 8 rows, always beside another finder. I can't tell how far the worker read the archive. For somebody who plans the next run or the next merge this is the useful number: a run that writes its own gap table and keeps its failed programs gives rows, and a large archive of raw output gave none that the others had not found.

3. **The names of the marks.** Rule 3 describes the five states in words and leaves out their names (`POSITIVE-VERIFIED`, `NEGATIVE-VERIFIED`, `NEGATIVE-BOUNDED`, `CONTESTED`, `RETIRED`). The ledger still uses such names, so a reader can't connect the rule with what stands in a row. This is small, and the names fit in brackets.

The fairness note on Astra's small model (`e10747b2-4411`, `8be87655c7`) is not in this account, and need not be: `09-08-blinded-run.yaml` cites it. That the curator said the next morning that they cared most for the record of the exploration is told in `09-09-process-records.yaml`. I saw no matter that stands between these accounts and is told in none.

**What it has that is not of these days' matter.** Nothing. "Method" is long for what a reader needs: rules 2, 4 and 6 describe columns and sections that can be seen in the ledger itself. Rules 1, 3, 5 and 7 carry the lesson.

**What it has better than my page**

- It found that the head of the ledger claims too much. The head says that every row was run again, and the log holds no run of the programs named for rows 5, 41, 75 and 78. I searched the log for every program that the ledger names, and this is right. Nobody said it on the day. It is the best sentence in the account, since it shows that "No row enters on hearsay" was not fully kept even by the worker who was given the rule.
- It says why `m[3,7]^2` goes wrong, in words that need no knowledge of the code.
- It says that the eight findings were passed to the curator as facts before anybody here had run them, and then shows one of them falling. My page has both halves, but ties them less clearly.
- It explains why both runs had left so much: their briefs asked for it in the same words. I checked both briefs, and they do.
- It tells of the curator's reason for not knowing what Astra had committed, and of the `.gitignore` that would have hidden the logs here too.

**Would somebody who was there find the days again?** Yes. The question about what the runs had learned, the missing archive, the doubt about precedence and the split answer are all there, in order, and with the right weight. The curator's part in the doubt is told fairly: it was half right, and it led to the discovery of the silent wrong result.

**What would somebody with the like work do differently because of it?** They would look at what a run left before they ask for transcripts. They would demand in the brief that failed programs are kept, because row 83 shows what happens without one. They would run a claim before passing it on, and give a disputed reading to a check that may prove them wrong. They would also compare the log with the rows before they believe "every row was run again". They would not learn that the form of the rows needed the curator's word, nor which kind of source was worth the effort.

**Grade: 4.** It is correct and readable, and it teaches. Two added sentences, on whose form it was and on what each source yielded, would make it a 5.

**What in its build brought the shortfall about.** "Method" is filled from the worker's brief, and a brief gives rules without saying who decided them. So the field shows what was ordered and has no place for who wanted it. And "outcome" follows the coordinator's closing message, which counted rows by mark and not by finder, so the yield of each source was not asked for.
