# Cold read: fortress-repo, base 65b0cace4

Parts read: `references/compiler.md`, `references/interpreter.md`, `references/revival-changes.md`. I read `SKILL.md` whole first, and each part whole.

## 1. The lint

Command: `python3 explorations/coordinator/tools/skills-lint.py .claude/skills/fortress-repo/references/compiler.md .claude/skills/fortress-repo/references/interpreter.md .claude/skills/fortress-repo/references/revival-changes.md`

Output: none. Exit code 0. No hits.

## 2. What I would do differently, section by section

### compiler.md, "What the compiled path cannot compile yet"

- The deleted paragraph on `println` (R-1098): I would now write a `println` of a number or a boolean in a one-library run test. No other part still names that limit.
- Line 88: I would write an abbreviated array type, as `RR64[3]`, as the static argument of an extended generic trait, and compile against the one library. Under the prelude I would expect a checker crash. Limit: I cannot tell if "there" means only that static argument or any place (flag C1).

### compiler.md, "Traps of the compiled path"

- Line 154: I would know that the compiled path gives `Infinity` for a radix-point numeral that rounds to an infinity at a place that fixes no type, and that the rules refuse it. I would not know what a compiled test asserts for it. Its neighbours say "Assert no value for it in a test", and this line no longer does (flag C3).

### compiler.md, "The checker's time"

- Step 5: I would key a memo on every input that its answer reads, before I audit it. Limit: I might key it on the method's arguments only (flag C4).

### interpreter.md, "How walk evaluates a program"

- Line 40: I would write a walk test of R-980 as an `XXX` test that asserts a refusal, by the default of line 36. Limit: I would look in `revival-changes.md`, "Numbers", for that refusal and not find it (flag I1).

### revival-changes.md, opening

- Line 9: I would expect a "Silent defect" to give an error on one path and none on the other, so I would test it on both paths.

### revival-changes.md, "Dispatch and overloading"

- Line 15: nothing. The deleted clause only compared with the Working Draft.

### revival-changes.md, "Static parameters, `where` clauses and sizes"

- Line 62: I would omit the static arguments of `mk()` in `takesBox64(mk())`, in a program for both paths too, since line 3 says that a rule that names no path holds on both. Limit: I cannot tell if walk narrows by an expected type. `SKILL.md`, "Static parameters", and `interpreter.md`, "How walk evaluates a program", describe walk without it (flag R1).
- Line 76: nothing. It adds a row to a citation.

### revival-changes.md, "Numbers"

- Line 88: I would know that the narrowest-default rule applies only where the call has no expected type. Limit: I cannot tell what the type parameter takes where there is one, or whether `Any` counts as one (flag R4).

## 3. The flags

### compiler.md

**C1. Line 88.**
- Passage: "Under the compiler's prelude, which declares no array type, an abbreviated array type there crashes the checker (ledger R-1087); against the one library it compiles."
- Kind: a sentence that reads two ways.
- Problem: the deleted example `object O extends Holder[\RR64[3]\]` anchored "there". Now "there" points back two sentences, past the definition of an abbreviated type. So a worker can read it as "any abbreviated array type" and expect one to crash or compile anywhere.
- Confidence: medium.
- Fix: restate. "An abbreviated array type as that static argument, as in `object O extends Holder[\RR64[3]\]`, compiles against the one library."

**C2. Line 88.**
- Passage: "Under the compiler's prelude, which declares no array type, an abbreviated array type there crashes the checker (ledger R-1087);"
- Kind: detail that changes no action (second question).
- Problem: line 90 says that the prelude has no array types, line 92 that a compiled test uses none of them until the switch-over, and line 171 that R-1087 crashes the checker. So this clause tells a worker nothing new.
- Confidence: low.
- Fix: delete the clause. Keep only the one-library half, as C1 restates it.

**C3. Line 154.**
- Passage: "The rules refuse it, as at a place that fixes a type."
- Kind: a gotcha that the passage leaves out.
- Problem: the change deleted "Assert no value for it in a test". Its neighbours at lines 155 to 157 still give a test instruction, and this list has no default like `interpreter.md` line 36. So a worker who writes a compiled test of this case can assert `Infinity`, the current result, and pin the defect.
- Confidence: medium.
- Fix: restate. Add: "A test of it asserts the refusal, as an `XXX` test (`tests-writing.md`)."

**C4. Line 286, step 5.**
- Passage: "give the memo a key that holds every input that the answer reads."
- Kind: a sentence that reads two ways.
- Problem: a worker can read "input" as the memoised method's arguments only. Then it leaves out the checker state that the computation reads, and the key is wrong.
- Confidence: low.
- Fix: restate. "give the memo a key that holds every input that the answer reads: its arguments, and each field or environment of the checker that the computation reads."

