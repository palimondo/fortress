<!-- The brief of each Sonnet agent of the find: for each open gap-ledger row of its chunk, whether the row holds one defect or several. -->

# Which open ledger rows hold several defects

Read `explorations/coordinator/overnight-2026-12-02/briefs/00-common.md` first. Tier: Sonnet. You are one agent of a fan-out; your launch message names your chunk, its rows and your output file.

## The problem

The gap ledger (`explorations/fortress-gap-ledger.md`) holds the project's known gaps, one row each. The curator's rule: one defect per row. A row that holds several defects is split, one row per defect, and every reference to it is repointed. In a sample of 50 open rows, 7 held two or three defects. Tonight the whole ledger is searched: the 650 open rows, in chunks of 25. Your answer decides which rows an Opus writer splits; the writer checks each row that you mark, so a row marked "several" in error costs a little, and a row missed is not split tonight.

## What you do

1. Print your rows, all at once, straight from the ledger file: `cd /home/user/fortress && for n in <your rows>; do grep -E "^\| $n \|" explorations/fortress-gap-ledger.md; done`. Each row is one line of eight cells: number, claim, status, class, specification citation, reproducer, found by, notes.
2. Judge each row from its own text: the claim and the notes. Open nothing else.
3. Write one line per row to your output file, in your rows' order, and a last line `DONE`.

A row's status `POSITIVE-VERIFIED` marks a finding that the tree does something right, not a defect. For such a row, judge findings in place of defects.

## One defect or several

The curator's test: a row holds several defects when it names two things that can each be fixed, tested and closed apart. Ask of each wrong behaviour that the row names: could a change repair it, and a test of it pass, while another behaviour of the row still fails its own test? If so, they are two defects, however the claim words them.

- Several defects, whenever the row names any of these, in its claim or in its notes:
  - two areas, for example the checker and the code generator, or walk and the checker;
  - two constructs, positions or binding sites that fail at different places in the code, even where the claim states them as one limitation ("a name can be read only as a call argument", "stays generic at a return type or a field"); a row that names two error sites, two methods or two error messages from different code, names two defects;
  - two missing declarations, for example two operators or two types missing from the prelude: each can be added apart;
  - a defect beside an open question of design or orientation in another area, as a CONTESTED row can hold;
  - a case that the row's reproducer or `XXX` test leaves out and that only a probe shows: a fix can turn the test green and leave it failing.
- One defect: symptoms, programs or error messages that one change necessarily repairs together, because they fail at one place in the code; one behaviour that fails under both walk and the compiled path, since a row names the paths that show its defect; a note that adds a fact, a measure or a workaround about the same defect; a part already fixed, told as history.
- Not a defect of the row: a reading that the row itself calls "not a row" or "a reading"; a behaviour that the row itself gives as a documented rule of walk or the checker; a cross-reference to a sibling row, which has its own row. Do not count these.
- "Closes at the switch-over" or one shared fix in the future does not make two defects one: judge whether each can be fixed and tested apart.
- Unsure: the text does not say whether two behaviours fail at one place in the code. Say which two, and what would settle it.

## The output line

Tab-separated, five fields:

    N<TAB>one|several|unsure<TAB>COUNT<TAB>DEFECTS<TAB>REASON

- COUNT: the number of defects (1 for one).
- DEFECTS: for several or unsure, each defect in 15 words or fewer, separated by ` || `; for one, `-`.
- REASON: 25 words or fewer.

Write nothing else, and change no file but your output file.

## Your final message

Its first line: `DONE <chunk> one=<n> several=<n> unsure=<n>`. Then the numbers of the rows marked several or unsure, one line.
