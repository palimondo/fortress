# Cold read: fortress-repo, climb batch 39, run 1

Skill: `fortress-repo`, read as a worker new to the repository.
Base: `9dfd24603`. Head: `f37ab64fa8`.
Parts: `references/compiler.md`, `references/interpreter.md`.

## 1. The lint's output

Command, from `/home/user/fortress`:

    python3 explorations/coordinator/tools/skills-lint.py --since 9dfd24603 .claude/skills/fortress-repo/references/compiler.md .claude/skills/fortress-repo/references/interpreter.md

Output: none. Exit status 0. The lint found no hit.

## 2. What I would do differently, section by section

`compiler.md`, "Traps of the compiled path", the tuple bullet (lines 144-146).
I would no longer give two names to an object's method that is overloaded at a pair and at another type. I would still avoid the two forms that remain. The limit: each tuple parameter is still one JVM parameter for each element (F-378). The section has no repair history.

`compiler.md`, "The checker's gaps", "Overloads:" (line 178).
I would take the `tint` pair as valid, and the checker's refusal as a defect. I would still write no such pair in a compiled program, because the checker still refuses it. I cannot state why `Box[\Bottom\]` leaves the domains: "no instance is `Bottom`" reads two ways (flag C2). I cannot state what a test of the pair asserts (flag C4). The section has no repair history.

`interpreter.md`, "How walk evaluates a program", line 22.
I would expect walk to compare declared domains only among overloads that apply without coercion. Among overloads that apply only with coercion, I would expect it to compare instances. I would expect walk to stop with 'Ambiguous coercion' where a generic declaration's instance matches a more specific declaration, and the rules to run the more specific one. I cannot state these limits: what "matches" means, whether the case needs a numeral, whether the compiled path stops too, and what a test asserts (flags I2, I5, I6). The section has no repair history.

`interpreter.md`, "What walk checks", the R-713 paragraph (line 97).
I would take the pair as valid, and walk's refusal as a defect. I would guess that a test asserts that the pair loads, as an `XXX` test under walk, but the paragraph does not say so (flag I7). The section has no repair history.

## 3. The flags

### `references/compiler.md`

**C1.** Line 144.
- Passage: "So in a `VerifyError`, the method's descriptor lists each element of a tuple parameter as a parameter of its own. These two tuple forms fail:"
- Kind: a sentence that reads two ways. The change made it so.
- Problem: the removed form was the one that failed the JVM's verification. Now neither listed form fails with a `VerifyError`, so a worker can read the lead as saying that the two forms give a `VerifyError`.
- Confidence: low.
- Fix: restate the lead as "These two tuple forms fail, each with another Java exception:". Keep the `VerifyError` sentence.

**C2.** Line 178.
- Passage: "The pair is valid, since no instance is `Bottom` (P-48), so the checker's refusal is a defect (ledger R-786)."
- Kind: a sentence that reads two ways. It also breaks the register: it chains two reasons in one sentence.
- Problem: "no instance is `Bottom`" can mean that no value has the type `Bottom`, or that no static argument is `Bottom`. `interpreter.md` lines 16-20 say that walk gives `Bottom` to a type parameter in some cases. So a worker cannot tell why `Box[\Bottom\]` is not in both domains.
- Confidence: medium.
- Fix: restate as two sentences, if the second reading is meant: "The pair is valid: no static argument is `Bottom` (P-48), so `Box[\Bottom\]` is in neither domain. The checker's refusal is a defect (ledger R-786)."

**C3.** Line 178.
- Passage: "since no instance is `Bottom` (P-48)".
- Kind: a claim that a worker could not check.
- Problem: this skill gives P-48 only as "a type parameter that a call does not fix takes its bound" (`compiler.md:186`, `revival-changes.md:62`). From that, a worker cannot see how P-48 rules out `Bottom`. It must print P-48 to check the claim.
- Confidence: medium.
- Fix: state the rule in the sentence, as C2's restatement does. Then P-48 only names the source.

**C4.** Line 178.
- Passage: "so the checker's refusal is a defect (ledger R-786)."
- Kind: a gotcha that the passage leaves out.
- Problem: the change deleted "Assert neither path's answer in a test" and put nothing in its place. A worker who writes a compiled or `typecheck` test of the `tint` pair does not know that the test fails until the fix. It may also assert the checker's refusal.
- Confidence: low.
- Fix: add "A test of the pair asserts that it is valid. On the compiled path, it is an `XXX` test (`tests-writing.md`)."

### `references/interpreter.md`

**I1.** Line 22.
- Passage: "Otherwise, and among overloads that apply only with coercion, it compares the instances that the call makes."
- Kind: a sentence that reads two ways. It also breaks the register: "the call makes" gives the call the agency.
- Problem: "Otherwise, and among ..." joins two conditions in one clause. A worker can read "Otherwise" as the coercion case alone, and miss the case where neither declared domain lies inside the other.
- Confidence: low.
- Fix: restate the first two sentences as a list: "Walk chooses among overloads in two ways: - Among overloads that apply without coercion, where one declared domain lies strictly inside the other, it compares the declared domains. - Among the other overloads that apply without coercion, and among overloads that apply only with coercion, it compares each declaration's instance at the call."

