<!-- The unique citation form of a gap-ledger row, R-307, built into the record's tools on 2026-12-02 (its search, ledger.py split, record.py split, the readers), and the rewrite of every prose row citation into it, run on the local branch row-citations for review and not landed. -->

# Row citations: R-N, the splits, and the rewrite

The tools worker's report, as it returned it; the harness refused the worker's own write of this file, and the coordinating session wrote it from the worker's final message, word for word.

Commits on `main`: `3f67b6e21` (the tools and tests), `35f5cd47b` (the rewrite writes through the ledger's and the record's own tools), `1ba39d8f7` (a heading reads alike in either form, plus the branch's dry-run output). The rewrite is on branch `row-citations`, commit `d70493f93`, in the worktree `/home/user/fortress-rowcite`, local only, based on `35f5cd47b`: it lacks `1ba39d8f7`, so merge or rebase it onto `main` before landing. `citations.py` (new) holds the forms, the search of every tracked file and the repoint machinery; every tool below shares it.

## Commands

Shorthands: `T=explorations/coordinator/tools/facts-extract.sh`, `L="python3 explorations/coordinator/tools/ledger.py"`, `R="python3 explorations/coordinator/tools/record.py"`.

**Queries (`facts-extract.sh`)**
- `$T 'R-307'` prints row 307, as `ledger:307` does.
- `$T 'history:R-307'` prints its `### Row 307` blocks.
- `$T 'R-307+'` adds: the entries and rows that row 307 cites; every row and entry that cites it; every line of every other tracked file that cites it, as `file:line: line` (a line over 1,200 characters is cut around the citation); the history files and transcripts by count only.
- It reads `R-307` and the prose forms, so it works before the rewrite.
- `$T 'F-87+'` gains the same rows and file lines.
- On the tree, `R-307+` prints 364 KB (639 lines in 291 files). It and `F-129+` together take 2.7 s.

**Whole numbers**
- `F-87` never matches `F-878`.
- Title, heading and `code:` queries match a number at the query's end whole.
- A heading that cites a row matches in either form: `doc:PATH#3. Row 676: ...` finds `3. R-676: ...`. Without this, the histories' provenance would stop resolving after the rewrite: on the branch, `record.py check` reported 34 more unresolved headings.

**`$L split N KEPT NEW... [--section TITLE] [--dry-run] [--repoint FILE] [--note TEXT]`**
- Row N keeps KEPT's line. Each NEW line (`?` in its # cell) becomes row max+1, and so on, in N's section. Each line is checked against the row template, as `add` and `rewrite` check.
- `--dry-run` prints every citation of `R-N` as a repoint file to fill in: one line each, `FILE:LINE 1175` or `FILE:LINE keep 307`, with the cited line above it as a comment.
- It writes nothing until the repoint file judges every citation found: none missing, none extra, every target a part of the split.
- Then it writes, in one step: the ledger's history (`split into R-307 and R-1175` on N, `split off R-307` over N's old line on each new row, and each repointed row); the ledger; FACTS and POSITIONS entries through `record.py`, one `rewritten` block each; other files in place.
- A repointed citation is written in the new form: `rows 305 to 308` with 307 → 1175 becomes `R-305, R-306, R-1175, R-308`. A range wider than 12 rows is refused; keep it or edit it by hand.

**`$R split F-87 KEPT NEW... [--section] [--dry-run] [--repoint FILE] --note WHY`**
- The same shape for an entry, through `record.py`'s `execute`.
- History kinds: `F-412 split off, rewritten` on F-87, and `added, split off F-87` on the new part.
- F-87's block lists the entries it repointed: `pointers to F-87 repointed to F-412 in: F-12`. Their quoted words are refreshed to the new part's title.
- Ledger rows go through the ledger's history; other files are edited in place.

**`$R check`**
- Fails on an `R-N` that names no ledger row (where the checkout has a ledger).
- Reports a prose citation of a number that is no row.
- Counts the entries still citing rows in prose form: 251 today.

**`$L landing-check`**
- Reads `R-642 is fixed`, `fixed (R-642)` and `R-642, R-644 and R-651`.
- `close` and `duplicate` now write `full text: history, R-N` and `duplicate of R-M`. Every reader takes both forms.
- `ledger-pass`, `record-landing` and `plan-consolidate` also read R-N.

**`python3 explorations/coordinator/tools/rewrite-row-citations.py [--out DIR] [--write] [PATH ...]`**
- Without `--write` it is the dry run: it writes `counts.md`, `aid.tsv`, `left.tsv` and `files.tsv` in DIR and changes nothing.

