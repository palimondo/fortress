# Task: fix the cold read's flags on the install

The cold read of your install `c4bc8a518` is at `/home/user/fortress/explorations/coordinator/orientation-2026-12-06/evidence/install-cold-read.md`: 38 flags, 5 high, 14 medium, 19 low. Work in the same worktree, on top of `c4bc8a518`.

Fix the high and medium flags, and each low flag whose fix is short. Decline a flag whose fix would be a list of cases, or meet it with one principle that covers the cases. Say for each flag what you did.

The coordinator's rulings on the main ones:

- **R3 and R9, a rule that holds on both paths is now only in an area part.** A worker reads the revival part whole and the part of its own area, so a rule of the language that both paths follow must be findable from the revival part. Give each such rule one short line in the revival part's section for its topic: the rule in a sentence and the area part that holds its detail (P-152, P-60 and P-147 from `interpreter.md`; P-48, P-51 and P-55 from `compiler.md`; P-154 from `library.md`; any other that the flags name). Keep the detail where it is. If the "sizes" heading still names no rule, give it the size rule's line or drop "and sizes" from it, and fix the pointer `compiler.md:136` that names it.
- **I2, `interpreter.md:69`.** Restore the two exceptions, R-999 and R-1221, where walk's load check still refuses a valid pair.
- **R14, R-1008's line.** Restore that a program meant for both paths writes the reduction's static argument at those places.
- **C3.** Say which operators the `BOX` and `DOT` spellings are, in place.
- **The gotchas that now stand in no part** (walk's `Bottom` cases, `mk()` as an argument under walk, the compiled `ZZ32` power at a negative exponent, a `Maybe` as an `if` condition under walk, the join of tuple elements under walk, walk's order of tuples and lists): give each a short line in the part where its reader looks, as the old text had it, or say why it needs none.

Keep the revival part under about 17,500 characters; if a fix would pass that, say which. Run the lint. Commit in the worktree; do not push. Report: the commit, each flag's outcome in one line, and the part's size.
