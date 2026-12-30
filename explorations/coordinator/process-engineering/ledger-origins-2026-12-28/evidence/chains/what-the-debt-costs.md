<!-- What the open rows of the gap ledger cost now that the optimization work comes next, asked one question at a time from the curator's words of 30 December 2026, "change in relative priorities and cost of ignoring the technical debt as we enter the next phase of our efforts". A gap that no line of microGPT meets was off the path to microGPT. It can lie on the path of the unboxing, which changes how the compiler decides, for every program: 114 of the 617 open rows are in the code that it edits. 22 open rows let a compiled call run the wrong declaration with no error, in the place that the unboxing's dispatch rung builds on, and 8 of them have no test in a suite; the design of the unboxing names three of the 22. What an open row has cost so far, by cases; what no source says; and where the trigger does not hold. -->

# What does the debt cost now?

30 December 2026, by a clone of the coordinator. **The trigger:** "change in relative priorities and cost of ignoring the technical debt as we enter the next phase of our efforts". The study's report has no word on it. No row was judged anew. The counts are of 617 open rows, by `what-the-debt-costs.py` beside this file. *Counted* is what the script counts, *read* is one reader's reading of the rows' claims, *inferred* is a conclusion.

**The answer in short.** The priority changed because the kind of work changed. The way to microGPT followed one program, so a gap that this program does not meet was off the path. The unboxing changes how the compiler decides, for every type and every program (P-191, P-192, P-198). So a gap that was off the path can now lie on it. What it has cost so far shows in cases, and not as a sum: no source holds a sum.

## 1. What does the optimization touch first?

The compiler's decisions, and no program of its own. PLAN's phase 7 begins with the representation program, 28 to 34 rungs (`representation-design/00-rungs.md`). In its order: one table of how each type is stored (C1), arithmetic on bare numbers (C2a), the choice of the declaration at a call and its dispatch (C3), the class loader's rewriting of stamped code (L1, L2a, L3a), then tuples, fields, closures, cells and the array store. P-198 asks each to be designed for all that the team specifies.

*Why the next:* if it touches decisions, which open rows lie in them?

## 2. Which of the 617 open rows lie there?

- **114 are the code generator's or the run time's,** the code that every one of these rungs edits: 66 bugs of the team's, 26 of ours, 22 missing things. A change of ours has already worked beside 64 of them and left them (*counted*).
- By rung, from the claims (*read*, examples):
  - C1, the table: a type with two names at run time (R-995), a numeral at a program's own sized number type (R-1754).
  - C3, the choice at a call: section 3.
  - L1, the names of stamped classes: R-559, R-1472, R-1831, three rows of one cause, how a union's name is spelled.
  - C4 and C5, tuples and closures: R-339, R-1622, R-1708, R-1827.
  - C7a, S1 and S5, the cells and the store: R-466, R-948, R-984, R-1478, R-1533.
- **The design knows the gaps of the store, and hardly those of dispatch.** The rung table names one open row, R-1478, which waits for the curator's answer (review-queue item 675). The documents on the store and on variance name R-466, R-948, R-984 and R-1533, and R-538, R-851 and R-1622. The two on the code generator and the class loader name R-112, R-538 and R-1356 alone (*counted*, by search). Of the 22 rows of section 3's first group, 11 stood in the ledger by 22 December, when the table was last brought up to date, and are named nowhere in the design: R-400, R-480, R-694, R-1257, R-1308, R-1310, R-1390, R-1437, R-1510, R-1568, R-1587.
- Climb batch 46's review saw the link from the other side: four decisions that the compiler still takes in more than one place, and "unboxed numbers have to pass each of them" (`reviews/batch-46-review.md`, section 4). Under two of them it names rows: R-1822; R-1310 and R-1821 (its list, 6 and 7).

*Why the next:* a gap that stops with an error is found by whoever meets it. Which are silent?

## 3. Which open rows give a wrong answer with no error?

In a valid program, compiled, by the claims of the code generator's, the run time's, the checker's and the library's rows (*read*, so a few either way; walk's 168 rows and those of the prelude alone were left out):

- **22 run the wrong declaration or the wrong clause:** R-400, R-480, R-538, R-694, R-851, R-1257, R-1308, R-1310, R-1390, R-1437, R-1510, R-1568, R-1587, R-1622, R-1705, R-1726, R-1809, R-1810, R-1821, R-1831, R-1843, R-1853. 12 are ours, 10 the team's. Changes worked beside 12 of them and left them.
- **9 lose or reorder a write or an initialiser:** R-313, R-466, R-948, R-984, R-1011, R-1344, R-1345, R-1533, R-1751.
- **10 give a wrong value or text:** R-700, R-781, R-880, R-904, R-912, R-913, R-956, R-1152, R-1541, R-1808.

The first group is about one decision, which declaration a call runs, taken by the checker and again by the dispatch. C3 is to build "the one choice function" there, out of the arrays that today's dispatch is written from (the rung table, C3's note).

