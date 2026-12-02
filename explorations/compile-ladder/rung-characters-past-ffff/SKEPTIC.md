# Skeptic of rung U (climb batch 37b), rung-characters-past-ffff

Head judged: e181a7de21. One launch of the skeptic worked this rung. REPORT.md and record.md were already on the branch (commit e181a7de21), so the journal step wrote nothing. No fix and no trim: the verdict is approved.

## What I checked

- **The stages.** The count stage (nohup at 06:01:52, call aUNCrL) and the distance stage (nohup at 05:51:48, call QhfHtF) both started after the last code commit, a0c67c8125 (05:51:35). Read from the worker's files: `diff tmp/rung-characters-past-ffff/checker-count-postedit.txt explorations/compile-ladder/climb-batch-37/gate/checker-count.txt` prints nothing; `explorations/coordinator/tools/distance/compare.sh explorations/compile-ladder/climb-batch-37/gate/distance.txt tmp/rung-characters-past-ffff/distance-postedit.txt` prints `DISTANCE SAME   0`; `dist-post/errors.tsv` holds its header line only. The diff changes no Scala of the checker, so I ran no count stage of my own. The tables in REPORT.md are those of the worker's head.
- **The suites.** `tmp/rung-characters-past-ffff/testSystem.txt:1121` `BUILD SUCCESSFUL`, `:1123` `EXIT=0`; `testQuick.txt:5645` `BUILD SUCCESSFUL`, `:5647` `EXIT=0`; both started after a0c67c8125.
- **Test first**, from the worker's transcript (UTC, call ids):
  - R-925: `Expected failure:` echoed, then harness-one.sh at 05:32:16 (oZQVv1). It failed as stated: `Syntax Error: a hexadecimal character literal has fewer than four hexadecimal digits.`, `Tests run: 1,  Failures: 1`. The Literal.rats edit came at 05:33:09 (qLQ7Lb).
  - R-924 walk: on the old code at 05:35:37 (NhBY4Q), `Syntax Error`, `Tests run: 1,  Failures: 1`, before its edit at 05:36:18 (mSJBJd).
  - R-924 compiled: written after the fix and run on the old code at 05:39:15 (1KxGuh), which tests-writing.md, "The order", allows: "If your tree already holds the fix, run the test through the harness on the old code". It failed: `File CharLiteralSupplementaryCompiled.fss has 1 error.`, `Tests run: 2,  Failures: 2`. The expected line also named the error at 'BETA', which did not show. REPORT.md gives the cause: the parser stops at the first error.
  - R-872, R-915, R-927 and R-887, walk and compiled: each ran on the old code before its helper edit. 872 at 05:40:41 and 05:41:05, edited at 05:41:20; 915 at 05:41:53 and 05:42:06, edited at 05:45:05; 927 and 887 at 05:42:22 and 05:42:57, edited at 05:46:55 and 05:47:09. Each failed in the way its line stated.
  - The passing runs were on build5 (BUILD SUCCESSFUL at 05:50:14), after the last edit: harness-one.sh `OK (5 tests)`, junit.sh `OK (8 tests)` (f3wYvQ).
- **The diff, against fork U1 and the section.**
  - Literal.rats: the hexadecimal choice now comes after the last name. A surrogate pair is read by the new `SupplementaryCharacter` in its own redundant and single-character choices, and the error production takes a pair.
  - ExprFactory.makeCharLiteralExpr reads by code point.
  - The four helpers and FChar.getString use `new String(Character.toChars(x))` under `Character.isValidCodePoint(x)`, and today's form otherwise.
  - `choose` answers 0 where `k < 0`, or where `n >= 0` and `k > n`, as fork U1 reads; a negative `n` stays review-queue item 333's.
  - Each change does what the report says, and only that. The worker added a separate supplementary choice in place of rewriting the BMP choice's check. That is the same behaviour as the section's way, and the report records it as decision 2.
- **Names against hexadecimal codes.** I extracted the 246 names of CharLiteralContent (Literal.rats:199-445). None is all hexadecimal digits of one case. Exactly the eleven of R-925 begin with two such digits. So moving the hexadecimal choice after the names cannot change how a code reads. None of the names begins with `U+` either.
- **Sibling sites.**
  - Walk's Evaluator.forCharLiteralExpr (`FChar.make(x.getCharVal())`) and CodeGen.forCharLiteralExpr (`visitLdcInsn(x.getCharVal())`) both carry the int.
  - FortressAstToConcrete writes the literal's text.
  - The remaining `(char)` casts in nativeHelpers/ and glue/ either are guarded by `x <= 0xFFFF` or serve R-912, R-913, R-914 and R-931, which stay open for their triage classes.
  - `ledger.py find --open --cites` on each edited file lists 200 376 924 925 1120 183 (Literal.rats), 693 (ExprFactory.java), 857 872 912 (simpleChar.java), 927 931 (fileOps.java), 887 (simpleArbitraryPrecisionArith.java) and 872 915 (FChar.java). These are the report's list.
