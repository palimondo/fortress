# The comparison worker's answers when its rows were questioned

The curator disputed verdicts in file 5. The worker that wrote it was revived and asked what it had meant. Its answers are given here as it wrote them, with the time (UTC). File 5 itself is left as it was.

## Row 1, 2026-11-30 14:57

Row 1 should be **same**. My "partial" was wrong. Answers from the passages I read; no file changed.

**1. What I took the third layer to be.** The reports and the history files. The skills give their purpose:
- `coordinator` `SKILL.md`, "The record: what goes where": "the reports and notes, which hold the detail".
- `record.md`, "What an entry is": the entry "says when the report is needed".
- `records.md`, "POSITIONS and FACTS": "Read its history only when the tree disagrees with the entry."

**2. What "search the record" and `index:` search.** INDEX.md's lines, not report bodies. `records.md`, "Reading the record": "`$T 'index:WORDS'` prints the INDEX lines that hold the words." `exploring.md`, step 5: "search the record for it, INDEX included (`index:WORDS`)". The other queries read FACTS, POSITIONS and the ledger.

**3. How this differs from the design's index.** In mechanism, it does not. INDEX is searched and never loaded ("Never read INDEX whole", `SKILL.md`, "The boot"). A report section is printed with `doc:PATH#HEADING` "when your brief or a note names a section". That is the design's rule.

**4. My evidence for "searched by default".** None that holds. No rule tells an agent to search report bodies. I inferred it from the archive being on `main`, and I misread "INDEX included" as a search of the archive. It is a search of the one-line index.

**5. Why the coordinator's reading counted against the row.** It should not have. It is about who loads how much, which is row 7. I counted it twice.

**6. What I give row 1 now, and what remains.** Same. The differences that remain in the third layer belong to other rows:
- The archive sits on `main`, not on a separate branch, so a plain grep of the tree can still land on it (row 15).
- An INDEX line is about 560 characters, not one short line (row 15).
- Each entry's earlier text is kept in a history file in the tree, where the design relies on git (rows 13 and 14).
- One rule does send a reader to the archive routinely, by pointer: the coordinator reads an entry's history "before any claim about the entry's reasons".

The tally becomes 2 same, 1 same but not enforced, 1 stronger, 19 partial, 2 opposite. The verdict on the claim stands on rows 3, 10 and 13, not on row 1.
