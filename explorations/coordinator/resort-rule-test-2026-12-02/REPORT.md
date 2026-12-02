<!-- The test of the FACTS re-sort's rules, as the curator took them on 2026-12-01, on 41 real entries: where each rule fails or does not decide, with the smallest change of its words, four candidate rules for the one-line openings with their counts, and each entry as the rules make it; by an Opus worker on 2026-12-02, which wrote nothing to FACTS, POSITIONS or the gap ledger. -->

# The re-sort's rules, tested on 41 entries

The rules are the six bullets of `explorations/coordinator/record-consolidation-plan.md`, "Open questions for the recap", question 2, with his answer on bare verdicts. They were applied as written, without improving them, to 41 entries: the experiment's 30 (`experiment-2026-11-30-unskilled-fable/evidence/9-what-facts-entries-are-made-of.md`), seven of which the sorting map keeps whole across subjects, and the 11 more that the map's pilot cases bring (`postmortem-2026-11-24-record-regrowth/evidence/sorting-map/MAP.md`, section 7). Each entry was read at `b4ebc0adf`, the last commit that changed FACTS, with its claims from the map's claims files and its disposition from `map.json`. Where a rule gave a wrong result, two readings or no answer, it is written down below and the reading closest to the goal was taken.

The page for the curator, https://claude.ai/artifact/E9KvMCqSCPW2no9ZdJ12cK, is built from `evidence/` by `evidence/build.py`, which also writes this report. Added words in the new texts are marked `<ins>`, compared sentence by sentence with the current text; a row citation's new form, R-307, counts as its old form, "row 307", so it is not marked.

## 1. The counts

- Entries tested: 41. After the rules: 38 entries. 10 send one or more claims to another entry (F-19, F-90, F-141, F-174, F-228, F-256, F-299, F-374, F-383, F-63), F-19 to a new one; 4 are retired, since every claim left (F-54, F-108, F-143, F-359); 27 are rewritten in place.
- Their lines: 63,322 characters today, 49,905 after the rules, not counting the sentences that owner entries outside the 41 take; their openings 7,787 and 6,264.
- Rule findings: 2 failures, 20 gaps, 2 rules applied with no failure or gap (section 2).
- Candidate rules for openings tried: 4 (section 3).

## 2. The rules' failures and gaps, rule by rule

### 2.1 The shape of an entry

The words: "The opening states the main claim in the subject's own words and nothing more; the body never restates it and holds, in this order, each part the entry has: limits (conditions and exceptions), how it works (mechanism), what it means for the work, open defects (row number and a few words), a worker's choice, evidence (tests, and observed, read in the code or inferred), the report section."

1. **Gap: No part for further claims on the subject.** Entries: F-252, F-256, F-90, F-63, F-141, F-174, F-314, F-343, F-374, F-408, F-388, F-299.
   - What it gave: Most entries hold several claims on one subject: F-252 about twelve, F-256 five, F-174 four rules of the specification. The body's list names limits, mechanism, meaning, defects, choice, evidence and the report, and no part for a second claim that is none of these.
   - Why that is wrong or open: Without a part, a writer either splits each claim into an entry of its own, which the subject rule does not ask, or files it under a part it is not, such as a limit.
   - The reading taken: Further claims on the subject come first in the body, before the limits.
   - The change of words: "... holds, in this order, each part the entry has: further claims on the subject, limits (conditions and exceptions), ..."
2. **Gap: An opening that is a list, or two claims joined by "and".** Entries: F-63, F-90, F-314, F-78, F-141, F-299, F-374, F-408, F-291, F-383, F-280.
   - What it gave: "The main claim" assumes one. F-63 and F-90 open with a list of separate forms; F-78, F-141, F-299 and F-374 join two claims by "and"; F-291, F-383 and F-408 put a defect with its row in the opening; F-280's opening is R-807's defect itself.
   - Why that is wrong or open: Where no claim is the main one, the rule does not say what the opening states. Where the opening is a row's defect, cutting the defect leaves no opening.
   - The reading taken: A second claim on the subject went to the body; a claim on another subject left; a defect went to the body's open defects; where no claim is main, the opening kept what the list shares; F-280's opening became the library's rule that its body states.
   - The change of words: "The opening states the main claim, or what the entry's claims share, in the subject's own words, and nothing more: no defect, limit or second claim."
3. **Gap: "Limits" against "open defects".** Entries: F-256, F-291, F-365, F-157, F-279, F-141.
   - What it gave: A case that the code does not handle is both a limit and a defect. F-256's three cases "not read" have one row among them; F-291's shapes "not run" and F-365's untested row-lift form have none; F-141 keeps two contested rows, R-663 and R-825, whose question is whether the behaviour is a defect at all.
   - Why that is wrong or open: Put under limits, the case stays in the entry; put under defects, its description goes to a row, which must then exist.
   - The reading taken: A case with a row is an open defect, named by its row; a case with no row that the entry states as not built, not run or not tested is a limit and stays; a contested row's behaviour stays as a limit with its row.
   - The change of words: "limits (conditions, exceptions, and what is not run or not tested), ..., open defects (each with its row number and a few words)"
4. **Gap: No part for the decision that an entry builds.** Entries: F-44, F-67, F-78, F-130, F-141, F-174, F-228, F-299, F-314, F-407, F-408, F-163, F-102.
   - What it gave: 13 of the 38 entries point to a decision of the curator's, as "It builds P-48" or "P-43 keeps the rule". The shape names a worker's choice and no curator's decision.
   - Why that is wrong or open: The pointer to the decision is how a reader knows that a behaviour is decided, which changes what the reader may change.
   - The reading taken: The pointer stays, in the place of the choice, after the open defects.
   - The change of words: "... a worker's choice, marked as one, or the decision that the entry builds (P-N), ..."
5. **Gap: No part for pointers to other entries.** Entries: F-252, F-299, F-44, F-67, F-141, F-102.
   - What it gave: F-252 points to F-257, F-258, F-274, F-275, F-318 and F-375; F-299 indexed about 25 family entries; F-67 points to F-69 and F-146. The shape has no part for them.
   - Why that is wrong or open: A pointer that carries a limit of the claim is needed; an index of entries is what the openings, loaded as an index, already give.
   - The reading taken: A pointer that carries a limit stays, with the limits; an index of entries was cut as detail; a claim restated from another entry was cut to a pointer.
   - The change of words: Under limits: "a limit that another entry holds is a pointer to that entry"; and in the cut: "a list of other entries is cut".
6. **Gap: "What it means for the work" is optional here, required elsewhere.** Entries: F-103, F-286, F-179, F-395.
   - What it gave: The shape lists the meaning and the evidence "each part the entry has". The record's form in the `fortress-repo` skill asks every entry for what it means for the work and for its test or command. F-103 names no evidence; the new walk entry made from F-19 has none; most entries state no meaning.
   - Why that is wrong or open: Applied as written, the rules add nothing, so entries without a meaning or evidence stay so.
   - The reading taken: Nothing was added.
   - The change of words: Either "each entry states what it means for the work and its evidence", or the record's form drops the requirement.
7. **Gap: History that is evidence.** Entries: F-359.
   - What it gave: F-359's history is the evidence for a question of the team's intent, the check that the split rule asks for. The evidence part names tests, observation, reading of the code and inference, not the history.
   - Why that is wrong or open: The cut then removes evidence that the split rule's own check needs.
   - The reading taken: Cut, since P-178 settled the question; the history file keeps it.
   - The change of words: "evidence (tests, and observed, read in the code, read in the history or inferred)"

### 2.2 The split

The words: "A claim is one thing that can be true or false on its own and change apart from the others, and it is the unit that moves; an entry holds one subject, and a claim on another subject moves to that subject's owner entry, by the sorting map; a claim takes its own conditions, meaning, tests, evidence and report section with it, and a sentence that does two jobs goes with the claim it serves; a defect's description goes to its ledger row; a worker's choice stays, marked as one; before a sentence is treated as a defect, the writer checks whether the team built the behaviour on purpose."

1. **Gap: "By the sorting map": the width of a subject.** Entries: F-19, F-90, F-44, F-130, F-163, F-343, F-388, F-252.
   - What it gave: The map joins 566 labels of the claims files into 153 subjects. Its subject for F-19 joins the specification's rule, walk's tasks and the compiled forks, so the map keeps F-19 whole; the claims files give F-19 five subjects. The same holds for the seven entries the experiment named.
   - Why that is wrong or open: Read by the map, F-19 stays one entry whose opening is not its subject's main claim, and the walk claims cannot be found by an opening. Read by the claims files, F-388 splits into four entries of one design.
   - The reading taken: The claims files' subjects where the map joins claims about different paths or parts that can change apart (F-19, F-90); the map's subject where the claims are one design on one path and what follows from it (F-44, F-163, F-343, F-388). For F-130 the bare-verdict rule settled it: its second subject's sentences are R-700's cause.
   - The change of words: "an entry holds one subject: one behaviour on one path, or one part of the library or the specification, with what follows from it; ... moves to that subject's owner entry, by the sorting map where its subject is no wider"
2. **Failure: The map's dispositions against the rules' words.** Entries: F-90, F-157, F-291, F-365, F-404, F-228, F-374, F-359, F-332, F-351, F-395, F-314.
   - What it gave: The plan names the map as the re-sort's plan. Followed, the map sends present properties to the history or the plans because of their wording (F-90's `String` and `QQ` claims, F-157's "measured under walk only", F-291's "Not run", F-365's untested row-lift form, F-404's "Without it", F-228's read through a trait); sends classes and routes to the detail (F-314, F-395); merges a history into an entry (F-359 into F-388); and moves a sentence that serves the entry's own claim (F-332 to F-299, F-365's memo to F-65, F-351's exception table to F-373).
   - Why that is wrong or open: The shape keeps limits, meaning, evidence and the route; the split keeps a sentence with the claim it serves; FACTS holds no history. In 12 of the 41 entries the map's disposition loses or misplaces a part that the rules keep.
   - The reading taken: The rules' words over the map's dispositions; the map only for the subject and the owner.
   - The change of words: "... moves to that subject's owner entry, by the sorting map's subjects and owners, not its kinds or its lists of what goes out"
3. **Gap: No owner for the subject.** Entries: F-19, F-174, F-44, F-252.
   - What it gave: Walk's task spawning (F-19) and walk's refusal of an overload at a `T extends Any` parameter (F-174) have no owner entry. The map lists five such subjects, among them "walk: two instantiations of one trait", which R-416 in F-44 and F-252 belongs to.
   - Why that is wrong or open: The rule moves a claim to its owner entry and does not say what happens when there is none.
   - The reading taken: A new entry for F-19's walk claims; F-174's walk half went with the map's part to the checker's owner, F-75, against the one-subject rule; R-416 stayed as a pointer in place.
   - The change of words: "... moves to that subject's owner entry, or to a new entry where the subject has none"
4. **Gap: An entry whose every claim leaves.** Entries: F-54, F-108, F-143, F-359.
   - What it gave: Four of the 41 entries are left empty. The rule does not say that the number is retired, nor what becomes of the pointers to it. By `git grep -l -w` at the base, 241 files name F-54, 133 F-108, 228 F-143 and 85 F-359, most of them past landing records; among the live ones, F-53 cites F-54, R-430 cites F-108, and R-663 and R-716 cite F-143.
   - Why that is wrong or open: A row that points into FACTS dangles once the entry goes, and the record's rule on which part may point to which does not say whether a row may point to an entry at all.
   - The reading taken: Each is retired, with where each claim went; the pointers are listed, not changed.
   - The change of words: "An entry whose every claim leaves is retired: its history names where each claim went, and the split command lists every pointer to its number for repointing."
5. **Failure: The row has no room for the description.** Entries: F-108, F-157, F-44, F-141.
   - What it gave: Of the 25 rows that would take text from these entries, 13 have under 50 characters of notes left, 5 of them none or one: R-298, R-416, R-430, R-458 and R-112. `ledger.py note 430 ... --check` refuses F-108's three JVM flags, 211 characters, with "the note does not fit"; R-299 cannot take F-157's measured 58 to 63 times, which corrects the row's 54.
   - Why that is wrong or open: Where the row already holds the description, the move is a cut and costs nothing. Where the entry holds what the row lacks, the rule's move cannot be made with the ledger's note command.
   - The reading taken: The move is listed, not made; this test writes no row.
   - The change of words: "a defect's description goes to its ledger row: cut where the row holds it, and written by a rewrite of the row where it does not"
6. **Gap: A defect that names no row.** Entries: F-67, F-256, F-343, F-252.
   - What it gave: F-67 states the refusal to infer a `bool` with an `XXX` test and no row; it is R-307. F-256's refusal at name binding and two "not read" cases name none, and none was found. The map labels F-343's `'a' || 'b'` and F-252's `o[\T\]` sentence defects with no row; read in place, neither is one.
   - Why that is wrong or open: The rule sends the description to "its ledger row" and does not say to look for one, or who files a new one.
   - The reading taken: Searched by the defect's words (F-67, found); kept as a limit where none was found; kept as a property where the team's-intent check or the next sentence showed no defect.
   - The change of words: "... goes to its ledger row, found by the ledger's search, or to a new row handed over for filing"
7. **Gap: Positive rows.** Entries: F-157.
   - What it gave: R-298 and R-299 are POSITIVE-VERIFIED: measurements of cost, not defects. The rule speaks of a defect's description.
   - Why that is wrong or open: The curator's rule of 2026-11-30 cuts any restatement of an open row, and positive rows are open, so the two readings differ only in words; his question on the 117 positive rows, whether some belong in FACTS, bears on it.
   - The reading taken: Cut to pointers, as a defect's would be.
   - The change of words: "a defect's or a measurement's description goes to its ledger row"
8. **Gap: Where a worker's choice goes.** Entries: F-141, F-228, F-78, F-332, F-374, F-63.
   - What it gave: "A worker's choice stays" and "a claim takes its own conditions ... with it" disagree when a choice qualifies a claim that moves: F-141's "That rule is the coordinator's call" qualifies the reduction rule that goes to F-228. Choices come from an agent (F-78), a judge (F-332), a planner (F-374), the coordinator (F-141) and a worker (F-63); R-592 holds one as a ledger row of class "deliberate".
   - Why that is wrong or open: The rule says neither which way the choice goes, nor whether a choice that the ledger holds as a row is also kept in the entry.
   - The reading taken: The choice moves with its claim; F-141 keeps D3 with R-592 beside it.
   - The change of words: "a worker's choice stays with the claim it qualifies, marked as one"
9. **Gap: A choice the entry states as a property.** Entries: F-237.
   - What it gave: The checks of 2026-11-24 found that F-237's opening states as established a place that the coordinator chose as a default. The rule marks the choices an entry names.
   - Why that is wrong or open: A choice stated as a property is not found by reading the entry.
   - The reading taken: Not re-checked; nothing was added.
   - The change of words: "... marked as one; the writer reads the claim's report section for a choice the entry does not mark"
10. **Gap: The team's-intent check names no evidence.** Entries: F-343, F-252.
   - What it gave: Applied to F-343, a grep found `||` declared only with a `String` first in both libraries, so the refusal of `'a' || 'b'` is the team's design. The rule does not say what evidence settles the check, nor whether it is run again on a row already filed.
   - Why that is wrong or open: The plan's FACTS section lists the evidence (a team comment that states the rule, a commit message, the same choice across its types); the rule's words do not.
   - The reading taken: The library's own declarations as the evidence.
   - The change of words: "... checks whether the team built the behaviour on purpose: a team comment that states the rule, a commit message, or the same choice across its types"

### 2.3 Mechanism

The words: "Only what a worker needs to change or rely on the behaviour stays, the route and the classes to search for; the rest is cut."

1. **Gap: File and line: mechanism, or evidence.** Entries: F-63, F-78, F-111, F-286, F-351, F-279.
   - What it gave: Most entries cite `File.java:120-140`. Read as mechanism, a line number is not "the classes to search for" and is cut; read as evidence, it is "read in the code" and stays. The checks found the cited lines moved in five of these entries.
   - Why that is wrong or open: The two readings differ on most entries, and neither re-reads a moved line.
   - The reading taken: Evidence: file and line stay; the moved ones are flagged on the page, not fixed.
   - The change of words: "... the route and the classes and methods to search for; a file and line go with the evidence"
