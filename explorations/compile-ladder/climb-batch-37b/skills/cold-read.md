# Cold read: fortress-repo, climb batch 37b

Skill: `fortress-repo`, read as a worker new to the repository. Base: `e4272f756`. Head: `bae70bede`. Changed part judged: `.claude/skills/fortress-repo/references/interpreter.md`. The commit also changes `references/sources.md`, which the task does not name and which no task loads; it is not judged here.

The change, in `interpreter.md`, section "How walk evaluates a program":

- Line 16: "a local variable declared with the type" becomes "a local or top-level variable declared with the type".
- Line 18: the first departure no longer lists an immutable top-level variable. Its example changes from a top-level `g` to a function `pick()` with a declared arrow return type. R-1019 is dropped from its citations.
- The Numbers list loses its bullet on a numeral type written as a static parameter's bound or a `typecase` arm's type (R-1135).
- The two-bullet list "at these bindings" loses its R-1024 bullet (`var t: ZZ32[2] = [5 6]` immutable). The R-1025 bullet becomes the one-paragraph line 31.

## 1. The lint's output

Command, from `/home/user/fortress`:

    python3 explorations/coordinator/tools/skills-lint.py .claude/skills/fortress-repo/references/interpreter.md

Output: none. Exit status 0. No hits.

## 2. What I would do differently, section by section

One section changed: "How walk evaluates a program". I answer for each changed passage in it.

- Line 16, the receiving arrow type. Under walk, a generic function passed as a value takes its instance from a declared arrow type that receives it: a parameter, a local or a top-level variable, or an assignment. If no arrow type receives it, or the type leaves a static parameter open, the value stays generic, and the checker refuses the program. So in a program for both paths, I give each such value a declared arrow type that fixes every static parameter. I now expect a top-level `g: Vector[\RR64,3\] -> Vector[\RR64,3\] = half` to fix `n` at 3 under walk.
- Line 18, the first departure. Under walk, an object's field of arrow type and a function's declared arrow return type do not fix the instance. So `pick()(w)` runs for a `w` of the wrong length. I would not rely on walk to refuse such a call. The bullet does not tell me what to write instead (flag 3).
- Lines 24-29, the Numbers list. A numeral type written as a static parameter's bound or a `typecase` arm's type is no longer a walk departure. I take walk to refuse it at load, as `revival-changes.md`, "Numbers", says the checker does.
- Line 31, the assignment. `t := [7 8]` fails under walk with 'Type mismatch assigning'. I bind the literal to an immutable name of the array type, and assign the name. I cannot tell from the text which variables `t` stands for (flag 5), or whether a test of it is an `XXX` test (flag 6).

The second question. No changed passage holds repair history. No changed passage holds detail that changes no action. The lead sentence of line 31, "Walk also departs from the rules at an assignment.", only introduces one case; flag 4 proposes to fold it into the case.

## 3. The flags

All flags are in `.claude/skills/fortress-repo/references/interpreter.md`.

**Flag 1. Line 18.**
- Passage: "An object's field of arrow type and a declared arrow return type keep the generic value."
- Kind: a sentence that reads two ways.
- Problem: an object's value parameter, as `f` in `object O(f: Vector[\RR64,3\] -> Vector[\RR64,3\])` built as `O(half)`, is both a field (line 18: keeps the generic value) and a parameter (line 16: takes the instance), so a worker cannot tell which rule holds for it. The wording predates the change, but the change rewrote the sentence and gave an example only for the return type.
- Confidence: low.
- Fix: restate, naming the form. For example: "A field declared in an object's body with an arrow type, as `f: Vector[\RR64,3\] -> Vector[\RR64,3\] = half`, and a declared arrow return type keep the generic value." The writer confirms which form, and says where the value parameter falls.

