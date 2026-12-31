<!-- What the record landing lets stand in FACTS that it should have removed or corrected: sixteen entries after the clarity workflow, each change sorted by whether a reader would act otherwise, the date of each fault, the landing that had it in hand, the cause in the briefs and in what the agents did, and the smallest change with its cost. 2026-12-25. Read only; nothing was run or changed. -->

# What the record landing leaves in FACTS

## The answer

**Section 6 has the outcome: the change that this report proposes was tried and failed.**

- **Yes, the landing lets faults of meaning stand.** Of the sixteen entries, eleven held a sentence by which a reader would act or decide wrongly, twelve such faults in all. The landing could have seen ten of the twelve. For five of them the proof lay in the landing's own evidence folder.
- **The main cause:** no role of the landing sets a sentence that already stands in an entry beside its source. The sorter is told to leave the cited report sections alone. The checker is told to skip truth for the entries that "need nothing". The writer changes only the words that the sorter names.
- **The smallest change** is in one brief, `check.md`: check these entries for truth too, with the source's words written beside each sentence. It costs about one more checker at each landing, some 0.5M tokens on 5.9M. That is my estimate. It would have shown five of the twelve, perhaps seven.
- **It has not been tried,** and an earlier trial of a merely general rule failed twice. So replay it on old landings first. Let it take the place of the landing's work on wording, not come on top of it.

## The words used here

- A **landing** here is the record's run after a batch. It has a sorter, who lists what the record owes; two writers; a checker; and a judge.
- **The pass** is the sorter's verdict on each entry that the batch added or changed. Its weight is high, low or none. "None" means that nothing is owed, and then no writer sees the entry.
- A landing has an entry **in hand** if its evidence prints the entry whole, or prints the sentence by which it names a changed one.
- There was no landing after climb batch 43 or 44. The one after 44b covers all three.

## 1. What the clarity workflow changed

### The twelve faults that count

I opened the source of each one myself.

| | Entry | What it said | What is so | What a reader would do wrongly |
|---|---|---|---|---|
| 1 | F-444 | Comparing *plain* declarations by `OverloadingOracle.lteq` is the costly mistake | F-621: plain ones cost one question, *generic* ones are costly (`TypeSchemaAnalyzer.subtypeEDInner`) | avoid the cheap way and miss the costly one |
| 2 | F-444 | A call that writes static arguments keeps the checker's set. Visible is what the component imports | The code keeps that set for a type assumption, a varargs or a dotted method. Visible is also what the component declares itself (`STypesUtil.rewriteApplicand`, `reachedOverloadings`) | reason from the wrong set of declarations |
| 3 | F-497 | A `double[]` store "gains only with unboxed arithmetic" | In the report's first table the store with plain access is faster than the boxed one in all four columns. Nobody computed the paired difference | order the work by a claim that nobody measured |
| 4 | F-498 | The price of the store's semantics is "a choice the curator's to decide" | Since 13 December one part is the coordinator's determination, told to the curator. Another part is open | ask again what is settled |
| 5 | F-489 | How microGPT's compiled step divides, with a lookup that takes a fifth of one program's step | The lookup went with climb batch 41, and the entry doesn't say so. The nearest later profile gives boxes 16 to 29 %, not 10 and 15 % | take the old shares for today's; `PLAN.md:154` does |
| 6 | F-491 | microGPT's compiled checks were "observed once each", with four reports as proof | The gate runs them at each batch, but turns nothing red. Three of the four reports show some of the programs failing | trust a green gate, or open the wrong report |
| 7 | F-599 | Four rules on numerals, stated as properties of the tree | They are a worker's choices (`perf-probes/generic-equals/REPORT.md`, section 7: "None is the curator's except where said") | take them for the curator's decision |
| 8 | F-538 | For shorter names "more is out of reach" | The table in the section that it cites has a further step: class files at 65.8 %, not 72.3 % | give up a step that is open |
| 9 | F-537 | The registry in the tree lacks only some fixed rules, and has four costs | It also finds no header for a class made from a template, and the last cost is not there | rely on an answer that never comes |
| 10 | F-536 | A byte comparison "counts 887" classes | The names probe counted 1,034 for the same program | take a right count for a fault |
| 11 | F-443 | A list of compiled failures that reads as whole. The checker "refuses" `l[#]` | More rows fit, among them R-1257, R-1308 and R-1310. `l[#]` itself passes; a call that needs a `List` refuses it | take a known failure for a new one |
| 12 | F-646 | Which names the class loader replaces, under an opening on the reader and writer of names | Another subject, now an entry of its own | not find the rule; programs failed where it was broken |

On fault 2, that such a call reaches another component's declaration is read in the code. No run shows it.

### True corrections that change nothing for a reader

- F-502 says in one sentence that the optimizer removes boxes, and in the next that the removal is switched off. Its conclusion stays the same.
- F-519 has two wrong details. The number of places and the advice stay.
- F-646 names a method that calls the right one.
- F-592 now says that the repair is future work. Row R-404, which it names, says so already.
- F-634 now says what its time leaves out. The time was already the checker's own, which is what P-212 asks about.
- F-589 loses a rule of work that the skill holds.