**I2.** Line 22.
- Passage: "With coercion, a generic declaration ties with a narrower one that its instance at the call matches: 'Ambiguous coercion'."
- Kind: a sentence that reads two ways.
- Problem: the sentence does not say what matches what: the generic declaration's instance and the other declaration's parameter types, or the instance and the call's arguments. It does not say that walk stops with the message. So a worker cannot build the case, or tell it from the 'Ambiguous coercion' that `revival-changes.md`, "Numbers", gives both paths where no declaration is more specific.
- Confidence: high.
- Fix: restate "Among overloads that apply only with coercion, walk stops with 'Ambiguous coercion' where a generic declaration's instance at the call has the same parameter types as a more specific declaration." Add one example call.

**I3.** Line 22.
- Passage: "a narrower one".
- Kind: a sentence that breaks the register: one word for one thing.
- Problem: `SKILL.md:130` and `revival-changes.md:96-98` say "more specific" for a declaration whose domain lies inside another's. "Narrower" makes a worker ask whether it means a narrower number type, as in "a wider type declares a `coerce` from each narrower one" (`SKILL.md:134`).
- Confidence: medium.
- Fix: write "a more specific declaration", as I2's restatement does.

**I4.** Line 22.
- Passage: "The rules run the narrower one (P-46)."
- Kind: a sentence that breaks the register: a thing as the subject of a verb of agency.
- Problem: rules do not run a declaration; a call does.
- Confidence: medium.
- Fix: restate "By the rules, the call runs the more specific declaration (P-46)."

**I5.** Line 22.
- Passage: "The rules run the narrower one (P-46)."
- Kind: a sentence that reads two ways.
- Problem: `revival-changes.md`, "Numbers", gives P-46 as the rule that a numeral can run a more specific declaration. The sentence names no numeral. So a worker cannot tell whether the tie and the rules' answer hold for any argument that coerces, or only for a numeral.
- Confidence: medium.
- Fix: say which argument the case needs, as "where an argument is a numeral" or "where an argument is a value that coerces". Cite the rule of `revival-changes.md` that gives the answer.

**I6.** Line 22.
- Passage: the whole of "With coercion, a generic declaration ties ... (P-46)."
- Kind: a gotcha that the passage leaves out.
- Problem: the passage gives walk's answer and the rules' answer, but not that walk departs from the rules here. It gives no ledger row, no form of a test, no form that a program writes in its place, and not whether the compiled path stops too. A worker who meets 'Ambiguous coercion' under walk searches the ledger, or records a second row for a known defect. It may assert the tie as the rules' answer.
- Confidence: medium.
- Fix: move the case into the list of walk's departures from "Numbers" (line 36), which says that a test asserts the rules' answer as an `XXX` test. Give its ledger row, the paths that show it, and the form that a program writes in its place.

**I7.** Line 97.
- Passage: "The pair is valid, so walk's refusal is a defect (P-45, ledger R-713)."
- Kind: a gotcha that the passage leaves out.
- Problem: the paragraph stands after the list "Walk departs from the rules in these cases" (lines 81-95), not in it. A worker who scans that list for walk's departures misses this one. The change deleted "Assert neither path's answer in a test", and the paragraph does not say what a test asserts.
- Confidence: low.
- Fix: make it a bullet of the list at line 81: "It refuses `f[\T extends { K, R[\T\] }\](x: T)` beside `f(x: Z)`, where ...: 'fails the Meet Rule'. The checker accepts the pair (ledger R-713)." Add "A test of the pair asserts that it loads. Under walk, it is an `XXX` test (`tests-writing.md`)."

## 4. The undefined terms

- "no instance is `Bottom`": `compiler.md:178`.
- "narrower" (of a declaration): `interpreter.md:22`.
- "ties" (what walk does at a tie): `interpreter.md:22`.
- "matches" (an instance and a declaration): `interpreter.md:22`.

## 5. The gotchas

- `interpreter.md:22`: a worker who meets 'Ambiguous coercion' under walk finds no ledger row, test form or workaround. It may record a second row, or assert walk's tie.
- `interpreter.md:22`: a worker may take walk's tie for the stop that both paths make where no declaration is more specific (`revival-changes.md`, "Numbers").
- `interpreter.md:97`: a worker who scans walk's list of departures misses R-713. It does not know what a test of the pair asserts.
- `compiler.md:178`: a worker who writes a test of the `tint` pair does not know that it is an `XXX` test on the compiled path.
- `compiler.md:144`: a worker may expect a `VerifyError` from the two forms that remain.

## 6. The count

Flags: 11. High: 1 (I2). Medium: 6 (C2, C3, I3, I4, I5, I6). Low: 4 (C1, C4, I1, I7). Lint hits: 0.
