# The report and the record

## What every report holds

Your brief says where your report goes: a file that it names, your final message, or both. If it names no file, your report is your final message.

A finding is something that your work learned about the tree or the language, and that the record does not hold yet. Examples: a defect, a behaviour that departs from the specification or from a decision of the curator, a measurement. What you did along the way is not a finding, for example the files that you read or edited. Your transcript keeps that.

A fact is a finding that is an established property of the language or of the original tree, such as its specification, library, implementation, build or test harness, or a measurement of them, and that later work builds on. A defect also gets its ledger row, and a fact about it may cite the row.

A point to report is a kind of change or finding that the curator wants to review. Your brief names its points to report. Examples: a changed line of a test that the team wrote, a checker edit inside a change to the library, a changed line of the model program.

Put each of these that you have in your report, in this form, whatever else your brief asks for:

- **Defects.** Each defect that you measured, and the test or ledger row that records it (`tests-writing.md`, "How a defect is recorded"). Also each defect that you read in the code and could not reproduce, with its file:line and the words "no run shows it".
- **Sentences of the specification made false.** Each sentence of the specification that your change makes false, quoted with its file and line. Such a sentence says what walk or the compiled path does. It stands in a `\revision` or `\note{}` box beside a passage, in an entry of Appendix I (`Specification/appendices/changes.tex`), or in the front matter (`Specification/fortress/preamble.tex`).
- **Decisions.** Each choice that you made among alternatives, as a decision apart from the findings: what you chose, the alternatives, and the evidence, cited. If no decision of the curator covers it, say so, and say which reading you acted on. A decision left as a line inside the findings counts as not made.
- **Points to report.** Each point that your brief names and the work reached, with its evidence, also one that only part of the work reached.
- **For FACTS.** Each fact that your work established, in the hand-over form of "Writing to the record". If your brief let you write FACTS, give instead the number of each entry that you added or rewrote. If your work established no fact, write "none". A rule of how to do a task, such as how to cite or what to check before a run, is not a fact: list it under "Rules for the skills". If a property of the tree implies such a rule, hand over the property here, and the rule there.
- **Commands.** Each command that you had to work out because this skill does not give it, with what it does.
- **Rules for the skills.** Each rule of how to do a task that your work learned, with its evidence.
- **Questions for the curator.** If something needs the curator's decision, list it as a decision not taken, in the form that `exploring.md` gives. The reader of your report brings it to the curator. Do not choose which of your items anyone reviews.

## At a point to report

- If the work reaches a point to report, do what the brief says for it. For example, a brief can say that a defect in the code is recorded in a ledger row and not repaired.
- Then finish the work.
- If a step cannot be undone, or would change a decision of the curator, report it instead. List it as a decision not taken, with its alternatives.

## Timings and citations

- Name the machine with every timing: `nproc`, the CPU, the boot time (`uptime -s`), the load at start, the JDK, `FORTRESS_THREADS`. For the CPU, give the `model name`, `cpu family`, `model` and `cpu MHz` lines of `/proc/cpuinfo`. Set a timing beside an earlier one only where both name the same CPU lines and boot time. A timing that names no boot time is comparable with none. Only a pair of timings taken in one run measures a difference.
- If you take a measurement again because the code changed, say what changed.
- In a report, cite the tree at file:line, and quote results, two to five lines, each with its command. Never cite a file under `tmp/`.

## POSITIONS and FACTS

POSITIONS and FACTS describe the present: no dates, no names of who found what, no "corrected" or "superseded" notes. The history of each entry is in `POSITIONS-history.md` and `FACTS-history.md`, beside them. When your work needs the detail of an entry, print the report section that it cites (`$T 'doc:PATH#HEADING'`, below). Read its history only when the tree disagrees with the entry.

Each entry is one line that starts with its permanent number: `F-87` in FACTS, `P-48` in POSITIONS. An entry holds one subject: its claims answer one question and change together. Never add a fact to an entry on another subject. A FACTS entry opens with a bold title: the fact as it stands now, in the words that a title query for it (`$T 'WORDS'`, below) would use. The rest of its line gives the fact's limits, the rows of its defects, its evidence and the report section that holds the detail. Cite an entry by its number. If the reader must know what the entry says without printing it, add the first words of its title in quotes: F-87, "The first words ...".

