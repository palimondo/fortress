<!-- What the clarity workflow found in the facts that climb batch 46 wrote, after the batch's push and before its record landing: 26 entries new or rewritten whole, and three from beside the batches; how many would have misled a reader and by what, what was removed, how long the texts became, what the judges held, and what an entry costs. By the coordinator's clone, 2026-12-26. -->

# The facts that a batch writes itself

## The answer

- **Of the 26 entries that climb batch 46 wrote new or whole, 14 held a sentence by which a reader would act or decide wrongly:** six of the twelve new ones, eight of the fourteen rewritten ones. Nineteen such sentences in all. In two of the entries, F-308 and F-377, the sentence is older than the batch.
- **For nine of the fourteen, another entry of FACTS or a row of the ledger said the opposite, or gave the exception.** The batch's record had not noticed.
- **An entry costs about 200K tokens written,** 5.9M for the 29. The longest of the three runs took 68 minutes. The record landing waited for it.
- **The entries became right, and longer.** The 29 went from 57K to 69K characters, by 21 %, though three left the file. So the workflow is no remedy for the growth of FACTS. Their openings became shorter, by 25 %.

No record landing had seen these entries. So the number says what a batch lets in. What the landing then leaves standing is in [`18-what-the-landing-leaves.md`](18-what-the-landing-leaves.md): eleven of sixteen.

## What was run

The workflow as it is (`tools/record-clarity/`, in its re-sort mode), as three runs side by side: `dispatch` 10 entries, `natives` 9, `check` 10. Each has an assessor, who reads each sentence at its source, a writer, two cold readers, a checker and a judge. The files are in `explorations/compile-ladder/climb-batch-46/record/facts-clarity/`. F-584 was left out, since the same workflow had just made its text.

F-295 is one of the 26. F-233, F-261 and F-663 are the three from beside the batches.

## What would have misled

The assessor named each sentence with its source, and the checker and the judge read it again. The first seven are the worst.

| Entry | What it said | What is so | What a reader would do wrongly |
|---|---|---|---|
| F-667, new | Each writer of a method asks `Entry.of` for its name and signature | F-455, of the same batch: the plan of a class makes its own, for bridges, forwarders and abstract methods | give a new form of a value to `Entry` alone, and miss all of these |
| F-666, new | A type that a helper is to take gets a row in the table, "and nothing anywhere else"; a Java `Object` takes every type on both paths | F-519: each of ten places that has the type has to change. Walk refuses most such helpers | add the row, and get a type that half works |
| F-671, new | A pass over the classes of instances goes into `Stamping.stamp` | Tuples, arrows and unions are written elsewhere | leave out every tuple and every function |
| F-675, new | The dispatch methods "still" count their locals by hand | So do the methods that write arrows, tuples and unions | mend one of two places |
| F-298 | A compile refuses a native outside the helpers' package | Against the one library it compiles, and the call stops the program. A run in the batch's own plan had shown it | take a green compile for a proof. After the switch-over there is no other case |
| F-455 | The comparison tool finds no difference without a known reason | Over the suites it reports known ones as new, and exits with 1 | look for a fault of their own |
| F-455 | The order of an `extends` clause decides nothing; arms for another number of parameters are planned and not written | R-1264: in one shape it decides, in silence. Those arms are not in the plan | trust the order; mend the writer instead of the plan |
| F-42 | An error of one step of the check keeps no other step from running; a parse error ends the command | An error of the first two steps ends the check. A component's parse error ends the work on that component alone | read "no more errors" where the check had stopped |
| F-111 | The count stages run with the settings of `typecheck` | F-43: they switch off a memo that a compile has on | not find why a stage and a compile disagree |
| F-100 | A run takes nothing that another build made | F-673: after a build that failed it does | trust a run after such a build |
| F-640 | Each value at a type variable gets a cast | R-1827: at a function or a tuple this cast dies | rely on it |
| F-664, new | A call of a method holds the declaration that it chose "as a function call holds its own" | A function call holds all that it can reach, and of the chosen one the type alone | read a name that is not there |
| F-665, new | Which nodes are made without a type; the check has one caller | The check lets just these pass (`TreeCheck.OPEN`). F-492: the command `typecheck` runs one of its rules, the count stages too | take a tree for right that nobody looked at |
| F-308 | The transfers between Java and Fortress change nothing | F-307: the one that makes a `Char` checks the range | miss the only error that a transfer raises |
| F-377 | No cast where the value's type is a subtype | F-640: at a function type, a tuple type and a type variable there is one | as F-640 |

Of the three from beside the batches one would have misled, F-261, on negative exponents: with the bases 0, 1 and -1 nothing overflows.

## Where the sentences came from

My reading of the assessments; an entry can stand under two points:

- **A design's sentence taken for the code's.** F-666, F-667 and F-664 say what the probe or the rung wanted to reach. The code of the merged tree does it in most places.
- **A list that reads as whole.** F-675, F-665 and F-42.
- **Another entry or row says otherwise.** The nine: F-667 (F-455), F-666 (F-519), F-111 (F-43), F-100 (F-673), F-455 (R-1264), F-640 (R-1827), F-665 (F-492), F-308 (F-307), F-377 (F-640).

## What became of them

- **Rewritten: 26. Removed: 3,** F-295, F-233 and F-261. Each said only that something works now, and its test says so too.
- **New rows: 3.** R-1850: against the one library a compile accepts a native outside the helpers' package. R-1851 and R-1852: a call on `self` in a trait that lists a type at a size dies, or is refused, where walk runs it. The runs of the judges found the last two.
- **Rows corrected: 5,** R-1472, R-1829, R-559, R-846 and R-864. One entry outside the run, F-449, was false since the batch, and is corrected too.
- **The workflow makes such faults too.** The judges held five entries because a sentence of the new text said more than a run showed: F-42, F-299, F-473, F-377 and F-672, and three more with F-299. In F-473 the fault was the old text's as well. The runs settled each wording, so I put it in as the judge recommended. The judges found all five by running small programs, not by reading.

## What it cost

| Run | Entries | Tokens written, agents | Tokens written, writer | Time |
|---|---|---|---|---|
| dispatch | 10 | 1.88M | 0.69M | 68 minutes |
| natives | 9 | 1.30M | 0.38M | 38 minutes |
| check | 10 | 1.32M | 0.32M | 36 minutes |

"Written" is what `spend.py` counts: input and what goes into the prompt cache. That is 203K for each entry, against about 300K for the sixteen of the day before. My own work of landing and settling is not in it.

At this price a batch like 46 pays 5 to 6M tokens. By the rule that `unpassed.py --batch` has since then, a new entry or 40 changed words, it would have picked 47 of the batch's entries. That would be about 9M.

## How sure this is

- **Sure:** the nineteen sentences and their sources, what was removed and what was held, the lengths, the tokens.
- **A judgement:** that a reader "would act wrongly". One assessor set the mark, and no worker is known who was misled. F-100, F-377 and F-664 are the weakest cases.
- **Not measured:** whether the rate of one half holds for the entries that a batch rewrites in part. Climb batch 46 had some seventy of these. They were not read here.
- **Not measured:** what a cheaper way would do. The assessor's step alone named all nineteen sentences and wrote 1.4M of the 5.9M tokens. But it corrects nothing, and the five faults of the new texts were found by the steps after it.