## Tests

- `test_ledger.py`: 26 pass (21 before, 5 new): the forms and whole numbers; the R- queries; split with a repoint file, and its refusals; the rewrite; the rewrite through the ledger's history.
- `test_record.py`: 28 pass (23 before, 1 of them failing; 5 new): split; merge's documented usage; R-N in check; F-N+'s file lines; the rewrite through `record.py`.
- `test_ledger.py` also passes (26) on the branch.

## Why `test_merge` failed: a fault in the tool

- `record.py merge F-100 --into F-97 FILE --note ...` exited 2: "unrecognized arguments: FILE".
- The header documents `merge N --into M [FILE]`, with FILE an optional positional after N.
- Python's argparse before 3.13 matches such a positional empty when an option follows it, then refuses the leftover argument. Measured with a three-argument parser: Python 3.11.18 and 3.12.3 leave `x.md` unrecognized; 3.13.18 parses it. Here `python3` is 3.11.
- `main` now takes merge's one leftover argument as FILE.

## The rewrite: forms, counts, branch

**Forms read**, measured on the tree by grepping `[Rr]ows?` followed by digits and sorting the matches by shape: `row N` and `Row N`; `rows N and M`, also with `or` or `&`, and a singular `row 307 and 761`; `rows N, M, K`; `rows N to M` and `rows N-M`, also with `through`, `–` or `—`; `rows N/M`; `row-N`, as in "the row-336 bullet"; `row~N`, LaTeX's tie; `rows (N, M)`; `siblings: N, M`.

**Read by the search but never rewritten:** `rows: N`, which also counts things ("rows: 53 in section 3").

**Not citations:** a row's length: `row 1129 of 1,200` (775 of these), `(row 1196, notes 689)`, `Refused: row 998`; a number with a thousands comma; a date or a time; a number followed by a unit; a path, such as `postmortem-...-row-932/`.

**Counts.** The run was at `35f5cd47b`: 90,211 citations in 3,275 files.
- By form: `row N` 64,455; `Row N` 12,034; `rows N and M` 5,342; `rows N, M, K` 4,864; `siblings: N, M` 1,580; `rows N to M` 893; `row~N` 358; `rows N-M` 306; `row-N` 263; `rows (N, M)` 73; `rows N/M` 43.
- By directory: `explorations` 89,442; `.claude` 660; `docs` 54; `ProjectFortress` 49; `research` 6.
- Rows written by directory, with each row of a range written out: `explorations` 115,159, `.claude` 872, `docs` 74, `ProjectFortress` 49, `research` 6.

**Left as they stand** (`evidence/left.tsv` lists the 1,103 citations outside the history files and transcripts, and why):
- In history files: 13,722.
- In transcripts: 387.
- In the specification and its HTML: 440.
- In string literals, or code outside comments: 1,210.
- Inside a markdown code span: 781.
- A range wider than 12 rows, or reversed: 134.
- The colon form `rows: N`: 92.
- A number that is no row: 71.
- The row would pass a length limit of the template: 25, in 15 rows (listed in `evidence/left.tsv`).
- In the rewrite's own output folder and its two defining files: 2,521.

**The branch `row-citations`** (`d70493f93`):
- `git diff main..row-citations` is 3,278 files, +66,601 −58,687 lines.
- It includes the history the tools require: the earlier lines of 1,071 ledger rows, in the ledger's history; 251 `rewritten` blocks in FACTS-history and POSITIONS-history.
- On it these pass: `ledger.py check --base main`; `record.py check --base main` (0 failures); `ledger.py landing-check main` (no finding).
- A second dry run on it finds nothing left to rewrite.

**The reviewer's aid, `evidence/aid.tsv`:** 230 rewrites where "row" may not mean a gap-ledger row, each with file, line, why and the line's text: 95 `row N of X`, where X is not the ledger; 55 in files that speak of a matrix's row 0 (the microGPT tour, `explorations/microgpt-walk/src/` and `docs/microgpt/`, and `CLIMB-BATCH-3.md`); 64 with "table", "matrix" or "column" just before or after it; 24 right after another file's name; 7 followed by a unit; 4 old forms quoted in a comment of `ledger.py`.

## Brief and skill passages that tell an agent to write "row N" (listed, not changed)

