I've brought the `fortress-repo` skill in line with climb batch 36b's landing in two commits. Lint found nothing in any changed file, and nothing is pushed.

**Why, in short:** each number type now converts into `RR64` by its own getter, `x.asRR64`, and no type declares `asFloat` any more. Three bugs in compiled programs (ledger rows R-1101, R-1102 and R-1103) are fixed. The skill still taught `asFloat` and still listed those three bugs.

### Commits
- `895766882` — "fortress-repo: install the orientation update of climb batch 36b's landing" (`revival-changes.md` and its lines in `sources.md`).
- `d83f01607` — "fortress-repo: bring compiler.md and library.md in line with climb batch 36b's landing" (`compiler.md`, `library.md` and their lines in `sources.md`).

### The orientation, installed
The judge marked all seven sections "install" and held none, so I copied `orientation.md` over `revival-changes.md` word for word. The file goes from 34,447 to 34,501 characters. Only two sections changed:
- **"Numbers":**
  - "no `asFloat`" is cut from what a numeral type lacks, because no type declares `asFloat` now.
  - "`Number` declares nothing" now says that the prelude has no such getter. It has a method `asRR64()` on `ZZ32` and `NN32` only, so there you write `i.asRR64()`. The comparison is now `x.asRR64 = y`.
  - `/` on two integers now converts each `ZZ64` operand as `s.asRR64 / n.asRR64`.
  - A receiver is now one of the places where a numeral takes its default, as in `(2.5).asRR64`.
  - Four small wording fixes do not change any meaning.
- **"Static parameters":** one "still" is cut.

`sources.md` has a new section, "Climb batch 36b's landing, 2026-12-05". It gives one line for each change, and it names the earlier provenance lines that each change replaces.

### Sentences changed in the other parts
- **`library.md`, "The curator's decisions on the library":** it said a `ZZ64` converts into `RR64` "by `asFloat`", which no longer exists. It now reads "`ZZ64` converts into `RR64` only explicitly, by its getter `x.asRR64`." Ground: F-324.
- **`compiler.md`, the numerals trap:** it said to write `i.asRR64`, but the prelude refuses that with 'ZZ32 has no getter called asRR64'. It now reads "Write `i.asRR64()` for a `ZZ32` value `i`. The prelude has no `isInfinite`." I checked this against `CompilerBuiltin.fsi:268` and `:327`.
- **`compiler.md`, what fails against the one library:** I deleted the two items for R-1101 (`u.asString` in a generic body) and R-1102 (an uncaught exception reported with a placeholder). Both rows are FIXED by `4939f0f14`. The list's opening sentence stays for R-1098, as the review asks. That leaves a list with one item.
- **`compiler.md`, compiled-path traps:** I deleted the item on an exception object without value parameters that a helper raises becoming a second instance (R-1103). The row is FIXED, and the fix is shared by both libraries.

### Sentences already true, and data I could not place
- The curator's decision P-165 changed its citation from `traits.tex:430` to `:431`. No skill sentence cites that line, so nothing changed.
- No line of the data was already true, and I placed every line.

### Choices and decisions not taken
- **A list with one item in `compiler.md`.** I left it as a list with one item, because the review says the opening sentence stays and that is the fewest words. The other choice is to make it one sentence: "Against the one library, a compiled `println` of a number or a boolean fails…".
- **No line marked as replaced for `library.md`.** I found no earlier `sources.md` line that gives the old `asFloat` for `library.md`, so the new line replaces none.

### For the coordinator
- Three new problems in compiled programs (R-1149, R-1150, R-1151) are left for you, as the data says. I added no sentence for them.
- The judge found points on sentences that this update did not change; they are listed in `judgement.md` for the next consolidation. The part stays about 2.9 times its size budget.
- The quiz key files `regression/key.md` and `regression/questions.md` are still modified and uncommitted in the working tree. I did not touch them.
- No other skill names `asFloat`, R-1101, R-1102 or R-1103.
- **A fault in the data:** `entries-report.md` has no "For the skill writer" section. Its only passage about the skill (line 110) adds nothing beyond the review's Part 3.
---
session ade87b94-f291-4de9-830b-83e8cbb495ac turns 47 cache writes 73220 reads 2740233 output 15489 labels {'ephemeral_1h_input_tokens': 73152, 'ephemeral_5m_input_tokens': 0}