## The gap ledger

The ledger's rows are the bug reports that the work fixes. A fix of a row starts with its reproduction, written as a test (`tests-writing.md`).

A row is one line of eight cells, at most 1,200 characters, in the table of a topic section. It keeps its number for good.

A row holds one gap. A new gap gets a new row, even when it is in the same code as another row's gap: never add it to that row as a note. If a row that your brief gives you holds more than one gap, split it with `split` (below). Report any other such row under "Defects".

Cite a row as `R-307`, as an entry is cited as `F-87`. Write a list of rows out in full, `R-523, R-524, R-525`, never as a range: a search for `R-524` does not find a range.

In a row's specification cell, cite the passage that the gap departs from. A row points to the specification, never the other way (`specification.md`, "Changing the text: the revision form").

- Its status is one of seven words: `POSITIVE-VERIFIED`, `NEGATIVE-VERIFIED`, `NEGATIVE-BOUNDED`, `CONTESTED`, `RETIRED`, `FIXED`, `DUPLICATE`. The last three close a row. The row template (below) defines each.
- Its class is a kind and an area, such as `implementation gap (checker)`.
- The earlier text of a changed row is in `explorations/fortress-gap-ledger-history.md`.

Read the ledger only through the queries below: it is too large to read whole.

A row states its gap as it stands now. A note adds a fact. If your work changes what a row says, write the row's whole new line with `rewrite` (below), not a note that tells the repair.

The heading reader of `ledger.py` does not expand the specification's `\Trait{X}` macro. So a row that names a library trait's section cites `Specification-1.0-frozen/` by line.

## Reading the record

Read only the slice of the record that you need. This tool prints whole entries, in parts of bounded size:

    T=explorations/coordinator/tools/facts-extract.sh

- `$T 'F-87'` prints one entry by its number, and `$T 'P-48'` one of POSITIONS. `$T 'F-87+'` adds each entry and row that F-87 cites. It also adds each entry and row that cites F-87, and each line of every other tracked file that cites it, but counts only the lines in the history files and transcripts. `$T 'history:F-87'` prints its history. Run one when your brief or a note cites an entry by its number.
- `$T 'positions:WORDS OF A TITLE'` prints one of the curator's decisions. Run it before you choose among ways to do something. If several titles hold the words, it names them.
- `$T 'WORDS OF A TITLE'` prints each FACTS entry whose bold title holds them, and `$T 'section:HEADING'` every entry of a FACTS section. Run one before you investigate a behaviour of the tree, and when your brief or a note names an entry. These queries and `positions:` read titles only: before you write that the record does not hold something, also grep FACTS and POSITIONS for its words.
- `$T 'index:WORDS'` prints the INDEX lines that hold the words. Run it to find the notes on a topic.
- `$T 'ledger-find:WORDS'` prints one line for each ledger row that holds every word. Run it when you meet a defect, before you investigate it.
- `$T 'R-307'` prints one row whole. Run it for each row that you need from a find, your brief or a note. `$T 'R-307+'` adds what `F-87+` adds for an entry, so it lists every place that cites the row. `$T 'history:R-307'` prints the row's earlier lines. An older text's `ledger:307` still works, and its "row 307" means R-307.
- `$T 'doc:PATH#HEADING'` prints a section of any note, or of a `.tex` chapter, and `$T 'map:FILE#HEADING'` a section of a note under `explorations/coordinator/map/`. Run one when your brief or a note names a section. `#HEADING@WORDS` prints only the table rows and list items of that section that hold every one of WORDS.
- `$T --check QUERY ...` prints only where each query matches and its size. Run it before a query whose size you do not know. `--part N` prints part N of a long output, and `--help` gives the rest.

A word of a query that ends in `*` matches the start of a word. Any other word matches a whole word. A number always matches whole: `F-87` does not match `F-878`.

Before you edit a file of the original tree, list the ledger rows that cite it, and read each row that your edit can change:

    python3 explorations/coordinator/tools/ledger.py find --cites FILE

## Writing to the record