2. **Gap: A route that is also a row's cause.** Entries: F-78, F-252, F-90, F-280.
   - What it gave: F-78's second attempt exists because of R-507; F-252's search for the Meet Rule is R-539's cause; F-90's `SUFFIX_SUM` form works around R-661. The mechanism rule keeps the route; the bare-verdict rule cuts the row's cause and workaround.
   - Why that is wrong or open: Two rules give opposite answers to one sentence.
   - The reading taken: The route and the behaviour stay; the words that explain the row's cause go to the row.
   - The change of words: Under bare verdicts: "the row's message, example, cause and workaround are cut; the route of the entry's own claim stays"

### 2.4 The cut

The words: "What the reader does not need is cut; `record.py set` keeps the whole earlier line in the entry's history, and the entry names its report section where it has one. Nothing "goes to the report": the report is the entry's source and holds it already."

1. **Gap: A closed row.** Entries: F-78, F-174, F-228, F-291, F-179.
   - What it gave: "(row 541)", "(row 398, fixed)", "since row 534's fix", "(row 718, fixed)", "(row 832, fixed since)", "row 302's fix". The shape's parts name open defects only.
   - Why that is wrong or open: Some carry a present property (F-228's read through a trait); one is the entry's evidence (F-179).
   - The reading taken: The closed row's number was cut and its property kept, except where it is the evidence.
   - The change of words: "a closed row's number is cut, unless it is the entry's evidence; the property it carried stays"
2. **Gap: A value that each landing replaces.** Entries: F-240, F-299, F-54.
   - What it gave: F-240's times, F-299's count of 373 of 401 bindings (372 of 402 by the checks of 2026-11-24) and F-53's distance change at every landing.
   - Why that is wrong or open: The rules say nothing of how such a value is kept current, or in which entry.
   - The reading taken: Kept, each in one entry, with the gate it was read at.
   - The change of words: "a value that each landing replaces is stated once, with the gate it was read at"
3. **Gap: No step for a claim found false, gone or beyond its support.** Entries: F-44, F-63, F-78, F-102, F-111, F-252, F-286, F-299, F-351, F-19.
   - What it gave: The checks of 2026-11-24 found claims false today (F-63, F-111, F-299's count), cited things gone (F-44's probe, F-102's pointer, moved lines in five entries) and claims beyond their support (F-252, F-237). The plan's step 3 says "fix the claims that are false today"; the rules' bullets give no such step.
   - Why that is wrong or open: Applied as written, a false claim is moved or kept like a true one; the cut removed some only by chance.
   - The reading taken: A gone thing or a wrong pointer was cut or replaced; the rest stays, flagged on the page.
   - The change of words: A new bullet: "A claim that the checks find false, beyond its support or citing a thing gone is fixed or cut before it is placed."

### 2.5 No mark on an opening

The words: "No mark on an opening whose body limits its claim; the pilot's test of decisions, with a reader given only the openings and fetching on demand, runs once with a mark and once without."

1. **Decided: Applied with no failure; its cost is in the openings.** Entries: F-291, F-383, F-408, F-314.
   - What it gave: Four openings lost a defect or a limit to the body under this rule and "nothing more". With no mark, the opening alone answers the safety question in 2 of the 38 entries (section 3).
   - Why that is wrong or open: The rule decides every case; whether its cost is right is the test of decisions' question.
   - The reading taken: No mark.
   - The change of words: None.

### 2.6 Bare verdicts

The words: "A bare verdict with its row number counts as a pointer and stays; the row's message, cause and workaround are cut. (His answer of 2026-12-01 to question 2.)"

1. **Decided: Decided in every entry where the row holds the text.** Entries: F-130, F-383, F-407, F-279, F-141, F-174, F-228.
   - What it gave: Examples, causes and workarounds went to their rows: R-700's generator, R-1160's compiled test, R-1161's unsized `Array`, R-663's `pick` example, R-717's `List[\Shape\]`. Where the row already held them, nothing was lost.
   - Why that is wrong or open: The rule needs only one word more: an example is part of the row's message.
   - The reading taken: An example was cut with the message.
   - The change of words: "the row's message, example, cause and workaround are cut"

## 3. The openings

Four candidates were applied to the openings of the 38 entries that the rules leave. Safety: whether, from the opening alone, a reader can tell when the body changes what to do. Lookup: whether, from the opening alone, a reader can tell when the body is needed for a task. One reader judged each once; the search words of D were written by the same writer, who knew each body, so D's lookup count is an upper bound. B and D add nothing a reader could act on for safety, so they score as A there; C scores as A for lookup.

- **A, the claim only.** The opening states the main claim in the subject's own words and nothing more. This is the re-sort's shape rule, with no mark. Safety: yes 2, in part 0, no 36. Lookup: yes 27, in part 11, no 0. Length: 6,264 characters. Safety fails wherever the body holds a limit, an open defect or a choice, since the rule keeps them out of the opening. The experiment's reader found that the body changes what a reader does in 19 of its 30 entries, read with today's longer openings; with the openings cut to the claim, and any limit, defect or choice a worker could meet counted, it does in 36 of these 38. Lookup fails in part where the body serves a task the opening does not name, such as F-67's message for an unknown size.
- **B, the claim with a path letter.** Candidate A, with one letter in front for where the claim holds: W walk, C the compiled path, B both paths, L the library, S the specification, H the harness and the gate, T the tools and the repository. This is the curator's suggestion of one letter with a legend. Safety and lookup: as A. The opening's words already name the path or the area in 36 of the 38; in F-157 and F-286 they imply the library by its own types. A second letter fits as well in 9 of the 38. Length: 6,340 characters. Almost every opening already names its path in words, such as "Under walk" or "The compiled checker". The letter adds no answer to either question, and it is open to two readings where a claim of the library holds under walk, or where a prelude is the compiled path's library.
- **C, the claim with its main limit.** Candidate A, with the one limit, exception or open defect in the body that most changes what a reader does. The experiment's reading proposed it; it breaks the shape rule's "nothing more" and the rule of no mark. Safety: yes 14, in part 24, no 0. Lookup: as A. Length: 8,243 characters, 1,979 more than A. Where the body holds one thing that changes what to do, the opening can carry it; where it holds several, as F-141's six open rows do, one limit answers in part only.
- **D, the claim with search words.** Candidate A, with the names a lookup would search for in parentheses: the classes, operators, tests and messages that the body is about. This is the curator's point that the search words are fine. Safety: as A. Lookup: yes 38, in part 0, no 0. Length: 8,947 characters, 2,683 more than A. The words name the tasks that need the body, so lookup holds in every entry. They do not say when the body changes what to do. The same writer wrote the words knowing each body, so the count is an upper bound.
- An open defect or a choice the curator has not decided sits in the body of 24 of the 38; a mark would flag those, and not say which task they touch.

What the counts carry: no candidate answers safety from the opening alone in most entries (A 2 of 38, C 14 and 24 in part), so safety rests on fetching the entry whole before acting, as the goal says; the search words answer lookup (D 38 against A 27); the path letter changes no count: the words already name the path or area in 36 of 38 and imply it in 2, and a second letter fits as well in 9. No recommendation beyond these counts is made.

Each entry, as letter, safety A then C, lookup A then D, and what in the body changes what to do:

- F-19: S; safety no, partly; lookup yes, yes; a program cannot count on parallel runs; `seq` makes a loop sequential; the programs' parallelism comes only from loops, tuples and arguments
- F-new: W; safety yes, yes; lookup yes, yes; nothing
- F-44: C (or L, W); safety no, partly; lookup yes, yes; walk applies no exclusion (R-416); the `ANDCOND` of two relational predicates (R-458); P-43 keeps the rule
- F-67: C; safety no, yes; lookup partly, yes; no inference of a `bool`, `dim` or `unit` static argument (R-307)
- F-78: C; safety no, partly; lookup partly, yes; the order of attempts, two of them an agent's choice; an instance at an intersection type dies as it loads (R-559)
- F-90: L; safety no, yes; lookup partly, yes; `SUFFIX_SUM` avoids a strided range, which the checker refuses (R-661)
- F-102: H; safety no, partly; lookup yes, yes; the compiled corpora differ; a `.test` file only for a refusal at load; imports from `test_library/`; the message is not compared
- F-103: H; safety no, partly; lookup yes, yes; such a defect needs two `.test` files; a plain-named compile test is red on any error; a key whose program compiles is red
- F-111: H; safety no, yes; lookup yes, yes; an edit of a helper of `nativeHelpers/` can move the counts
- F-130: L (or C); safety no, partly; lookup yes, yes; the compiler prelude's ∔ and ∸ saturate (R-348); one library body wraps where it should not (R-700)
- F-141: W; safety no, partly; lookup partly, yes; the lone parameter, the function-domain parameter and the F-bound each take another instance; six open rows; two defaults of a rung
- F-157: L (or W); safety no, partly; lookup partly, yes; the override was measured under walk only; views through the library cost more (R-298, R-299)
- F-163: S (or T); safety no, yes; lookup yes, yes; on some topics the team's restart is later (F-166)
- F-174: S; safety no, partly; lookup yes, yes; a restriction stated as the compiled path's; neither path runs every set; five open rows
- F-179: B (or T); safety no, yes; lookup yes, yes; a fix in one copy does not reach the other
- F-228: W; safety no, partly; lookup yes, yes; the contexts that direct it; the fallback where a type does not fit; three open rows; the coordinator's call
- F-237: C; safety no, partly; lookup yes, yes; a type ill-formed where written is reported at the declaration; R-776
- F-240: H; safety no, yes; lookup yes, yes; the distance stage ran under a suite's load; times compare only under a like load
- F-252: W; safety no, partly; lookup partly, yes; the pairs that are not read again, the exclusion and its withdrawal, two open rows
- F-256: C; safety no, partly; lookup partly, yes; three cases not read; a type `where`-clause variable refused at name binding on both paths
- F-279: W (or L); safety no, yes; lookup yes, yes; compiled, a shifted `Array2`'s column or row subscript is refused (R-1161)
- F-280: L; safety no, yes; lookup yes, yes; another type's own `=` is reached only through a `FortressLibrary` trait, else identity (R-807)
- F-286: L; safety yes, yes; lookup yes, yes; nothing
- F-291: C; safety no, partly; lookup yes, yes; measured once; shapes not run; `()` fails (R-339); a generic operator on a tuple fails (R-1056); no gated test
- F-299: W; safety no, partly; lookup yes, yes; 15 names run walk's own operations; the `FlatString` carrier; the refusals at load; three departures in the skill
- F-314: W (or L); safety no, partly; lookup yes, yes; `ZZ`'s `CHOOSE` out of range answers otherwise; `nanoTime`'s type (R-75)
- F-332: W (or L); safety no, partly; lookup yes, yes; `FileWriteStream` makes no flush after a non-flat write, a judge's choice; `uncheckedReadChar` answers -1 at the end
- F-343: B; safety no, partly; lookup partly, yes; `'a' || 'b'` is refused; a string built at run time is a new object; a test that needs a rope joins a literal with a variable
- F-351: C; safety no, partly; lookup yes, yes; the atomic expression's limits (R-322); a nested block sees another thread's plain write (R-984)
- F-365: C; safety no, partly; lookup yes, yes; the model's row-lift form is not tested; four open rows, two accepted and dead at run time
- F-374: C; safety no, partly; lookup partly, yes; a `value` object with a `var` field (R-112, `Lazy`); every access pays a check (R-641); the planner's choice, not decided
- F-383: H; safety no, partly; lookup partly, yes; a `fail` is asserted only as a stop at load; a syntax check's refusal counts as 'Failed after load' (R-1160)
- F-388: C (or L); safety no, partly; lookup yes, yes; a program's object below a number type is refused; R-1081; R-1082
- F-395: W; safety no, yes; lookup yes, yes; `ReflectCollection()` and `ReflectMethod()` register only when called
- F-404: T; safety no, yes; lookup yes, yes; a seed without `build-one` empties both caches and stops a compiled run
- F-407: B; safety no, yes; lookup yes, yes; two departures on the compiled path (R-1131, R-1132)
- F-408: C; safety no, partly; lookup yes, yes; the order by place, which P-181 rejects where it decides (R-1136, R-1143, R-1145); a kept tie
- F-63: L; safety no, yes; lookup partly, yes; the forms are a worker's choice

## 4. Each entry's result

### The seven entries that the map keeps whole across subjects

#### F-19, the specification's parallel evaluation

Result: Split in two: the specification's rule stays; walk's tasks go to a new entry; the compiled forks go to F-350. The map (2026-11-24): "F-19 · rewritten in place: "the code generator: forking and the range grain" (owner F-350) · out: detail 13 · defects: rows 982, 987 (6) · check: unsettled."

- F-19 **By the specification, the iterations of a `for` loop, the elements of a tuple, and the arguments of a call or an operator may run in parallel, and a program must assume that they do.** A `for` loop is sequential only if every generator is, as `seq(g)` or `sequential(g)` makes it. An implementation may also run them one after another (`evaluation/parallelism.tex:95-97`), so a program cannot count on parallel runs either. By grep, no program under `explorations/`, the model programs and the probes, writes `spawn`, which starts an explicit thread, or an `also do` block, so their parallelism comes only from loops, tuples and arguments. The revival's tests under `ProjectFortress/` write both. Source: `Specification/basic/expressions/for.tex:28-32`, `tuple-expr.tex:23-24`, `operator-app.tex:58-59`, `evaluation/parallelism.tex:57-87`.

- F-new **<ins>Under walk, every block</ins> of a <ins>split range is a task, and</ins> the elements of a tuple, <ins>the operands of an operator</ins> and the arguments of a call <ins>start</ins> a task only where <ins>`TupleTask.worthSpawning`</ins> judges it worth it.** 

Where each claim that leaves goes:

- Walk's tasks, `TupleTask.worthSpawning` and "every such block is a task": to a new entry. The subject, walk's task spawning, has no owner entry. F-19 gives these claims no evidence and no report section of their own, and the checks of 2026-11-24 left "every block is a task" unsettled.
- Compiled, the first block runs in place and each other block forks where `BaseTask.forkIfProfitable` judges it worth it; the compiler prelude's `parloop` splits down to `FORTRESS_LOOP_CHUNK`, 1 by default: to F-350, the owner of the compiled forks, which lacks it.
- The analyzer counts no call of a function declared later in the file (R-987): to F-350, which holds R-982 and lacks R-987.
- A `for` loop over a range without `seq` runs by splitting the range into `do … also do … end` blocks, and a range with a stride splits down to single elements: to F-350, beside its grain of 16.
- Walk's library splits a `ZZ32` range into chunks of at most 16 elements; compiled arguments fork where `ParallelismAnalyzer` marked the argument tuple, with their joins; R-982: cut. F-350 states each.
- `FORTRESS_THREADS` sizes the pool: cut. The `fortress-repo` skill states it.

What changed and why:

- The map keeps F-19 whole, under its subject "the code generator: forking and the range grain". That subject joins six labels of the claims files: the specification's rule, walk's tasks, the compiled forks, the library's range split, the parallel shape at microGPT's sizes and the programs. Kept whole, the entry's opening, the specification's rule, is not the main claim of the map's subject, which F-350 owns.
- So the split follows the claims files: each claim on another path leaves. The specification's rule keeps what it means for the programs, a sentence that serves it.
- No back-pointer is left in F-19 to where the claims went: the openings, loaded as an index, find F-350 and the new entry.

Which rule failed or did not decide:

- The split, "by the sorting map": two readings. The map's subject keeps F-19 whole; the claims files give five subjects. The claims files' reading was taken.
- The split, "moves to that subject's owner entry": no answer. Walk's task spawning has no owner entry. A new entry was made.
- The shape, "evidence": the new entry has none, since F-19 gave none for those claims. The record's form asks every entry for its test or its command.

#### F-44, the instantiation exclusion rule

Result: Kept whole, as the map says; two defects cut to pointers; a dead probe name and a copied gate value cut. The map (2026-11-24): "F-44 · rewritten in place: "the checker: instantiation exclusion" (owner) · out: history 6 · defects: row 416 (4); row 458 (7) · check: cites a thing that is gone."

- F-44 **The compiled checker enforces the multiple instantiation exclusion rule and relies on it, and the one library meets the rule.** The rule: no type extends two different instantiations of one generic trait. F-48 gives the kinds of static argument that the rule compares. The checker's Return Type Rule relies on it: with the rule relaxed alone, a program passes the checker and dies with `IncompatibleClassChangeError` (`OverloadingOracle.scala:81-105`). The team's JVM type mapping relies on it too: no closure of extends lists names one generic at two static arguments, so the class that template expansion makes for an instantiation carries the type relations over as Java ones (`Papers/Implementation/TypeMapping.tex:125`, read). Besides the flat number tower of P-43, the library meets it by three changes: `TotalComparison` extends `Comparison` and `StandardMinMax[\TotalComparison\]`, no longer `StandardTotalOrder[\TotalComparison\]`; `AnyMaybe` extends `AnyUniqueItem` alone, no longer `Equality[\AnyMaybe\]` beside it; and `andCondCombine` chooses `andRelCond` by a `typecase`, in place of a second `ANDCOND`. <ins>Open:</ins> walk applies no instantiation exclusion (R-416); under walk, a program's `p1 ANDCOND p2` of two relational predicates is <ins>not</ins> a relational predicate (R-458). P-43 keeps the rule. Detail: `reviews/multiple-instantiation-exclusion.md` sections 1 to 3; `Library/FortressLibrary.fsi` (`TotalComparison`, `AnyMaybe`) and `Library/FortressLibrary.fss` (`andCondCombine`).

Where each claim that leaves goes:

- Walk accepts a type that extends two instantiations, and its overloading check does not count them as excluding: to R-416, which holds it. The entry keeps the pointer.
- "conditions built from a relation over a generator, which `filter` fuses": to R-458, which holds it. The entry keeps the pointer.
- The probe `ProbeMIEPick`: cut. A cleaning commit removed it from the tree; the report section holds the probe's result.
- "The distance holds no exclusion error (F-53)": cut. F-53 states the distance, 0.

What changed and why:

- The claims files put the library's three changes and walk's lack of the rule under other subjects. The map joins them into "the checker: instantiation exclusion". Here the map's reading was kept: the library's changes follow from the rule that the checker enforces, and walk's lack of it is an open defect, named by its row.
- Both rows that take the cut text already hold it. Their notes are full: R-416 has 0 characters left, R-458 has 1.

Which rule failed or did not decide:

- The split, "by the sorting map": two readings again; the map's reading was taken, since the claims are one rule and what follows from it.
- The cut: no rule covers a cited thing that is gone. The probe's name was cut as not needed.

#### F-90, the library's declarations that the checker accepts

Result: Split: the array and matrix declarations stay; the string and rational claims go to their owners; a plan, a row's cause and a false pointer cut. The map (2026-11-24): "F-90 · rewritten in place: "the library: the array element bound and algebra" (owner F-151) · out: history 7; plan 8 · defects: row 661 (6) · check: false today, cites a thing that is gone."

- F-90 **In the interpreter's library, several array and matrix declarations and `SUFFIX_SUM` are written so that the compiled checker accepts them.** `__DefaultVector`, `__DefaultMatrix` and `TransposedMatrix` declare the array family's bound `T extends { Number, MultiplicativeRing[\T\] }`, which F-151 owns; `__immutableFactory1` is declared to answer an `ImmutableArray1` (its branch for lowest index 0 is cast to that type, F-264); `__ImmutableSubArray1` has no `put`; `Matrix`'s `mul` writes its two parallel calls as a parallel `do … also do … end` block, typed `()`; and `TransposedMatrix`'s `add`, `subtract` and `negate` call `Matrix`'s operators. The unary operator `SUFFIX_SUM` on a `ZZ32` array (`FortressLibrary.fsi`) loops over `seq((0 # (|x| - 1)).reverse)`, <ins>not over</ins> a strided range (R-661). Under walk, `tests/TransposedMatrixAndFreeze.fss` checks the values of `mul`, of the factory's callers `replica` and `freeze`, of the sub-array and of the transposed arithmetic, and `tests/IntegerOrderNumerals.fss` checks `SUFFIX_SUM`'s. Detail: `compile-ladder/rung-library-slips/REPORT.md` sections 1 and 6.

Where each claim that leaves goes:

- `String`'s `left` and `right` answer `Just(c)` (P-53), with `tests/StringPieces.fss`: to F-83, the map's owner of the library's strings.
- `QQ`'s `ceiling` and `truncate` raise `DivisionByZero` at +∞, −∞ and 0/0, P-54's present rule, with `tests/NumberOrderListDeclarations.fss`: to F-131, the owner of the subject into which the map joins the rationals.
- "P-54's later change, after the switch-over, is still to build": cut. P-54 holds it.
- "since a strided range `a:b:c` is declared `Range[\ZZ32\]`, which is no generator, so the checker refuses `seq(a:b:c)`": to R-661, which holds it.
- "No test covers the bound": to F-151, with the bound that it limits.
- "The distance stage shows that the checker accepts these declarations: none of its sites is in them (F-53, which lists the five)": cut. F-53 states the distance, 0, and lists no five.
- "once a tuple typed `((), ())`": cut, history.

What changed and why:

- The opening held the whole list, 678 characters. The rule keeps the main claim there, so the list moves into the body.
- The map keeps F-90 whole and sends the `String` claim to the history and the `QQ` claim to the plans. Both are present properties of the library, so they move to their owners instead. The claims files hold four subjects, joined only by one rung's change.

Which rule failed or did not decide:

- The split, "by the sorting map": two readings; the claims files' reading was taken for the strings and the rationals.
- The map's dispositions against the shape: failed. The map sends two present properties to the history and the plans; the shape keeps them.
- The shape, "the opening states the main claim": no answer for an opening that is a list. Its shared claim was kept as the opening.

#### F-130, the wrapping operators

Result: Kept; the generator's two sentences are R-700's cause and go to the row. The map (2026-11-24): "F-130 · rewritten in place: "the library: wrapping operators" (owner) · defects: row 348 (3); row 700 (4)."

- F-130 **The specification's wrapping operators ∔, ∸ and ⨰ are declared in the interpreter's library, and the library bodies and team tests that meant to wrap use them.** <ins>Open:</ins> the compiler prelude's ∔ and ∸ saturate, and it declares no ⨰ (R-348); one library body, <ins>`Random`'s `LinearCongruential`,</ins> uses <ins>them</ins> where wrapping is wrong (R-700). It builds P-73. Gated by `tests/WrapOperatorsRungD.fss`. Detail: `compile-ladder/rung-wrap-operators/REPORT.md` section 2; their users, `reviews/wrap-dependent-code.md`.

Where each claim that leaves goes:

- "`Random`'s `LinearCongruential` computes `(mult DOTTIMES widen(state)) DOTPLUS add` and only then takes `MOD modulus`. So it agrees with the true state only where no step overflows or where the modulus divides 2^width of its type `N`": to R-700, whose claim and notes hold it.
- "The library builds it only with the modulus 2^48, where it is right": to R-700, whose notes hold it.
- "by reading, not run": to R-700.

What changed and why:

- The claims files give the generator a subject of its own. Read against R-700, its two sentences are that row's cause and its reach, so the bare-verdict rule moves them, and the subject question does not arise.

Which rule failed or did not decide:

- Bare verdicts: decided. The row holds the message, the cause and the reach.
- The split, "by the sorting map": not needed here, since the bare-verdict rule settles the second subject.

#### F-163, the two copies of the specification

Result: Kept whole; reordered. The map calls it not about the tree; the rules have no such disposition. The map (2026-11-24): "F-163 · not about the tree: the skill's `references/specification.md` says how to cite each copy · out: detail 4."

- F-163 **Of the two copies of the specification, `Specification/` is the one to search and change; `Specification-1.0-frozen/` is byte for byte the Working Draft of 2011-02-02, and only its `fortress.1.0.pdf` is the 1.0 text.** A third text, the team's unfinished restart, is later on some topics (F-166). In the frozen copy, Appendix I, the changes appendix, is a stub that the team left; in `Specification/` it holds the revival's changes (P-96). `Specification/fortress.pdf` is a draft build, so the team's `\note` boxes print. The `fortress-repo` skill's `references/specification.md` says how to cite and change each copy. `git diff --quiet 2f8b4331a:Specification c02fa44d0:Specification-1.0-frozen` succeeds; `2f8b4331a` is the team's last commit of the draft (2011-02-02). Detail: `reviews/spec-change-form.md` sections 5 and 7.

What changed and why:

- The map's disposition is "not about the tree", since the skill says how to cite each copy. Its claims that the frozen copy is the draft byte for byte and that Appendix I differs are about the tree; the first claim, which copy to search and change, is a rule of work.
- The rules have no disposition for an entry not about the tree, and none for a rule of work. Kept, with the limit first.

Which rule failed or did not decide:

- The split: no answer for a rule of work in FACTS, or for the map's "not about the tree".
- The split, "by the sorting map": the claims files give Appendix I and the restart their own subjects; kept here, as limits and a pointer.

#### F-343, string literals and their identity

Result: Kept whole; the team's-intent check turns the map's defect into the team's design; examples that restate the opening cut. The map (2026-11-24): "F-343 · rewritten in place: "both paths: string literals and their identity" (owner) · defects: no row named (4)."

- F-343 **Two string literals of one text are one object on both paths, and a concatenation by `||` of string and character literals is one string literal before the checker.** Two character literals first, `'a' || 'b'`, are not folded: neither library declares `||` on two characters, <ins>the interpreter's library declaring it only with a `String` first (`Library/FortressLibrary.fsi:2651-2652`),</ins> and both paths refuse the call (walk: 'Failed to find any matching overload'); a worker left it so (climb batch 29's rung S, its decision 4). A string built at run time is a new object, except where Java answers the same string, as a whole slice does. Walk interns a literal's text and compares two flat strings by the Java strings they carry (`interpreter/evaluator/Evaluator.java`, `forStringLiteralExpr`; `values/FString.java`, `seqv`); the compiled path loads a literal with `ldc` and `equality.sEquiv` compares two `FJavaString`s' carried strings by `==` (`nativeHelpers/equalityRule.java`); the pre-typecheck desugaring that both paths run folds infix `||` of string literals, or of string and character literals with a string among the first two (`compiler/desugarer/PreTypeCheckDesugaringVisitor.java`). A concatenation of literals is a flat literal, not a rope, so a test that needs a rope or a string built apart joins a literal with a variable. Tests: `tests/StringLiteralIdentityWalk.fss`, `compiler_tests/StringLiteralIdentityCompiled.test`. Detail: `compile-ladder/rung-string-literals/REPORT.md`, sections 1, 4 and 8.

Where each claim that leaves goes:

- "So `"ab" SEQV "ab"`, `f() SEQV f()` for `f(): String = "ab"` and `("foo" || "bar") SEQV "foobar"` are `true`": cut. The opening states it, and the body never restates it.

What changed and why:

- The map labels `'a' || 'b'` a defect with no row. The check of the team's intent, a grep of the library, finds `||` declared only with a `String` first, in both libraries, so the refusal is the team's design and stays as a limit. One clause of evidence was added.

Which rule failed or did not decide:

- The split, "before a sentence is treated as a defect, the writer checks whether the team built the behaviour on purpose": decided, against the map's label. The rule names no evidence that settles it; here a grep did.
- The shape, "the body never restates it": decided; three examples cut.

#### F-388, the compiler's number types as value objects

Result: Kept whole, as the map says; reordered; two rows cut to their verdicts. The map (2026-11-24): "F-388 · rewritten in place: "the library: the number types as value objects" (owner F-379) · defects: row 1081 (8); row 1082 (9)."

- F-388 **The compiler's prelude declares its seven number types as value objects, whose classes the code generator writes over the run time's payload classes.** `ZZ32`, `ZZ64`, `ZZ`, `NN32`, `NN64`, `RR32` and `RR64` are `value object`s in `CompilerBuiltin`; each object's class extends the abstract payload class `compiler/runtimeValues/F<T>`, which holds the JVM value. Descriptors, stamped instances and the RTTI's `className()` name the type by the payload class, while the RTTI's class stays the object's, so that the type lies below its traits at run time; a dotted call casts its receiver to the object's class; `F<T>.make` reaches the object's class's `make` by the name that `LibraryNames` gives: the first set's names the prelude's seven, and under the selection the code generator writes the one library's seven over the same payload classes, whose names the second set's `LibraryNames` gives (F-396). So a program's object below a number type is refused at the compile, <ins>and</ins> an overloading at `ZZ32` beside one at a program's trait is valid. <ins>Open:</ins> a `typecase` clause at such a trait over a number is refused as unreachable (R-1081, <ins>contested);</ins> a number type named as a value does not compile (R-1082). Tests: `compiler_tests/NumberObjectsCompiled.test`, `compiler_tests/XXXNumberTypeExtendRefusedCompiled.test`, `compiler_tests/ComprisesMeetGenericTrait.test`. Detail: `compile-ladder/rung-number-payload-objects/REPORT.md`, "The design as built (a point to report)"; `compile-ladder/rung-first-run-one-library/REPORT.md`, "The design as built (a point to report)".

What changed and why:

- The claims files put its claims under four subjects: the prelude, the code generator, the run time and the checker. They are one design on one path and what follows from it, so the map's one subject was kept.

Which rule failed or did not decide:

- The split, "by the sorting map": two readings; the map's was taken, by the same test as for F-44.

### The other 23 entries of the experiment's sample

#### F-54, the classes of the distance

Result: Retired: its one claim of its own goes to F-53; the rest repeats F-53. The map (2026-11-24): "F-54 · merged into F-53: it repeats F-53."

No entry is left.

Where each claim that leaves goes:

- The `#class` rows of a gate's `distance.txt` (X1, BR, OT), `classify.py` and "at a distance of 0 there are none", with its report section `perf-probes/prelude/distance-triage.md` section 2: to F-53, in place of F-53's pointer "(F-54)".
- "F-53 gives the last gate's total": cut, a pointer to the receiving entry.
- "'#crash none': `Char` to its end (F-334), `FortressLibrary` too (F-233)": cut. F-53 states both.
- `reviews/batch-28-review.md`, section 1: cut with the claims that F-53 already states.

What changed and why:

- The map merges F-54 into F-53. Under the split rule each claim moves to its subject's owner, F-53, and the entry is left empty.
- Pointers to F-54 stand in F-53 and in other files of the record: by `git grep -l -w` at the base, 3 other lines of FACTS and 241 files of the tree, most of them landing records and briefs of past batches.

Which rule failed or did not decide:

- The split: no answer for an entry whose every claim leaves. Nothing says that its number is retired, or what becomes of the pointers to it.

#### F-67, the checker's sizes

Result: Kept; a claim that F-48 owns cut; a restated claim of F-146 cut to a pointer; a defect named by its row. The map (2026-11-24): "F-67 · rewritten in place: "the checker: sizes" (owner) · defects: row 406 (4) · check: false today."

- F-67 **The compiled type checker checks `nat` and `int` static parameters.** A size is a size parameter's name, a literal or an operation on sizes; <ins>F-146 gives when</ins> two sizes are equal. A call that leaves a size unknown is refused, "Could not infer static argument ... without context"; F-69 gives when an overload set is refused and when it is not. <ins>Open:</ins> the checker refuses to infer a `bool`, `dim` or `unit` static argument <ins>(R-307,</ins> `XXXNatBoolChecker`). It builds P-40. Gated by `compiler_tests/NatInferredChecker`, `NatWrittenChecker`, `NatMethodChecker`, `NatExportChecker` and `XXXNatMismatchChecker`. Detail: `compile-ladder/rung-nat-checker/REPORT.md` section 1.

Where each claim that leaves goes:

- "It does not compare `bool` arguments, so `object F extends { Flag[\true\], Flag[\false\] }` ... passes it, and code generation then stops on it (row 406, open, a part of P-40 still to build)": cut. F-48 states it with R-406 and its test; the plan words go with it.
- "Two sizes are equal when their written forms are, once each operation on numerals is computed, so `2 3` equals `6` but `m n` does not equal `n m`": cut to a pointer. F-146 owns it.

What changed and why:

- The refusal to infer a `bool` was stated as a property with an `XXX` test and no row. It is R-307's claim, so it is named as an open defect.
- The rest is one subject, the checker's sizes, as the map says.

Which rule failed or did not decide:

- The split, "a defect's description goes to its ledger row": no answer when the entry names no row. Here R-307 was found by its words; the rule does not ask the writer to look.
- The split, "each thing in its one home": decided. A claim that another entry owns is cut to a pointer, as a row's restatement is.

#### F-78, the checker's instance of an unfixed type parameter

Result: Kept; the opening cut to its main claim; a row's cause and a closed row cut. The map (2026-11-24): "F-78 · rewritten in place: "the checker: static-argument inference" (owner F-73) · defects: row 559 (6) · check: cites a thing that is gone."

- F-78 **The compiled checker instantiates a type parameter that nothing at a call fixes at the intersection of its upper bounds, never `BottomType`.** An argument of intersection type fixes a parameter at the whole intersection, not at one conjunct. <ins>Where</ins> the <ins>call has an expected</ins> type, <ins>it</ins> tries a call by subtyping without the expected type first, and its attempts come in this order: subtyping without the expected type, kept when its result converts to it; subtyping with the expected type; coercion with it; and coercion without it. The second lets a call whose untyped function argument only the expected type fixes type-check (R-507). <ins>Open:</ins> such an <ins>instance</ins> at an intersection type dies as it loads (R-559). It builds P-48 and P-49: P-49 decides the first and the third <ins>attempt;</ins> the second and the fourth are an agent's choice, the instance-bound rung's (its decision record, D4). Gated by `compiler_tests/InferResultOnly*` and `InferContextKeepsFit`. Detail: `compile-ladder/rung-instance-bound/REPORT.md` sections 1 and 7; the order, by reading, `compile-ladder/rung-instance-bound/decision-record.md`, D4, and `scala_src/typechecker/impls/Functionals.scala:962-966`.

Where each claim that leaves goes:

- "since the coercion attempt cannot check such an argument": to R-507, which holds this cause.
- "The run time has no class for an intersection type": to R-559, which holds the cause. The entry keeps the verdict and the row.
- "(row 541)", a fixed row: cut. The property it carried stays.

What changed and why:

- The opening joined two claims by "and": the instance at the bounds, and the first attempt of the order. The order is the body's, so the opening keeps the first claim alone.
- The checks of 2026-11-24 found that `Functionals.scala:962-966` does not hold the order. No rule re-reads a citation, so it stays, flagged here.

Which rule failed or did not decide:

- Bare verdicts against mechanism: two readings. "The second lets a call ... type-check" is how the order works, and its reason is R-507's cause. The route was kept and the cause cut.
- The cut: no answer for a closed row's number. It was cut, and the property kept.

#### F-108, the order in walk's ambiguity message

Result: Retired: its claims are R-430's defect and one claim on the harness, which goes to F-102. The map (2026-11-24): "F-108 · split: keeps "both paths: deterministic order" (owner F-232) · parts: "the harness: XXX tests and refusals at load" (4) to F-102 · defects: row 430 (1)."

No entry is left.

Where each claim that leaves goes:

- The order varies from run to run, as `bin/fortress` and the suites run walk: R-430's claim, which holds it.
- With `-XX:+UseSerialGC -XX:TieredStopAtLevel=1 -XX:ActiveProcessorCount=1` set together, the order is fixed for a given library, and a library edit can flip it; which flag does it is not known: to R-430. Its notes name them only as "F-108's three JVM flags", and have 1 character left: `ledger.py note 430 ... --check` refuses the 211-character note. The move needs a rewrite that cuts the row's notes.
- "The harness reads only that the `XXX` test fails, not the order ... no gate stage compares the message (P-103)": to F-102.
- "Evidence: observed: `compile-ladder/rung-wrap-operators/JUDGE.md` sections 3 to 5": to R-430, with the flags.

What changed and why:

- The opening states R-430's defect, and the body its conditions. By the split rule a defect's description goes to its row, so the entry is left empty.
- The map keeps F-108 as an entry beside F-232 and sends only its harness claim to F-102.
- R-430 cites F-108 by number. Once F-108 is retired, that pointer from a row into FACTS dangles.

Which rule failed or did not decide:

- The split, "a defect's description goes to its ledger row": failed here. The row has no room for the text the entry holds and the row lacks.
- The split: no answer for an entry whose every claim leaves, nor for a row that points to it.

#### F-143, walk's open F-bounded parameter

Result: Retired: merged into F-141, as the map says; its reduction claims are F-228's. The map (2026-11-24): "F-143 · merged into F-141: the exception, an F-bounded parameter left open, of F-141's rule; its reduction claims go to F-228 · parts: "walk: reduction instantiation" (2, 3) to F-228 · out: detail 5 · defects: row 716 (3); row 663 (4); row 825 (6)."

No entry is left.

Where each claim that leaves goes:

- The F-bound rule, its open type, the overload comparison (R-663) and the list comprehension (R-825), with the two tests and the report section: to F-141 (see F-141's item).
- The reduction claims and R-716: cut. F-228 states them.
- The skeptic's probe: cut. Observed once, no test.

What changed and why:

- Pointers to F-143 stand in other entries and rows: R-663's notes say "F-143 records the rule", and R-716's notes cite it. By `git grep -l -w` at the base, 228 files of the tree name it, among them four other lines of FACTS, two rows and one file of the skills.

Which rule failed or did not decide:

- The split: no answer for an entry whose every claim leaves, nor for the rows that point to it.

#### F-157, the idiom for an array view

Result: Kept; two measurements that two positive rows hold cut to pointers; a limit kept that the map sends to the history. The map (2026-11-24): "F-157 · rewritten in place: "the library: array views and slices" (owner) · out: history 3 · defects: row 298 (4); row 299 (5)."

- F-157 **An array is a trait with `get` and `put`, and a view is an object that implements it over other storage; this is the language's own idiom for a view of a runtime shape, as the library's own `TransposedMatrix` is.** Under walk, a subtype of `Matrix` that overrides `mul` gets its own product through the library's `Matrix` juxtaposition and `DOT`, which forward to `mul`; the override was measured under walk only. It needs no api line, since walk dispatches the method on the receiver's run-time type. Views through the library cost more <ins>under walk:</ins> a row slice (R-298) <ins>and</ins> a diagonal <ins>as</ins> a plain `Matrix` view (R-299). Detail: `reviews/c4-flatarrays-review.md` section 1 (the idiom); `run-c4/probes/vocabulary/diag-override.md`, "Result" (the override).

Where each claim that leaves goes:

- "the row slice `m[i,:]` took five times as long as a six-line user view": to R-298, which holds it (0 characters of notes left).
- "13 times as long as a row-scaling operator at n = 16, and 58 to 63 times at n = 64 (row 299, which says 54)": to R-299, with `diag-override.md`, "Timings against row 299". The row says 13 to 54 times; the entry's 58 to 63 is a correction the row lacks, and its notes have 5 characters left.
- "In two measurements under walk at `b176a4b79`": with the measurements, to the rows.

What changed and why:

- R-298 and R-299 are POSITIVE-VERIFIED: measurements, not defects. The curator's rule of 2026-11-30 says that facts that repeat open ledger rows leave FACTS, and positive rows are open, so the restatement was cut.
- "The override was measured under walk only" is a limit. The map labels it history and sends it out.

Which rule failed or did not decide:

- The split, "a defect's description goes to its ledger row": no answer for a positive row's measurement. Taken as the same.
- The split: failed in practice. R-299 cannot take the entry's correction as a note.
- The map's dispositions against the shape: failed; the map cuts a limit.

#### F-174, the specification's overloading model

Result: Split: the checker's claims go to F-75; the five rows cut to pointers. The map (2026-11-24): "F-174 · split: keeps "the specification: overloading with static parameters" (owner) · parts: "the checker: the overloading rules" (5, 7, 9) to F-75 · defects: row 1048 (9); row 537 (10); row 539 (11); rows 779, 780 (12)."

- F-174 **The specification states the type group's 2011 overloading model: declarations of one name may differ in their static parameters, and a declaration with static parameters is read as one declaration over all its instances within its bounds.** The section "Declarations with Static Parameters" states the OOPSLA 2011 paper's three rules: No Duplicates, Return Type and Meet. It gives one more restriction as the compiled path's, not the language's. Where one generic declaration is more specific than another with as many static parameters, the two must declare them of the same kinds, position by position. Also, the more specific one's return type must be a subtype of the other's when their static parameters are matched by position. The section "Principles of Overloading" forbids overloading a functional whose single parameter's type is a type parameter with the bound `Any` written, as `T extends Any`. A type parameter with no `extends` clause, whose bound is also `Any`, is exempt. Neither path runs every set that the rules allow. Appendix I's entry "Overloading with static parameters" names the sets that each path fails. <ins>Open:</ins> R-1048 (the checker), R-537 (the code generator), R-539, R-779 and R-780 (walk). It states P-45 and P-42. Detail: `Specification/advanced/overloading.tex:134-150` and `:531-674`; `compile-ladder/rung-spec-overloading/decision-record.md` sections 3 and 4.

Where each claim that leaves goes:

- "so the checker refuses an override whose return type reorders its static parameters (row 398, fixed)": cut. F-75 states the positional rule, with `XXXOverloadPermutedStaticParams`.
- "Both paths refuse such an overload: the checker in `OverloadingChecker.checkBoundAny`, and walk since row 534's fix": to F-75, as the map sends it. Walk's half then sits in an entry of the checker: walk's refusal has no owner entry.
- The five rows' examples, such as `ident[\T\](x: T): T` beside `ident(x: (Circle, Circle)): (Circle, Circle)`, and each failure's path and message: to R-1048, R-537, R-539, R-779 and R-780, which hold them.

What changed and why:

- The entry is the owner of the specification's overloading model; its claims on the checker leave, as the map says.
- The rows stay as pointers, a few words each, beside Appendix I's entry that names them.

Which rule failed or did not decide:

- The split, "moves to that subject's owner entry": no answer for walk's half of a sentence whose checker half has an owner.
- The split, "a claim is one thing that can be true or false on its own": decided. "Both paths refuse" is two claims.

#### F-237, where the checker reports an ill-formed type

Result: Kept; the exception first; a copied gate value cut; a choice the checks found unmarked stays unmarked. The map (2026-11-24): "F-237 · rewritten in place: "the checker: well-formedness errors" (owner) · out: detail 7 · cut: copied gate value (6) · defects: row 776 (3) · check: beyond its support."

- F-237 **The well-formedness walk reports an ill-formed type whose span lies outside the expression that the walk is in at that expression, so a call whose static argument breaks the bound of the callee's result type is reported at the call.** Where the type is ill-formed where it is written, its error stays at the declaration. A call's type keeps the spans of the callee's declared type. An error on such a type is reported at the innermost expression the walk met it in, once for each call that made the type: the expressions that a call's value flows to share its type node and add no error, and a second call with the same printed static argument gets its own error. A local variable's right-hand side is walked before the lines that use the variable, so a call whose value a variable holds is reported at the call, not at a later use. Open: of two nested calls of one callee at static arguments that print alike, only the inner call is reported (R-776). Source: `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/TypeWellFormedChecker.scala`, `check`, `error`, `outside` and `within`, and its `SLocalVarDecl` case. Gated by `compiler_tests/XXXStaticArgBoundAtCall`, `XXXStaticArgBoundAtCallOnce`, `XXXStaticArgBoundAtEachCall`, `XXXStaticArgBoundAtCallNotAtUse` and `XXXIllFormedTypeAtDeclarationOnce`, and `XXXStaticArgBoundNestedCall`, which pins R-776's single error. Detail: `compile-ladder/rung-checker-abstract-callsite/REPORT.md` sections 1 and 6, its `SKEPTIC.md` sections 5.1 and 5.2 and its `JUDGE.md`.

Where each claim that leaves goes:

- "One known gap, still open", the example `next[\T\](next[\T\](x))` and "the program is still refused": to R-776, which holds them.
- "In the library, by reading, reporting at the call adds and drops no error against reporting at the declaration, and the distance holds no well-formedness error (F-53)": cut, as the map says: a copied gate value, and a reading the report holds.

What changed and why:

- The checks of 2026-11-24 found that the opening states as established a place that the coordinator chose as a default. The entry does not say so, and the rule marks only a choice the entry states. This test did not re-check the choice, so nothing was added.

Which rule failed or did not decide:

- The split, "a worker's choice stays, marked as one": no answer for a choice the entry states as a property.

#### F-252, walk's load check of generic pairs

Result: Kept, one subject by the map; a claim F-26 states cut; two rows' messages cut; a claim the map calls a defect kept as mechanism. The map (2026-11-24): "F-252 · split: keeps "walk: the load check of a generic beside a plain declaration" (owner) · parts: "walk: dispatch on declared domains" (17) to F-26 · defects: no row named (5); row 416 (11); row 539 (13) · check: beyond its support."

- F-252 **Under walk, where the parameter-by-parameter check refuses two declarations with static parameters of their own, or one beside a generic trait's functional method that declares none of its own, the load check reads the pair again on its declared domains, by the No Duplicates, Return Type and Meet Rules.** A declaration with static parameters of its own is a generic function, a generic object's constructor, or a functional method that declares static parameters in a trait or object that has none. It reads a refused pair of two such declarations again, each over all its own instances, and loads the pair if it meets the three rules. An own generic beside such a functional method is read as two own generics, the trait's static parameters standing for the method's (F-318). Walk's load check first compares two overloads parameter by parameter, and a pair that it finds excluding loads, except a plain declaration inside an own generic's declared domain where the two lists differ only at object types, which it reads on the declared domains (F-375). A pair that the parameter check orders is read again only for the No Duplicates Rule (F-274). F-275 holds the Return Type Rule. A pair with a varargs parameter is not read again and keeps the parameter check's refusal (F-257). A pair whose domains exclude when read whole also loads, where neither declaration has a `where` clause of its own (F-258; R-787). It reads two generic functions of one name and one list of static parameters at one shared symbolic instantiation, and two instances of one generic object as two object types that cannot be extended, so they exclude. So `o[\T\](x: P[\T\])` beside `o[\T\](x: Q[\T\])`, with `trait P[\T\] excludes { Q[\T\] }`, excludes at one `T`, though a type that extends `P[\ZZ32\]` and `Q[\String\]` has both. Walk then reads such an exclusion again over the instances of each, and withdraws it where their instances do not exclude. Instances of one generic type exclude only where their static arguments cannot be equal. Any other exclusion stands where the two still exclude with their static parameters renamed apart. Or, read at the shared instantiation, it stands where every generic type that both extend forces their static arguments to be equal, since no type extends two instances of one generic trait: so `Array` and `ImmutableArray` exclude at every pair of instances through `ReadableArray`. A pair whose exclusion is withdrawn is read on its declared domains as a refused pair is. Two declarations with static parameters of their own <ins>whose</ins> parameter types <ins>are</ins> instances of one generic type at different ground static arguments load where the reading of the whole parameter type finds the instances apart, as `h[\I\](a: Array[\RR64,I\])` beside `h[\J\](a: Array[\ZZ32,J\])` loads and runs (F-155, F-258). For the Meet Rule, <ins>the search</ins> for a third declaration that covers the overlap reads a bound that names its own parameter from the declarations, so two such bounds meet, and unifies a symbolic size with a size parameter. <ins>Open:</ins> the parameter check does not find two instances of one generic type at different ground static arguments excluding, so two plain declarations so typed are refused (R-416); the <ins>search</ins> for the Meet Rule's third declaration <ins>matches too few positions</ins> (R-539). Gated by `tests/DispatchRenamedGenericArmWalk`, `DispatchSwappedGenericArmWalk` and `GenericPairNestedBoundsWalk` (load and dispatch), and the expected failure `XXXOverloadExistentialMeetWalk` (R-539); for the withdrawal, as refusals at load, by `GenericBoundsNoMeetWalk`, `NoDuplicatesRuleWalk`, `NoDuplicatesRuleSizeWalk` and `GenericOverloadInstancesApartWalk`, and as programs that load, by `GenericBoundsMeetWalk`, `GenericFBoundsMeetWalk`, `GenericPairExcludingWalk`, `GenericSizePairNestedWalk`, `ShuffleTest` and `GenericPairExcludesTogetherWalk`. Detail: `compile-ladder/rung-walk-generic-pairs/REPORT.md` sections 1 and 5; `compile-ladder/rung-walk-overload-if/REPORT.md` section 1, "Row 373", and section 9.

Where each claim that leaves goes:

- "At a call, walk compares a functional method of a generic trait or object on the instance that the call makes. F-253 gives the case of a generic dotted method": cut. F-26 states both.
- "such as `Tg[\3\]` and `Tg[\4\]`": to R-416, whose example it is.
- "walk looks for a third declaration that covers the overlap only where, at each position, the two parameter types are equal, or one of them is a static parameter, or both are instances of one generic type whose static arguments match in the same way": to R-539, whose notes hold it with `matchApart`.

What changed and why:

- The map labels the `o[\T\]` sentence a defect with no row. Read in place, it is the first step of a reading that the next sentence withdraws, so it is mechanism, and no row is needed.
- The checks found two claims beyond their support: the unification of a symbolic size, whose source is not among the sections cited, and the `h` pair, observed once with no test. No rule handles a claim beyond its support; both stay, flagged here.
- The definition of "static parameters of its own" is also F-26's. It stays, since the opening uses the term.

Which rule failed or did not decide:

- The split, "before a sentence is treated as a defect": decided here by reading the next sentence, against the map's label.
- Bare verdicts against mechanism: two readings for R-539's search; the route went to the row, which names `matchApart`.
- The cut: no step for a claim beyond its support.
- The shape: no part for further claims, and none for pointers to other entries; five pointers carry limits and stay.

#### F-256, the checker's `where` constraints

Result: Kept; two walk defects go to walk's owner as pointers; a history claim cut; limits first. The map (2026-11-24): "F-256 · rewritten in place: "the checker: where clauses and conditional extension" (owner F-250) · out: history 9 · defects: no row named (3); row 470 (6); row 777 (7); row 778 (8)."

- F-256 **The compiled checker checks a `where` clause's trait constraints where they apply.** At a dotted call, a candidate whose `where` clause constrains its trait's or object's static parameter is not applicable where the receiver's static argument breaks the constraint ('Method Holder[\String\].showIt is not applicable: its where clause requires String to extend Shows.'). If a function's or method's `where` clause has a trait constraint, the clause's `nat` and `int` variables become static parameters of its arrow, inferred at the call. So a constraint whose bound names such a variable is met where some value of it meets every constraint. A trait's or object's own constraint is checked where its type is used, with the bound's message, also at a constructor call through the call's type. A type `where`-clause variable of a `comprises` clause is bounded by its binding and by the clause's constraints on it, where it is opened and in the check of an extender. Walk and the compiled path both refuse a function's or method's type `where`-clause variable at name binding ('E is undefined.'), so this inference never reaches one. Not read: at a dotted call, a constraint on the trait's or object's static parameter whose bound names the method's own static parameters or `where`-clause variables; at a type's use, a constraint whose bound names a `where`-clause variable; and a static argument written at a top-level call (R-470). In a bound that names the variable itself, as `E extends StandardTotalOrder[\E\]` does, the opened type stands for the variable. When the type variables' solutions leave only size constraints, the solver tries once more to solve them. Tests: `compiler_tests/XXXWhereBoundDottedCallChecker`, `WhereVariableBoundCallChecker`, `XXXWhereConstraintTypeUseChecker`, `XXXWhereConstraintExtendsChecker`, `XXXComprisesWhereBoundExtenderChecker`, `OpenTypeWhereConstraintChecker`, `XXXComprisesWhereConstraintExtenderChecker`, `OpenTypeWhereSelfBoundChecker`. Detail: `explorations/compile-ladder/rung-checker-where-checks/REPORT.md`, sections 1 and 6, and `SKEPTIC.md` beside it.

Where each claim that leaves goes:

- "Walk still runs a dotted call that breaks a method's condition (row 777)": to F-148, the owner of walk's `where` clauses, as a pointer.
- "a `comprises` clause's `where`-clause variable captures a same-named static parameter in another declaration's bound (row 778)": to F-148 as a pointer. R-778 is walk's, though the map labels it the checker's.
- "These checks moved no site of the count or the distance (F-53 holds the current values)": cut, history.

What changed and why:

- The map keeps the walk defects in place as pointers. They are another path's subject, so they move as pointers to walk's owner.
- The "Not read" list and the refusal at name binding were left as limits. The map counts the refusal as a defect with no row, and the first two "not read" cases have no row either.

Which rule failed or did not decide:

- The shape, "limits" against "open defects": no answer for a case that the checker does not handle and that has no row.
- The split, "a defect's description goes to its ledger row": no answer when no row exists.

#### F-280, `=/=`, `assert` and a type's own `=`

Result: Kept; the opening restated R-807's defect, so it now states the library's rule; a claim F-366 owns cut. The map (2026-11-24): "F-280 · rewritten in place: "the library: equality and equivalence" (owner) · defects: row 807 (2)."

- F-280 **The library's `=/=` over `Any` and its three-argument `assert` call `=` in `FortressLibrary`'s scope, <ins>so</ins> `List` extends `Equality[\List[\E\]\]`.** A type that extends `Equality` reaches `Equality`'s own `=/=` before the one over `Any` (F-366). `List` extends `Equality[\List[\E\]\]` outside its conditional order (`Library/List.fsi:67`), so a list's `=` stays element by element there whatever the condition. <ins>Open:</ins> they compare by identity <ins>a value whose own `=` no `FortressLibrary` trait declares</ins> (R-807). <ins>Source:</ins> `Library/FortressLibrary.fss:98`, `:308`. Tests: `XXXNotEqualOwnEquality`, `ListEqualityElementwise`. Detail: `compile-ladder/rung-slices-list-equality/REPORT.md`, sections 1 and 2.

Where each claim that leaves goes:

- "see a value's own `=` only through a `FortressLibrary` trait" and "A type's own `=` reaches them only where it implements a `FortressLibrary` trait's `=`, such as `Equality`'s; otherwise they compare by identity": to R-807, whose claim it is.
- "the negation of its `=` (`:102`)": cut. F-366 states it.

What changed and why:

- The opening stated R-807's defect as the entry's claim. With the defect's description in its row, the opening states the library's own rule, the call in `FortressLibrary`'s scope, which is the entry's mechanism.

Which rule failed or did not decide:

- The shape, "the opening states the main claim": no answer when the opening is a row's defect. The rule left after the cut was taken.

#### F-286, `String`'s abstract members in the api

Result: Kept; one consequence that F-282 states cut. The map (2026-11-24): "F-286 · rewritten in place: "the library: the api's members against its components" (owner) · cut: copied gate value (4) · defects: row 607 (5) · check: cites a thing that is gone."

- F-286 **The api's `String` writes `abstract` on every member that its component's trait leaves without a body, and every string object defines them.** `Library/FortressLibrary.fsi:2593-2668` writes 14 of `String`'s members `abstract`: `size`, `depth`, `asFlatString`, `isBalanced`, `verify`, `asDebugStringIndented`, `get`, `uncheckedSubstring`, `rangeContains`, `splitWithOffsets`, `split`, `balanced`, `opr ||(self, c:Char)` and `writeOn`. The component's trait (`Library/FortressLibrary.fss:4608-4744`) declares all 14, none with a body. `FlatString`, `CatString`, `EmptyString` and `SubString` each define all 14 under walk. `String`'s `excludes` clause is `{ Number, Char, AnyMultiplicativeRing }` on both sides; `AnyList` states its exclusion of `String` itself (`Library/List.fsi:55`). Gated by `ProjectFortress/tests/StringMembersPromisedWalk.fss` and by the distance stage's per-site list. Detail: `compile-ladder/rung-string-members/REPORT.md`, sections 1, 2 and 5.

Where each claim that leaves goes:

- "So `String` has no entry in the `FortressLibrary` export error (F-282)": cut. F-282 states that the component matches its api.

What changed and why:

- F-63's `split` pair is among the 14 listed here, so F-63's first claim is cut as a repeat of this entry.
- The checks found `List.fsi:55` a comment, the line now `:57`. No rule re-reads a citation; flagged here.

Which rule failed or did not decide:

- The cut: decided. A consequence another entry states is not needed here.

#### F-291, generics at tuples and arrows under the bound `Any`

Result: Kept; two defects leave the opening for the body; "not run" kept as a limit, against the map; a closed row and a repeat of F-296 cut. The map (2026-11-24): "F-291 · rewritten in place: "the checker: the default bound Any" (owner F-296) · out: history 6; plan 7; detail 4, 10 · defects: row 339 (2); row 1056 (3); row 470 (8)."

- F-291 **With the bound `Any`, the compiled path compiles, loads and runs generics at tuple and arrow static arguments as it does with `extends Any` written.** Measured once: generic functions, objects and traits, dispatch to a generic arm and `typecase`, at a pair or an arrow, with the static argument written or inferred. Not run: the one library's own instantiations at tuples, tuples of three or more and nested ones, generic functional methods at a tuple, a native that receives a tuple. The class loader made the same classes by name, and the program jars read the same under `javap`, as the same programs with `extends Any` written under the compile command's bound `Object`. So the switch to the bound `Any` costs the run time no work for these shapes; its test cost is F-292. <ins>Open:</ins> `()` fails whatever the bound (R-339); so does a generic operator whose one parameter has the type parameter's type, applied to a tuple (R-1056); with `extends Object` written, they are refused, or pass unchecked where the static argument is written (R-470). No gated test. Detail: `perf-probes/bound-any-compiled/REPORT.md`, "The shapes by setting" and "What the class loader makes".

Where each claim that leaves goes:

- "A generic dotted method with one tuple-typed parameter runs (row 832, fixed since)": cut, history.
- "the compile command's bound is `Any` (`Shell.java:378`)": cut. F-296 states it with the same line.

What changed and why:

- The opening held two defects with their rows. The rule keeps the opening to the main claim, with no mark, so they move to the body's open defects.
- The map sends "Not run" to the plans and "Measured once" to the detail. Both limit the claim, and the experiment's reader found them the body's main safety content, so the shape keeps them.

Which rule failed or did not decide:

- The map's dispositions against the shape: failed. The map cuts two limits.
- The shape, "limits": decided, if "not run" counts as a limit; the rule's words do not say.

#### F-299, walk's loader of native helpers

Result: Split: the count goes to F-32; the index of family entries cut; the loader stays. The map (2026-11-24): "F-299 · split: keeps "walk: loading native helpers and its own operations" (owner) · parts: "the library: native bindings and their counts" (2) to F-32 · out: detail 9 · check: false today."

- F-299 **Walk loads a `builtinPrimitive` string that names a static helper of `nativeHelpers/` beside its glue classes.** For 15 names it runs walk's own operations instead and loads no helper: eight by the table `OWN_OPERATIONS` of `interpreter/glue/NativeApp.java`, `stringOps.typeName` and `equality.sEquiv` (F-328) and `runtime`'s six (F-335), and `arrayOps`' seven by one rule (F-333). The library's own `FlatString`, identified by the component that declares it, carries `self` in a Java `String`; a program's own type named `FlatString` or `JavaString` carries none. The loader (`interpreter/glue/StaticNativeApp.java`) calls the overload whose Java types carry the declared types, `self` first, and raises a helper's `fortress.<Api>$<Name>` as the library's `<Name>`. It refuses at load a string that names no helper or fits none, and a declared type that no Java type carries, `self`'s among them, read from the declaring type. The `fortress-repo` skill's `references/interpreter.md`, "Natives", gives the carriers, the messages, the refusal of a helper parameter declared `String`, and the loader's departures (R-864, R-551 and R-846). It builds P-58, "Every native binding is a ...", whose compiled half F-298 gives. Test: `tests/NativeHelperBindingWalk.fss`, `NativeHelperRaiseWalk`, `ZZ32DivisionByZeroWalk`, `NativeHelperFamilyZZ32Walk`, `NativeHelperCarriedSelfFlatStringWalk`, `NativeHelperStringRopeWalk`, `compiler_tests/NativeHelperFamilyStringCompiled`, and the refusals `NativeHelperMisspeltWalk`, `NativeHelperMisfitWalk`, `NativeHelperUncarriedWalk`, `NativeHelperUncarriedSelf*Walk` and `NativeHelperNonFlatStringWalk`; the entries of the other families name their own tests. Detail: `compile-ladder/rung-natives-walk/REPORT.md`, "What changed and why"; `compile-ladder/rung-natives-self/REPORT.md`, "What changed and why"; `compile-ladder/rung-string-natives/REPORT.md`, "What changed and why".

Where each claim that leaves goes:

- "373 of the one library's 401 live bindings name one", with `compile-ladder/rung-number-objects/REPORT.md` and `climb-batch-28/RECORD.md`, "The count of the bindings": to F-32, which states the 401 and the 28 that name glue classes. The checks of 2026-11-24 found 372 of 402.
- "The 373 by type", with a pointer to each family's entry, F-303 to F-337: cut, detail. The report holds it, and the openings index finds the family entries.
- "The other 28 name glue classes, `Reflect`'s (F-32)": cut. F-32 states it.

What changed and why:

- The opening joined a property of the loader and a count of the library's bindings, a count that each landing changes. The count's subject, the library's bindings, is F-32's.
- F-332 pointed here for the count; that pointer now goes to F-32.

Which rule failed or did not decide:

- The shape: no part for an index of other entries. It was cut as detail.
- The cut: no answer for a count that each landing changes.

#### F-314, walk's helpers for the integer divisors

Result: Kept; the exception leaves the opening; the helpers' place kept as the route. The map (2026-11-24): "F-314 · rewritten in place: "the library: native bindings of the number types" (owner F-323) · out: detail 3 · defects: row 75 (4); row 887 (5)."

- F-314 **Under walk, `GCD` and `LCM` on the five integer types, `partitionL` on the four fixed widths, `CHOOSE` on `NN64` and `ZZ`, `ZZ`'s `cmp` and `nanoTime` name 18 new helpers of `nativeHelpers/`, which share no state and keep every value the glue classes gave.** Out of range, `ZZ`'s `CHOOSE` <ins>does not keep the glue classes' value: it</ins> answers as F-316 states for the five integer types. The helpers stand at the ends of `simpleIntArith`, `simpleLongArith`, `simpleUnsignedIntArith`, `simpleUnsignedLongArith` and `simpleArbitraryPrecisionArith`, and the fixed widths' helpers share one unsigned Euclid's algorithm, `simpleUnsignedLongArith.unsignedLongGcd`. <ins>Open:</ins> `nanoTime` answers `ZZ64` through a `long`, which the compiled checker reads as `ZZ64` (R-75). It builds P-58, P-70 and P-73. Test: `tests/NativeHelperFamilyDivisorsWalk.fss`, `compiler_tests/NativeHelperFamilyDivisorsCompiled`. Detail: `compile-ladder/rung-natives-divisors/REPORT.md`, "1. What changed and why", whose table gives each string's line and its helper, and "5. Old against new".

What changed and why:

- The opening's "except that of `ZZ`'s `CHOOSE` out of range" is a limit; the rule keeps the opening to the main claim, with no mark.
- The map sends the helpers' place to the detail; the mechanism rule keeps the classes to search for.
- R-75's claim says that `nanoTime` has a different type on each path, `RR64` compiled; the entry says the checker reads `ZZ64`. Which is current was not checked.

Which rule failed or did not decide:

- The map's dispositions against mechanism: the mechanism rule keeps what the map sends out.

#### F-332, walk's file reader

Result: Kept whole: the sentence the map moves to F-299 serves this entry's opening; the choice marked. The map (2026-11-24): "F-332 · split: keeps "the library: I/O streams" (owner) · parts: "walk: loading native helpers and its own operations" (2) to F-299."

- F-332 **Walk carries `FortressLibrary`'s `JavaBufferedReader` in a Java `FortressBufferedReader`, and `FileReadStream`, `Reader`, `stdIn` and `FileWriteStream` are plain Fortress objects over the Java-backed traits `JavaBufferedReader` and `JavaBufferedWriter`.** `uncheckedReadChar` answers -1 at the end by the reader's `eof`, since `jbrRead` answers 0 there. A missing file raises `FileNotFoundException`, and a read after `consume` raises `IOFailure`. A `catch` sees each on both paths, since a compiled helper's raise builds the exception of the library in use (F-336). The trait's eight methods and its two factories, over a file name and for standard input, are natives on `nativeHelpers/fileOps` (`Library/FortressLibrary.fss:2092-2112`); walk's loader carries the trait by its name through `FortressBuiltin`'s private native object `JavaBufferedReaderObject` (`interpreter/glue/StaticNativeApp.java:71`). `File` and `Reader` are plain components, and each object holds its Java-backed value in its field `under`. `FileWriteStream` is a `WriteStream` with its `flush`; its write of a string that is not flat makes one write and no flush (`Library/File.fss:57`), where `Writer`'s flushes after it (`Library/Writer.fss:32-35`), <ins>a choice of</ins> the rung's judge, to keep the file stream's buffering (`compile-ladder/rung-io-reader/JUDGE.md`). <ins>F-32</ins> counts the bindings. Tests: `tests/NativeHelperReaderWalk`, `compiler_tests/NativeHelperFamilyReaderCompiled`, `compiler_tests/FileOpsRaiseCaughtCompiled`. Detail: `compile-ladder/rung-io-reader/REPORT.md`, "What changed and why".

What changed and why:

- The map sends "walk's loader carries the trait by its name through ... `JavaBufferedReaderObject`" to F-299. That sentence is how the opening's first claim works, so by the split rule it goes with the claim it serves.
- "climb batch 28's rung R" named who chose, which the record's form leaves out; the choice keeps its mark and its source.

Which rule failed or did not decide:

- The map's dispositions against "a sentence that does two jobs goes with the claim it serves": failed. The map moves a sentence that serves this entry's claim.

#### F-359, the prelude's number types as traits, a history

Result: Retired: its history is cut; three present claims go to F-131, F-271 and F-11, as the map says. The map (2026-11-24): "F-359 · merged into F-388: the history of the prelude's number types that F-388 states now · parts: "the library: the flat number types" (3) to F-131; "the repository: the type group's papers" (4) to F-271; "the compiled runtime: boxing and the cost of loops" (5) to F-11 · out: history 1, 2; detail 7."

No entry is left.

Where each claim that leaves goes:

- "Both reasons are gone from both libraries": to F-131, whose flat tower states the first reason gone; the second, the literal objects, left with `IntLiteral` (F-32).
- "Chase's paper on the mapping calls the hand-written classes ... special cases 'for the time being' (`Papers/Implementation/TypeMapping.tex:91-92`), and gives as the rule that a trait is an interface and an object a final class": to F-271, the map's owner of the type group's papers, without the author's name.
- "His plan for unboxing (`compiler/optimization/Unbox.java`) is written over objects and `comprises` clauses and has no case for an open trait": to F-11, the owner of boxing.
- The commits, dates and authors of 2009, the `git log -S` command, and "the sources do not settle whether it is a decision of the team's in the sense of P-26": cut, history. P-178 has since made the number types value objects (F-379), so the question no longer guides work.

What changed and why:

- The map merges F-359 into F-388 as "the history of the prelude's number types that F-388 states now". FACTS holds no history, so the cut rule cuts it, and only its three present claims move.
- This history was the evidence for a team's-intent question. The shape's evidence part names tests, observation, reading of the code and inference, not the history.

Which rule failed or did not decide:

- The map's dispositions against the cut: failed. The map merges a history into an entry.
- The shape, "evidence": no answer for history that is evidence of the team's intent.

#### F-365, the checker's reference to a generic function

Result: Kept; an untested form kept as a limit, against the map; the memo kept with the claim it serves; rows' examples cut. The map (2026-11-24): "F-365 · split: keeps "the checker: the expected type" (owner F-87) · parts: "the checker: speed, memos and memory" (7) to F-65 · out: plan 8 · defects: rows 1009, 1010 (9); rows 1012, 1013 (10)."

- F-365 **The compiled checker instantiates a reference to a generic function by the arrow type that receives it, and refuses one that the arrow type leaves open.** No test compiles the form of the model's row lift, `rows(rmsn, x)`, a generic callee whose sizes its other argument fixes; the test passes a sized generic function to a callee that is not generic. An arrow type that carries its own static parameters is a subtype of no arrow type and coerces to nothing (`scala_src/types/TypeAnalyzer.scala`, `scala_src/typechecker/CoercionOracle.scala:292-293`). The applied value of an untyped binding is refused with a message. A functional reference with one declaration that has static parameters, no written static arguments and an expected arrow type takes the static arguments that make its instance a subtype of that type (`instantiatedReference`, `scala_src/typechecker/impls/Functionals.scala`); as an argument it is typed again in the retry with each candidate's parameter type (`retypable`). A static parameter that the arrow type's domain does not fix, such as one that only the function's return type mentions, is refused: 'A reference to the generic function pick takes its static arguments from the arrow type that receives it, and ZZ32->ZZ32 does not fix B.' A static parameter of the function's own counts as unbound also where the kind environment holds its name for another declaration's parameter, as inside a generic declaration that calls its static parameter the same (`carriesOwnStaticParams`, `TypeAnalyzer.scala`), and the memo of normalized arrow types keys an arrow type by its static parameters too, so that a generic function's type and an instance written alike are not taken for each other. Open: refused or stopped, a name with several declarations of which one is generic (R-1009) <ins>and</ins> an untyped binding never applied (R-1010); accepted and then dead at run time, a reference whose expected type is not an arrow type (R-1012) and a functional method of a generic trait passed as a value inside the trait (R-1013). Tests: `compiler_tests/GenericFunctionAsValueCompiled`, `GenericFunctionAsValueSameNameCompiled`, `XXXGenericFunctionAsValueOpenCompiled`, `XXXGenericFunctionAsValueUntypedCompiled`. Detail: `compile-ladder/rung-static-argument-inferred/REPORT.md`, "Step 2, row 758: the reference to a generic function" and "5. Old against new".

Where each claim that leaves goes:

- "as at a parameter of type `Any`": to R-1012, whose example it is.
- "Still refused or stopped" and "Still accepted": "Still" cut, a history word.

What changed and why:

- The map sends the arrow memo to F-65, the owner of the checker's memos. The memo's key is part of the sentence on the function's own static parameters and exists so that two arrow types are not confused, so it stays with that claim.
- The map sends the untested row-lift form to the plans. It is the limit that matters most for microGPT, so the shape keeps it, first.

Which rule failed or did not decide:

- The map's dispositions against "a sentence that does two jobs goes with the claim it serves" and against the shape: failed twice.

#### F-395, walk's native singletons

Result: Kept; the route kept against the map; the exception first. The map (2026-11-24): "F-395 · rewritten in place: "walk: loading native helpers and its own operations" (owner F-299) · out: detail 2."

- F-395 **Walk registers a native singleton's constructor with its values' class as it binds the singleton, so no line of a library names a native object as a value for walk.** The constructor objects `ReflectCollection()` and `ReflectMethod()` still register theirs only when called, which `Library/Reflect.fss:365-367` does. In the first pass over a component, `BuildNativeEnvironment.forObjectDecl1` applies the constructor of each singleton of a native component, `FlatString`, `Boolean`, `Char`, `NN32` and `RR32` (`BuildNativeEnvironment.java:161-163`), and `BuildEnvironments.forObjectDecl1` that of each native number object of `FortressLibrary`, `ZZ32`, `ZZ64`, `ZZ`, `NN64` and `RR64` (`BuildEnvironments.java:531-533`): after the run's reset of the native constructors and before any top-level variable is initialised, so a value made before the object's name is read, as a string that a native function answers, has its type. `Library/FlatString.fss` holds no `ignore(FlatString)`, so the compiled path's refusal of a number type named as a value (R-1082) has no site there. Test: `ProjectFortress/tests/NativeStringsReadyAtLoadWalk.fss`. Detail: `explorations/compile-ladder/rung-flatstring-name/REPORT.md`, "1. What changed and why".

What changed and why:

- The map sends the two classes and their lines to the detail. They are the route and the classes to search for, which the mechanism rule keeps.

Which rule failed or did not decide:

- Mechanism against the map's dispositions: the rule keeps what the map sends out.

#### F-404, the seed script and `build-one`

Result: Kept; what the map calls history is what follows when `build-one` is not copied, so it stays. The map (2026-11-24): "F-404 · rewritten in place: "the tools: the build and the caches" (owner F-100) · out: history 3; detail 4."

- F-404 **`explorations/coordinator/tools/seed-worktree.sh` copies `ProjectFortress/build` and, where the base build has it, `ProjectFortress/build-one`, so a seeded worktree's first `ant` target keeps the seeded caches.** The implementation's stamp covers `build-one` (`build.xml:400-402`, `:469-470`) and the script copies it, with `default_repository/caches-one` (`seed-worktree.sh:91-93`, `:101-108`). Without it, in a worktree seeded from a base build that has `build-one` the first target prints 'Sources and build as the last build left them? no', rebuilds the Scala and starts both `default_repository/caches` and `caches-one` again, empty; a compiled run under `FORTRESS_LIBRARY=one` before it stops, 'java.lang.Error: The type ZZ of the library that the compiled path reads is not compiled over com.sun.fortress.compiler.runtimeValues.FZZ of the run-time classes on the class path'. No test: in a worktree seeded from a base build that has `build-one`, the first `ant compileAll` prints 'Sources and build as the last build left them? yes' and keeps both caches (`88f286dc30`). Detail: `compile-ladder/rung-boolean-equivalence/REPORT.md`, "Defects, and their homes".

What changed and why:

- The map sends "Without it ..." to the history and "No test ..." to the detail. The first is what a seed without `build-one` does today, so it is what the claim means for the work; the second is the entry's evidence. The shape keeps both.

Which rule failed or did not decide:

- The map's dispositions against the shape: failed; the map cuts the meaning and the evidence.

#### F-407, a numeral coercion's four numbers

Result: Kept; reordered; two rows already in a few words. The map (2026-11-24): "F-407 · rewritten in place: "both paths: the four numbers of a numeral coercion" (owner) · defects: row 1131 (7); row 1132 (8)."

- F-407 **A numeral coercion's four numbers convert where they stand, on both paths, a `ZZ` where nothing fixes a type.** Walk binds each as a static number whose default is a `ZZ` (`interpreter/evaluator/values/Numerals.java`), which converts where its place fixes a type as a folded constant does and is refused there when the place runs. The checker types it `ZZ`, keeps it so at a call that a declaration takes so, converts it where its place fixes a bounded number type, also in a result position of a join there, and refuses at the numeral's place a number that does not fit, for a coercion of the numeral's own component. The code generator converts it from the `ZZ`. So `ZZ32`'s coercion is `= v` and a byte type's `Byte(v)`. <ins>Open,</ins> both on the compiled path: a number that does not fit, in another component's coercion, is not refused statically (R-1131); a number at a call runs the declaration that takes a `ZZ` (R-1132). It builds P-174's rule for a coercion's body, with P-173's conversion. Tests: `tests/NumeralCoercionBodyWalk.fss`, `NumeralCoercionNumberRangeWalk.fss`, `NumeralCoercionNumberAtCallWalk.fss`, `compiler_tests/NumeralCoercionBodyCompiled`, `XXXNumeralCoercionNumberRangeCompiled.test`. Detail: `compile-ladder/rung-numeral-coercion-body/REPORT.md`, "What changed and why".

What changed and why:

- One subject. Only the order of the parts and the row citations change.

Which rule failed or did not decide:

- Bare verdicts: decided; the entry already names each row in a few words.

#### F-408, the choice among a call's declarations

Result: Kept; the opening cut to its main claim; the order by place and the kept tie go to the body's open defects. The map (2026-11-24): "F-408 · rewritten in place: "the checker: choice among a call's declarations" (owner) · defects: rows 1136, 1143, 1145 (3); row 1136 (7)."

- F-408 **The compiled checker chooses among a call's declarations by their signatures as declared, and refuses a tie that the rules leave.** The candidates are in the order of their declarations' places, file then line then column. Of a tie's candidates, a declaration met twice counts once, and the one more specific than every other on its declared arrow decides. P-60's tie is typed by its intersection where the tied declarations, and every declaration more specific than one of them that the call may run, have no static parameters. Any other tie is 'Ambiguous call ...', save a tie that the overloading check reports instead: among the declarations of the unit, the component being checked, or among duplicates. The code generator casts `self` where the chosen declaration takes a listed type (F-377). So a call's choice and type <ins>do not</ins> follow the JVM's identity hashes, and the one library's calls on `self` in `QQ` take `Ratio`'s declarations. <ins>Open: where</ins> the order of places decides a call, the tree departs from P-181 (R-1136, R-1143, R-1145); of a tie that no rule decides among the unit's own declarations, in a set that the overloading check accepts, the first by place is kept with no error (R-1136). It builds P-45, the choice by declared parameter types, and P-60's tie, with `self` in the signatures as F-225 gives. Tests: `compiler_tests/GenericTiesDeclaredCompiled`, `ComprisesSelfListedTypeCompiled`, `ComprisesFunctionalMethodNarrowedReturn`, `CoverageReturnGenericFamily`, `OverloadGenericObjectTwoParams`. Detail: `compile-ladder/rung-checker-most-specific/REPORT.md`, "What changed and why".

What changed and why:

- The opening held the order by place, which P-181 rejects where it decides a call, and the kept tie with its row. Both are defects or their source; the rule keeps the opening to the main claim, with no mark.
- "no longer follow" became "do not follow": the record states the present.

Which rule failed or did not decide:

- The shape, "nothing more" and no mark: decided; the safety question then rests on the body.

### The entries that the map's pilot cases bring

#### F-102, `XXX` tests in walk's corpus

Result: Kept; a wrong pointer replaced; takes a claim from F-108. The map (2026-11-24): "F-102 · rewritten in place: "the harness: XXX tests and refusals at load" (owner) · out: detail 5 · check: beyond its support."

- F-102 **An `XXX*.fss` in the interpreter corpus is a gated expected-failure test.** The compiled corpora's rule differs (F-103). `SystemJUTest` marks a file of `ProjectFortress/tests/` whose name starts with `XXX` as one that must fail, and the suite goes red when it passes. The harness reads only that the `XXX` test fails, not <ins>its message,</ins> and no gate stage compares the message (P-103). Such a test needs a `.test` file only to name a refusal at load, as any program of `tests/` does <ins>(F-383:</ins> walk's <ins>harness</ins> and its <ins>`load_` keys).</ins> An `XXX` test that imports an api with its component, as `XXXImportImportCollision.fss` does, takes them from `ProjectFortress/test_library/`, so it needs no new api folder. Source: `ProjectFortress/src/com/sun/fortress/tests/unit_tests/FileTests.java:784-786` and `:395-413`; the `fortress-repo` skill's `tests-writing.md`, "How `XXX` works".

Where each claim that leaves goes:

- "(F-29: walk's load check and its `load_exception_contains` key)": replaced by F-383. The checks of 2026-11-24 found that F-29 does not hold the key, and F-383 does.

What changed and why:

- It takes F-108's claim on the harness, as the map and the pilot say.
- The limit, that the compiled corpora differ, comes first, by the shape's order.

Which rule failed or did not decide:

- The cut and the split: no step fixes a pointer that the checks found wrong. It was replaced, which goes beyond the rules' words.

#### F-103, `XXX` tests in the compiled corpora

Result: Kept; takes F-383's claim on compiled refusal tests. The map (2026-11-24): "F-103 · stays as it is: "the harness: XXX tests and refusals at load" (owner F-102)."

- F-103 **The `XXX` expected-failure mechanism in `compiler_tests/` and `library_tests/` cannot express, in one `.test` file, a program that compiles and then fails at run time.** The `XXX` prefix of a `.test` file's name makes every command that the file drives a must-fail. So such a defect needs two `.test` files over one component: a plain-named file that drives `link`, and an `XXX` file that drives `run` (the `fortress-repo` skill's `tests-writing.md`, "Writing an `XXX` test"). A compile-stage failure needs one `XXX` compile test, green when the compile refuses as its keys expect: a plain-named compile test is red whenever the compile reports errors. An `XXX` compile test with a `compile_err_contains` key whose program compiles is red: "Saw wrong failure". Detail: `explorations/compile-ladder/rung-tryatomic/REPORT.md`, "The measured defect, and its home".

