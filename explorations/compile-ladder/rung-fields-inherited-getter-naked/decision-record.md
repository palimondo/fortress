# Decision record: the setter of a mutable field, and a reference to a field of a trait

Climb batch 44, run 2, rung F. The lines are at this branch's head. The Working Draft of February 2011 is `Specification-1.0-frozen/`.

## 1. "Abstract Field Declarations", the modifier `settable`

- **Passage.** `Specification/basic/traits.tex:768-793`, with its box.
- **Original.** `Specification-1.0-frozen/basic/traits.tex:598-600`: "A field declaration with the modifier settable has an implicit setter method unless there is an explicit setter declared in the enclosing trait." And `:611-613`: "Because the settable modifier implies var, and the var modifier without settable only affects implementations, abstract field declarations do not include the var modifier."
- **New.** After the first sentence: "A field of an object that is declared with the modifier var or initialized with `:=' has one too, without the modifier settable (§fields)." The second reads: "Because the settable modifier implies var, and, for an API, the var modifier without settable only affects implementations, abstract field declarations do not include the var modifier. An API declares the setter of a mutable field with the modifier settable."
- **Reason.** P-26: the team's later decision wins, in a text or in code, where the team made it the language's rule. Sukyoung Ryu gave the two forms a setter on 18 August 2008: `3a97529083`, "Fixed a bug recognizing settable fields without modifiers", with `player.thisWon += 18` for `thisWon : ZZ32 := 0` added to `tests/setterTest.fss`, and `56afbe7a16`, with `player.thisLost += 81` for `var thisLost : ZZ32 := 0`. `Compiled6.bj.fss` says of a field without either: 'Should be no setter, since z is not mutable'. The sentence of the text came into the tree with the whole specification at `0f49d86983` on 6 November 2009, whose message says that the technical decisions since 1.0 were still to be added.
- **The second sentence is kept, for an API.** The export check, and two gated tests of it (`one_library_tests/ExportVarFieldMatchesField`, `compiler_tests/ExportVarObjectParameter`), rest on it: a component's `var x` satisfies its api's `x`. That holds as it did, since an api's field without `settable` asks for no setter.
- **Way back.** Restore the two sentences and drop the new one of section 2. Take the setter of a field without `settable` from `NodeUtil.declaresSetter`, and write `settable` on each field of the library and of the programs that code outside its object assigns.

## 2. "Field Declarations"

- **Passage.** `Specification/basic/objects.tex:303-313`, with its box.
- **Original.** `Specification-1.0-frozen/basic/objects.tex:275-278`. The section says that a field declaration has the form and the meaning of a top-level variable declaration, and that additional modifiers apply. It says nothing of a setter. Its sentences stand unchanged.
- **New.** Between the two: "A field that is declared with the modifier var or initialized with `:=' is mutable, and has an implicit setter method, as a field with the modifier settable does (§abstract-fields), also where it is hidden, unless there is an explicit setter declared in the enclosing object."
- **Reason.** As in section 1. This section is where an object's fields are defined, and a `var` cannot stand in the trait's section, whose grammar has none (`AbsFldMod`).
- **`hidden`.** The traits chapter says that a `settable hidden` field declares a setter alone, so `hidden` takes the getter and not the setter. Both paths do the same for `hidden var c: ZZ32 = 3` and for `hidden d: ZZ32 := 4`: `O.c := 30` and `O.d := 40` run on both.

## 3. Appendix I

`Specification/appendices/changes.tex`, "The setter of a mutable field" (`\seclabel{revival-mutable-field-setter}`), before "The reach of the rule for an operator parameter's method". Its effect names one departure, NEW-F-1. The front matter's paragraph on the revision (`Specification/fortress/preamble.tex:60-70`) stays true.

## 4. "Field Declarations", a reference within a trait declaration

- **Passage.** `Specification/basic/objects.tex:373-388`, with its box, and Appendix I, "A reference to a field of a trait" (`\seclabel{revival-trait-field-receiver}`).
- **Original.** `Specification-1.0-frozen/basic/objects.tex:337-345`: "Within an object declaration or object expression, a field can be accessed by a `naked' identifier reference. Unlike within trait declarations, such a reference does not invoke the getter or setter method of that name. To invoke a getter or setter of that name, it is necessary to use dotted field access."
- **New.** "Such a reference does not invoke the getter or setter method of that name. To invoke a getter or setter of that name, it is necessary to use dotted field access. Within a trait declaration, a `naked' reference to a field of the trait is a static error: the trait's body names the field by dotted field access, as self.id."
- **Reason.** The rung's step 3 refuses the reference on both paths, so the old words would be false. Two sources of the team say that it is not allowed: Sukyoung Ryu's note in "Method Declarations", dated 08/11/08, 11 August 2008, and the comment that Eric Allen wrote in the name binding on 14 August 2008 (`3de10c33ed`), "References to all three must have an explicit receiver". The 1.0 release of 31 March 2008 has the sentence on objects and not the one that this change strikes (`Specification-1.0-frozen/fortress.1.0.pdf`, section 11.2). No implementation ran by that sentence.
- **Way back.** Restore the sentence, and let name binding turn a reference to a trait's field into a read of its getter on `self`, or a call of its setter where it is assigned.