- Write FACTS and POSITIONS only with `explorations/coordinator/tools/record.py`, never by hand. `add` gives a new entry its number, and `set` rewrites an entry. `split F-87 KEPT NEW... --note WHY` divides an entry that holds more than one subject. F-87 keeps the line in KEPT, and each NEW file holds a new entry's line, without a number. Take the steps of a row's `split` (below). The tool writes the entry to `FACTS.md` or `POSITIONS.md`, and its earlier text to the history file beside it. It commits nothing: commit both files in one commit. Its header gives its usage.
- If your brief lets you write FACTS, add each fact as a new entry in the section of its topic, in the commit that establishes it. Put its detail in a section of your report: the file:line citations, the commands with their output, and the measured numbers. Point the entry to that section, by your report's file and the section's heading. If your report is only your final message, hand the fact over instead. Give the entry what the hand-over below lists. Spend no effort on the rest of its wording: it is rewritten to the record's form after your work.
- If your brief does not let you write FACTS, hand each fact over in the "For FACTS" item of your report, with:
  - the fact as it stands now, in one sentence that names the construct, the operator, the class, the test or the file, and the path (walk or the compiled path) where it holds;
  - its limits: the conditions, the exceptions, and the cases that neither your runs nor a test cover;
  - the choice that a later worker would get wrong without it. If you can name none, say so: the rewrite after your work decides whether the fact stays;
  - the number that a decision rests on, if any, with what it counts; if its parts belong to different ledger rows, the part of each row;
  - each defect that is not fixed, by its ledger row as `R-307`, or by its `XXX` test if it has no row, or by its file:line if you only read it in the code, with a few words. If the row's notes say whose decision its repair is, say whose, as "its repair the curator's to decide". If POSITIONS holds that decision, cite its `P-` number instead;
  - its evidence and its kind: the test that fails if the fact stops holding, or the command and the output that show it; for a measurement, also the commit and the machine that it measured. If you read the fact in the code or inferred it, say so, and say that no run shows it;
  - if your evidence comes from a build that you or a probe changed, check the change. If it makes the compiled path treat a named library class or function unlike a program's own, say so. P-190 rules out such a build as a design. Name a change that names no library code and gives every program the same effect, or say that none is known;
  - the section of your report that holds the detail.
- In an entry or a hand-over, cite the code, the specification, a test or a command, never this skill or its parts.
- If your brief lets you write FACTS, rewrite a wrong entry in place. Otherwise say in your hand-over that the entry is wrong, with the evidence.
- POSITIONS holds each of the curator's decisions, in one place. Everything else points there. Write a decision there only if your brief gives it to you to record. If you have evidence against one, do as `exploring.md` says.
- Put new files of the work under `explorations/`. A file that only feeds a report, yours or one that your brief names, goes in an `evidence/` folder beside it, with no INDEX line. If you add another note or report directly in `explorations/` or `explorations/reviews/`, add its line to INDEX: ``- `PATH`: `` and its header comment. The comment says what the note answers and what it found, in the words that a reader would search for.

Write the gap ledger only with `ledger.py`, which checks each line that it writes against the row template.

    L="python3 explorations/coordinator/tools/ledger.py"

Add a row, or write one into your report, only for a gap that a run shows: a test, a probe or a command that your work ran, or whose output your brief cites. A command whose output shows the gap counts, also where no program can observe it (`tests-writing.md`, "How a defect is recorded", item 3). If you know a gap only from reading the code, first write and run a test or a probe that shows it. If you cannot, report the gap under "Defects" and add no row.

A draft row is a row that a report holds and the ledger does not. Before you add one, run its reproducer on your tree as it stands, unless the report shows that run. Its result decides whether you add the row, narrow its claim or drop it.

In a row, its notes included, cite no FACTS or POSITIONS entry. Where a row rests on a decision of the curator, state the decision in words.

To add a row:

1. Print the row template: `$T 'doc:explorations/fortress-gap-ledger.md#The row template'`.
2. Write the row as one line in a file under your tree's `tmp/`, with `?` in its number cell.
3. Run `$L add FILE --section TITLE`. It numbers the row and puts it in that section. If the row breaks the template, it adds nothing and prints each rule broken. `$L sections` lists the titles.

To change a row:

