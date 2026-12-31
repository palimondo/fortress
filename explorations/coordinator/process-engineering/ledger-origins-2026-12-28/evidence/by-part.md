<!-- The 617 open rows of the gap ledger by the part of Fortress in which the fault lies and by whose it is, and where the interpreter and the compiled path answer differently, 30 December 2026. Found: three of four open bugs of ours lie in the checker and the interpreter, and the checker has the most for each 1,000 lines that we wrote; the front end, the run time and the library hold mostly bugs of the team's; in 263 rows the two paths answer apart, 152 times by a fault of the compiled path (63 ours) and 93 times of the interpreter (48 ours); in 155 both are wrong alike, and in 122 the row tells of one path alone. Which part the clean-up should take first, by number and by harm. By script (tools/by_part.py) from the judges' verdicts and the ledger's cells, no row judged anew; a second reader held it against a sample and 40 rows were set anew. All numbers and the rows by number: by-part.txt. -->

# Where in Fortress do the gaps lie, and whose are they?

The curator's question on 30 December: the breakdown by the parts of Fortress, the interpreter, the compiled path with its pieces, the specification, and what they disagree on, by whose fault it is.

## The open rows by part

All 617, in the order: all, bugs of ours, bugs of the team's, missing, wrong tests or texts.

- **Interpreter: 161.** 64 ours, 89 the team's, 8 missing.
- **Compiled path: 251.** 95 ours, 121 the team's, 35 missing.
  - Checker 143: 70 ours, 60 the team's, 13 missing.
  - Code generator 81: 21 ours, 40 the team's, 20 missing.
  - Run time with the class loader and the Java helpers 27: 4 ours, 21 the team's, 2 missing.
- **Front end that both share** (parser, name binding, desugaring, the fold of numerals): **67.** 10 ours, 47 the team's, 8 missing, 2 wrong texts.
- **Library: 61.** 8 ours, 34 the team's, 17 missing, 2 wrong texts.
- **The compiler's old library: 34.** 2 ours, 17 the team's, 15 missing. It goes at the switch-over.
- **Specification: 7,** all wrong texts.
- **Tests and tools: 36.** 17 the team's, 5 missing, 14 wrong tests or texts.

**The closed rows,** from 200 judged of 903, so with a range: our bugs were in the checker some 104 times (70 to 150), in the interpreter 77 (49 to 119), in the code generator 45 (25 to 81), in the library 32 (15 to 64), in the front end and the run time about 5 each (1 to 25).

## Where the two paths answer apart

540 of the open rows lie in a part that a path runs, without the old library.

- **Apart: 263.** The other path is right, or does something else.
  - The compiled path has the fault in 152: 63 ours, 74 the team's, 15 missing.
  - The interpreter has it in 93: 48 ours, 43 the team's, 2 missing.
  - 18 lie in the front end or the library and show on one path.
  - In 9 the specification has no word on it, and in 8 the row says that it isn't settled what is right.
- **Alike: 155.** Both paths have the gap, or both fail at the program. 88 are the team's, 36 missing, 29 ours, 2 wrong texts. 130 of them go against a passage of the specification, and on 25 it has no word.
- **Not said: 122.** The row and the judge's answer tell of one path alone, as far as the search shows.

**Sources that disagree.** 22 open rows are marked as unsettled. In six of them two sources of the team's speak against each other, by my reading: R-729, R-792, R-838, R-850, R-863, R-880. In the others the text is silent, or the cause isn't known. Two of the six, R-792 and R-863, are also among the seven rows of the specification itself: places where its chapters contradict each other or name something that isn't there. So the two counts share these rows.

## Where our own bugs crowd

Bugs of ours, open and closed, for each 1,000 lines that we wrote and that stand today:

- Checker: 16 (13 to 21), on 10,600 lines.
- Interpreter: 11 (9 to 15), on 12,500 lines.
- Library: 6 (4 to 11), on 6,500 lines.
- Code generator: 6 (4 to 9), on 11,800 lines.
- Run time: 1.5 (1 to 5), on 6,100 lines.
- Front end: 1.4 (1 to 3), on 11,400 lines.

So we built about as much in the code generator as in the checker, and have about a third as many bugs there. Two things can lie behind this besides the quality of the work. The checker and the interpreter's check at load hold the rules of overloading, inference and `where` clauses, where most of the forms lie that nobody tried (`chains/seen-too-late.md`). And a wrong refusal is easier to notice than a wrong class file.

## What the consolidation would gain the most from

This is my inference from the numbers and from two decisions of the curator's.

1. **By number, the checker.** It has the most open bugs of ours, 70, though only just before the interpreter's 64, and every compiled program goes through it. For each 1,000 lines the ranges of the two overlap.
2. **By harm, the code generator with the run time beside it.** Few of its 108 rows are ours. But of the 22 rows in which a compiled program runs the wrong function in silence, 15 lie there and 7 in the checker, and the unboxing rebuilds that code (`chains/what-the-debt-costs.md`).
3. **The interpreter in two halves.** 64 of its 161 rows are about what it checks before a program runs. Once the interpreter runs the checker (P-12), some 30 of them are answered, since the checker refuses what the interpreter lets through. In some 20 the interpreter refuses a valid program, so its own check has to go as well. About 12 stay. That is a second reader's sorting of the claims. By P-12 and P-33 the step comes only after the switch-over, and so after the unboxing: it is no part of this clean-up. The other 97 rows are about what the interpreter computes, and stay.

## How it was counted

- **A row counts once,** in the part where its fault lies, also if it shows in several. The part is the area in the row's class cell.
- **32 rows were moved to the front end.** Their cell names the interpreter, the checker or the code generator, but the source file that the judge names first belongs to the parser, name binding or desugaring, and none to the cell's part. R-1375 would be another, and stays in the checker by hand, since the half that is open is the checker's.
- **In 22 rows the judge names only files of another part than the cell.** These stay where the cell puts them. Most are next to each other: code generator and run time, checker and code generator, the old library and the new.
- **Apart, alike or not said** comes from patterns over the claim and the notes. I then read what the patterns had found in all 437 rows of the interpreter, the checker, the code generator and the run time, and read those rows of the front end and the library that came out as "apart". 66 rows were set by hand. A second reader then judged 20 rows anew: the side with the fault held in all of them, and what the row says of the other path had been missed or misread in five. So they went through the rows that were not said, and 40 of these do name the other path, in the row or in the judge's answer. They were looked at one by one and set anew, with R-101 and R-725. For R-1395 neither says it, and the compiled checker was run on its program: it accepts what the interpreter refuses.
- **"The fault" of a side** is what the row and the judge say. No row was judged anew, and no program was run but that of R-1395.
- **The lines** are those that stand on `main` and not in the team's tree at `75cca6683`, without the generated parsers, the tests and the second copy of the run time. A line that we wrote and took out again is in no count, and moved code counts as ours. A part in which we looked harder shows more bugs.
