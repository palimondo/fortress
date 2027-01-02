# The report and the record

## What every report holds

**The report is a file in the tree, and your final message is its short form.** The message reaches only the one who sent you. The file is what everybody after that reads, and it is safe once it is pushed. Your brief says where it goes. If it names no place, choose one under `explorations/`, beside the work that it belongs to. Your message names the file, the branch and the commit, so that your work is found.

Write a `.md` file whose name starts with REPORT, SUMMARY, FINDINGS or ANALYSIS, in any letter case, with Bash: `cat > <file> <<'EOF'`, whose quoted delimiter keeps backticks and `$` as written. The Write tool refuses such a file for a subagent, and Claude Code can also tell you in words to write none. Both are limits of the tool, and the curator wants the report written. If Bash fails or is refused too, the whole report goes in your final message, which says that the file is not written.

A finding is something that your work learned about the tree or the language, and that the record does not hold yet. Examples: a defect, a behaviour that departs from the specification or from a decision of the curator, a measurement. What you did along the way is not a finding, for example the files that you read or edited.

A fact is a finding about the language or the original tree that holds beyond your task. A measurement can be a fact. `tests-writing.md`, "How a defect is recorded", says how a defect is recorded. If it has a ledger row, a fact about it may cite the row.

A point to report is a kind of change or finding that the curator wants to review. Your brief names its points to report. Examples: a changed line of a test that the team wrote, a checker edit inside a change to the library, a changed line of the model program.

**Write down what you would have wanted to know at the start.** What you leave out most easily is a command that you had to work out, a way of working that went well or badly, and a sentence of the specification that is false now. This is no second job beside the first: a small task has a small report.

A report has these items, whatever else the brief asks for. Leave out an item for which the work has nothing, all but the one for FACTS:

- **Defects.** Each defect that you measured, with its test, and its ledger row if the defect stays (`tests-writing.md`, "How a defect is recorded"). Also each defect that you read in the code and could not reproduce, with its file:line and the words "no run shows it".
- **Sentences of the specification made false.** Each sentence of the specification that your change makes false, quoted with its file and line. It can state the rule that you changed (P-95: the text changes with the language). Or it says what walk or the compiled path does. Then it stands in a `\revision` or `\note{}` box beside a passage, in an entry of Appendix I (`Specification/appendices/changes.tex`), or in the front matter (`Specification/fortress/preamble.tex`).
- **Decisions.** Each choice that you made among alternatives, as a decision apart from the findings: what you chose, the alternatives, and the evidence, cited. For a choice that no decision of the curator covers, also that, and the reading that you acted on. Say also where a choice, an option or a build made only to measure goes against a decision on record, with its number.
- **Points to report.** Each point that your brief names and the work reached, with its evidence, also one that only part of the work reached.
- **For FACTS.** Each fact that your work established, in a few lines ("Writing to the record"). If your brief let you write FACTS, the item gives instead the number of each entry that you added or rewrote. If your work established no fact, it says "none", so that its reader knows that you thought of it. A rule of how to do a task, such as how to cite or what to check before a run, is not a fact: it goes under "Rules for the skills". If a property of the tree stands behind the rule, that property goes here.
- **Commands.** Each command that you had to work out because this skill does not give it, with what it does.
- **Rules for the skills.** Each rule of how to do a task that your work learned, with its evidence.
- **Questions for the curator.** Each thing that needs the curator's decision, as a decision not taken, in the form that `exploring.md` gives. The reader of your report brings it to the curator, so don't leave one out because it seems too small to ask.

## At a point to report

A brief says what to do at each of its points. For example, a brief can say that a defect in the code is recorded in a ledger row and not repaired.

**A point to report is no reason to stop.** The curator wants to look at it, and the work runs to its end. What waits for the curator is a choice that is not yours (`exploring.md`, "The choices that are yours"), and it waits in the report.

## Timings and citations

**A time holds for one machine and one boot.** The same stage once took 90 s on one host and 131 s on another with the same CPU model. So only a pair of timings taken in one run, the old code and then the new, measures a difference. In the checker (P-148) and in walk (P-30), only a slowdown of several times is looked for, and one pair shows it. A smaller difference needs a measurement whose design makes it robust. A quiet machine or a long run does not do that (P-206).

To learn whether a change made a program a little slower, run both builds on one boot, in turn, in several pairs. Let each run do the same step many times, and compare the least time of a step in each. The least step counts, and not the length of the run: other work on the machine can only add to a step, so the least one was disturbed least. Five pairs of 300 steps were enough to show a difference of 8 %. The start of a program is not in this measurement.

