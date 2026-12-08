<!-- The orientation workflow's preservation check, update mode, for climb batch 38c: whether the two admitted findings (F-446's R-1313, P-180's removal of the R-705 sentences) keep every rule, condition and path difference, in the new text or in the destination the admission names. -->

# Preservation check: climb batch 38c

**Inputs.** The new text, `orientation.md` (122 lines, 17,417 bytes). The old part, `.claude/skills/fortress-repo/references/revival-changes.md` at `65b0cace4e` (17,626 bytes). `admission.md`, `sources-mapping.md` and `writer-1.log` in this folder. A `diff` of the two texts changes two lines, `:62` and `:76`, and nothing else. I read P-48, P-51, P-151, P-180 and F-446 with `facts-extract.sh`, and the rows R-705, R-777, R-1256 and R-1313. I opened each destination that the admission names: `compiler.md:189`, `sources.md:638` and `:1808`, and the `coordinator` skill. I also read the evidence of the install of 2026-12-06, `explorations/coordinator/orientation-2026-12-06/evidence/install-cold-read.md` and `disposition.md`, because `sources.md:1808` names it as the source of the line that `:62` cuts.

## Failures

### 1. `:62`: the rule's condition left with the R-705 sentences (P-48, P-51)

**Old passage** (`revival-changes.md:62`):

> **A type parameter that a call does not fix takes its bound (P-48).** Only the checker gives a call written as an argument the enclosing call's context (P-51; `compiler.md`, "The checker's gaps", "Inference:"). So in a program for both paths, write that call's static arguments (R-705).

**New passage** (`orientation.md:62`):

> **A type parameter that a call does not fix takes its bound (P-48).**

**What is lost.** P-180 bars the third sentence, the workaround, so removing it is right. The second sentence did two jobs, though. It stated a difference between the paths, which is R-705. It was also the orientation's only statement of the condition on the bold rule, and its only pointer to where that condition lives. The source of the bold rule states that condition:

> P-48: "At checking, that is narrowed by what the call's expected type (P-49 defines it) requires of the declared return type; at run time, by the static type that the checker gave the call."

> P-51: "If none of the compiled checker's attempts at the call accepts `f(g(x))` …, the checker checks `g(x)` again, once for each declaration of `f`, with that declaration's parameter type at `g(x)`'s position as its expected type."

The skill's own wording treats the expected type as a condition beyond "a call does not fix". `compiler.md:189` reads: "a type parameter that a call does not fix takes the intersection of its upper bounds, **narrowed by the expected type** (P-48)". The new `:62` stands alone, so it says more than P-48: it gives the bound with no narrowing. The orientation's `:3` adds "A rule holds on both paths unless it names one." Read with that sentence, the rule as written describes walk's defect (R-705: "a static argument only its result mentions takes its bound") and presents it as the rule for both paths. No other sentence of the new text names P-51, the expected type of a generic call, or `compiler.md`'s "Inference:" bullet. `:114` names the expected type for reductions only.

**The destination.** The rule is in the destination that the admission names. `compiler.md:189` holds P-48's narrowing and P-51's retry, with `takesBox64(mk())`. Walk's lack of it is in R-705. The provenance is at `sources.md:638` and `:1808`. But the install of 2026-12-06 already found that this destination does not reach the workers who need it. That is why the sentence that `:62` cuts was written:

> `install-cold-read.md:97`, flag R3: "P-48 and P-51, how a call fixes a type parameter: `compiler.md:182`. A walk or library worker never loads it."
>
> `install-cold-read.md:102`: "put each both-path rule back here in one bold sentence with its P-N, and point to the area part for the detail. … In "Static parameters ...": "`compiler.md`, "The checker's gaps", gives how a call fixes a type parameter (P-48, P-51) …""
>
> `sources.md:1808` records that fix: "one line each, with a pointer to the area part that keeps the detail, for … P-48 and P-51 with R-705 …".

The admission (item 1, "Why both sentences go") weighs the second sentence only as a statement of the defect. It does not mention that this sentence was R3's fix. `sources-mapping.md` lists `:1808` only as "Old provenance".

