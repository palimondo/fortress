# The specification

Three folders hold the team's specification:

- `Specification/` is the team's text, as the revival revises it by the curator's decisions.
- `Specification-1.0-frozen/` is the unrevised copy. Cite it as "the Working Draft of February 2011". Only `fortress.1.0.pdf` in it is the 1.0 release. Leave this copy unchanged.
- `Documentation/Specification/` is the team's later restart, which they did not finish. If its Types chapter, `Documentation/Specification/Prose/Language/types.tick`, covers a topic, cite it beside `Specification/` as the designers' later word.

Appendix I, `Specification/appendices/changes.tex`, records the changes to the text. Its revival section has one entry for each change that the revival made.

A draft build prints the team's `\note{}` boxes, and a release build hides them. Many say that a feature was not built, for example "Reduction variables are not yet supported." This prints the notes of a chapter: `grep -n '\\note{' Specification/<file>.tex`. Look there before you record that a feature is missing: if the team said so itself, the note is the gap's source.

The api listings of the library part are generated from the library's `.fsi` files when the specification is built (`Specification/library/apis/`, not in the tree). A listing shows the library itself, so it can't show that the library is right. The prose can, or another source of the team. For what the library declares, cite the `.fsi` file.

`exploring.md`, "Weighing the sources", weighs the specification against the team's later texts, and shows how to find the designers' reason for a rule.

## Changing the text: the revision form

**When the language changes, the text changes with it (P-95).** Otherwise the two contradict each other openly, and nobody knows which one holds. So a change of a rule in the checker, walk or the library brings the passage that states the rule along in the same work.

**The text says what the language is, and not what is wrong with our implementations.** A defect gets repaired, and a sentence about it is then false, though the language has not changed. The text once held 223 mentions of ledger rows, and all of them had to be taken out again. By a decision of the curator, `Specification/`, Appendix I included, reports no defect of walk or the compiled path, and names neither a ledger row nor the ledger. The text says what an implementation lacks only if a decision of the curator asks for it. A defect is recorded as `tests-writing.md` says. If it gets a row, the row cites the passage.

**Everybody can see what the revival changed in the team's text, and can undo it.** Otherwise a reader takes our word for theirs. So change as little as you can: mend or cut what is false, and leave a true sentence as it is, also where you would put it better. A rewrite of chapter 2 once went far beyond what was false in it.

The preface and chapters 1 and 2 have a decision of their own (P-179). A new reader follows them with the implementation of this repository, so there a sentence is false if it is not true of the tree. It is cut, or changed only as far as makes it true. The revival adds no prose of its own there, and nothing on building the implementation, which the repository's `README.md` holds.

**A test runs a program, and not your sentence. So look yourself whether the sentence is true.** It can go against a decision of the curator: a query of POSITIONS shows that. It can say that walk or the compiled path does something that it does not do: a run shows that.

Each change of the text has the four parts below (P-96). The callout tells the reader at the place that the words are ours. The entry lets the reader judge the change and undo it. The record keeps the reasoning that is too long for the entry.

1. An entry in the revival section of Appendix I: a `\subsection` with a `\seclabel`. The entry gives:
   - the affected sections, the change, its rationale and its effect on the language: which programs become valid, stop being valid or give another result;
   - the original text, quoted with its path and line in `Specification-1.0-frozen/`;
   - what a reversal to the alternative not taken would need;
   - the decision of the curator that it follows (its POSITIONS entry), or the reason that your brief gives, so that the reader sees who decided.

   For the form, print one entry (`$T`: `SKILL.md`, "The record"): `$T 'doc:Specification/appendices/changes.tex#implicit bound of a type parameter'`.

2. At each changed passage, a callout that prints in every build, unlike a `\note`:

       \revision{<label>}{<what changed, in a sentence or two>}

   `<label>` is the `\seclabel` of the entry. `Specification/fortress/fortress.tex` defines `\revision`.

3. The front matter's one paragraph on the revision, in `Specification/fortress/preamble.tex`. If your change makes it false, correct it.

4. The full reasoning, in `decision-record.md` in the folder of your work under `explorations/`: each changed passage, the original and the new text, the reason, and the way back. For the form, print one passage of an earlier record: `$T 'doc:explorations/compile-ladder/rung-spec-route-a/decision-record.md#3.3'`.

If the revision refuses an example, keep the example in the text, marked "Not allowed", as the specification itself does. If your change contradicts a calculus of Appendix A, keep the calculus's rules and soundness claims. Add a callout to it that says what it predates.

## Building it

To check your LaTeX, build the specification in a built tree, after the setup lines (`build-and-caches.md`). It takes about 90 s, so start it detached (`session.md`, "Long commands"):

    nohup bash -c '( cd Specification/fortress && ./ant genSource && ./ant tex ) > tmp/spec.txt 2>&1; echo EXIT=$? >> tmp/spec.txt' >/dev/null 2>&1 &

- Both commands must end in `BUILD SUCCESSFUL`, and `grep -c 'LaTeX Warning: Reference\|LaTeX Warning: Label .* multiply defined\|LaTeX Warning: There were multiply-defined labels\|^! Undefined control sequence' Specification/fortress/fortress.log` must print 0.
- If `pdflatex` is missing, install the packages of the `PKGS` line of `explorations/experiment/setup.sh` with `apt-get update -qq && apt-get install -y`.
- The build leaves only ignored files, its log among them, which can reach 400 MB. Remove them afterwards: `git clean -fXq -- Specification`.
- In the main tree, commit the edit, then run `explorations/coordinator/tools/spec-pdf.sh <base build> <out.pdf>` instead, detached. While the build above runs, it writes files under `SpecData/` and `Library/`, and a gate there takes them for changed code. The script builds the committed text in a tree of its own, and prints each wrong reference. `worktrees.md` says how to find a base build.
- The web pages of the revised specification, `docs/specification/revival/`, are made from this LaTeX. This shows whether they can show your change: `python3 explorations/coordinator/tools/spec-html/spec2html.py --try <chapter>`. It takes about 15 s, needs no build of the specification, and writes nothing under `docs/`. `--list` prints the chapters' names. The run names each construct of the chapter that it did not convert. If one is in your change, your report says so. The published pages are made again when a brief asks for it, by the script without options. That takes about 3 minutes, so run it detached (`session.md`, "Long commands"). Its `README.md` says how to check the pages.
- `Specification/fortress.pdf` is updated when a brief asks for it: copy the PDF that you built over it.

## When the text and an implementation disagree

The side that you happen to be editing looks like the one that has to give way. Look first whether that is decided.

- If a decision of the curator says which side is correct, the other side is wrong. If it is in your area, mend it: the implementation test first, the text in the revision form. If not, `tests-writing.md`, "How a defect is recorded", says how the departure is recorded.
- If no decision says so, the disagreement is a conflict. `exploring.md` is the part for it.

## Citing it

- A test can name a section of the specification. `git grep` finds these citations when you rename a section or take it out, so that they change in the same commit.
- Inside the text, cite a section with `\secref{label}`.