- **The report's citations.** I opened each: `basic-integers.tex:641-643` ("If n<0 or n>m, the result is 0."), `lexical-structure.tex:816-818`, `simpleChar.java:23`, `FCharacter.java:21-24`, `simpleIntArith.java:218` (`if (k < 0 || k > n) return 0;`), `FortressLibrary.fss:1256-1257` and `:2078`, `FortressBuiltin.fss:405-407`, and `glue/prim/Char.java:173`. Each says what the report claims. The eight historical files exist at a874948ac.
- **The worker's probes.** `tmp/.../helpers/`: the old and new digests are equal over -70000..65535 and over 1114112..1200000, and differ over 65536..1114111. `tmp/.../sweep/`: `diff old.tsv new.tsv` names only CharLiteralSupplementaryCompiled.fss, CharLiteralShortName.fss and CharLiteralSupplementary.fss.
- **FACTS.** The sentences that record.md quotes are, word for word, in F-329, F-323 (FACTS.md:157), F-314 (:152) and F-316. No other entry names the helpers or the rows.
- **Specification.** The entry `changes.tex:5156-5158` now says what the parser and asExprString do. The other sentences of the entry are whole. `grep -rn '~925\|~924\|~872\|~915\|~927\|~887' Specification --include=*.tex` prints nothing on the head.
- **Competing declarations.** `SupplementaryCharacter` is declared only in Literal.rats. Each new test name names one file, its `.fss` (and its `.test`).
- **The failure mode.** One loud failure becomes a value: the syntax error at a character past U+FFFF now reads as that character, which "Character Literals" gives. R-887 changes a value, 1, into the specification's 0. A bad redundant pair still gets the redundant literal's message (below).
- **No model line changed.** `git diff --name-only` names no file under run-c4/ or apl/mg/.

## My programs (the differential)

All of them are in `tmp/rung-characters-past-ffff/skeptic/`. The diff writes no mutable state, so each ran at one thread setting.

- **SkCharWalkOld.fss, walk, old against new.** Old: `timeout -k 5 120 /home/user/fortress-base37b/explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base37b /home/user/fortress-characters-past-ffff/tmp/old-caches SkCharWalkOld.fss`. New: the rung's `bin/fortress`. `diff old-walk.txt newB-walk.txt`:

      < asString e: 62976
      > asString e: 55357 56832
      < s||e: 120 62976
      > s||e: 120 55357 56832
      < ch:1 1 1 1 1 1 1 137846528820 1
      > ch:0 0 0 1 1 1 1 137846528820 0

  The two outputs agree on the BMP lines: `asString a: 1024`, `ffff: 65535`, `d800: 55296` and `s||a: 120 1024`, and on `lit3:97 65 233 233 51966 56848 913 10 172 8713 8746` ('a', 'A', 'é 00e9', '00E9', 'CAFE', 'DE10', 'ALPHA', '\n', 'NOT', 'NOTIN', 'UNION'). The `ch` columns are 3 CHOOSE 5, 5 CHOOSE -1, -3 CHOOSE -1, -3 CHOOSE 2, 5 CHOOSE 5, 5 CHOOSE 0, 0 CHOOSE 0, 40 CHOOSE 20 and 5 CHOOSE 6. -3 CHOOSE 2 stays 1, which is item 333's.
- **SkCharWalk.fss, the new code only.** Most of its literals do not parse on the old code. It prints:

      lit1:128512 128512 128512 128512 1114111
      lit2:8745 8706 8731 8867 162 176 8914 914 916 946
      lit4:66560 66560

  These are '😀', '😀 1F600', 'U+1F600', '1f600', '10FFFF'; the ten names of R-925; and '𐐀' and '𐐀 10400'. `max: 56319 57343` is U+10FFFF as its pair, and `print(e)` writes 😀.
- **SkNames.fss, walk, old against new.** This is the reserved point "a character literal of the library or a test that the parser reads otherwise than before". It prints the code point of 251 literals: every name of CharLiteralContent but the eleven, the codes '0041', '00e9', '1D11E', '1d11e', '10FFFF', 'U+0041', 'U+1D11E' and '4E2D', redundant forms, escapes, 'x' and `'''`. It also writes U+00E9, U+0400, U+4E2D and U+FFFD through a Writer and reads the line back. This is the reserved point "a value of a native helper that changed for a character below U+10000". `diff old-names.txt new-names.txt` printed nothing (`SAME`, 252 lines), with the last line `wr éЀ中� 4` on both.
- **SkCharComp.fss, compiled under the prelude, old against new.** Old: `old-fortress.sh ... compile SkCharComp.fss && old-fortress.sh ... run SkCharComp`. `diff old-comp.txt new-comp.txt`:

      < asString e len:1
      < s||e len:2
      > asString e len:2
      > s||e len:3

  The two runs agree at U+0400, U+FFFF, U+D800 and on the BMP literals. SkCharCompNew.fss, new code only, prints `lit1:128512 128512 8745 8706 8731` ('😀', '😀 1F600', 'CAP', 'DEL', 'CBRT').
- **SkBad.fss and SkBad2.fss, new code.**
  - `'😀 1f601'` gets `Syntax Error: The character in a redundant character literal is invalid or does not match the given hexadecimal codepoint.`
  - `'BE'` still gets `Syntax Error: a hexadecimal character literal has fewer than four hexadecimal digits.`

Walk and the compiled path agree wherever both run.

## Homes

R-925, R-924, R-872, R-915, R-927 and R-887: home 1, each with its gated test and compiled twin. My programs measured no new defect.

## Where I differ from the worker

- In makeCharLiteralExpr, `n > width &&` can never be false in that branch, since a text of two or more code points is longer than its first. It is harmless, so I left it untrimmed rather than build a code state for it.
- Between d68f4aa0c3 and df6454ddaa, NativeHelperFamilyFloatMixedCompiled fails. REPORT.md says so. It matters only to a bisect.

## Verdict

Approved. Every row is fixed as fork U1 and the section give it, and each test was seen failing on the base's code and passing on the head. The record's quotes of FACTS and its rows are true as written, and the stage tables are those of the worker's head, e181a7de21.