### What goes out of date

The workflow took out line numbers, machines, loads and exact counts. The line numbers matter most. F-519 has 29 and F-502 has five. Ten of the twelve history blocks of F-502 do nothing but bring line numbers up to date.

### Only climb batch 46, so no landing's fault

- F-519: eleven places, no longer twelve, and walk's copy gone.
- F-502: the team's comment, gone from the code.
- F-589: a run now checks its parts, and stack-map frames no longer depend on other jars.
- F-443: five of its rows, by the batch's commit `b8a0323de8`.
- F-444: the row R-1675, and a method name that is gone.

The rest is other words for the same thing.

### Where I differ from the workflow's own reports

- One assessment says that the question which removes line numbers reached the rules only on 25 December. It has stood there since 13 October (`7b434aae52`).
- Another says that later commits made F-444's two sentences false. They were false when written. For the first, the commit that made it false came two minutes earlier. For the second, one commit changed the code and wrote the sentence.
- The workflow makes faults too. Its judge held two of the sixteen, F-444 and F-498, because the new text said something wrong.

## 2. When each fault came in, and who had it in hand

| Fault | Came in | Landings that had it in hand after that | Could they see it? |
|---|---|---|---|
| 1 F-444 | with the sentence, batch 43 | 44b, 45 | **Yes.** At 44b the sorter printed both entries whole, then wrote "Read against F-603, F-621 ...: agrees" |
| 2 F-444 | with the sentences, batches 42d and 43 | 42d, 44b, 45 | Yes, in the code and in two reports that the entry cites |
| 3 F-497 | with the entry, 12 December | 41 | **Yes.** The table's row is in its evidence (`entries.md:2223`) |
| 4 F-498 | 13 December, by a design outside any batch | none | No |
| 5 F-489 | batch 41 | 41; by pointer 42 to 45 | **Yes.** F-456, printed beside it, says that the lookup's table is now kept |
| 6 F-491 | the reports: written by landing 41 itself; "once each": batch 42's gate | 41; by pointer 42 to 45 | **Yes** for the reports (`entries.md:1910`, `:1944`). 42d calls the entry "read whole and holding" |
| 7 F-599 | with the sentences, batch 43 | 44b, 45 | Yes, but in a report that the entry didn't name. 44b marked a fifth choice and left these four |
| 8 F-538 | with the sentence, batch 45's record | 45 | **Yes.** The row is in its evidence (`entries.md:7005`) |
| 9 F-537 | batch 42 | 42, 42b, 42d, 45 | Hardly. Nobody knew until 10:27 UTC on 25 December. The numbers that hinted at it, 918 and 887, were called in agreement at 42b |
| 10 F-536 | by 24 December | 45 | Yes, in the names report, one section on from the one that it used. It changed the words beside the number |
| 11 F-443 | the list: landing 38b's own split; `l[#]`: batch 39b | most since then, last 44b and 45 | Yes. 44b saw the danger and added five rows, but not that there are more |
| 12 F-646 | with the entry, batch 45's record | 45 | Yes. It even added a sentence to the misplaced part |

"Yes" in bold means that the proof was in the landing's own folder. I say this knowing the answer, which the sorter didn't.

The landings did find other faults in these same entries. Landing 42 narrowed a claim of F-502 and removed a contradiction in F-536. Landing 42d corrected F-444's opening. Landing 44b added a limit to F-589.

## 3. Why the landing left them

**It does not ask whether a standing sentence is true to its source.** `record.md`, "The pass", asks exactly this: read the report, and set the draft against it. The landing's briefs take it back:

- `sort.md` calls the cited report sections "the entries writer's: open a section of it only where a change's ground turns on it". Yet weight none is to mean that the entry "states nothing false against its ground".
- `check.md` has an entry of weight low or none checked "for subject, form and direction". Truth, its class "fidelity", is not among them.
- `entries.md` tells the writer to rewrite the whole entry. In practice the writer changes the words that the sorter named and reports "Meaning: unchanged". The checker then compares the new line with the old one, so an old fault passes.

The transcripts show the same. The sorter of landing 41 opened one of 78 cited sections. Those of 44b and 45 cut the evidence file off where the sections begin. No agent of landing 41's sort or check opened the report behind F-497, and its writer only searched it for six numbers. This accounts for faults 2, 3, 6 and 8.

**It asks some questions and does not follow them.** This accounts for faults 1, 5, 7, 11 and 12, and for the line numbers.

- Entries must agree with each other. But "agrees" had become a phrase. At landing 45 a script added "Read against ...: agrees." to the verdicts, from the list of pointers. At 44b and 45 the checker's script wrote one and the same sentence for 81 and 78 entries. Each line says that the entry was read; none shows a comparison.
- The share of passes with weight none rose from 26 % at landing 41 to 80 % at landing 45, while the evidence grew from 0.4 to 1.4 million characters.
- On line numbers two orders collide. The rules leave them to the report. The batch's record role orders them kept up to date (`batch-roles/record.md`, step 7), and the landing then notes "citations alone changed". 94 of the 523 entries still have one.