What changed and why:

- F-383's claim on compiled refusal tests is F-103's subject, as the pilot found.
- The entry names no evidence of its own, only its report section. The record's form asks for a test or a command; the shape lists evidence only where the entry has it.

Which rule failed or did not decide:

- The shape, "each part the entry has": evidence is optional in the shape and required by the record's form. Nothing was added.

#### F-111, what can move the count and distance stages

Result: Kept; a sentence false today cut as detail; the route kept; the limit first. The map (2026-11-24): "F-111 · rewritten in place: "the gate: how the count and distance stages run" (owner) · out: detail 3, 6 · check: false today, cites a thing that is gone."

- F-111 **The checker-count and distance stages read only the compiler's phases, so an edit under `Specification/`, `Documentation/`, the test corpora, walk's evaluator and natives (`interpreter/evaluator/`, `interpreter/glue/`), or `explorations/` outside the stages' own folders cannot move their counts.** The stages' own folders are `explorations/coordinator/tools/checker-count/` and `distance/`. The library names walk's natives in strings: a glue class, which only walk resolves, or a helper of `nativeHelpers/`, which the stages read through the compiled path's rewrite at the parse as a call checked against the helper's Java signature (F-298, F-299). Both stages run the compiled checker on the interpreter's library, not on the tests, <ins>through</ins> `Shell.compilerPhases` <ins>and</ins> `PhaseOrder.compilerPhaseOrder`. None of these phases is walk's own: walk's `OVERLOADREWRITE_FOR_INTERPRETER` is not among them, and walk's evaluator is not a phase. Compiler code that names walk's classes, such as `SimpleClassLoader`, was read and does not change what the checker reports. Evidence: read in the code, not measured: `checker-count/WorldFlip.java:25` and `:42`; `distance/DistanceMulti.java:40-43` and `distance/run.sh:127`; `compiler/phases/PhaseOrder.java:125-147`.

