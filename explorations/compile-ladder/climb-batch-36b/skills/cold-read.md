# Cold read: fortress-repo, base 6c7e64563

Read as a worker new to the repository. Parts judged: `references/compiler.md`, `references/library.md` and `references/revival-changes.md`, with `SKILL.md` read whole. Head: d83f01607.

## 1. The lint

Command, from `/home/user/fortress`:

    python3 explorations/coordinator/tools/skills-lint.py .claude/skills/fortress-repo/references/compiler.md .claude/skills/fortress-repo/references/library.md .claude/skills/fortress-repo/references/revival-changes.md

Output: none. Exit status 0. No hits.

## 2. What I would do differently, section by section

compiler.md, "What the compiled path cannot compile yet" (lines 47-51). In a one-library run test, I would avoid only `println` of a number or a boolean, or make that test an `XXX` test that names R-1098. I would now write `u.asString` in a generic body, and let an exception go uncaught. Limits: compiled runs against the one library only.

compiler.md, "Traps of the compiled path", the numerals bullet (line 142). Against the compiler's prelude, I would pass a `ZZ32` value at an `RR64` place as `i.asRR64()`, with parentheses. I would call no `isInfinite`. Limits: until the switch-over. It says nothing of a `ZZ64` or `NN64` value.

compiler.md, "Traps of the compiled path", the removed R-1103 bullet. I would no longer test a raised exception only by the type of its `catch` clause. I could compare it by `SEQV`.

library.md, "The curator's decisions on the library" (line 23). I would convert a `ZZ64` into `RR64` with the getter `x.asRR64`, not with `asFloat(x)`. Limits: the interpreter's library, so walk and the one library.

revival-changes.md, "Static parameters, `where` clauses and sizes" (line 68). Nothing. The change drops "still".

revival-changes.md, "Numbers" (lines 89-116):

- Line 89: I would not add `QQ` to the compiler's prelude, because the limit ends at the switch-over.
- Lines 91 and 93: nothing. The changes drop "still" and `asFloat`.
- Line 97: a numeral at a receiver takes its default, so `(2.5).asRR64` runs `RR64`'s getter.
- Line 99: in a numeral coercion's body, I would expect a static argument to be a `ZZ` only where nothing fixes a type.
- Line 107: I would read the R-1016 departure as one about the comparison `a = 0`, not a binding.
- Line 112: I would convert any number type into `RR64` by `x.asRR64`, and compare across types as `x.asRR64 = y`. Against the prelude, I would write `x.asRR64()`, on a `ZZ32` or an `NN32` only.
- Line 116: I would divide two `ZZ64` values as floats by `s.asRR64 / n.asRR64`.

The second question: the changed text holds no repair history. The changes remove two history words ("still", lines 68 and 91). One qualifier repeats a fact (flag 8).

## 3. The flags

### compiler.md

**Flag 1. compiler.md:47-51.**
- Passage: "Against the one library, a compiled program fails where walk runs these constructs: - `println` of a number or a boolean: 'NoSuchMethodError' (ledger R-1098). Write none of these in a one-library run test. A test of one is an `XXX` test that names its row"
- Kind: breaks the part's register; reads two ways.
- Problem: a list of one item keeps the plural "these constructs" and "none of these", and "A test of one" can read as a test of the numeral one.
- Confidence: low.
- Fix: restate: "Against the one library, a compiled `println` of a number or a boolean fails with 'NoSuchMethodError', where walk runs it (ledger R-1098). Write none in a one-library run test. A test of it is an `XXX` test that names the row (`tests-writing.md`)."

**Flag 2. compiler.md:142.**
- Passage: "The prelude has no `isInfinite`."
- Kind: gotcha left out.
- Problem: `revival-changes.md:95` tells a worker to test an infinity with `x.isInfinite`; this sentence says the prelude cannot, but not what to write instead, so the worker must search.
- Confidence: low.
- Fix: restate with the action that holds, as "The prelude has no `isInfinite`: until the switch-over, [write … / assert no infinite value in a compiled test]." The writer fills in the action.

### library.md