**Consequence for a worker.** A walk, library or test-writing worker reads the orientation whole and never loads `compiler.md`. That worker reads the following as the rule on both paths: `mk()` in `takesBox64(mk())`, or in `s: String = f(mk())`, instantiates at its bound.
- Walk's behaviour then looks right, in R-705's loud case and in its silent variant, where walk runs `f(x: Any)` in place of `f(b: BoxT[\ZZ64\])`.
- A test may assert walk's answer for both paths.
- The checker's retry reads as a departure from the rule.
- `:7` sends such a worker to explore a case that P-48 and P-51 already decide. That is gotcha 4 of `install-cold-read.md:361`, which the fix of 2026-12-06 closed and this update reopens.

**A repair that keeps P-180** (no workaround, fewest words; the writer's choice of wording):

> **A type parameter that a call does not fix takes its bound, narrowed by the call's expected type (P-48). The checker retries a call written as another call's argument against the enclosing call's parameter types (P-51; `compiler.md`, "The checker's gaps", "Inference:").**

Walk's departure then falls under `:7` as a defect, and its row is R-705. Its main case is loud, as the admission says.

### 2. `sources-mapping.md`, item 1: R-705 described as loud only (minor; provenance, not the orientation)

**Source** (R-705, notes): "Where another declaration accepts the argument at its bound, walk runs it: `s: String = f(mk())` runs `f(x: Any): Any`, not `f(b: BoxT[\ZZ64\])`." The admission keeps this ("Its silent variant needs an overload at the argument's bound beside the one that the context picks").

**New passage** (`sources-mapping.md`, "Source:"): "R-705 is open (`NEGATIVE-VERIFIED`). Its case stops with a message, so it gets no silent-defect line."

**Consequence.** This mapping goes into the skill's `sources.md`. A skill writer, or a later admission, reads there that R-705 is loud and that this is why it has no line. The silent variant, which the admission weighed, is dropped. No worker is misled directly.

## Checked and kept

- **F-446, `:76`, "walk runs a dotted call that breaks a method's condition (R-777, R-1313)."**
  - The rule matches F-446 ("Limits: not checked for … a dotted generic method's own clause (R-1313), or a dotted method's condition on its object's parameter (R-777)") and R-1313's claim (`Holder.m(Ob)` gives `1`).
  - The path difference is kept. The line names walk, and R-1313 records: "The compiled checker refuses the call."
  - The condition "dotted" is kept. F-446 says that a generic functional method's own clause is checked: "its call refused 'Failed to find any matching overload'".
  - "A method's condition" covers both of `:69`'s method forms: its own static parameters (R-1313) and its trait's (R-777).
  - The line leaves out the workaround in R-1313's row ("bound the parameter in the method's header"), as P-180 requires. It says no more than its sources.
  - F-446's other walk limit, "a `where` clause that introduces variables", has no silent run: both paths refuse such a function's type variable at name binding, 'E is undefined.' (R-1238).
  - F-446's walk check is in no area part yet (`interpreter.md`, "What walk checks"). The admission lists it for the skill writer (its item 6).
- **P-180, the removal at `:62`.**
  - The rule is applied: the workaround sentence is gone.
  - `:7` still carries the rule "Where the two paths differ, the difference is a defect, not a rule (P-180)."
  - The removed claims are where the admission says. The checker's retry is at `compiler.md:189`, with `takesBox64(mk())`. Walk's lack is in R-705 (`NEGATIVE-VERIFIED`, with its case and its workaround). The provenance is at `sources.md:638` and `:1808`.
  - The condition that went with these claims is failure 1.
- **P-180's new sentence, home "the `coordinator` skill".**
  - `coordinator/references/batch.md:38` ("The post-batch review's list for the batch after is an input to the plan, not its target") and `:72` route a review's findings into the next batch.
  - "Needs no go of its own" is in no part of the `coordinator` skill. This concerns the coordinator, not a worker, and lies outside this workflow.
- **The rest of the text.** Only `:62` and `:76` changed. The passages that the admission checked and kept (`:7`, `:11`, `:15`, `:24-30`, `:47`, `:66-75`, `:80`, `:84-92`, `:96`, `:98`) are the same, byte for byte.
- **Not checked by me.** The writer did not run the lint (`writer-1.log`).

## Count

I checked 2 admitted findings (F-446 and P-180) against the 2 changed passages and the 5 destinations named for them: `compiler.md:189`, R-705, R-1313 with R-777, `sources.md:638` and `:1808`, and the `coordinator` skill. The table's other 36 rows are not admitted, and their passages are unchanged. Failures: 2. Failure 1 changes what a worker reads. Failure 2 is in the provenance file.