Where each claim that leaves goes:

- "The count stage calls `Shell.compilerPhases` with `PhaseOrder.compilerPhaseOrder`. The distance stage calls it with that list's first six phases, up to the type check": cut. The checks found it false today (the count stage now also stops after the type check); the route, the two names, stays.

What changed and why:

- The helper of `nativeHelpers/` is what an edit outside the opening's list can move, so it is the entry's limit and comes first.
- `WorldFlip.java:25` and `:42` moved; no rule re-reads a citation, so they stay, flagged here.

Which rule failed or did not decide:

- Mechanism: decided. The route and the classes stay, the call's detail goes.
- The cut: no step for a claim the checks found false. Here the cut of detail removed it by chance.

#### F-141, walk's instance of an unfixed type parameter

Result: Kept and takes F-143; its reduction claim and the coordinator's call go to F-228; row messages cut. The map (2026-11-24): "F-141 · split: keeps "walk: static-argument inference" (owner) · parts: "walk: reduction instantiation" (6, 7) to F-228 · out: plan 14 · defects: rows 591, 616 (10); row 612 (11); row 587 (12); row 589 (13)."

- F-141 **Under `walk`, a type parameter that nothing at a call fixes takes its declared bound.** A lone one with no narrowest candidate takes its bound where every argument is below it; a lone type parameter is one that is the whole declared type of some argument and that no other argument fixes (F-137); where some argument is not below its bound, it takes the arguments' join. A type parameter that the declared parameter types mention only in function domains, an odd number of arrows deep and never inside a static argument, as `T` in `g: T -> ZZ32`, is bounded by the arguments only from above. Where nothing bounds it from below, it takes the meet of its declared bound and the bounds that the arguments place on it. A type parameter whose bound mentions itself, an F-bound, as in `mk[\T extends Cmp[\T\]\]()`, <ins>is left</ins> open. The open type, printed `OPEN`, is below every type, and every value matches it. Where overloads are compared, a tuple, arrow or generic type that holds the open type admits no more than it would at `BottomType` (R-663, contested). F-228 gives a reduction's or a comprehension's <ins>instance.</ins> Open, each with an expected failure: two bounds that walk cannot meet (R-591); a bound only from above that mentions another static parameter, which keeps `Bottom` (walk's `BottomType`) (R-612); two upper bounds from two function arguments that walk cannot meet, which fail the call (R-616); a parameter that only the result of a function expression with no declared return type fixes, which takes `Bottom` (R-587); a generic passed over at dispatch when its arguments have several minimal common supertypes (R-589); a list comprehension written at an open parameter, <ins>which</ins> ends in `CastError` (R-825, contested). Two more rules are defaults of the walk-instance rung's decision record. First, a parameter that only another fixed parameter's bound mentions takes that parameter's instance, not its own bound (D3, R-592). Second, a lone one whose bound mentions a static parameter has the arguments' supertypes among its candidates, and so takes their narrowest common supertype, never its bound (D5). It builds P-48. Gated by `tests/Infer*Walk.fss`, `OpenTupleDispatchWalk.fss` and `OpenParameterListComprehensionWalk.fss`. Detail: `compile-ladder/rung-walk-instance/REPORT.md` section 2 and its `decision-record.md` section 2; `compile-ladder/rung-walk-elements/REPORT.md` section 1; `compile-ladder/rung-walk-meet/REPORT.md` section 1; `compile-ladder/rung-walk-open-param/REPORT.md` sections 1 and 11.