*Why the next:* would the optimization's own checks see such a row?

## 4. Would they make a measured gain or a test untrustworthy?

**A measured gain: hardly. Here the trigger does not hold.**
- The programs that measure pass. The two `CC64` stress programs pass every assert on both paths (F-511), and microGPT's three programs pass their checks compiled, 40, 40 and 14 (F-491). By a search of the open rows for their names, two touch what C4 does, and it goes round both today: R-1346, met by its arrays before they had sizes, and R-1369 (*read*).
- What does make their times uncertain is no row: two runs of the same code lay 17 % apart in their median, and other measures up to 39 %, from a cause that nobody has found (F-526).

**A test: yes, in three ways.**
- **A form that nobody tests can change unseen.** Of the 22 rows of the wrong choice, 8 have no test in a suite (R-400, R-480, R-694, R-1390, R-1510, R-1622, R-1810, R-1853), and 7 of the 9 on writes have none (*counted*). The rung table verifies by "tests; suites".
- **The proof that a clean-up changed nothing keeps the wrong answer too.** The consolidation rungs are proved by equal class files. That is right for them, and it says nothing of whether the old answer was right (*inferred*).
- **Some rows wait for the unboxing to begin.** R-1530, equality of value objects by NaN bits: "No Fortress program reaches it today: every compiled field is a box". Rung C6 makes the fields flat. R-466: a second initialisation is ignored in silence, against the api. R-953 warns that an unboxed store "has the same shape" as one that loses updates, unless it gets an api for its slots.

*Why the next:* that is the cost to come. What has it cost already?

## 5. What has an open row cost when later work met it?

- **It stopped the goal, once that can be shown.** R-1063, the checker's crash on a grammar api, was filed on 17 November (climb batch 33). Climb batch 39 listed it among the rows left in a file that its rung edited. Climb batch 40's plan says that it "stops the compiled link of the APL program", and left it again, since no rung edited that file. Climb batch 41 mended it on 12 December, as one of the last four walls before microGPT ran. The other three (R-1435, R-1436, R-1441) were found on 11 December, so nobody had set them aside. Earlier walls were not looked at.
- **It turned from a stop into a silent wrong answer, twice in three days.** Beside the known R-1558, climb batch 44b's rung P let a compiled call pass a pair: "One loud failure has become a quiet wrong answer" (R-1705; `reviews/batch-44b-review.md`). Beside the known R-559 and R-1472, climb batch 46 let an object at a union run: "a wrong answer without a word is worse than a stop" (R-1831; `reviews/batch-46-review.md`, section 3).
- **It hid others.** A refused pair in `Map`'s api had hidden 14 errors of the component (R-1649; climb batch 42d's record). R-1346 ends a declaration at its first error, so the errors behind it are not counted.
- **It was mended in part, and came back.** 73 of the 617 open rows are what an earlier repair should have covered: 48 of them bugs of ours (*counted* from the judges' answers).
- **It was read again and again.** A third rung or a later one has met 70 of the open rows that are free to be mended (the report). R-507 was met 13 times. Eight of these changes edited the very method, the attempt by coercion, and none closed it.
- **It holds the team's programs off the compiled path.** 46 of their 52 demos do not run compiled, and one line of the library's quicksort, R-1660, alone stops some 23 (climb batch 46's review, section 1).

*Why the next:* these are cases. Is there a sum, and does waiting make a repair dearer?

## 6. Does a gap get dearer by waiting?

**The sources are silent.** The one price on record is climb batch 38's, 146,000 to 166,000 tokens for a small row, worker and skeptic together. Nobody compared a row that was mended at once with one that waited, or the time that a review spent on known rows. PLAN's sentence that a gap under the optimization "would then have to be found again in faster and harder code" is the coordinator's, of 29 December, and a reason, not a finding.

The chain ends here.

## What this leaves standing

- **The root (*inferred*).** "On the path" was asked of a program. For the optimization it has to be asked of a decision of the compiler: a row is on the path if it lies where a rung decides something for every type. The ledger's rows carry their area, but not that decision. So neither the rung table nor the report shows which ones are debt now.
- **The debt that the unboxing meets is small beside the ledger:** 114 rows by the widest count, and 41 silent ones by the narrowest, some of them the same. The 617 as a whole don't show it.
- **For the climb, setting aside was mostly cheap by this look:** one of the last four walls was a known row.