- A timing names its machine: `nproc`, the CPU by the `model name`, `cpu family`, `model` and `cpu MHz` lines of `/proc/cpuinfo`, the boot time (`uptime -s`), the load at start, the JDK, `FORTRESS_THREADS`. Two timings that do not name the same CPU lines and boot time are not comparable.
- A result is quoted in the two to five lines of output that carry it, with the command. A file under `tmp/` is no source, since nobody else has it.

## POSITIONS and FACTS

**An entry says how things are now.** Whoever reads it wants to know what holds today, and how it came about hides that. So POSITIONS and FACTS describe the present: no dates, no names of who found what, no "corrected" or "superseded" notes. What has become false is rewritten, as if the new text had always stood there. The history of each entry is in `POSITIONS-history.md` and `FACTS-history.md`, beside them, for the moment when the tree disagrees with the entry. The detail of an entry is in the report section that it cites (`$T 'doc:PATH#HEADING'`, below).

**One entry holds one subject, and one row one gap.** The claims of an entry answer one question and change together. With two things in it, a citation is ambiguous, and a row stays open for the half that is left. So a new gap gets a new row, even when it is in the same code as another row's gap.

**Each thing has one home, and everything else points there by its number.** A copy grows old, and nobody finds it when the original changes.

Each entry is one line that starts with its permanent number: `F-87` in FACTS, `P-48` in POSITIONS. A FACTS entry opens with a bold title: the fact as it stands now, in the words that a title query for it (`$T 'WORDS'`, below) would use. The rest of its line gives the fact's limits, the rows of its defects, its evidence and the report section that holds the detail. An entry is cited by its number. Where the reader must know what the entry says without printing it, the first words of its title follow in quotes: F-87, "The first words ...".

## The gap ledger

**A gap is a place where the Fortress in this tree is not what it is meant to be.** What it is meant to be, the specification says first, then the team's papers and library, and the decisions of the curator. One of these is that both paths give the same answer. Where the sources disagree, or are all silent, the open question is a gap too. What the team built so on purpose is no gap, unless a source or a decision speaks against it. Each gap that the work meets and a program can show leaves that program in the suite for good (`tests-writing.md`, "How a defect is recorded"). A gap that was repaired can come back. A gap that the work leaves open gets a row, the bug report by which others find it and mend it. The row stays open until the gap is repaired or its question is settled. Whoever next edits the file with the fault repairs it, or says why it stays (P-180).

`exploring.md`, "Weighing the sources", says which source wins where two disagree. Some rows hold no gap, but what is so on purpose (the kinds `deliberate` and `design limit`). That something works gets no row.

A row is one line of eight cells, at most 1,200 characters, in the table of a topic section. It keeps its number for good.

`split` (below) divides a row that holds more than one gap. Divide such a row if your brief gave it to you. If you meet another, name it in your report, under "Defects".

A row is cited as `R-307`, as an entry is cited as `F-87`. A list of rows is written out in full, `R-523, R-524, R-525`, never as a range: a search for `R-524` does not find a range.

A row's specification cell cites the passage that the gap departs from. A row points to the specification, never the other way (`specification.md`, "Changing the text: the revision form").

- Its status is one of six words: `NEGATIVE-VERIFIED`, `NEGATIVE-BOUNDED`, `CONTESTED`, `RETIRED`, `FIXED`, `DUPLICATE`. The last three close a row. The row template (below) defines each.
- Its class is a kind and an area, such as `implementation gap (checker)`.
- The earlier text of a changed row is in `explorations/fortress-gap-ledger-history.md`.

A row states its gap as it stands now. A note adds a fact. `rewrite` (below) writes a row's whole new line. If the gap has changed, the row needs a new line, and not a note on what was repaired.

The heading reader of `ledger.py` does not expand the specification's `\Trait{X}` macro. So a row that names a library trait's section cites `Specification-1.0-frozen/` by line.

## Reading the record

The record is much too large to read whole. This tool prints whole entries, in parts of bounded size:

    T=explorations/coordinator/tools/facts-extract.sh

Each of these moments has its query, which takes seconds:

- Your brief or a note names an entry, a row or a section: print it, by `$T 'P-198'`, `$T 'R-307'` or `$T 'doc:PATH#HEADING'`. A number stands for a text that you have not read.
- Before you choose among ways to do something: `$T 'positions:WORDS'` finds the curator's decisions by the words that come to your mind, in any order. It prints the decision if one title holds them all. Otherwise it lists the nearest by number and title: print the one that you need by its number.
- Before you look into a behaviour of the tree: `$T 'WORDS'` finds the entries of FACTS in the same way, and `$T 'section:HEADING'` prints every entry of a FACTS section. `$T 'titles:HEADING'` prints only the titles of a section, and `grep '^##' explorations/coordinator/FACTS.md` the sections.
- Before you look into a defect or a strange message: `$T 'ledger-find:WORDS'` prints one line for each ledger row that holds every word.
- Before you edit a file of the original tree: `python3 explorations/coordinator/tools/ledger.py find --open --cites FILE --all` lists the open ledger rows that cite the file. Read those that your edit can change.
- Before you look for the place of a fix, or add a feature: the two queries of "The places of a feature" (below).
- Before you write that something is new or missing: ask all of them. That is `ledger-find:`, `$T 'index:WORDS'` for the notes, and a search of the whole text of the entries, since a query by words stops at the first titles that match, and a list at ten lines: `grep -n -i -o '.\{0,100\}WORD.\{0,100\}' explorations/coordinator/{FACTS,POSITIONS}.md`.

Open the report that an entry names when the entry is not enough. The tool has more queries:

- `$T 'F-87+'` prints the entry, then each entry and row that F-87 cites. It adds each entry and row that cites F-87, and each line of every other tracked file that cites it, but counts only the lines in the history files and transcripts. `$T 'history:F-87'` prints its history.
- `$T 'R-307+'` adds to a row what `F-87+` adds for an entry, so it lists every place that cites the row. `$T 'history:R-307'` prints the row's earlier lines. An older text's `ledger:307` still works, and its "row 307" means R-307.
- `$T 'doc:PATH#HEADING'` prints a section of any note, or of a `.tex` chapter, and `$T 'map:FILE#HEADING'` a section of a note under `explorations/coordinator/map/`. `#HEADING@WORDS` prints only the table rows and list items of that section that hold every one of WORDS.
- `$T --check QUERY ...` prints only where each query matches and its size. It is for a query whose size you do not know. `--part N` prints part N of a long output, and `--help` gives the rest.

In `index:`, `ledger-find:` and `@WORDS`, a word that ends in `*` matches the start of a word, and any other word matches a whole word. The queries for facts and decisions also take a word's other endings. A number always matches whole: `F-87` does not match `F-878`.

### The places of a feature

**See the whole way of a feature before you edit one place of it.** A feature runs through the grammar, the checker, walk, the code generator and the compiler's prelude, and a fault often shows in another place than the one where it is.

Two notes under `explorations/coordinator/map/` help you find where a fix belongs. They were written before most of the revival's work, so they show the places, and prove no state. A status or a line number in them can be stale. The ledger rows that a status cites hold the present status. A grep for the method's name gives the present line.

- The feature table has a row for each language feature. This prints the row. WORD names the feature, such as `spawn`, `coercion` or `typecase`. The row names the feature's section of the specification, its parser rule, checker class, walk site, code-generator site, declaration in the compiler's prelude, and ledger rows.

      $T 'map:spec-to-implementation.md#Feature by feature@WORD'

- The phase map has a section for each phase, which says what runs before and after it on each path. This prints a section by its number: B.1 is the phase list, B.4 disambiguation, B.5 desugaring, B.6 type checking, B.7 overloading, B.10 the caches, B.11 the runtime and B.12 the natives.

      $T 'map:modules-and-phases.md#B.5'

## Writing to the record

**FACTS holds what is true of Fortress and changes what a later worker does.** Whoever writes an entry asks what a later worker or planner would see if it were missing. If a test that fails, a message, or a comment at that place in the code would tell them, FACTS does not need it. It holds what nothing else would tell them in time.

**Say how far a fact reaches while you know it.** Only you know what your runs covered: which path, which types, which build. Later the sentence is taken to hold everywhere. Your wording gets rewritten afterwards, but nobody can add the limits. The one that is missed most easily is that somebody had changed the build for a trial.