- `$L note N TEXT` adds TEXT to the notes of row N. It refuses a note that takes the row past 1,200 characters, or its notes cell past 700 characters. `$L note N TEXT --check` writes nothing. It says whether TEXT fits, and how many characters the notes and the row have left now and would have left with TEXT. These counts include the separator that the tool adds. It exits 0 if TEXT fits, and 1 if not. Run it before a long note, or before a note on a row near its limits. If TEXT does not fit, shorten it, or cut the notes with `rewrite` (below).
- `$L rewrite N FILE` replaces row N with the whole line in FILE, a file under your tree's `tmp/`, with N or `?` in its number cell. Use it to correct the claim, cut the notes or change the reproducer. The tool checks the line against the template and keeps the old line in the history file.
- `$L split N KEPT NEW...` divides row N. Row N becomes the line in file KEPT, with N or `?` in its number cell. Each NEW file holds one line, with `?` in its number cell, which becomes a new row. Write the files under your tree's `tmp/`. The steps, for row 307:
  1. Run it with `--dry-run`, and save what it prints in a file under `tmp/`: the repoint file. Its first lines give the new rows' numbers. Then each citation of R-307 has a line, `FILE:LINE keep 307`, under its text.
  2. Repoint a citation in a text that describes the tree as it is now: FACTS, POSITIONS, the ledger, the skills, the tests, the tools and the briefs. If it means a new row, such as 1173, make its line `FILE:LINE 1173`. Keep a citation in a text that records a past moment, such as a finished report or its evidence: it cites the ledger as it stood.
  3. Run `$L split 307 KEPT NEW... --repoint FILE`, without `--dry-run`. It refuses a file that does not judge each citation once, but a file that you left unedited repoints nothing. It writes the rows, their history and every repointed citation in one step, and commits nothing. Its last line names the files that it wrote: commit those, with the history files beside the record files, in one commit.
- `$L duplicate N --of M` makes row N a pointer to row M.
- `$L close N --commit HASH --test NAME` marks row N `FIXED`, by the commit HASH and its test NAME. Run it once that commit is in `HEAD`, and commit the close after it. NAME can also be a file under `explorations/coordinator/tools/`, the bare name of a unit-test class (`NeighbourCompilesJUTest`), or `none` with `--note REASON`. For a `CONTESTED` row, add `--settled TEXT`, which names what settled its question.
- `$L landing-check BASE` prints each problem, and exits 1 on any. Run it when your brief asks for it. It checks the whole ledger against the template, and all of `Specification/`, so a problem that BASE already had there counts too. The problems are:
  - a row that breaks the template;
  - an `XXX` test deleted or renamed while a row that is not closed names it;
  - a row that is not closed though a commit says it fixed it;
  - a FACTS or POSITIONS entry that disagrees with a row's status;
  - a line of `Specification/` that names a row or the ledger.

## The repository's history

- The repository is a 2018 fork of `sirinath/fortress`, a git conversion of the project's java.net Mercurial repository. Its trunk runs from 2007-01-04 to 2012-08-31 and ends at `a874948ac`, the team's last commit.
- The commits after `a874948ac` are the revival's. After the tag `sealed-tree`, commit `75cca6683`, the revival began to fix the team's code, test first. Before it, the revival changed mainly the build and the toolchain.
- `git diff a874948ac -- FILE` shows what the revival changed in a file, and `git diff 75cca6683 -- FILE` what it changed after the tag.
- If the commands above fail, run `git rev-parse --is-shallow-repository`. It prints `true` in a shallow clone, where these commits do not resolve. There, a copyright header of Sun Microsystems or Oracle, as in `Library/Format.fss`, marks a file that the team made, but not which of its lines the port or the revival changed. If your task needs those lines, say in your report that the clone is shallow.
- The conversion cut 146 parent links, so a `git log` of a directory stops at a cut and misses the team's earlier commits. Use `git log --follow` on a file, or compare contents.
- To find who wrote something, or where the repository's history after 2012 comes from, read `research/authorship.md` and `explorations/coordinator/lineage.md`.
- Commit `8fe1daa8f` copied a third-party port of the tree to Java 9 onto the team's last commit, `a874948ac`. Give its lines no credit, and name no author of it in any text that you commit. In a reconstruction of authorship, attribute nothing of it to anyone.