- `.claude/skills/fortress-repo/references/records.md`: `:46` "Reports cite a row by its number"; `:64` the queries (add `R-307`, `R-307+` and `history:R-307`); `:105`–`:108` the ledger commands (add `split`).
- `.claude/skills/coordinator/references/record.md:24`: "The entry may name it as "row N"".
- `.claude/skills/coordinator/SKILL.md:226`: lists the `F-87+` queries only.
- `explorations/fortress-gap-ledger.md:19`, `:20`, `:25`: the row template's notes forms `full text: history, row N`, `duplicate of row M` and `siblings: N, M`.
- `explorations/coordinator/tools/ledger-pass/writer.md:22`: `siblings: N, M`.
- `explorations/coordinator/tools/ledger-clarity/writer.md`: `:8` grep "row N"; `:10` the "full text: history, row N" marker.
- `explorations/coordinator/tools/plan-consolidate/brief-common.md:30`: Write "row N".
- `explorations/coordinator/tools/record-landing/sort.md:27`: "closed row N; rows.md, row N".

## Decisions

1. **More history files.** Besides the three the brief named, the rewrite and the splits also leave `PLAN-history.md` and `microgpt-run-c-handover-history.md`. Their headers say they keep earlier text verbatim, which is the brief's reason for the three.
2. **What counts as a transcript.** A path with a part that names a transcript (including `tools/transcript-study/`), `explorations/conversations/`, and `his-words/`. The tree holds no raw transcript; those are on `transcripts-blinded`.
3. **Other code.** In `.py`, `.js`, `.sh`, `.java` and `.scala`, only comments are rewritten, as in Fortress. A string literal is data a program prints or matches: `test_ledger.py`'s assertions, the batch manifests' briefs.
4. **Code spans are left.** A citation inside a markdown code span quotes a command, a search term or a line as it stood. The alternative was to rewrite them and flag them, which would add 781 lines to the aid.
5. **Wide ranges.** A range wider than 12 rows is a span of the ledger ("rows 640 to 794 (155 new)"). It is read as its two ends and never written out.
6. **Generated pages.** `docs/specification/`, which `tools/spec-html` builds from the specification, is left with it. `docs/microgpt/` and its source are both rewritten.
7. **The ledger and the record go through their tools**, so every changed row and entry has its history block. A row the rewrite would push past a length limit is left as it is, since no rule says which part to cut.
8. **The tools now write `R-N`**: the notes markers, the history lines, and record-landing's terms. Their messages to the terminal still say "row N".
9. **A split searches every tracked file**, past reports and evidence included. A split of a much-cited row therefore asks for hundreds of judgements, most of them `keep`. The alternative is to limit it to the live record and the skills. (The coordinator's ruling, 2026-12-02 00:4x UTC: a split repoints the live record, the skills, the tests, the tools and the briefs; a past report, its evidence and a decision record keep their citations as they stood, judged `keep` mechanically, since a report cites the record as it stood at its commit and the row's history records the split.)

## Points for the reviewer

- Some files quote other files' lines verbatim, and the rewrite changes the quote but not its source: `process-engineering/row-mentions-2026-12-02/evidence/tests-mentions.tsv` quotes test strings that stay `ledger row 351`; FACTS entries that quote a specification sentence citing a row.
- `orientation/regression/key.md` (327 rewrites) is a quiz key. Its graders compare it with agents' answers that may still say "row N".
- The branch predates `1ba39d8f7`, which makes headings read alike in either form. Land the branch on top of it.

## For FACTS

At `35f5cd47b` the tracked files hold 90,211 prose citations of gap-ledger rows in 3,275 files, which `rewrite-row-citations.py` writes as R-N, and 13,722 more in the history files. Shown by `python3 explorations/coordinator/tools/rewrite-row-citations.py --out DIR` (see `evidence/counts.md`).

## Commands worked out

To commit the branch's 3,278 paths by name, without `git add -A`: `git add --pathspec-from-file=LIST --pathspec-file-nul` and `git commit --pathspec-from-file=LIST --pathspec-file-nul`, with LIST from `git diff --name-only -z`.

## Files

- New: `explorations/coordinator/tools/citations.py`, `explorations/coordinator/tools/rewrite-row-citations.py`.
- Changed: `ledger.py`, `record.py`, `facts-extract.py`, `test_ledger.py`, `test_record.py`, `ledger-pass/common.py`, `ledger-pass/apply.py`, `record-landing/evidence.py`, `plan-consolidate/plan-consolidate.py`, all under `explorations/coordinator/tools/`.
- Dry-run output: `explorations/coordinator/process-engineering/row-citations/evidence/` (`counts.md`, `aid.tsv`, `left.tsv`, `files.tsv`).
- Worktree: `/home/user/fortress-rowcite`, on branch `row-citations`.