**Flag 2. Line 18.**
- Passage: "`pick(): Vector[\RR64,3\] -> Vector[\RR64,3\] = half`"
- Kind: a sentence that reads two ways.
- Problem: line 77 of the same part writes an arrow return type in parentheses, `ident(x: Circle -> Circle): (Circle -> Circle)`, and line 18 writes it bare, so a worker who copies one form into a test must find out by a run whether the parentheses are needed.
- Confidence: low.
- Fix: restate with one form in both places, the one that parses: `pick(): (Vector[\RR64,3\] -> Vector[\RR64,3\]) = half`, or drop the parentheses at line 77.

**Flag 3. Line 18.**
- Passage: "So for `pick(): Vector[\RR64,3\] -> Vector[\RR64,3\] = half`, `pick()(w)` runs for a `w: Vector[\RR64,2\]` (ledger R-1176, R-1036)."
- Kind: a gotcha left out.
- Problem: the other two bullets of this list each end with what to write ("Write the static argument", "Declare it at the top level"), and this one ends with none, so a worker who needs the instance fixed at a field or a return type, or who tests this case, has to guess.
- Confidence: low.
- Fix: restate, adding one sentence. For example: "Write the static argument there, as `half[\3\]`." Or, if the bullet is only a test matter: "A test of it asserts the rules' answer, as an `XXX` test." The writer confirms which.

**Flag 4. Line 31.**
- Passage: "Walk also departs from the rules at an assignment."
- Kind: a sentence that reads two ways.
- Problem: "the rules" last means the rules of `revival-changes.md`, "Numbers" (line 24), which say nothing of array literals; and "at an assignment" can read as every assignment, where only one case follows.
- Confidence: medium.
- Fix: delete the lead sentence and restate the case on its own (with flag 5): "Under walk, an array literal assigned to a mutable variable of an array type, as `t := [7 8]` for `var t: ZZ32[2]`, is not built into an array: 'Type mismatch assigning' (ledger R-1025). Bind the literal to an immutable name of the array type, and assign the name."

**Flag 5. Line 31.**
- Passage: "An array literal assigned to a variable, as `t := [7 8]`, is not built into an array"
- Kind: a gotcha left out.
- Problem: the deleted R-1024 bullet held the only declaration of `t`, `var t: ZZ32[2]`; now `t` has no type, so a worker cannot tell whether the failure holds for a variable of any type (as `var t: Any`) or only for one declared with an array type, and so whether its own assignment is safe.
- Confidence: medium.
- Fix: restate, giving `t`'s declaration, as in the sentence proposed for flag 4. The writer confirms the type that the ledger row records.

**Flag 6. Line 31.**
- Passage: the whole paragraph, read against line 24: "A test of one of these cases asserts the rules' answer, as an `XXX` test (`tests-writing.md`), unless the case says otherwise."
- Kind: a gotcha left out.
- Problem: line 24's test rule covers "these cases", the Numbers list, and line 31 stands outside the list after "Walk also departs from the rules", so a worker who writes a test of the array-literal assignment cannot tell whether it is an `XXX` test that asserts the array is built.
- Confidence: low.
- Fix: restate, adding one sentence to line 31. For example: "A test of it asserts that `t` holds the new array, as an `XXX` test." The writer confirms.

## 4. The undefined terms

- "the rules", where it means rules other than the Numbers ones: `references/interpreter.md:31`. Line 24 defines it only as the rules of `revival-changes.md`, "Numbers".

## 5. The gotchas

- A worker cannot tell which variables the array-literal assignment failure covers, now that `t` has no declaration, and may write `t := [7 8]` where it fails: `references/interpreter.md:31` (flag 5).
- A worker that writes a test of the array-literal assignment cannot tell whether it is an `XXX` test: `references/interpreter.md:31` (flag 6).
- A worker that meets the field or return-type departure gets no instruction on what to write instead: `references/interpreter.md:18` (flag 3).

## 6. The count

Flags: 6. High confidence: 0. Medium confidence: 2 (flags 4 and 5). Low confidence: 4 (flags 1, 2, 3 and 6). Lint hits: 0.