Where each claim that leaves goes:

- "A reduction or comprehension that writes no static argument fixes its big operator's parameter by the declared type of its value, else by its elements' join (F-228)": cut to a pointer. F-228 states it.
- "That rule is the coordinator's call": to F-228, with the rule it qualifies.
- D3's example, "`ap[\T, A extends T\](a: A)` gives `T` the type of `a`": to R-592, a row of class "deliberate (walk)", which holds it.
- "whose repair changes which declaration runs, the curator's to decide": to R-589, whose notes hold it.
- From F-143, the example "beside `pick(x: Any)`, `pick(x: (T,T))` does not take `(1, 2)`, though a lone `one(x: (T,T))` does": to R-663, whose claim it is.
- From F-143, the cast at `List.fss:179`: to R-825, which places it at `CovariantCollection.fss:17`; the entry's citation was stale.
- From F-143, the empty `SUM` or `PROD` (R-716) and "the open parameter reaches a reduction only where neither fixes it": cut. F-228 states both.
- From F-143, the skeptic's probe, "a method declared over `T` in an object whose `T` stayed open was the most specific one": cut. Observed once, no test; the report holds it.

What changed and why:

- The opening joined two rules by "and"; the lone parameter's rule is a further claim and goes to the body.
- F-143 is the exception to this entry's rule, as the map says, so the two become one entry.
- R-663 and R-825 are contested: whether the behaviour is the rule or a defect is open. The entry keeps it as a limit, with the row, and the row keeps the example.