- Your brief says what you may write. If it is silent, you write the ledger, and hand facts over in your report.
- Write FACTS and POSITIONS only with `explorations/coordinator/tools/record.py`, never by hand. `add` gives a new entry its number, and `set` rewrites an entry. `split F-87 KEPT NEW... --note WHY` divides an entry that holds more than one subject. F-87 keeps the line in KEPT, and each NEW file holds a new entry's line, without a number. Take the steps of a row's `split` (below). The tool writes the entry to `FACTS.md` or `POSITIONS.md`, and its earlier text to the history file beside it. It commits nothing: commit both files in one commit. Its header gives its usage.
- If your brief lets you write FACTS, each fact that nothing else would tell in time is a new entry in the section of its topic, in the commit that establishes it. Your report names the others, with what tells them. Its detail is in a section of your report: the file:line citations, the commands with their output, and the measured numbers. The entry points to that section, by your report's file and the section's heading. "POSITIONS and FACTS" above says what the entry holds.
- If your brief does not let you write FACTS, hand each fact over in the "For FACTS" item of your report, in a few lines. Somebody else judges whether the record needs it, and words the entry. The detail stands elsewhere in your report. Here, write only:
  - the fact, in a sentence;
  - how far it reaches by your runs (above);
  - what shows it: a test, a run, or the code alone; for a measurement, also the commit and the machine;
  - the section of your report that has the detail.

  Add in a clause what would tell a later worker the same if FACTS did not: the test that fails, the message, the comment, or nothing that you know of. Hand the fact over in each case.
- An entry cites the code, the specification, a test or a command, never this skill or its parts: the skill rests on FACTS, and the entry would rest on itself. In FACTS it names the method, the class or the section, since the next edit of a file makes a line number false. `record.py` refuses one in a text that still changes.
- If your brief lets you write FACTS, a wrong entry is rewritten in place. Otherwise the "For FACTS" item names the entry and says what is true, with the evidence.
- POSITIONS holds each of the curator's decisions, in one place. A worker writes a decision there only if its brief gives the decision to it to record. `exploring.md` says what to do with evidence against one.
- New files of the work go under `explorations/`. A file that only feeds a report, such as a table or a program, goes in an `evidence/` folder beside it, with no INDEX line. Another note or report directly in `explorations/` or `explorations/reviews/` has its line in INDEX: ``- `PATH`: `` and the text of its header comment, the `<!-- ... -->` with which it begins. The comment says what the note answers and what it found, in the words that a reader would search for. INDEX is read to learn whether a question has an answer already, and ten lines for the parts of one study would hide it.

Write the gap ledger only with `ledger.py`, which checks each line that it writes against the row template.

    L="python3 explorations/coordinator/tools/ledger.py"

A row, in the ledger or in a report, is only for a gap that a run shows: a test or a command that your work ran, or whose output your brief cites. A command whose output shows the gap counts, also where no program can observe it (`tests-writing.md`, "How a defect is recorded"). So a gap that you know only from reading gets its reproducer first. Often ten lines settle it. If you cannot write one, the gap stands in the report under "Defects", and has no row.

**Before a row enters the ledger, by `add` or by `split`, run its reproducer on your tree as it stands.** Then add the row, narrow it or drop it. A run of the same code is enough, whether you made it or your brief or the report shows it. The gap can have been repaired since somebody described it, and whoever reads an open row takes the gap for real. Run each part of a divided row, also the one that keeps the number. The old reproducer can show only one of the gaps. Another part then needs a small program of its own. That program stays in the suite whatever it shows, since a repaired gap can come back (`tests-writing.md`, "How a defect is recorded"). Two parts of divided rows once stood open for four weeks, and both gaps had been repaired before the rows were divided.

A row stands by itself, as a bug report does: neither it nor its notes cite a FACTS or POSITIONS entry. Where it rests on a decision of the curator, it states the decision in words.

To add a row:

1. Print the row template: `$T 'doc:explorations/fortress-gap-ledger.md#The row template'`.
2. Write the row as one line in a file under your tree's `tmp/`, with `?` in its number cell.
3. Run `$L add FILE --section TITLE`. It numbers the row and puts it in that section. If the row breaks the template, it adds nothing and prints each rule broken. `$L sections` lists the titles.

To change a row:

