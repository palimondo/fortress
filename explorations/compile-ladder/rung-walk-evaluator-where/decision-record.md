<!-- The decision record of climb batch 38c's rung E for the revision of the specification's export rule: the passage, its original and new text, the reason, the departures and the way back. -->
# The export rule's revision: a wider declaration that satisfies an exported function

The revision follows P-182 ("... the export check keeps the team's 2012 cover: a component's wider declaration satisfies an api's narrower ones", and "the specification's text states the note's rule") in the revision form of P-96. Its Appendix I entry is `Specification/appendices/changes.tex`, subsection "A wider declaration that satisfies an exported function" (`\seclabel{revival-export-cover}`).

## 1. The passage

`Specification/basic/components/source-code.tex`, section "Export Statements", the sentence on a top-level function declaration and the team's draft note beside it.

Original, the Working Draft of February 2011, `Specification-1.0-frozen/basic/components/source-code.tex:355-370` (the base's `Specification/basic/components/source-code.tex:356-370` holds the same lines):

```latex
A top-level function declaration is satisfied by
a set of top-level function and functional method declarations
the union of whose parameter types
is the parameter type of the exported declaration,
and each of whose return types
is a subtype of the return type of the exported declaration.
\note{Victor: also need type of thrown checked exceptions

Victor: it may also be satisfied by a declaration
 or set of declarations whose parameter type is a supertype
 of the exported declaration's parameter type
 provided that there is an overloaded exported declaration
 whose parameter type is a supertype of the satisfying declarations.
 (This comment also applied to the method declarations below.
 We need a term for this concept.)
}
```

New text: the six lines of the union sentence stand; after them, before the note, which stands as written:

```latex
It is also satisfied by
a declaration, or a set of such declarations,
whose parameter type is a supertype
of the parameter type of the exported declaration,
and each of whose return types
is a subtype of the return type of the exported declaration,
provided that the \apiN\ declares a function of the same name,
overloaded with the exported declaration,
whose parameter type is a supertype
of the parameter types of the satisfying declarations.
\revision{revival-export-cover}{The Working Draft of February 2011 stated
only the sentence before this one; Victor Luchangco's draft note beside it,
kept below, gave the rule of this sentence.
The revival decided on 7~December 2026 that the text states the note's rule,
which the team's compiled type checker built, in its last form of February
2012: an exported function that another exported function of its name covers
is satisfied by the component's declaration that satisfies the covering one.
The sentence adds the return clause of the sentence before it, which that
check did not ask.}
```

## 2. The reason

- The curator's decision P-182 (7 December 2026): the export check keeps the cover, and the specification's text states the note's rule; the history of the entry is `explorations/coordinator/POSITIONS-history.md`, P-182's blocks of 2026-12-07 01:14Z and 01:44Z.
- The team built the rule in its compiled export check. On 2009-03-14 Sukyoung Ryu's check (`f765207b0`) let an exported declaration that another exported declaration of its name covers go unmatched in the component; on 2012-02-22 Guy Steele's last form (`06b72ca72`, "Numerous typechecker fixes") made the cover `lteq(f, g) && !lteq(g, f) && satisfiesReturnTypeRule(f, g)`, which the revival's `uncoveredDeclarations` keeps (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala:613-621`). The history is `explorations/reviews/export-rule-616-2026-12-05.md`, line 36, and `explorations/reviews/export-rule-616-dispatch-way-2026-12-07.md`, section "The team's history" and its table.
- The return clause. The note says nothing of return types; the sentence takes the clause of the union sentence before it ("each of whose return types is a subtype of the return type of the exported declaration"), as the batch's fork E1 has it, so that a call typed by the exported declaration receives a value of its return type. R-1266 is the check's departure from it (section 3).
- "Overloaded with the exported declaration" renders the note's "an overloaded exported declaration": another declaration of the same name in the api, which with the exported one forms an overloaded set.

## 3. The departures the entry's effect names, each as its row stands on the base bec5d583c4

- R-1266 (checker): the cover drops an exported declaration whose covering declaration answers a wider type, asking only the Return Type Rule; the text's return clause refuses it. Climb batch 38c's rung D repairs it in this run (its step 3).
- R-1098 (code generator): a compiled call that names an exported declaration met only by a wider declaration dies, `NoSuchMethodError`. Rung D repairs it in this run (its step 2).
- R-769 (checker): the check asks one component declaration of equal header for each uncovered exported declaration, so a set whose parameter types unite to the exported one's is refused.
- R-834 (CONTESTED, specification): the check asks the exported header exactly, return type included, where the text takes a strict subtype; which side changes is open.
- R-841 (walk): walk compares no component with the apis it exports.

The sentences that rung D's fixes make false in the entry's effect (the two on R-1098 and R-1266) are the gather's to correct.

## 4. What the revision leaves

- The team's note stands as written, its first remark (checked exceptions) included.
- Its remark that the rule "also applied to the method declarations below" is not taken into the method sentence (`source-code.tex`, "A method declaration is satisfied by ..."), which stands: the compiled check matches a trait's members header for header (R-834's notes), and no run shows what either path does with a wider method; no row holds such a departure (fork E1, way not taken).
- The section's other draft notes, among them note 2 on a trait with a comprises clause (R-770, CONTESTED), are untouched.

## 5. The way back

Remove the sentence and its box, and the Appendix I entry. The rule would again live only in the draft note, which a release build hides; the compiled export check, which keeps the cover, would then accept components that the text refuses, a departure to record against the check, unless the check returned to matching every exported declaration. Such a check refuses an api that keeps a declaration its component dropped, as the one library's api kept its six prints at `Number` and `Boolean` from 2008 until P-182 struck them.

Route C: the same under route C.