Which rule failed or did not decide:

- The split, "a worker's choice stays" against "a claim takes its own conditions ... with it": two readings. The coordinator's call moved with its rule to F-228.
- The split: no answer for a choice that the ledger also holds, as R-592's class "deliberate" does.
- The split: no answer for a contested row. The behaviour was kept as a limit.
- The shape: no part for further claims; they come first in the body.

#### F-179, the two copies of tasks and transactions

Result: Stays as it is. The map (2026-11-24): "F-179 · stays as it is: "the repository: two runtimes" (owner)."

- F-179 **Tasks and transactions are implemented twice, in `interpreter/evaluator/` and in `runtimeSystem/`, independently.** A fix in one copy does not reach the other: R-302's fix is in the compiled copy only. Detail: `coordinator/map/modules-and-phases.md`, "B.11 The runtime".

What changed and why:

- One subject. R-302 is closed, but here it is the entry's evidence, so it stays.

Which rule failed or did not decide:

- The cut: no answer for a closed row; kept here as evidence.

#### F-228, walk's instance of a reduction

Result: Kept; takes the coordinator's call from F-141; one library claim goes to F-59; row messages cut. The map (2026-11-24): "F-228 · split: keeps "walk: reduction instantiation" (owner) · parts: "the library: reductions, their identities and static arguments" (6) to F-59 · out: history 7 · defects: row 716 (8); row 717 (9); rows 510, 705 (10)."