**It cannot see some things from where it stands.** Fault 4 came by a design between batches, and fault 9 was not known. Fault 10 lies between: the right number stood in a report that the landing had open, but nobody was looking for it.

## 4. The smallest change

**In `check.md`, check these entries for truth too.** Its class "coverage" says now that a pass of weight low or none "is checked for subject, form and direction as if a writer had written it". It would say:

> ... is checked for fidelity, subject, form and direction as if a writer had written it. Set each sentence that the range wrote into the entry beside the passage of its source that carries it. Set each sentence by which it names another changed entry beside what that entry says now. Write both by their words. A sentence that you did not look up is "not checked", never "pass".

("The range" is the briefs' own word for the batch and what followed it up to the landing.)

The line under "What you read in part" that exempts these entries changes with it. The writers' second round, which exists already, mends what is found, by the fewest words.

**What it would have shown:** faults 1, 3, 5 and 8, and the reports of 6. Perhaps 2 and 7, whose proof lies further off. Not 4, 9, 10, 11 or 12.

**What it costs.** I counted the sentences to check: 411 at landing 41, 226 at 42, 705 at 42d, 1,044 at 44b, 720 at 45. The evidence already prints the pointers and the first 2,500 bytes of each cited section. I estimate 0.4M to 0.6M tokens written, about what today's checker writes. A second checker beside the first would add little time.

**Two changes that save work:**

- No script fills in a verdict. An entry that nobody compared is listed as not compared.
- Step 7 of the batch's record role cuts a line number and names the method instead. In seven landings I count about 150 times that an entry changed by its line numbers alone, and each time the sorter owed it a verdict.

**What it should not be:** the clarity workflow after each landing. The sixteen entries took 4.9M tokens, about 300K each. Its first step alone, the assessment that found nearly all of this, took about 70K each. Landing 45 had 88 entries that were new or reworded.

## 5. What speaks against changing anything

- **A general rule has failed before.** On 11 December a rule to read each entry against those that it names missed the known case in two runs of two. It was caught in two of two once the evidence put the two sentences side by side (`tools/record-landing/evidence/contradicted-entries-2026-12-11.md`). That is why the change asks for the words of both.
- **Today's study of the landing wants less of it, not more** (`process-engineering/record-landing-2026-12-25/REPORT.md`): no second pass over the facts, since the batch now has its own record writer. My findings fit that in part. The landing's work on wording found none of the twelve. But the batch's writer let faults 8 and 12 in, and it checks its own sentences. So a second reader is still worth having, for truth and not for wording.
- **I found little proof of harm.** `PLAN.md:154` and `:158`, `representation-design/00-rungs.md:19` and the page on arrays repeat faults 3 or 5. I did not search for a worker who was misled.
- **The sixteen are no fair sample.** They are long, central entries that a decision cites. The rate for all 523 can be lower.

I would make the change, but only after a replay of the check on landings 41, 44b and 45, by a reader who isn't told what to find. They hold faults 1 to 3 and 5 to 8. The study proposes a replay of landing 45 as well, so one could serve both.

## 6. The replay: the change of section 4 did not work

Added by the coordinator's clone on 26 December 2026. The change to `check.md` was tried before it went in. Two fresh Opus readers did the check step of landings 41 and 44b over again, on copies of the tree as those landings left it, with the changed brief (`18-replay/brief-changed.md`). They were not told what there was to find, and neither opened a file outside its copy.

| Landing | Entry | Forecast | Named by the reader |
|---|---|---|---|
| 41 | F-497, the gain "only with unboxed arithmetic" | yes | no; another fault of form in the entry |
| 41 | F-489, the lookup that is gone | yes | no; a stale pointer in the entry |
| 41 | F-491, the reports that show programs failing | yes | no; a wrong command in the entry |
| 44b | F-444 against F-621 | yes | no: "pass" |
| 44b | F-444, the checker's set | perhaps | no |
| 44b | F-599, choices of a worker's | perhaps | one of them |
| 44b | F-443, rows that are missing | no | no; two conditions that were lost |

So none of the four that it was made for. **The change did not go in.** The readers wrote 0.47M and 0.72M tokens.

They did report other faults that those two landings had left: 31 at landing 41 and 17 at landing 44b (`18-replay/check-41.md`, `18-replay/check-44b.md`). In 19 entries of FACTS and POSITIONS such a fault still stood on 26 December. They were corrected at their sources in `680e900510`. The one that would have misled most is in F-151: it said that `Number` does not tell the checker that an element type excludes `String`, where the library's `String` excludes `Number`.

What replaced the change: since 26 December the clarity workflow, which found the twelve faults, takes a batch's own facts before the landing starts (`19-the-batchs-own-facts.md`).

## How sure this is

- **Sure:** the twelve faults, their dates, what the briefs say, and what the sorters and checkers wrote. I read each at its source.
- **Fairly sure:** the cause. It rests on the transcripts of the sorters of 41, 44b and 45, the checkers of 41, and the scripts of the checkers of 44b and 45. I didn't read those of the other landings.
- **A judgement:** where "acts otherwise" begins. Fault 10 and fault 12 are the weakest of the twelve.
- **An estimate:** the cost of the change, and what it would have caught.
