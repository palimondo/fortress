<!-- The page "C5 by Fable": Fable's running microGPT, explorations/run-c5/fable/src/MicroGpt.fss, whole, in the microGPT walk-through's three notations, with a note above each block from the report's section 3; its text, build and check, and the artifact it is published as. Written 2026-12-08 at the curator's ask. -->

# The page "C5 by Fable"

The curator asked on 2026-12-08, at 21:4x UTC, for an HTML presentation of Fable's C5 model in the Unicode and the typeset forms, like the walk-through of microGPT. This page shows `../src/MicroGpt.fss` whole, in eleven blocks, in the walk-through's three notations, with its switch, its look and its fonts. Above each block is a short note on what changed against C4 and C5, from section 3 of `../REPORT.md`.

It is published as the artifact https://claude.ai/artifact/RTaXCs2TaRvQx4okBoei7q, title "C5 by Fable".

## The files

- `notes.md`: the page's text, and the line ranges of the blocks. Its head gives the markup.
- `build.py`: the build. It uses the walk-through's own code: `explorations/microgpt-walk/notation.py` for the notations, the corrections and the fonts, and its `fragments.el` through Fortify. It sets each line as the walk-through's `build.py` sets a quoted line.
- `check.js`: the check in Chromium, through Playwright, at 390 px, light and dark, in each notation, after the walk-through's `check.js`.
- `site/index.html` and `site/fonts/`: the built page, which is what is published. `index.html` is the page's content only: the artifact service wraps it in its own document skeleton, and `check.js` wraps it the same way. The SVG of each line and Fortify's LaTeX are kept in `tmp/c5-fable-page/`, which git ignores, as the walk-through keeps its own in `tmp/microgpt-walk/`.

## Building, checking, publishing

From the repository root:

    python3 explorations/run-c5/fable/page/build.py --strict
    python3 -m http.server 8767 --directory explorations/run-c5/fable/page/site &
    node explorations/run-c5/fable/page/check.js http://localhost:8767/index.html /tmp

Then publish `site/index.html` with the Artifact tool to the URL above, with every file of `site/fonts/` under `files` as `fonts/<name>`. A publish without the URL makes a new page.

The build stops if a line of the file is in no block, if a line or a code word of the notes does not convert back from its ASCII form, and, with `--strict`, on a LaTeX error, on a correction that applies to no line, on a character that the fonts lack and on a code word that has no typeset form.

## The three notations of this file

The file is typed in Unicode, unlike C4, which the walk-through shows. So the notations are made in the other direction:

- **Typeset** is Fortify's rendering of the file as typed. Fortify reads its Unicode directly: its own table gives `ε`, `η0`, `θ`, `⊙`, `√`, `∑` and the white brackets.
- **Unicode** is the file as typed. The build checks that the walk-through's conversion (`notation.unicode_form`) leaves every line as it is.
- **ASCII** is the specification's ASCII conversion read backwards (`ascii_form` in `build.py`): a Greek letter becomes its short name, an operator its word, a white bracket `[\` or `\]`. Where the word would touch a letter or a digit, an ampersand joins them, which the conversion removes (Appendix E, "Eliminating Ampersands"): `εA` is typed `epsilon&A`, `x·x` is typed `x&DOT&x`, `√c` is typed `SQRT&c`. The build checks that the walk-through's conversion, with that removal of the ampersands, gives each line back.

Comments and strings stay as typed in every notation, as in the walk-through.

## What the build adds to the walk-through's tables

- `ODOT` for `⊙`, which C4 does not use. The build checks it against the operator tables of the specification (`operators.tex`: U+2299 CIRCLED DOT OPERATOR, `ODOT`), with the walk-through's `check_unicode_table.py`.
- `\odot` in the typeset form of a code word inside a sentence.
- One correction of Fortify's output, in place of the walk-through's six, which are for C4's lines: the modifier letter `ᵀ` in line 18's comment, which Fortify prints as a box with its code point, is set as a raised T.
- The walk-through's font check flags the bar of `↦` in line 18's comment, a glyph of no width. A browser may leave such a glyph unpainted when it stands alone in its SVG text. Here it stands in one text with the arrow that follows it, so the build accepts it, and fails for such a glyph at the end of a text.