- F-228 **Under walk, a reduction or a comprehension that writes no static argument instantiates its big operator by a declared type, else by the join of its elements' run-time types, else at its bound, where an F-bounded parameter stays open.** The declared type is a local variable's, or a top-level or local function's declared return type, for either also where the clause form ends a block. A method's return type, a top-level variable, a field, an assignment, a function expression, a branch, a call's argument and another clause form's body do not direct it. A declared type or a join that does not fit falls back to the instance that no hint gives: a plain-bounded parameter takes its bound, and an F-bounded one stays open (F-141). So a `SUM` of `ZZ32` and `RR64` values, whose join `Number` is outside the bound, runs with each `+` at its operands' types. The same holds with no element and no declared type. A big operator whose declared result is a trait of its own is read through the `BigReduction`, `Comprehension` or `BigOperator` that the trait extends. Otherwise the clauses run once into the library's collector, `__elemsOf`, which keeps the elements in order, typed at the join of their run-time types, and the operator is instantiated at that join; the reduction then runs over the collected elements, so each body runs once. Open: an empty clause form that no declared type directs takes its bound or stays open (R-716); a comprehension that no declared type reaches is built at the join of its elements' run-time types (R-717); a clause form that is a call's argument gets no declared type (R-510, R-705). That rule is the coordinator's call. It builds P-48. Gated by `tests/UnwrittenListMapComprehensionWalk`, `UnwrittenComprehension*Walk`, `ComprehensionTypedBindingWalk`, `UnwrittenSetBigOperatorsWalk`, `UnwrittenEmptyFloatSumWalk`, `IntMapComprehensionTypedWalk` and `UserBigOperatorResultTraitWalk`. Detail: `compile-ladder/rung-walk-elements/REPORT.md` sections 1, 5 (5.3 lists the contexts) and 10, decision 6; `compile-ladder/rung-walk-overload-if/REPORT.md` section 1, "Row 718".

Where each claim that leaves goes:

- "With the big operator so instantiated, the library types `__bigOperator`'s local function `body(i: I)` at the element type `I`": to F-59, as the map sends it.
- "(row 718, fixed)": cut. The property it carried, the read through the trait, stays; the map sends the whole sentence to the history.
- "which a declared `List[\Shape\]` refuses where its elements are all `Circle`s": to R-717, whose example it is.
- "Still wrong, each a ledger row": cut to "Open:".

What changed and why:

- The pointer to F-143 becomes F-141, which takes F-143.

Which rule failed or did not decide:

- The map's dispositions against the shape: failed. The map sends a present property to the history with its closed row.
- The cut: no answer for a closed row; its number was cut and its property kept.

#### F-240, the times of the count and distance stages

Result: Kept as the last gate's measurement with its two lasting limits; its history cut. The map (2026-11-24): "F-240 · rewritten in place: "the gate: how the count and distance stages run" (owner F-111) · out: history 2, 3, 5; detail 1, 4."

- F-240 **The checker's count stage takes about 110 s and its distance stage 199 s at the last landed gate, climb batch 37b's.** The distance stage (`FortressLibrary` 128 s), over fourteen components, ran at a start load of 0.23, then beside the first minutes of `testFast`, so its time is one under that suite's load. Load can lengthen a stage more than twofold: climb batch 16's merged code took 217 s for the distance stage at its gate, at a load average of 3.3, and nearly the same code took 574 s at 4.6 to 5.3. So a time compares only with one taken under a like load. The count table records no seconds, so its time is the file times of the gate's log. Source: the file times of the gate's log and `compile-ladder/climb-batch-37b/gate/distance.txt`. Detail: `reviews/batch-16-review.md`, section 2.

Where each claim that leaves goes:

- The times at climb batches 15b, 21b, 22 to 26, 27 and 37, and the reasons given for each change: cut, history. `record.py set` keeps the whole earlier line in `FACTS-history.md`.
- "Since climb batch 21b the checker checks every symbolic operator (F-281), which costs the count stage about 15 to 25 %": cut, as the map says; F-281 states the check.
- The other eleven review sections: cut with the history they support.

What changed and why:

- The map keeps it in place as a measurement bounded to its day. Its opening changes at every landing, as F-53's does.

Which rule failed or did not decide:

- The cut: decided for the history.
- The cut: no answer for a value that each landing replaces.

#### F-279, walk's slices of arrays based above zero

Result: Kept; a row's cause cut. The map's disposition no longer applies: R-808 is fixed and the entry changed. The map (2026-11-24): "F-279 · rewritten in place: "the library: array views and slices" (owner F-157) · out: detail 2 · defects: row 808 (3, 4)."

- F-279 **Under walk an `Array2` or `Array3` based above zero slices like a 0-based one, and so does a shifted `Array2`.** Compiled under the one library, a column or row subscript of a shifted `Array2` is refused (R-1161). `Array2.subarray` and `Array3.subarray` hand their 0-based views the offset less the base, and `Array3`'s `[:]` passes its base, as `Array1`'s do (`Library/FortressLibrary.fss:3008`, `:3403`, `:3382`; `:2711`). `SubArray2`'s own `subarray` subtracts its own base (`:3083`), so these read the right elements: a slice of a shifted `Array2`, and the `shift` of a slice, of a column, of a row or of a shifted `Array2`. Tests: `Array2SliceAtNonzeroBase`, `Array3SliceAtNonzeroBase`, `Array2ShiftedSlice`. Detail: `compile-ladder/rung-slices-list-equality/REPORT.md`, sections 1 and 5; `compile-ladder/rung-library-arrays-strings/REPORT.md`, section 1.

Where each claim that leaves goes:

- "since `shift` answers the unsized `Array`": to R-1161, which holds it.

What changed and why:

- The map sends the shifted `Array2`'s defect to R-808. R-808 is now FIXED, and the entry states the fixed behaviour.
- The compiled refusal limits the claim's reach, so it comes first.

Which rule failed or did not decide:

- The split, "by the sorting map": the map is stale for this entry; the rules were applied to today's text.

#### F-351, compiled transactions

Result: Kept; takes the atomic expression from F-374; keeps a sentence the map moves to F-373. The map (2026-11-24): "F-351 · split: keeps "the compiled runtime: transactions and atomic expressions" (owner) · parts: "the code generator: label and exit" (6) to F-373 · out: detail 8 · defects: row 984 (7) · check: cites a thing that is gone."