### interpreter.md

**I1. Line 40.**
- Passage: "The rules refuse it, as at a place that fixes a type."
- Kind: a claim that a worker could not check.
- Problem: line 36 tells the worker to assert the rules' answer. But `revival-changes.md`, "Numbers", states the refusal of a numeral that rounds to an infinity only at a place that fixes a type (line 86). Line 88, on a place that fixes no type, says nothing of it. So the worker cannot find the rule that this line and `compiler.md` line 154 cite.
- Confidence: medium.
- Fix: restate in `revival-changes.md`, line 88, after "`RR64` with a radix point.": "At its default too, the checker refuses statically, and walk when the place runs, a numeral with a radix point that rounds to an infinity at `RR64`." Then this line and `compiler.md` line 154 can stay as they are.

### revival-changes.md

**R1. Line 62.**
- Passage: "**A type parameter that a call does not fix takes its bound, narrowed by the call's expected type (P-48).** If a call fails as written, a call written as its argument takes as its expected type each declaration's parameter type at that position (P-51)."
- Kind: a gotcha that the passage leaves out; also a claim that a worker could not check.
- Problem: the change deleted "Only the checker gives ..." and "So in a program for both paths, write that call's static arguments (R-705)". Line 3 says that a rule that names no path holds on both paths. So a worker now omits the static arguments of `mk()` in a program for both paths. But `interpreter.md` line 14 says that walk infers static arguments from the arguments' run-time types, and `SKILL.md`, "Static parameters", says only "takes its bound". A worker cannot tell whether walk now narrows by an expected type.
- Confidence: medium.
- Fix: restate. Say which paths narrow. If walk does not: "Walk does not: in a program for both paths, write that call's static arguments (R-705)." If walk does, also add the narrowing to `SKILL.md`, "Static parameters", whose "takes its bound" then becomes incomplete.

**R2. Line 62.**
- Passage: "If a call fails as written, a call written as its argument takes as its expected type each declaration's parameter type at that position (P-51)."
- Kind: a sentence that reads two ways.
- Problem: "fails" can mean fails to check or fails to dispatch at run time, which is how walk finds a type error (`SKILL.md`, "The phases"). "Each declaration" can mean each declaration of the inner call's name or of the enclosing call's name.
- Confidence: medium.
- Fix: restate. "If no declaration of the enclosing call's function applies as the call is written, each call written as its argument takes as its expected type the parameter type at that position of each of those declarations (P-51)."

**R3. Line 62.**
- Passage: "So `takesBox64(mk())` instantiates `mk[\T\](): BoxT[\T\]` at `ZZ64`."
- Kind: a term not defined where it is used.
- Problem: the example does not declare `takesBox64`, so a worker has to guess its parameter type from its name to follow the example.
- Confidence: low.
- Fix: restate. "So for `takesBox64(b: BoxT[\ZZ64\])`, `takesBox64(mk())` instantiates `mk[\T\](): BoxT[\T\]` at `ZZ64`."

**R4. Line 88.**
- Passage: "A type parameter that numerals alone fix, with no expected type, takes the narrowest default that holds them all."
- Kind: a sentence that reads two ways.
- Problem: the sentence says nothing of the case with an expected type. The same paragraph lists `Any`, `Object` and `Number` as places where a numeral takes its default. So for `p: Any = f(1, 2)`, with `f[\T\](a: T, b: T): T`, a worker cannot tell whether `T` is `Any` or `ZZ32`.
- Confidence: low.
- Fix: restate, if this is the rule: "A type parameter that numerals alone fix takes the call's expected type where the call has one, as `ZZ64` in `y: ZZ64 = f(1, 2)`, and else the narrowest default that holds them all." Say whether `Any` counts as an expected type here.

## 4. Undefined terms

- `takesBox64`: `revival-changes.md` line 62 (R3).
- "expected type": `revival-changes.md` line 62, its first use in this part, also at line 88. A worker who knows Scala likely reads it right, so I give no flag for it alone. Low.

## 5. Gotchas

- A compiled test of R-980 can assert `Infinity` and pin the defect: `compiler.md` line 154 (C3).
- A worker looks for the refusal of a numeral that rounds to an infinity at its default and finds no rule: `interpreter.md` line 40 and `compiler.md` line 154, against `revival-changes.md` line 88 (I1).
- A program for both paths can omit the static arguments of a call written as an argument, though walk may not narrow by an expected type: `revival-changes.md` line 62 (R1).
- A checker memo can be keyed on its arguments only: `compiler.md` line 286 (C4).

## 6. Count

Flags: 9. High 0, medium 5 (C1, C3, I1, R1, R2), low 4 (C2, C4, R3, R4). Lint hits: 0.
