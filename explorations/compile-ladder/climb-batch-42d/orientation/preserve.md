<!-- The orientation workflow's preservation check, update mode, for climb batch 42d's landing (run 4): the four rewritten paragraphs of orientation.md (R-342's line in "Dispatch and overloading"; three passages of "Numbers" for P-46) against the skill's current part, the admission and the sources; four failures, all in the new P-46 paragraphs, two of them consequential; the destinations outside the folder that do not yet hold their part; one probe run on both paths. -->

# Preservation check: climb batch 42d (run 4), update mode

**Inputs.** The new text, `orientation.md` (125 lines, 22,758 bytes). The skill's current part, `.claude/skills/fortress-repo/references/revival-changes.md` (123 lines, 21,869 bytes; "the old part" below). `admission.md` and `sources-mapping.md` in this folder. The entries P-46, P-49, P-173, P-59, P-74, P-165, F-269, F-276, F-341, F-342, F-366 and F-599, and the rows R-342, R-611, R-918, R-1016, R-1017, R-1425, R-1566 and R-1628, each read whole. Review-queue item 713; `BOOT.md:12`, the curator's sign-off; `reviews/numerals-beside-typed-values-2026-12-22.md`, sections 3 and 4.

## Failures

### 1. A condition of P-46 is lost: the numeral takes the value's type only where a declaration takes it there (`:101`, `:103`)

- **Source, P-46:** "Where no such value stands beside it, **or no declaration takes it at the value's type but one over a wider type** such as `Any`, the numeral goes to the most specific declaration that takes it, by its own conversion if need be, with its default as the last resort: ... `g(n, 5)` runs `g(a: ZZ64, b: ZZ32)`, not `g(a: Any, b: Any)`".
- **Old part, `:101`:** "A numeral can run a more specific declaration than the one that fits its default type (P-46)." It said nothing about a value beside the numeral, so it was not wrong for the calls below.
- **New, `:101`:** "**Beside a value of a known type, a numeral at a call takes the value's type, not its default (P-46).**", with no condition.
- **New, `:103`:** "The same holds where **only a declaration over a wider type, such as `Any`, takes** the numeral at the value's type."
- **What is lost.** `:103` covers the case where a wider declaration takes the numeral at the value's type. It leaves out the case where no declaration at all does. That case is common: a count, a radix or any other parameter of another type than the value's, and a numeral that the value's type cannot hold (`b + 300` for `b: ZZ8`). The example `g(n, 5)`, the only one that shows the wider case, is gone too. The admission's own words for passage 4 already have this narrowing.
- **Consequence for a worker.** By `:101`, `count(x, 7)` for `count(x: RR64, k: ZZ32)` and `x: RR64` reads as a call with an `RR64` second argument, and `:99` lets no `RR64` convert into a `ZZ32`. So the worker expects a refusal, or takes the accepted call for a defect. The rung that builds the rule on both paths is next (`PLAN.md:194`, R-1628). Its worker reads this paragraph as the rule, and would build one that breaks these calls. Both paths run them today (the probe below).
- **What would keep it:** put the condition in the headline, as "... takes the value's type, not its default, where a declaration takes it at that type (P-46)". In `:103`, write "where no declaration takes it at the value's type, or only one over a wider type, such as `Any`", and give `g(n, 5)` as the example.

### 2. A case that P-46 leaves to the curator reads as settled: a numeral where the only declaration is over `Any` (`:91`, `:101`)

- **Source, P-46:** "Where the only declaration is over `Any`, as at `n SEQV 7`, the numeral's type is the curator's to decide." Item 713 is open. Its default, `true`, is the coordinator's.
- **Old part, `:91`:** "Elsewhere a numeral takes its default: ... Elsewhere includes an untyped binding, a receiver, `Any`, `Object`, `Number`, ...". By this, the `7` of `n SEQV 7` is a `ZZ32`, and the answer is `false`, as on both paths today.
- **New, `:91`:** "Elsewhere a numeral takes its default, **unless a value beside it at a call gives it a type** (P-46, below)." With `:101`'s headline, the `7` is a `ZZ64`, and the answer is `true`. `:103` does not take the case out: it lets the numeral run a more specific declaration, and here there is none.
- **So the new text says more than its source.** It names neither the open case nor today's answer. `admission.md` does not name the omission. No part of the skill holds the case (`grep 'SEQV 7'` finds nothing).
- **Consequence for a worker.** `tests-writing.md:93-94` decides the kind of test by whether a rule of this part settles the case. A worker would write an `XXX` test that asserts `true` for `n SEQV 7`, or repair `SEQV`, where the case needs a test of today's behaviour and the curator's answer. The one library's `assert(x: Any, y: Any, failMsg: Any...)` (`Library/FortressLibrary.fsi:251`) has the same shape, so tests in every area meet it: `assert(f, 0.1, "m")` for `f: RR32 = 0.1` fails on both paths (the probe below). By the new text, the worker would record that as R-1628's defect, although P-46 does not say so.
- **What would keep it:** one sentence in `:101` or `:103`, as "Where the only declaration that applies is over `Any`, as at `n SEQV 7`, the numeral's type is not decided (P-46); both paths take the default today, so it is `false`."

### 3. "It does so where" became "must": a sufficient condition is now only a necessary one (`:103`)

- **Old part, `:101`:** "**It does so where** its coercion reaches a declaration whose parameter types are strict subtypes of those of the declaration that fits its default type."
- **New, `:103`:** "The numeral's coercion **must reach** a declaration whose parameter types are strict subtypes of those of the declaration that fits its default type."
- **Source, P-46:** "the numeral **goes to** the most specific declaration that takes it"; F-366: "a numeral at a call **runs** ... only one that its own coercion reaches".
- **Consequence for a worker.** With the title's "can run", the text no longer says that the more specific declaration does run whenever the coercion reaches it. Only the example `k(5)` shows it. A worker who judges a call where walk keeps the default's declaration could take it for allowed. Minor.
- **What would keep it:** the old sentence, "It does so where its coercion reaches ...".

### 4. The definition of the value has no source, and does not say that two values can disagree (`:101`)

- **New:** "The value is another argument or operand of the call."
- **Source, P-46:** "Beside a value of a known type", with no definition. Its last sentence says of the review that "its definition of a pair and its order of the declarations are the review's, not the curator's". `sources-mapping.md` gives no source for the sentence, and `writer-1.log` calls it the writer's own wording.
- **What it adds.** Any argument at any distance counts, and a method call's receiver does not. P-46 says neither. "The value" also reads as if there were one. For `h(n, 7, x)` with `n: ZZ64` and `x: RR64`, the text gives two types and no word that P-46 does not settle which. The curator has signed that the value on the left decides (`BOOT.md:12`), but P-46 does not hold it yet. The admission and the writer both say so, and the new text does not.
- **Consequence for a worker.** A worker on the rule's rung takes "any other argument" for the curator's definition, or picks one of two values without knowing that the choice is made elsewhere. Minor. It ends when P-46 takes his words and this paragraph their clause.

## Destinations outside this folder that do not yet hold their part

These are not failures of `orientation.md`, and the fix round should not change it for them. `admission.md`, "Outside the orientation", gives items 1 to 4 to the skill writer. The old part held none of them.

1. **The core, `SKILL.md:134`:** "A numeral is the one exception: it can run a more specific declaration that its coercion reaches." It leaves out the new rule. Until it changes, the core and the orientation differ on `f(n, 7)`. The words that the admission proposes ("beside a value of a known type it takes that type") have failure 1's gap too.
2. **`interpreter.md:122`**, to which the new `:32` points: it holds the library's half (the name declared two or more times, the filled cache, `COLD_CACHE=1`). It does not hold the new half, that a program's own pair loads from the second run on.
3. **`library.md`, "Designing a change"** (F-599): it lacks the rule that a declaration between two number types on an operator other than `=` moves that operator's numerals off the value's type.
4. **`compiler.md`, "The checker's gaps"** (F-366, P-49): it names neither R-1628 nor P-49's sentence on the first attempt.
5. **`references/sources.md`:** this update's section is owed from `sources-mapping.md`.

## What was checked and held

**The diff.** Four lines of the old part changed (`:32`, `:91`, `:99`, `:101`), and the last became two paragraphs. Every other line is identical byte for byte, so the admission's "Passages checked and kept" stand as they were.

**Passage 1, `:32` (F-269, R-342).** Held.
- The old condition "only with an empty cache" is kept as "any run with a filled cache loads them", and the program's own pair is added, as in R-342's claim and F-269.
- "The Meet Rule or the Return Type Rule" is narrower than F-269's "an invalid pair". The admission's runs support it: duplicates, and a top-level operator more specific than a functional method, are refused on every run.
- "Operators" is kept: F-269 has a pair named by identifiers refused on every run.
- Two limits are not in the sentence, and were not in the old one. Walk reads a program's operators against the library's only where the program declares the name two or more times: `interpreter.md:122` holds it. Some pairs of symbolic functional operators load on every run (R-611): `interpreter.md`, "What walk checks", holds it.
- "The checker refuses such a pair ..." now refers to both rules. It stays true: against the library the checker applies the No Duplicates Rule alone (R-918).

**Passage 2, `:91` (P-173).** The default's three types, the list of places and the examples are kept. P-173's "at a call, a value of a known type beside the numeral fixes its type too" is there. Failure 2 is its one fault.

**Passage 3, `:99` (P-46, F-366).** Held. The old rule and its example are kept. The exception agrees with P-46, and the reason, that `1.0` cannot be a `ZZ32`, with the review's section 4.3. The path difference, walk's choice by the run-time type against the checker's static one, is unchanged.

**Passage 4, `:101` and `:103` (P-46, F-366, F-599).**
- The example `f(n, 7)` is P-46's, word for word.
- "A value typed `Any` or `Number` has no known type here" is P-46's "fixes no type for the numeral beside it". Walk's silent departure there, R-1016, is not in the orientation. `interpreter.md:44` holds it, with the way to compare as the rule does.
- R-1628's line agrees with the row and with F-599, on both paths. "Under the one library" is the scope that `:11` gives to every rule. That the rule gives `true` for `x = 0.1` is P-173's.
- `k(5)`, `f(1.5)` and R-1017's line are kept, word for word.

**The probe.** One program, run under walk and compiled with `FORTRESS_LIBRARY=one`, on `main` at `72a8ea3909`, one thread, private caches folders. Both paths printed the same, and nothing in the tree was changed.

    only(a: ZZ64, b: ZZ32): String = "ZZ64 ZZ32"
    count(x: RR64, k: ZZ32): String = "RR64 ZZ32"
    g(a: ZZ64, b: ZZ32): String = "ZZ64 ZZ32"
    g(a: Any, b: Any): String = "Any Any"
    n: ZZ64 = 7; x: RR64 = 2; f: RR32 = 0.1

| Call | Both paths |
|---|---|
| `only(n, 7)` | runs, `ZZ64 ZZ32` |
| `count(x, 7)` | runs, `RR64 ZZ32` |
| `g(n, 5)` | `ZZ64 ZZ32` |
| `n SEQV 7` | `false` |
| `f = 0.1` | `false` |
| `assert(n, 7, "assert n 7")` | passes |
| `assert(f, 0.1, "assert f 0.1")` | `FAIL: a RR32: 0.1 =/= a RR64: 0.1; assert f 0.1` |

## Count

- 5 admitted findings checked: P-46, the correction, and its grounds P-173, F-366 and F-599; F-269, the ground of R-342's line.
- 4 passages, 5 paragraphs in the new text.
- 5 destinations outside the folder that do not yet hold their part.

4 failures of the new text: 1 and 2 are consequential, 3 and 4 minor. None in passages 1 and 3.