- F-351 **A compiled transaction validates itself and every ancestor, and an abort restarts the block whose transaction it names.** A compiled `atomic` block's transaction records no read of its own write; it records a read of an ancestor's write with that write, a read of the committed value with that value, and a read of an empty array element with a mark. Validation, at a read once the global lock has moved and at a commit that did not get the lock at its snapshot, covers the transaction and every ancestor. An abort names the transaction whose read failed; `abort()` names none. The block's handler takes every exception (`BaseTask.leaveTransaction`): it ends the block's transaction, starts the block again for an abort that names that transaction or names none (or any abort at the outermost block), commits the transaction on an exit, a `LabelExit`, and throws the exit on, or takes the abort path where that commit fails (F-401), and throws everything else on, after a nested transaction has handed its reads to its parent. A nested commit hands its parent its reads and its writes, also where it wrote nothing. The exception-table entry of a block or a `try` follows its body's code, so a nested one is taken first. `atomic e` is compiled by `CodeGen.forAtomicBlock` on the block that holds `e`, with the block's limits (R-322); F-380 gives how a numeral in its value or its body converts. Open: a nested block sees a plain write by another thread that runs its outer block (R-984). Source: `ProjectFortress/src/com/sun/fortress/runtimeSystem/Transaction.java:228-367`, `runtimeSystem/BaseTask.java:295-322`,`compiler/codegen/CodeGen.java:2148-2180` (`forAtomicBlock`), `:2490-2494` (`forTry`). Tests: `compiler_tests/AtomicOwnWriteNestedCompiled`, `AtomicNestedSameBodyCompiled`, `NestedAtomicAbortCompiled`, `AtomicNestedViewCompiled`, `AtomicSharedReadsCompiled`, `AtomicThrowRevertsCompiled`, `AtomicNestedReadsKeptCompiled`, `NestedTryInnerCatch`, <ins>`AtomicExprCompiled`;</ins> `ArrayStoreJUTest`. Detail: `compile-ladder/rung-compiled-transaction/REPORT.md`, "What changed and why"; `compile-ladder/rung-atomic-expr-field/REPORT.md`, "What changed and why".

What changed and why:

- The map sends the exception-table sentence to F-373, the owner of label and exit. It says why a nested block's handler is taken first, which this entry's handler claim needs, so it stays with that claim.
- The checks found `CodeGen.java:2148-2180` and `:2490-2494` moved and `ArrayStoreJUTest` not under `tests/`. No rule re-reads a citation; flagged here.

Which rule failed or did not decide:

- The map's dispositions against "a sentence that does two jobs goes with the claim it serves": failed, as for F-332.

#### F-374, a compiled object's `var` field

Result: Split: the atomic expression goes to F-351; the cell stays, with its limits, its defect pointer and the planner's choice. The map (2026-11-24): "F-374 · split: keeps "the compiled runtime: the cells of mutable variables and var fields" (owner) · parts: "the compiled runtime: transactions and atomic expressions" (7, 8) to F-351 · out: history 4; detail 11 · defects: row 641 (5); row 1043 (8); row 112 (10)."

- F-374 **A compiled object's `var` field lives in a cell that the object holds.** A field without `var` holds its value and has no check. A `value` object with a `var` field, which the specification forbids and nothing refuses (R-112), is not strictly equivalent to another built alike: `V(1) === V(1)` is `false`, since `SEQV` compares the cells by identity. The one library declares one, `Lazy` (`Library/Lazy.fss:18`). On the compiled path a `var` value parameter or `var` field of an object is a `MutableFValue` cell in a `public final` JVM field, made by the constructor; each read and write checks `BaseTask.inATransaction()` and goes through the transaction or the cell, by the code of a top-level `var`, and a loop body or a function expression in the object's method captures the cell. So an `atomic` block tracks a `var` field; a change of the transaction's variable code reaches fields with no second edit, and a new kind of nested context must capture a var field's cell as it does a top-level `var`'s. <ins>Open:</ins> every access of one pays the transaction check, outside `atomic` too (R-641). The batch's planner chose the cell as a default, and the curator has not decided it. Tests: `compiler_tests/AtomicFieldCompiled`, `compiler_tests/VarFieldCapturedCompiled`. Detail: `compile-ladder/rung-atomic-expr-field/REPORT.md`, "What changed and why" and "The bytecode".

Where each claim that leaves goes:

- "`atomic e` is compiled by `CodeGen.forAtomicBlock` on the block that holds `e`, with the block's limits (row 322); F-380 gives how a numeral in its value or its body converts", with `compiler_tests/AtomicExprCompiled` and the report section: to F-351, the owner of transactions and atomic expressions.

What changed and why:

- The opening joined two subjects by "and": the cell and the atomic expression. The map and the pilot split them.
- The map sends `Lazy` to the report. It is the one library's only `value` object with a `var` field, so it limits the claim; the cut keeps it, since nothing goes to the report.

Which rule failed or did not decide:

- The cut, "nothing goes to the report": decided against the map's disposition.

#### F-383, walk's harness and refusals at load

Result: Kept; a defect leaves the opening for the body; its workaround goes to R-1160; one claim goes to F-103. The map (2026-11-24): "F-383 · stays as it is: "the harness: XXX tests and refusals at load" (owner F-102)."

- F-383 **Walk's harness counts a static error that a phase after the parse raises before the run, such as the disambiguator's, as a refusal at load, so a walk `.test` whose `load_` keys expect a refusal at load passes on such an error that its keys match.** A failure that the library raises with `fail` prints `FAIL:` before it throws (`Library/FortressLibrary.fss:54-57`), and the harness fails a plain test whose output holds `FAIL`. So a walk test asserts such a failure only as a stop at load, from a plain top-level initializer, with `load_exception_contains=FailCalled`. `InterpreterTest.thrownAtLoad` (`ProjectFortress/src/com/sun/fortress/tests/unit_tests/FileTests.java`) counts a `StaticError` in the cause chain or a frame of `Driver.evalComponent`. <ins>Open:</ins> it reports a refusal of the parser's syntax check, as 'Object method n lacks a body.', as <ins>'Failed after load'</ins> (R-1160). Test: `tests/TypecaseUndefinedArmWalk.test`. Detail: `compile-ladder/rung-typecase-unbound-arm/REPORT.md`, "10. Decisions"; `compile-ladder/rung-library-arrays-strings/REPORT.md`, section 1.8.

Where each claim that leaves goes:

- "it reaches it as a `ProgramError` of the parse ... So no plain walk test asserts such a refusal; a compiled test does, as `compiler_tests/XXXObjectMethodAfterObjectExpr.test`": to R-1160, whose claim and notes hold the cause and the compiled test.
- "A compiled test of a refusal is `XXX`-named, and is green when the compile refuses as its keys expect: a plain-named compile test is red whenever the compile reports errors": to F-103, as the pilot found.

What changed and why:

- Since the map, the entry grew: R-1160 entered its opening, and the claim on `fail` and `FAIL:` entered its body. The rule keeps the opening to the main claim; R-1160 goes to the body as an open defect.
- The `fail` claim is on the subject, how a walk test asserts a refusal or a failure, and stays.

Which rule failed or did not decide:

- Bare verdicts: decided. The workaround, a compiled test, is the row's.

#### F-63, three lines of the one library's api

Result: Kept, smaller: a repeat of F-286 and its history cut; one claim goes to F-64; the choice marked. The map (2026-11-24): "F-63 · split: keeps "the library: the api's members against its components" (owner F-286) · parts: "the checker: comprises clauses and closed traits" (8) to F-64 · out: history 5, 7 · check: false today, cites a thing that is gone, unsettled."

- F-63 **The one library's api redeclares no `zip` in `List`, where the inherited `ZeroIndexed.zip` serves; has `Condition.map` return `Condition[\G\]`, the component's type; and closes `QQ` by `comprises { ... }`.** `Condition` is the sequential generator trait at `Library/FortressLibrary.fsi:1015`. `QQ`'s clause lists no type, since its one value type `Ratio` is private to the component, and an api may leave out a private type only by `...` (`Library/FortressLibrary.fsi:399`). The forms kept follow the specification's export rules, <ins>a worker's choice among the repairs tried</ins> (the report's Decisions). Detail: `compile-ladder/rung-library-defects/REPORT.md`, "Summary", "Decisions" and "Defects and their homes".

Where each claim that leaves goes:

- "declares `String`'s `split` and `splitWithOffsets` once, abstract": cut. F-286 lists both among the 14 abstract members.
- "In their earlier forms, the pair declared twice and `List`'s `zip[\F\](other: List[\F\])`, the checker refused the api (measured). The other repairs tried ... read the same count": cut, history; the choice they led to stays.
- "The `Condition.map` error was seen only under a checker change that did not land; otherwise it is read from the export check's comparison of return types, and no test gates that edit": cut, history. The checks found "no test gates that edit" false today and the error's ground unsettled.
- "No api-declared type extends `QQ`, so F-64's refusal, which falls on such a type, does not arise": to F-64, as the map sends it.

What changed and why:

- The map calls it mostly history. With the history cut and the repeat of F-286 cut, three forms of the api remain.
- The checks found `:1015` moved to `:1008`. No rule re-reads a citation; flagged here.

Which rule failed or did not decide:

- The shape, "the opening states the main claim": no answer for an opening that is a list of forms; the list stays, less the repeat.
- The cut: decided for the history; the false claim left with it.

## 5. Decisions

1. The brief's path names `03-resort-rules-test.md`; the brief on disk is `03-resort-rule-test.md`. That file was read and followed. Why: The only brief of that number in the folder.
2. A subject's width: the claims files' subjects where the map joins claims about different paths or parts that can change apart (F-19, F-90); the map's subject where the claims are one design on one path with what follows from it (F-44, F-163, F-343, F-388, F-252); for F-130 the bare-verdict rule settled it. Why: The goal: one subject per entry, found by its opening. The alternatives, the map always or the claims files always, are question 1.
3. A subject with no owner gets a new entry (F-19's walk tasks). Why: The rule gives no answer; a new entry keeps one subject per entry.
4. Further claims on the subject come first in the body. Why: The shape has no part for them; first keeps each claim near the opening it shares a subject with.
5. A file and line cited in the code are evidence and stay, moved ones included, flagged here. Why: The shape names "read in the code" as evidence; no rule re-reads a citation.
6. Where the map's disposition and the rules' words differ, the rules' words won: present properties kept, routes kept, history cut, a sentence kept with the claim it serves (twelve entries). Why: The brief: apply the rules as written.
7. A worker's choice moves with the claim it qualifies (F-141's coordinator call to F-228). Why: "A claim takes its own conditions ... with it" read as covering the choice.
8. A closed row's number is cut and its property kept, except where the row is the evidence (F-179). Why: The shape names open defects only.
9. An entry whose every claim leaves is retired (F-54, F-108, F-143, F-359); F-359's history is cut, not merged into F-388 as the map says. Why: FACTS holds no history; the history file keeps it.
10. A pointer that the checks found wrong was replaced (F-102's F-29 by F-383); F-332's pointer for the count follows the count to F-32; the name of a probe gone from the tree was cut (F-44). Why: Closest to the goal; beyond the rules' words, so listed as a gap.
11. A positive row's measurement is cut from the entry as a defect's description is (F-157). Why: The curator's rule of 2026-11-30 on open rows.
12. The team's-intent check for F-343 was a grep of both libraries for `||`. Why: The rule names no evidence; the library's own declarations are the team's.
13. No row of the ledger and no entry of FACTS was written. Each move into a row is listed, and each row's room was measured with `ledger.py note N x --check`, which writes nothing. Why: The brief forbids writing FACTS, POSITIONS or the ledger.
14. The openings were judged on the 38 entries that the rules leave, by one reader, once. The search words of candidate D were written by the same writer, who knew each body. Why: The brief: apply each candidate to every entry's opening. The judging limits are stated with the counts.
15. No back-pointer is left in an entry to where its claims went. Why: The openings, loaded as an index, find the owner; the cut keeps only what the reader needs.
16. No claim was re-checked against the tree (F-19's "every block is a task", F-63's `Condition.map` ground, F-252's two claims beyond their support, R-75 against F-314). Why: Re-checking is the plan's step 3, outside the rules under test.

## 6. Questions for the curator

Each is a decision not taken, in the form of `fortress-repo`'s `references/exploring.md`, step 11.

1. **How wide is a subject in the re-sort: the map's 153 subjects, the claims files' labels, or a stated test such as "one behaviour on one path, or one part of the library or the specification, with what follows from it"?**
   - Sources: The rule "by the sorting map" (2026-12-01); the map's join of 566 labels into 153 subjects (2026-11-24); the experiment's seven entries kept whole across subjects (2026-11-30); this test, F-19 and F-90 against F-388.
   - Solutions: (a) The map's subjects: F-19 stays whole, and its walk claims have no opening of their own. (b) The claims files' labels: F-388 and F-44 split into three or four entries each. (c) A stated test: the result above; the briefs carry its words.
   - Keeps the current behaviour: (a) is the plan as it stands.
2. **Where a defect's description goes to a row whose notes are full, is the row rewritten, or does the text stay in the entry?**
   - Sources: The rule (2026-12-01); `ledger.py`'s limits (notes 700, row 1,200 characters); this test: 13 of 25 receiving rows under 50 characters left, R-430 refusing F-108's flags, R-299 lacking F-157's correction.
   - Solutions: (a) Rewrite the row, cutting its notes. (b) Keep the text in the entry beside its pointer. (c) Cut it: the report holds it.
   - Keeps the current behaviour: None; today the text stays in the entry.
3. **Is a case the code does not handle and that has no row a limit, kept in the entry, or a defect, filed as a row and pointed to?**
   - Sources: The shape's two parts (2026-12-01); the curator's rule that defects are fixed, not taught (2026-11-23); this test: F-256, F-291, F-365.
   - Solutions: (a) A limit, kept. (b) A defect: a new row each, after the team's-intent check. (c) A limit where the specification does not require it, a defect where it does.
   - Keeps the current behaviour: (a) is what the entries do today.
4. **Does the pilot's test of decisions also try openings that state the claim with its main limit, beside the runs with a mark and without?**
   - Sources: The curator's points of 2026-11-30 (the path, the mark, the search words); the rule of no mark (2026-12-01); this test's counts: safety from the opening alone in 2 of 38 entries with the claim only, in 14 (and in part in 24) with the main limit.
   - Solutions: (a) Two runs, with a mark and without, as decided. (b) Three runs, adding the claim with its main limit. (c) Three runs, adding the search words.
   - Keeps the current behaviour: (a).
5. **Is an entry whose every claim leaves retired, and may a ledger row point to a FACTS entry?**
   - Sources: The goal's "pointers only in the allowed directions" (2026-11-30, 2026-12-01); this test: F-54, F-108, F-143 and F-359 left empty; R-430 cites F-108 and R-663 cites F-143.
   - Solutions: (a) Retired, the pointers repointed by the split command's list; rows may point to entries. (b) Retired, and rows never point to entries. (c) Kept as a one-line pointer to where the claims went.
   - Keeps the current behaviour: None; the rules do not say.
6. **Is an entry's restatement of a positive row, a measurement, cut as a defect's is?**
   - Sources: The curator's rule on open rows (2026-11-30); his open question on the 117 positive rows (2026-12-01); this test: F-157 with R-298 and R-299.
   - Solutions: (a) Cut to a pointer, as here. (b) Kept in the entry, and the positive row closed. (c) Waits for the positive rows' analysis.
   - Keeps the current behaviour: (c), until that analysis lands.
7. **Where a worker's choice qualifies a claim that moves, or is also a ledger row of class "deliberate", where is its one home?**
   - Sources: The split rule's "a worker's choice stays" and "a claim takes its own ... with it" (2026-12-01); this test: F-141's coordinator call, R-592.
   - Solutions: (a) With the claim it qualifies, in the entry. (b) In the ledger as a deliberate row, the entry pointing to it. (c) In the entry it was found in.
   - Keeps the current behaviour: (c) is the text today.
8. **Do the rules gain a step that fixes or cuts a claim the checks found false, gone or beyond its support before it is placed?**
   - Sources: The plan's step 3, "fix the claims that are false today" (2026-12-01); the checks of 2026-11-24 (`stale-claims.md`); this test: ten entries with such a finding.
   - Solutions: (a) A bullet in the rules. (b) A separate pass before the re-sort. (c) Left to the writer of each chunk.
   - Keeps the current behaviour: (c).

## 7. The other points of a report

- Defects: none measured in the tree. The findings are about the rules and the record.
- Sentences of the specification made false: none.
- For FACTS: none. Entries that the checks of 2026-11-24 found wrong and that this test did not re-check are flagged in their items: F-44, F-63, F-78, F-102, F-111, F-252, F-286, F-299, F-351.
- Commands worked out: `python3 explorations/coordinator/tools/ledger.py note N x --check` gives a row's room for notes without writing; `git grep -l -w F-N` counts the files that name an entry; `python3 explorations/coordinator/tools/ledger.py heads` gives each row's status for a script.
- Points to report: the brief names none.

