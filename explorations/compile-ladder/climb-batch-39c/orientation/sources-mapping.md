<!-- The orientation workflow's sources mapping, update mode, for climb batch 39c's landing: the two changes made to the orientation, each with its ground. -->

# Sources mapping: climb batch 39c

The orientation is `.claude/skills/fortress-repo/references/revival-changes.md` at `01910ba149` (18,391 bytes). This landing adds one paragraph and rewrites one sentence. No heading changes, and no section is added. The result is 18,951 bytes.

## "Dispatch and overloading": a top-level function beside a functional method

- **Change.** A new paragraph, after the P-152 paragraph and before the P-149 paragraph:

  > **A top-level function must not be more specific than a functional method of its name, also within one component** (`Specification/basic/overloading.tex:80-84`, `basic/components/source-code.tex:264-265`). So beside `opr +(self, other: S)` in a trait `S`, a top-level `opr +(a: V, b: V)` for a subtype `V` of `S` is refused. The checker says 'is more specific than the declaration of the functional method'. **Silent defect (R-1385):** walk runs such a plain top-level function, and a generic one beside a functional method of a trait without static parameters.

- **Ground.** F-318, as changed by this landing: walk refuses a top-level generic function more specific than a generic trait's functional method (R-894 `FIXED`). R-1385 (`NEGATIVE-VERIFIED`) is walk's remaining silent load: `tests/XXXPlainInsideTraitMethodRefusedWalk.fss` and `tests/XXXGenericInsidePlainTraitMethodRefusedWalk.fss`.
- **Checked against the tree.** The specification's sentence is at `Specification/basic/overloading.tex:80-84`; the single-component clause at `basic/components/source-code.tex:264-265`. The checker's message is in `scala_src/typechecker/OverloadingChecker.scala:691`. Walk's message for the generic form is in `interpreter/evaluator/values/OverloadedFunction.java:1083`. Its home is `interpreter.md`, "What walk checks", `:89`, which does not hold it yet: that line still says that walk loads the generic form and that the specification does not state the check. The owed rewrite C118 fixes it, and should land with this orientation (`preserve.md`, failure 1).
- **The example.** It is the mistake on record: a top-level `+` narrower than a trait's functional `+` (rung W's `tests/GenericInsideTraitMethodWalk.fss`; the team's `Vector` and `Matrix` `+` and `-`, `climb-batch-21/RECORD.md:287`).
- **Not written.** A remedy, as the admission proposed none.
- **Admission.** `climb-batch-39c/orientation/admission.md`, "The admitted correction".

## "Numbers": the fold's limits

- **Change.** "The fold covers the arithmetic operators, `^` up to the exponent 4096, `MIN`, …" became "The fold covers, within size limits, the arithmetic operators, `^`, `MIN`, …".
- **Why.** The old words said that a power folds at every exponent up to 4096, and gave `CHOOSE` no limit. The fold also limits the exponent times the base's bits to 65536, and `CHOOSE`'s `min(k, n - k)` and `n`.
- **Ground.** F-339. Checked in `compiler/desugarer/IntegerLiteralFoldingVisitor.java`: `MAX_EXPONENT` is 4096 (`:88`), and the bits test is at `:325`.
- **The sentences kept.** The passage's other sentences hold by F-339 and F-341.
- **Admission.** `climb-batch-39c/orientation/admission.md`, "Passages to remove or rewrite", passage 1.

## The fix round: changes from `cold-read.md`, `preserve.md` and `quiz-grade-1.md`

`quiz-grade-1.md` graded case 23 right and asked for no change. `preserve.md` found two failures outside `orientation.md`: failure 1 is corrected above, and failure 2 concerns the admission's homes in `compiler.md`. Each line below gives the change, the cold read's item in part 2 or 3, and its source. The file is 18,989 bytes after the round.

- Preamble, the untagged sentences: "To cite such a fact" replaces "When you cite it". Item 3. Wording only.
- Preamble, the papers: "and the revival revises `Specification/` to follow them". Item 4. Source: P-26.
- Preamble, exploring: "If the record does not settle the case". Item 5. Source: the core's definition of exploring.
- Preamble, the prelude's gaps: "among them" replaces "and some conversions and powers". Part 3, item 5. `compiler.md` keeps the full list.
- "instance" became "instantiation" at P-45, P-152 and R-774. Item 12. Source: the core's term.
- "Dispatch and overloading", R-1385: "walk runs such a function unless both the function and the trait have static parameters". Item 7. Source: F-318 and R-1385.
- "Static parameters", P-51: the rule stated with `f(g(x))`. Item 2. Source: P-51.
- "Static parameters", conditional extension: "constraints `T extends SomeTrait`". Item 19. Source: `compiler.md`, "The checker's gaps", "Conditional extension".
- "Traits and objects", `override`: "an inherited declaration at the same parameter types". Item 14. Wording only.
- "Traits and objects", P-60: "it need not name a direct subtype that lies below a listed type". Item 15. Source: P-60's "every value of the trait is a value of a listed type".
- "Numbers", R-1064: the clause names walk. Item 9. Source: R-1064, whose notes say that the checker refuses the arm.
- "Implementation limits": "the single api declaration". Item 23. Wording only.
