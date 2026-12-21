<!-- Climb batch 42d, rung D4: the full reasoning of the specification's revision of the reach of the rule for an operator parameter's method, Appendix I's entry "The reach of the rule for an operator parameter's method" (revival-opr-parameter-reach). -->

# Decision record: the reach of the rule for an operator parameter's method

## 1. The passages

Original, kept word for word: `Specification/basic/trait-parameters.tex:278-296` at the base `e95e207f4e`, the Working Draft of February 2011's `Specification-1.0-frozen/basic/trait-parameters.tex:231-249` (the same words):

```latex
An operator method declaration whose name is one of the operator parameters
of its enclosing trait or object may be overloaded with other operator
declarations in the same component; the operator parameter may be instantiated
with any operator in the same component.  Therefore, such an operator method
declaration must satisfy the overloading rules
(described in \chapref{multiple-dispatch}) with every operator declaration
in the same component.
For example, the above \OPR{IDENTITY} operator declaration is overloaded
with the following \OPR{IDENTITY} operator declaration:
...
Therefore, the declaration of the operator \EXP{\odot} in \TYP{IdentityOp}
must satisfy the overloading rules with \OPR{IDENTITY} and with \EXP{+}.
```

and `Specification/basic/overloading.tex:89-98` at the base, the Working Draft's `Specification-1.0-frozen/basic/overloading.tex:89-98`, the same rule followed by `\note{This restriction will be relaxed.}`.

New: a callout `\revision{revival-opr-parameter-reach}{...}` after each passage (`Specification/basic/trait-parameters.tex:297-319`, `Specification/basic/overloading.tex:99-106`), and the entry of the same label in Appendix I, `Specification/appendices/changes.tex`, "The reach of the rule for an operator parameter's method", placed before "Passages not yet revised". No sentence of the team's changes.

The callouts state the reading as built: such a method is checked at each instance of its trait or object that the component makes, at the operator that the instance passes for the parameter, with the instance's static arguments in place; over the type's static parameters at every operator that the component declares only where no instance fixes the operator (the component makes none, or an instance passes an operator parameter of a declaration around it); an API, which makes no instance, is held to the sentence at every operator that it declares; the declarations that the method's own type declares or inherits are judged by the two restrictions; the rule reaches the operators of the method's own component, an importer's instance being judged by the import rule (`Specification/basic/components/source-code.tex:257-259`). The trait-parameters callout also says that the worked example's last sentence, with `MyIdentity`'s instance at `IDENTITY` in view (`:238-244`), states the rule unrelaxed, and that the example is valid either way, since `IdentityOp`'s self type excludes `ZZ` at `+`.

## 2. The reason

- The team marked the rule as unfinished: the note "This restriction will be relaxed." follows it in the Working Draft (`Specification-1.0-frozen/basic/overloading.tex:98`), is absent from the 1.0 release of March 2008 (the Fable read's check of `fortress.1.0.pdf`, `explorations/reviews/run3-questions-fable-read-2026-12-20.md`, section 1), and stands with the rule in the 2012 restart (`Documentation/Specification/Prose/Language/overloading.tick:100-111`).
- The team's later word wins over its earlier one, and "the implementers' later word also outweighs unfinished text" (POSITIONS.md, "The team's later decision wins over its earlier one"). The one implementer's word on the point is `ProjectFortress/other_compiler_tests/OprPa3.fss` (David Chase, `a8a05179cd`, 2012-02-06), which the letter refuses and this reading accepts.
- Review-queue item 698, answered (b) by the research of 2026-12-20 (`explorations/reviews/run3-questions-2026-12-20.md`, section 2.4), reviewed by its Fable read, which corrects the research's claim that the worked example fits both readings: the example's words state the letter with an instance in view (`explorations/reviews/run3-questions-fable-read-2026-12-20.md`, section 1, "Where the report is loose", item 1). The callout states that correction.
- The reading is what the compiled checker builds since climb batch 42c's rung D3 (`OverloadingChecker.checkOprParameterMethods`, `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala`; FACTS F-573), and what walk builds for a type its component instantiates nowhere since this rung (`BuildEnvironments.checkOprParameterMethodsUninstantiated`, test `ProjectFortress/tests/OprParamNoInstanceOverloadRefused.fss`).

## 3. What the revision does not change

- No sentence of the team's text; the restatement of the rule in `Specification/advanced/overloading.tex:125-130` (section "Principles of Overloading") has no callout, and the entry says that it is read the same way.
- The two restrictions on what an instance passes (`Specification/basic/trait-parameters.tex:245-268`).

## 4. The way back

A reversal to the letter would need the compiled checker's `checkOprParameterMethods` to read every such method at every operator of its component whatever the instances pass (refusing `OprPa3`), walk's `checkOprParameterMethodsUninstantiated` to read the types that the component instantiates too, and the callouts and the entry removed.

Route C: the same under route C.