**Flag 3. library.md:23.**
- Passage: "`ZZ64` converts into `RR64` only explicitly, by its getter `x.asRR64`."
- Kind: term not defined where it is used.
- Problem: the changed text turns on the difference between a getter, read without parentheses (`x.asRR64`), and the prelude's method, called with them (`x.asRR64()`, revival-changes.md:112); the skill shows that call form only in passing (revival-changes.md:43), so a Java worker can write `x.asRR64()` against the interpreter's library.
- Confidence: low.
- Fix: define the term once, in revival-changes.md, which every task on the tree reads whole, at line 112: "A getter is read without parentheses, as `x.asRR64`; a method is called with them, as `x.m()`."

### revival-changes.md

**Flag 4. revival-changes.md:99.**
- Passage: "A static argument is a `ZZ` only where nothing fixes a type (P-174, P-173, P-40)."
- Kind: reads two ways.
- Problem: alone, it reads as a rule for every static argument used as a value, which line 97 makes a `ZZ32`; only the paragraph's earlier "The static arguments of either form" limits it to a numeral coercion's.
- Confidence: low.
- Fix: restate: "In the body, such a static argument is a `ZZ` only where nothing fixes a type (P-174, P-173, P-40)."

**Flag 5. revival-changes.md:112.**
- Passage: "Until the switch-over, the compiler's prelude has no such getter: it declares the method `asRR64()` on `ZZ32` and `NN32` only, so there write `i.asRR64()`."
- Kind: breaks the part's register.
- Problem: the instruction repeats compiler.md:142 ("Write `i.asRR64()` for a `ZZ32` value `i`"), its `i` is named nowhere in this paragraph (the sentence before uses `x`), and one sentence carries a fact, a contrast and an instruction.
- Confidence: medium.
- Fix: restate, and keep the instruction in compiler.md:142 only: "Until the switch-over, the compiler's prelude has no such getter. It declares the method `asRR64()`, called with parentheses, on `ZZ32` and `NN32` only."

**Flag 6. revival-changes.md:112.**
- Passage: "Each of the eight number types converts into `RR64` by its own getter, `x.asRR64`. Until the switch-over, the compiler's prelude has no such getter: it declares the method `asRR64()` …"
- Kind: gotcha left out.
- Problem: a worker who writes one test to run on both paths (SKILL.md, "How a program runs", asks for this after an edit of a shared phase) gets two spellings, and cannot tell whether walk takes `x.asRR64()` or the prelude takes `x.asRR64`, so it must try both.
- Confidence: medium.
- Fix: add one sentence that says which spelling both paths run, or that none does and what a program for both paths writes instead, as "A program for both paths [writes … / converts no value into `RR64` until the switch-over]." The writer fills in the fact that holds.

**Flag 7. revival-changes.md:112 and 116.**
- Passage: "it declares the method `asRR64()` on `ZZ32` and `NN32` only" (112), and "Until the switch-over, the compiler's prelude declares `/` only at `RR64`" (116).
- Kind: gotcha left out.
- Problem: against the prelude, a `ZZ64` or `NN64` value has no conversion into `RR64`, so a compiled test that divides `ZZ64` values as floats has no route; the worker must infer this from "only" and finds no workaround.
- Confidence: low.
- Fix: restate line 116's last sentence: "Until the switch-over, the compiler's prelude declares `/` only at `RR64` and converts no `ZZ64` into `RR64`, so a compiled `7 / 2` is a static error."

**Flag 8. revival-changes.md:116.**
- Passage: "convert each `ZZ64` operand with the one library's getter `asRR64`"
- Kind: detail that changes no action (the second question).
- Problem: line 112 already gives every number type the getter and the prelude none, and "the one library's" can make a walk worker ask whether walk, which runs the interpreter's library, has it.
- Confidence: low.
- Fix: delete "the one library's", leaving "convert each `ZZ64` operand with the getter `asRR64`, as `s.asRR64 / n.asRR64`."

## 4. Undefined terms

- getter, its call form without parentheses against a method's `x.m()`: library.md:23. The changed text at revival-changes.md:112 depends on it.
- `i`: revival-changes.md:112. The paragraph names no `i`.

## 5. Gotchas

- revival-changes.md:112: a worker who writes one test for both paths cannot tell which spelling of the conversion into `RR64` both paths run.
- revival-changes.md:112 and 116: against the prelude, a `ZZ64` or `NN64` value has no conversion into `RR64`; the part does not say so, or what to write instead.
- compiler.md:142: against the prelude, there is no `isInfinite`, and the part gives no other way to test an infinity.

## 6. Count

Flags: 8. High: 0. Medium: 2. Low: 6. Lint hits: 0.
