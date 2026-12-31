# Exploring: a question that the record does not settle

For a while your task is to find what the sources say, to write it down, and to see who may choose. Then you go back to building, and sooner if the record or `revival-changes.md` turns out to settle the question.

## The procedure

- `records.md` has the queries of the record. INDEX has a query of its own (`index:WORDS`).
- If two of the team's sources disagree, `revival-changes.md` can hold the construct. The look there comes before the search of the record.
- A decision's POSITIONS entry, and the notes that it names, show which evidence the decision used.
- These help in a search of the original tree: the feature table and the phase map (`records.md`, "The places of a feature"), the map of design areas (below), the team's `\note{}` boxes (`specification.md`), and the history of a file (`records.md`, "The repository's history"). For a collection, begin in `ProjectFortress/BirdyLib/`: it holds the team's last word on `Map`, `Set`, `List` and `Pairs`, of 2012. Nothing builds or runs it.
- `tests-writing.md`, "How a defect is recorded", says how each defect that you found is recorded, whether you repair it or the question stays open. `records.md`, "Writing to the record", says how a finding that is not a defect, such as a fact about the original tree, is recorded.
- If your brief keeps you out of the ledger, the row goes into your report. Write it in a file, in the form that `records.md` gives for a new row, and correct it until `python3 explorations/coordinator/tools/ledger.py check --rows FILE` names no broken rule but the `?` in the number cell.

## Weighing the sources

**The team's intent comes first, and its later word knows more.** The first specification was written before anybody had made the language run. Then the type group, the part of the team that built the type checker and the compiler from 2009 to 2012, learned what is possible. The revival knows less than either. So the team's later decision wins over its earlier one, where the team made it the language's rule (P-26), and `revival-changes.md` says where that is settled. What stays open the curator settles. For that, a report that sets the team's sources side by side says which of them is a late one. On a type rule, it also names the later works that you looked at, so that a gap can be seen: two judgements on the arrays once left out the paper of 2019, and only the curator noticed.

Where the type group's late positions disagree with the specification's earlier text, the late positions weigh more. These positions are:

- the exclusion rule;
- compiled code specialised to each instantiation of a generic, which they kept;
- the compiled number tower, which they flattened in 2009 and 2010;
- the 2012 write-up on the Return Type Rule (`Papers/Types/journal/`);
- the POPL 2019 paper on symmetric multiple dispatch (`research/extracts/ParkPOPL2019-extract.md`).

The team's later work is outside the original tree. It is in these places:

- `research/extracts/`: the POPL 2019 paper, Steele's talks of 2015 and 2016, and the project's web sites with the post of July 2012 that ended the project;
- the reading of the team's 2012 patents: `explorations/reviews/mie-probes/patents-forest-rule.md`.

If a conflict or a decision not taken needs the designers' reason for a rule, print the row of its design area (`$T`: `SKILL.md`, "The record"). WORD is a word of the area, such as `coercion`, `juxtaposition`, `dispatch` or `Arrays`. A word can match several rows.

    $T 'map:design-intent-sources.md#The map, by design area@WORD'

Then open the sources that the row names. Among them are the `\note{}` boxes and the team's written rationale in the Internal Document appendix: `Specification/appendices/FAQ.tex` and `future.tex`. The row also names the later works that speak to its area, after the words "after the repository (§7)". To read what one of them covers and does not cover, print its row of the map's section "After the repository". WORD is a word of its title, such as `Polymorphic`, `patents`, `JuliaCon` or `Wrapping`.

    $T 'map:design-intent-sources.md#After the repository@WORD'

## The choices that are yours

**The work does not stop for a question, and no choice stays hidden.** What you choose can bind others: the specification, the library and the two paths have to agree in the end, and you see one of them. Choices made with such a local view were a great fault of the early runs. So weigh a conflict by all the team's sources. If they leave one answer, take it, also where it binds others, and report it with its evidence, so that a second reader can check it. If they leave two, the curator decides, and also if the one answer goes against a decision of the curator or cannot be undone. A choice on which the sources say nothing is yours if it meets all four of these conditions:

- It changes only one area: nobody who works in another has to follow it.
- As far as you can see, it makes the model program read no worse and run no slower.
- It changes no decision of the curator.
- It can be undone.

If the choice is yours, make it. Take the way that lets the work go on and that is easiest to take back, and report it as a decision, so that somebody can still see it.

If it is the curator's, leave it open, and make it ready to be decided. The curator has not read the passages that you have read, so your report has to hold all that the decision needs. The form of a decision not taken:

- the question;
- each source, and its date ("Weighing the sources" says what else to note);
- each possible solution, and what it changes;
- which solution keeps the current behaviour.

If you could not get some piece of evidence, say which one, and how somebody can get it.
