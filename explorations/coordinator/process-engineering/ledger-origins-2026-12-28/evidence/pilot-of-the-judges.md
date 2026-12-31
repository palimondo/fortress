<!-- How far the judges of the ledger study can be trusted: the pilot of 29 December 2026, in which Sonnet 5.6 and Opus 5.6 judged the same rows of the gap ledger, neither seeing the other. The first round, 40 rows: where they differ, who was right by the code, and what was changed before the second round. The judges leave this file closed. -->

# The pilot of the judges

The curator asked to try Sonnet 5.6 in a small pilot. Two agents of Sonnet and two of Opus judged the same 40 rows, 30 open and 10 closed, drawn at random. `python3 tools/rounds.py` prints the table of the rounds from the judges' own files in `judged/`.

## The first round

Run `wf_b5cc1a8d-f06`, 10:09 to 10:20 UTC. It wrote 1.09M tokens, 0.46M of them Sonnet's.

- **The same verdict on 32 of 40 rows.** Sonnet said missing 15 times, Opus 8 times.
- **On the owner they agree.** Each time that both called a row a bug, they named the same owner, the team or us.
- **On who worked beside a gap and left it, they agree on 32 rows too.**

### The eight rows on which they differ

The coordinator read them against the code of both trees (`judged/settled.jsonl` has the ground for each). Opus was right on six, Sonnet on two.

- **R-1036, a bug of the team's.** Walk's check of a declared return type is there, and lets everything pass: `if (true || t.typeMatch(x)) return x;`. Sonnet: missing.
- **R-602, a bug of the team's.** Their object `StridedFullRange3D` lacks two methods that the other ranges define, and a program that calls one dies. Sonnet: missing.
- **R-1571, a bug of ours.** Our check of operator arguments looks at two places where a type is written, and passes over a third. Sonnet: missing.
- **R-1757, a bug of ours.** Our check of size conditions passes over one that names a `where` variable, and the call runs. Sonnet: missing.
- **R-1406, a bug of ours.** Our check of numeral types passes over every parameter type. Sonnet: missing.
- **R-1394, a bug of ours.** Walk's key for generic methods reads the bounds in the header, and passes over those in a `where` clause. Sonnet: missing.
- **R-53, missing.** Nobody has built vectors for an element type outside `Number`, which the team's library asks for. Opus: a bug of the team's.
- **R-63, a bug of the team's.** Their typesetting tool reads a parameter list as a superscript. Opus: a wrong tool. Both say that it's the team's.

**Sonnet's six errors are one error.** It said "missing" where code is there for the thing and passes over a case, or dies at it: "this check was built for static parameters only". The brief allowed that reading, since it called missing what "isn't built yet". Four of the six are bugs of ours. So the whole run would have counted a good part of our own bugs as nobody's.

By the limit that stood before the pilot, at most 4 wrong verdicts of 40, Sonnet did not pass the first round.

### Who worked beside a gap

- The packets of the 40 rows list 35 commits that changed the method around the gap. **Sonnet gave an answer for 15 of them, Opus for 19.** The brief said that a commit which "didn't really work at the place needs no word". So a commit left out by mistake looked the same as one left out on purpose.
- Sonnet left out commits that count on R-353, R-1394, R-1486, R-1792 and two on R-1036. Opus left out two on R-1059, which Sonnet calls missed.
- On six rows a judge found a commit that the script's list doesn't have (R-53, R-353, R-446, R-1036, R-1394, R-1792). Rungs that had the row in their section and left it are among them. So the list is a lower bound, as the plan says.

## What was changed for the second round

- **What is missing, and what is a bug.** The brief now says what the two are for. Missing is what nobody has built, or what the code itself refuses with a message that it isn't built yet. Code that is there for a thing and passes over a case, dies at it or answers wrongly has a bug.
- **Every listed commit gets an answer.** There is a third word, `elsewhere`, for a commit that didn't work at the place, with the reason in a few words. A script holds the answers against its list, and what is left out is asked for once more. These commits are in none of the counts.
- **40 new rows,** 30 open and 10 closed, again judged by both. They belong to the whole run, as those of the first round do. So nothing is judged twice for the pilot alone. The 16 commits that Opus had left out in the first round are asked for beside them.
- **The limit stays:** Sonnet judges the whole run if it is wrong on at most 4 of the 40 rows.

**How the first round counts.** Its rows count as Opus judged them, with the eight above as settled. Opus judged by the old brief, and two of the rows that both called missing look like bugs of the team's by the new one, read in the code and not settled yet:
- R-1303: the checker's test of an object expression is there, and its error is commented out under a TODO, so the wrong program passes without a word.
- R-1220: walk reads a `where` clause, but never binds the variable of a function's own one. The program loads, and stops with 'Missing type n'.

## The second round

Forty new rows, by both models, with the brief as adjusted, on 29 December.

- **The verdicts are the same on all 40 rows:** 24 bugs of the team's, 10 of ours, 3 missing things, 2 wrong texts or tools of the team's and 1 of ours. In the first round it was 32 of 40.
- **Neither judge saw the other's answers.** That was looked up, since 40 of 40 seemed too good: no sentence of one judge's file stands in the transcript of another.
- **Every commit on the script's list got its answer,** 28 of 28 from each model.
- **Commits beyond the list:** here they still differ. Opus added 27 that Sonnet doesn't have, 25 of them kept with a reason, mostly the batch that filed the row itself. Sonnet added 10 that Opus doesn't have. So the whole run counts too few that were kept. For the missed ones the two are close: Opus named 17 and Sonnet 22, 14 of them the same, and four that Sonnet calls missed are `elsewhere` for Opus.
- The coordinator looked at the code behind three of the rows on which both agree, R-916, R-1760 and R-1825. All three verdicts hold.

So Sonnet judges the whole run. The limit was set before the round: at most 4 of the 40 wrong. Two judges can still be wrong together, and the fresh reader at the end, who judges 20 rows anew, gives the rate of error.