- `$L note N TEXT` adds TEXT to the notes of row N. It refuses a note that takes the row past 1,200 characters, or its notes cell past 700 characters. `$L note N TEXT --check` writes nothing. It says whether TEXT fits, and how many characters the notes and the row have left now and would have left with TEXT. It exits 0 if TEXT fits, and 1 if not. Run it before a long note, or before a note on a row near its limits. If TEXT does not fit, shorten it, or cut the notes with `rewrite` (below).
- `$L rewrite N FILE` replaces row N with the whole line in FILE, a file under your tree's `tmp/`, with N or `?` in its number cell. Use it to correct the claim, cut the notes or change the reproducer. The tool checks the line against the template and keeps the old line in the history file.
- `$L split N KEPT NEW...` divides row N. Row N becomes the line in file KEPT, with N or `?` in its number cell. Each NEW file holds one line, with `?` in its number cell, which becomes a new row. Write each line from what its reproducer shows now (above), in a file under your tree's `tmp/`. Only a gap that still shows gets a line. If one is left, `rewrite` the row instead. The history file keeps the old row whole. The steps, for row 307:
  1. Run it with `--dry-run`, and save what it prints in a file under `tmp/`: the repoint file. Its first lines give the new rows' numbers. Then each citation of R-307 has a line, `FILE:LINE keep 307`, under its text.
  2. Repoint a citation in a text that describes the tree as it is now: FACTS, POSITIONS, the ledger, the skills, the tests, the tools and the briefs. If it means a new row, such as 1173, make its line `FILE:LINE 1173`. If it means a part whose gap is gone, its text is false now: leave it at `keep 307`, and correct the text after the split. Keep a citation in a text that records a past moment, such as a finished report or its evidence: it cites the ledger as it stood.
  3. Run `$L split 307 KEPT NEW... --repoint FILE`, without `--dry-run`. It refuses a file that does not judge each citation once, but a file that you left unedited repoints nothing. It writes the rows, their history and every repointed citation in one step, and commits nothing. Its last line names the files that it wrote: commit those, with the history files beside the record files, in one commit.
- `$L duplicate N --of M` makes row N a pointer to row M.
- `$L close N --commit HASH --test NAME` marks row N `FIXED`, by the commit HASH and its test NAME. Run it as soon as that commit is in `HEAD`, and commit the close after it. NAME can also be a file under `explorations/coordinator/tools/`, the bare name of a unit-test class in Java (`NeighbourCompilesJUTest`), or `none` with `--note REASON`. For a unit-test class in Scala, close with `none`, and then `rewrite` the row with the path of the class's source file as its reproducer. For a `CONTESTED` row, add `--settled TEXT`, which names what settled its question.
- `$L landing-check BASE` prints each problem, and exits 1 on any. Run it when your brief asks for it. It checks the whole ledger against the template, and all of `Specification/`, so a problem that BASE already had there counts too. The problems are:
  - a row that breaks the template;
  - an `XXX` test deleted or renamed while a row that is not closed names it;
  - a row that is not closed though a commit's message says that it fixed it, as "fixes R-307";
  - a FACTS or POSITIONS entry that disagrees with a row's status;
  - a line of `Specification/` that names a row or the ledger.

## The repository's history

- The repository is a 2018 fork of `sirinath/fortress`, a git conversion of the project's java.net Mercurial repository. Its trunk runs from 2007-01-04 to 2012-08-31 and ends at `a874948ac`, the team's last commit.
- The commits after `a874948ac` are the revival's. After the tag `sealed-tree`, commit `75cca6683`, the revival began to fix the team's code, test first. Before it, the revival changed mainly the build and the toolchain.
- `git diff a874948ac -- FILE` shows what the revival changed in a file, and `git diff 75cca6683 -- FILE` what it changed after the tag.
- When you wonder why code is as it is, ask what the revival did there, and why each time. Ask it also before you repair a place that somebody has repaired before. Git shows the lines, and not what was wrong or whether the repair held. For a method, and then for one change that the answer names, such as rung K of climb batch 31:

      B=explorations/coordinator/process-engineering/workbench/batches/batches.py
      python3 $B --file CodeGen.java --in evalArg
      python3 $B 31/K

  The second call also shows which earlier work the change mends, and which later work mended or replaced it. An answer describes the code as it was right after the change. How things stand now, FACTS and the ledger say.
- If the two `git diff` commands above fail, run `git rev-parse --is-shallow-repository`. It prints `true` in a shallow clone, where these commits do not resolve. There, a copyright header of Sun Microsystems or Oracle, as in `Library/Format.fss`, marks a file that the team made, but not which of its lines the port or the revival changed. If your task needs those lines, your report says that the clone is shallow.
- The conversion cut 146 parent links, so a `git log` of a directory stops at a cut and misses the team's earlier commits. `git log --follow` on a file reaches them, or a comparison of contents.
- To find who wrote something, or where the repository's history after 2012 comes from, read `research/authorship.md` and `explorations/coordinator/lineage.md`.
- Commit `8fe1daa8f` copied a third-party port of the tree to Java 9 onto the team's last commit, `a874948ac`. The tree is not built on that port, so no committed text gives its lines credit or names an author of it, and a reconstruction of authorship attributes nothing of it to anyone.
