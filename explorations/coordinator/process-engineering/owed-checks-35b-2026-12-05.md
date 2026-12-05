<!-- The two checks that climb batch 35b's review owes before the batch after, L.worker.1 against `Specification/basic/overloading.tex:149-151` and E.skeptic.2 against P-26, each with its verdict, the passages and code it rests on, five small programs run on the main tree's build at 0920e46a3b, and the words of the row corrections that follow. -->

# The owed checks of climb batch 35b's review: L.worker.1 and E.skeptic.2

Climb batch 35b's review puts two checks before the batch after (`explorations/reviews/batch-35b-review.md:377`, "The steps due before the batch after", step 4): L.worker.1 (R-744) against `Specification/basic/overloading.tex:149-151`, and E.skeptic.2 (R-1120) against P-26. `PLAN.md:13`, "Next", carries them as still owed; `PLAN.md:795` and `:798` hold the two items for his review. Tree: `main` at `0920e46a3b`.

**In short.**

| Finding | Verdict | What follows |
|---|---|---|
| L.worker.1 (R-744): no decision says whether walk runs the generic instance or the plain overload | Holds in part. The passage alone does not settle it. Read with the team's checker under P-26, it settles it for the generic instance, which is the review's conclusion by another route. | A repair under P-180, not his question: R-744 by rung L's way not taken, and a new row for the compiled run time, which runs the plain declaration at both a top-level and a dotted call. R-744 rewritten. His list item becomes a default that informs him. |
| E.skeptic.2 (R-1120): the overview and the operators appendix disagree, and no decision says which list the parser reads | Does not hold. The specification's own cross-references settle it, and so does P-26 through the team's 2012 restart: the operators appendix's names are the operator shorthands. | R-1120 rewritten as a defect of the overview's text (`NEGATIVE-VERIFIED`, `implementation gap (specification)`), repaired by a revision of `overview.tex:401-405`. No code changes. His list item becomes a default that informs him. |

## 1. Does anything already settle them?

No.

- **Later batches.** None took either row. Climb batches 35b to 37b keep both in the list for the batch after, "R-744 and R-1120 once their questions are settled" (`PLAN.md:60`, `:61`). Climb batch 37's triage classes 1120 as "decision" (`explorations/compile-ladder/plan-37/triage/slice-1.md:70`) and 744 as "medium" (`slice-3.md:100`).
- **The review queue.** No item names either row (`explorations/coordinator/review-queue.md`, searched for 744, 1120, `NOTEQUIV` and 35b's ids).
- **FACTS.** F-405 and F-242 cite R-744 as it stands and settle nothing. No entry names R-1120 or the overview's names.
- **POSITIONS.** P-45, P-46, P-48 and P-181 speak of dispatch, but none of a call that writes static arguments. P-26 is the decision that E.skeptic.2 is to be checked against.

## 2. L.worker.1 (R-744)

### What it claims

Rung L's decision 3 (`explorations/compile-ladder/rung-walk-load-check-generic-numeral/REPORT.md:218`): "A call writing static arguments to a set with a plain method among the generic ones still stops (R-744 stays). Way not taken: instantiating the generic ones and leaving the plain one out, which would run `distribute[\K\]` where the compiled path runs the plain overload (R-744's notes). No decision of the curator covers which is right." `PLAN.md:798` asks him: "should a dotted call that writes static arguments to a name its receiver overloads by a plain and a generic method run the generic instance, or the plain overload, as the compiled path does?"

The review's reading (`batch-35b-review.md:63`): "`overloading.tex:149-151` substitutes written static arguments only 'for the static parameters of the declarations that they instantiate', which a plain declaration has none of, so the text takes the generic instance and the compiled path departs."

### The passage

`Specification/basic/overloading.tex:149-151`: "We assume throughout this chapter that the static arguments that a call writes (\secref{idn-ref}, \secref{dotted-method-calls}) have been substituted for the static parameters of the declarations that they instantiate." The revival wrote this sentence (`576b4c287`, 2026-09-30). The Working Draft had "We assume throughout this chapter that all static variables in functional calls have been instantiated or inferred" (`Specification-1.0-frozen/basic/overloading.tex:137-138`). Its decision record gives the revision's purpose: written static arguments are substituted, and unwritten ones are inferred after the selection (`explorations/compile-ladder/rung-spec-overloading/decision-record.md:15`, `:157`). It did not consider a plain declaration beside a generic one at a call that writes static arguments.

### What the passage leaves open

The sentence says where written static arguments go. It does not say that a declaration they do not instantiate drops out of the call's candidates. The rest of the chapter, read alone, keeps a plain declaration in:

- A call is characterised for applicability "by the name of the functional and its argument type" (`:135-136`). Its static arguments are not part of that characterisation.
- "A declaration $\f(\Ps)$ is \emph{applicable} to a call $\f(\Cs)$ if the call is in the scope of the declaration and $\Cs \Ovrsubtype \Ps$" (`:191-192`). The dotted form is the same, with the receiver (`:232-234`).
- At run time, "the declaration to which a call dispatches may be one that the static call did not select" (`:312-315`).

On those lines alone, the plain `distribute(r: Mx[\T\])` is applicable, more specific, and runs. That is the compiled path's answer. The review's step from "which a plain declaration has none of" to "so the text takes the generic instance" needs a premise that the text does not state: that a call which writes static arguments reaches only the declarations those arguments instantiate. The expression chapters point the same way without stating that premise. A reference "which denotes a polymorphic function may include explicit static arguments" (`basic/expressions/var-ref.tex:35-37`), and "A method invocation may include explicit instantiations of static parameters" (`basic/expressions/method-invocation.tex:49`).

### The premise in the team's code, and what each path does

**The team's checker states the premise.** For a function reference: "Check all the overloadings and filter out any that have the wrong number or kind of static parameters." (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala:1894-1895`). If none is left, it reports 'Wrong number or kind of static arguments for function' (`:1918`). For a method: "Instantiate the arrows if you were given static args" (`:1741-1746`). Its `staticInstantiationForApp` returns `None` where the number of static parameters differs from the number of written arguments (`scala_src/useful/STypesUtil.scala:754`), so a plain declaration (zero static parameters) is dropped. Both passages are the type group's checker of 2009 (`cd21b0a93` and `b074d028d`, jrhil47), kept to the team's last commit `a874948ac`.

The run (programs in section 4) confirms it. With the generic declaration returning `Any` and the plain one `String`, `s: String = f[\ZZ32\](n)` and `s: String = Ob.m[\ZZ32\](n)` are refused statically:

    OwedSargsStaticTop.fss:9:15-25:
        Right-hand side has type Any, but declared type is String.
    OwedSargsStaticDot.fss:13:15-28:
        Right-hand side has type Any, but declared type is String.

So the checker types each call at the generic instance, although the plain declaration's `String` fits.

**Walk at a top-level call follows the same rule.** `OverloadedFunction`'s factory, "This code gives overloaded functions the interface of a set of generic functions" (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java:3101-3148`), takes only overloads that are generic declarations whose static parameters fit (`:3116`, `compatible` at `:3157-3170`). This is team code (`a874948ac`, the same text at `:892-937`), marked "TODO finish this." (`:3109`). Run: 'top-level, written ZZ32: generic'.

**Walk at a dotted call already applies half of the rule.** Rung L's skeptic's fix drops a generic overload whose static parameters do not take the written arguments, and cites this same passage, "Settled by `Specification/basic/overloading.tex:149-151` ... and `:193-195`" (`explorations/compile-ladder/rung-walk-load-check-generic-numeral/SKEPTIC.md:48`; `6fcbe62f95`). A plain overload makes `genericOverloadsAt` give up (`DottedMethodApplication.java:186`). That leads to the team's stub message (`:157`): 'Don't actually resolve overloading of generic methods yet.'

**The compiled run time runs the plain declaration, on both forms.** This departs from its own checker:

    top-level, written ZZ32:  plain
    dotted at Ob, written ZZ32:  plain
    dotted at Tr, written ZZ32:  plain

No comment or commit states this as a rule. Appendix I already describes the code generator's handling of written static arguments as the implementation's, not the language's: "its code generator hands the static arguments that a call writes, by position, to whichever declaration dispatch reaches" (`Specification/appendices/changes.tex:3076-3079`).

**Against: the library's commented call.** `Library/Generator2.fss:73-84` (emoken, `178e1585d`, 2008-12-12) keeps `r.distribute[\L1\](q)` commented out. It was meant to reach the plain fusion overloads beside a default. That makes it the earlier of the sources, and a line that never ran. R-744's notes date it 2009; the comment is in the first version of the file, of 2008.

### Verdict

**Holds in part.** The finding is right that the passage does not decide the question, and the review's reading does not follow from the passage alone. P-26 counts code as a decision "where the team ... stated its rule in a commit message, a comment or the checker". The type group's checker states the rule: a call that writes static arguments is typed only against the declarations those arguments instantiate. Walk's top-level call follows it, and the passage's words fit it. The compiled run time's dispatch to the plain declaration is not stated anywhere as a rule, contradicts its own checker's typing, and is the handing that Appendix I already calls the implementation's. Read under P-26, the generic instance is the answer, which is the review's conclusion. Both paths depart from it: walk stops at the dotted call (R-744), and the compiled run time runs the plain declaration at both forms (new row below). P-181, "a compiled call dispatches over every visible declaration of the name that its arguments can reach", does not conflict: under this reading, a call's written static arguments are among what decides which declarations it can reach.

### What follows

1. **A repair under P-180, not his question.** Walk's dotted call instantiates the generic methods that take the written arguments and leaves a plain overload out, instead of giving up (`DottedMethodApplication.java:186`; rung L's way not taken). Its test is an `XXX` walk test of the dotted form that expects the generic instance. The batch after's list already holds R-744 "once their questions are settled" (`PLAN.md:60`, `:61`). Appendix I's clause on R-744 (`changes.tex:2427-2429`) goes with that repair.
2. **A new row for the compiled run time**, repaired in the code generator's dispatch (size not measured), beside R-744 or with the dispatch work of R-935 and R-996. Its words, checked with `ledger.py check --rows` (only the `?` number fails, as it should), for section 5 of the ledger, "Overloading on the compiled path: checker and dispatch":

       | ? | a compiled call that writes static arguments to a name with a plain and a generic declaration runs the plain one, which its checker left out: `f[\ZZ32\](n)` beside `f(x: ZZ32)` and `f[\T\](x: T)` prints 'plain', and so does `Ob.m[\ZZ32\](n)` with `Ob`'s plain `m` beside an inherited `m[\U\]` | NEGATIVE-VERIFIED | implementation gap (codegen) | `basic/overloading.tex`, "Applicability to Named Functional Calls" | none | owed checks of climb batch 35b's review | siblings: R-744. The checker types such a call only against the declarations whose static parameters take the written arguments (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala:1741-1746`, `:1894-1919` at 0920e46a3b): with the generic returning `Any`, `s: String = f[\ZZ32\](n)` is refused, 'Right-hand side has type Any'. Walk runs the generic at the top-level call ('generic'; `OverloadedFunction.java:3101-3148`). P-26 reads the checker's rule as the language's. Programs and output: `explorations/coordinator/process-engineering/owed-checks-35b-2026-12-05.md`, "4. The programs and their output". |

3. **R-744 rewritten** (`ledger.py rewrite 744`; it passes the check). Write the new row's number in place of `R-NEW`:

       | 744 | under walk, a dotted call writing static arguments to a name its receiver overloads by a plain and a generic method stops, 'Don't actually resolve overloading of generic methods yet.' at `Sm[\ZZ32\].distribute[\Lifted[\ZZ32\]\](Mx[\ZZ32\])`, an inherited `distribute[\K\]` beside a plain `distribute` | NEGATIVE-VERIFIED | implementation gap (walk) | `basic/overloading.tex`, "Applicability to Dotted Method Calls" | none | generic-distribute probe | siblings: R-21, R-723, R-1057, R-NEW. `DottedMethodApplication.genericOverloadsAt` gives up on an overload that is no generic method's instance (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/DottedMethodApplication.java:186`, `:157` at 0920e46a3b); the team met it in 2008 (`Library/Generator2.fss:75-76`). The call should run the instances of the generic methods that take the written arguments, the plain one left out, as the checker types it and walk runs a top-level call (P-26; `explorations/coordinator/process-engineering/owed-checks-35b-2026-12-05.md`, "2. L.worker.1 (R-744)"). Compiled, it runs the plain overload (R-NEW). |

4. **His list.** `PLAN.md:798` leaves the question form and becomes a default that informs him: the generic instance, by P-26 read over the checker. The way not taken, the plain overload, is named with its sources (the compiled run time and `Generator2.fss:73-84`). If the coordinator reads P-26 as not reaching the compiled run time's dispatch, the item stays his question, in the form of section 6.
5. **microGPT.** Neither way changes a model line. Its calls that write static arguments, `array[\RR64\]`, `map[\RR64\]` and `ivmap[\RR64\]` (`explorations/run-c4/src/FlatArrays.fss:14-31`), name declarations that are all generic (`Library/FortressLibrary.fsi:1643-1645`, `:870`, `:1470`). This is by reading.
6. **FACTS.** No entry is wrong. F-405's "a call that writes static arguments stops (R-744)" and F-242's "would stop every fused pair under walk (R-744)" hold until the repair. One fact is handed over in section 5.

## 3. E.skeptic.2 (R-1120)

### What it claims

Rung E's skeptic (`explorations/compile-ladder/rung-boolean-equivalence/SKEPTIC.md:59`): "which list of ASCII names does the parser read, the overview's (`NOTEQUIV`, `NOTSUBSET`, `NOTSUBSETEQ`) or the appendix's?" The review adds: "the overview and the operators appendix disagree, no decision says which, and nothing landed. A question that waits for him, unless the coordinator finds the team's later word (P-26) settles which passage holds; then a repair" (`batch-35b-review.md:61`). As landed, both paths refuse `t NOTEQUIV f`, 'Operator NOTEQUIV is not defined.' (`ProjectFortress/tests/NotEquivShorthandWalk.fss`, with its `.test`).

### The passages

**The overview** (`Specification/preliminaries/overview.tex`, "Rendering"). It opens its table with "Here are some other common ASCII shorthands:" (`:385`) and lists `NOTSUBSET`, `NOTSUBSETEQ` and `NOTEQUIV` as becoming $\not\subset$, $\not\subseteq$ and $\not\equiv$ (`:401`, `:403`, `:405`). It then defers: "A comprehensive description of ASCII conversion is provided in \appref{ascii-unicode}." (`:422-423`).

**That appendix** (`Specification/appendices/ascii-to-unicode.tex:218-224`): "Fortress explicitly provides short ASCII names for many characters, especially ones that programmers might most commonly want. Some characters have more than one short name. For operators, these names are given in \appref{operators}, including the following common ones:". Its table of common operator names lists none of the three. A word that is no short name is compared with the Unicode names (`:321-323`). `NOTEQUIV`, `NOTSUBSET` and `NOTSUBSETEQ` are none.

**The operators appendix** (`Specification/appendices/operators.tex`). Each line gives "any ASCII shorthand or short names for the character" (`:32-36`). It gives `NEQV` for U+2262 (`:452`), `NSUBSET` for U+2284 (`:643`) and `NSUBSETEQ` for U+2288 (`:645`). Where a character has two names, it lists both: `EQV` and `EQUIV` for U+2261 (`:418`). The library chapter names the operator by the same name: "For \EXP{\not\equiv} \see{operator-NEQV}." (`Specification/basic-lib/booleans.tex:263`).

The Working Draft has the same three texts: `Specification-1.0-frozen/preliminaries/overview.tex:549`, `:566`, `ascii-to-unicode.tex` unchanged, and `operators.tex:452`, `:643`, `:645`.

### P-26 and the team's other texts and code

- **The team's latest word is the 2012 restart.** "many non-ASCII operators, including most of the common ones, have \emph{shorthands} specified in \appref{operators}" (`Documentation/Specification/Prose/Language/lexical-structure.tick:585-589`; the file is of May 2012, `37d7e5619`, Steele). The restart names no other list.
- **The parser's operator data**, from which `Operators.java` is generated, gives "not identical to, neqv", "not a subset of, nsubset" and "neither a subset of nor equal to, nsubseteq" beside "identical to, eqv, equiv" (`ProjectFortress/src/com/sun/fortress/parser_util/precedence_resolver/operators.txt:210`, `:352`, `:354`, `:180`). The same lines stand in the trunk's first commit, `72ae6881b` (2007-01-04). They are kept to 2012.
- **The typesetter's table** of 2009 (`31ef2605e`, gls, "Merged old fortify and new fortify") names ≢ "NEQV" and "NEQUIV", ⊄ "NSUBSET" and ⊈ "NSUBSETEQ" (`Fortify/fortify.el:4371`, `:4499`, `:4501`). Only its 2007 rendering rules render `NOTEQUIV` (`:6886`, from `4aa795c31`). Those rules too have `NSUBSET` and `NSUBSETEQ`, not the overview's subset names (`:6983`, `:6985`).
- **Character literals.** The one place that reads the overview's three is the character-literal names of 2009, "Implemented some simple ASCII conversion" (`c60169320`, Ryu): `ProjectFortress/src/com/sun/fortress/parser/Literal.rats:440-442`, in the same rule as `NEQV` (`:305`).

So the overview's three names are in no later text and in no operator table of the team. The overview itself defers to the appendix that names the operators appendix as the place.

### Verdict

**Does not hold.** A decision does say which list holds. The specification's own cross-references make the operators appendix the place of operator shorthands: overview, then the ASCII appendix, then the operators appendix. The overview's table is a summary that defers to it. P-26 settles it the same way: the team's 2012 restart puts operator shorthands in the operators appendix, and the team's parser data and its 2009 typesetter table follow that appendix. The parser is right. The defect is in the overview's text.

### What follows

1. **R-1120 rewritten** (`ledger.py rewrite 1120`; it passes the check):

       | 1120 | the specification's overview gives `NOTEQUIV`, `NOTSUBSET` and `NOTSUBSETEQ` as ASCII shorthands for `≢`, `⊄` and `⊈`, which the operators appendix that it defers to does not give; both paths follow the appendix and refuse `t NOTEQUIV f` for two booleans, 'Operator NOTEQUIV is not defined.' | NEGATIVE-VERIFIED | implementation gap (specification) | `preliminaries/overview.tex`, "Rendering"; `appendices/ascii-to-unicode.tex`, "Converting Restricted Words" | ProjectFortress/tests/NotEquivShorthandWalk.fss | climb batch 35b rung E's skeptic | siblings: R-184. The overview (`Specification/preliminaries/overview.tex:401-405`) defers to the ASCII appendix (`:422-423`), which gives operators' short names by the operators appendix (`ascii-to-unicode.tex:218-224`): `NEQV`, `NSUBSET`, `NSUBSETEQ` (`operators.tex:452`, `:643`, `:645`). The team's 2012 restart puts them there too (`Documentation/Specification/Prose/Language/lexical-structure.tick:585-589`; P-26). The parser follows it (`ProjectFortress/src/com/sun/fortress/parser_util/precedence_resolver/operators.txt:210`, `:352`, `:354`). Repair: the overview's entries revised. Workaround: `NEQV` or `≢`. |

2. **The repair is a text revision**, in the revision form, with P-26 as its decision: the three entries of `overview.tex:401-405` give the appendix's names. It goes with the next batch that edits the specification. The test stays as it is: it asserts the appendix's reading, and its comment already says so. The row closes on that revision's commit with that test.
3. **His list.** `PLAN.md:795` leaves the question form and becomes a default that informs him: the appendix's names, by the text's own cross-references and P-26.
4. **Two points of the same kind, by reading (section 5, "Defects")**: the overview's `XOR` entry, and the character-literal names. Neither is in R-1120's claim. The coordinator can give the first to the same revision.
5. **FACTS.** None wrong, and none to add: the row holds the fact.

## 4. The programs and their output

Each program was run on the main tree's build (`ProjectFortress/build`, stamp of 2026-11-30 07:49) at `0920e46a3b`. The source commits since that build, `a2fdc0b4b` (`NativeArray.fss`, array bounds) and `a02c7396a` (one comment line in `ExportChecker.scala`), do not touch dispatch. Walk was run as `bin/fortress P.fss`. The compiled path was run from `ProjectFortress` as `../bin/fortress compile P.fss` then `../bin/fortress run P`, with the default caches and the prelude. The setup was the skill's: `FORTRESS_THREADS=1`, JDK 25.0.4, 4 CPUs (Intel Xeon @ 2.30 GHz). The files were scratch under `tmp/owed-checks/` and are not committed, so their text is below.

`OwedSargsTop`:

    f(x: ZZ32): String = "plain"
    f[\T\](x: T): String = "generic"
    run(): () = do
      n: ZZ32 = 3
      println("top-level, written ZZ32: " f[\ZZ32\](n))
      println("top-level, none written: " f(n))
    end

`OwedSargsDotObj` (`OwedSargsDotTrait` is the same with `o: Tr = Ob` and `o.m[\ZZ32\](n)`):

    trait Tr
      m[\U\](x: U): String = "generic"
    end
    object Ob extends Tr
      m(x: ZZ32): String = "plain"
    end
    run(): () = do
      n: ZZ32 = 3
      println("dotted at Ob, none written: " Ob.m(n))
      println("dotted at Ob, written ZZ32: " Ob.m[\ZZ32\](n))
    end

| Program | Walk | Compiled |
|---|---|---|
| `OwedSargsTop` | 'top-level, written ZZ32: generic', 'top-level, none written: plain'; rc 0 | 'top-level, written ZZ32:  plain', 'top-level, none written:  plain'; rc 0 |
| `OwedSargsDotObj` | 'dotted at Ob, none written: plain', then 'InterpreterBug ... Don't actually resolve overloading of generic methods yet.' at 14:42-55; rc 1 | 'dotted at Ob, none written:  plain', 'dotted at Ob, written ZZ32:  plain'; rc 0 |
| `OwedSargsDotTrait` | the same InterpreterBug at 14:42-54; rc 1 | 'dotted at Tr, written ZZ32:  plain'; rc 0 |

`OwedSargsStaticTop` and `OwedSargsStaticDot` are the top-level and the `Ob` programs with the generic declaration returning `Any` (`f[\T\](x: T): Any`, `m[\U\](x: U): Any`) and the call bound as `s: String = ...`. Each compile exits 255 with 'Right-hand side has type Any, but declared type is String.' (section 2).

The compiled path prints two spaces because the prelude joins the two strings with one more space. It has no bearing on the result.

## 5. Report items

**Defects.**
- Measured: the compiled run time runs the plain declaration at a call that writes static arguments, at a top-level and at a dotted call, though its checker typed the call at the generic instance (section 4). It has no row yet; the words are in section 2, "What follows", item 2.
- Measured: walk at R-744's form, as the row has it (section 4).
- By reading, no run shows it: the overview's `XOR` entry, "\txt{XOR} & \emph{becomes} & $\oplus$" (`Specification/preliminaries/overview.tex:417`). By the ASCII appendix's own rule, `XOR` is the Unicode name of U+22BB and converts to that character (`ascii-to-unicode.tex:321-323`; `operators.tex:866`). The parser reads it so (`Operators.java:2141`), and the library declares `opr XOR` and `opr OPLUS` as two operators (`Library/FortressLibrary.fsi:2794`, `:2805`). This is a second wrong entry of the same table.
- By reading, no run shows it: `Literal.rats:440-442` makes the character literals `'NOTSUBSETEQ'`, `'NOTSUBSET'` and `'NOTEQUIV'` the characters ⊈, ⊄ and ≢. ASCII conversion applies inside character literals (`ascii-to-unicode.tex:134-137`), and with the settlement of section 3 these words are no short names. So the text would not convert them.

**Sentences of the specification made false.** None: nothing was changed.

**Decisions.**
- L.worker.1 read under P-26. P-26 counts code as a decision where the team "stated its rule in ... the checker". On that ground, the checker's filter (with walk's top-level factory beside it) wins over the code generator's dispatch, which states no rule and contradicts its own checker. The alternative was to treat the team's code as divided and the question as his by P-8. Section 6 holds that form, for the coordinator's routing. No decision of the curator covers the case directly.
- E.skeptic.2 read first by the specification's own cross-references, then by P-26. The alternative was to weigh the overview and the operators appendix as two equal texts. The overview's own sentence at `:422-423` rules that out.
- I ran five small programs, which the brief allows only where a claim needs a run. The compiled path's choice at a top-level call, and the checker's static choice, could not be read with certainty from the code. Each program was run once.

**For FACTS** (the brief does not let me write FACTS):
- *Fact*: the compiled checker types a call that writes static arguments, of a function or a method, only against the declarations whose static parameters take those arguments in number and kinds. A plain declaration of the name drops out, and so does a generic one of another number or kind. Walk runs a top-level call in the same way. The compiled run time still dispatches to the plain declaration (the new row).
- *Limits*: run with one plain and one generic declaration and a type argument. No run with a `nat` argument, with two generic declarations of different kinds beside a plain one, or under `FORTRESS_LIBRARY=one`.
- *The choice that a later worker would get wrong*: taking the compiled path's 'plain' as the language's answer for such a call, as R-744's notes now do, or expecting the checker to type the call at the plain declaration.
- *Defects not fixed*: R-744 and the new row; their repair is in section 2, "What follows", read under P-26.
- *Evidence*: section 4, the 'Right-hand side has type Any' compiles and the six output lines. The checker's code is `Functionals.scala:1741-1746` and `:1894-1919`, and walk's factory is `OverloadedFunction.java:3101-3148`. Commit `0920e46a3b`, build of 2026-11-30.
- *Detail*: section 2 of this file.

**Commands.** None beyond the skill's. The compile of a program outside the tree's test folders took about 5 s, and each run 1 s.

**Rules for the skills.** `references/revival-changes.md`, "Dispatch and overloading", has no sentence for a call that writes static arguments where the name also has a plain declaration. Once the repair lands, it needs one. Until then, a worker meets R-744 and the new row.

## 6. If the coordinator routes L.worker.1 to him: the question, as a decision not taken

**A call that writes static arguments to a name that also has a plain declaration: which declaration runs?**

- *Landed*: under walk, a top-level call runs the generic instance and a dotted call stops (R-744). Compiled, the checker types the call at the generic instance, and the run runs the plain declaration (the new row).
- *Way A, the default*: only the generic instances, at both stages and on both paths. Sources: `overloading.tex:149-151`'s words; the type group's checker of 2009 (`Functionals.scala:1741-1746`, `:1894-1919`); walk's top-level factory (`OverloadedFunction.java:3101-3148`); rung L's landed filter of kinds (`6fcbe62f95`). It changes walk's dotted call, a few lines at `DottedMethodApplication.java:186`, and the code generator's dispatch, whose size is not measured.
- *Way B*: the plain declaration stays a candidate beside the instances, and the most specific runs. Sources: the chapter's applicability rules, which ignore static arguments (`:135-136`, `:191-192`, `:232-234`); the dispatch paragraph (`:312-315`); the compiled run time (section 4); the library's commented call of 2008 (`Library/Generator2.fss:73-84`). It changes walk's top-level factory and its dotted call. The checker's static type stays the generic instance's, which the Return Type Rule keeps above the plain one's.
- *Which keeps today's behaviour*: neither. As landed, walk stops at the dotted call and the two paths differ at the top-level call.
- *microGPT*: no model line changes under either way (section 2, "What follows", item 5).

## 7. Applied

On the coordinator's word, the coordinator took way A for R-744 and this report's reading of R-1120; neither is the curator's question. The record changes landed in the commit after this report's first one:

- **The gap ledger.** R-1257 was added, the compiled run time's dispatch to the plain declaration, in section 5 of the ledger. R-744 and R-1120 were rewritten in section 2's and section 3's words. In the rows, the words "P-26" became the substance in words ("the team's stated rule", "the team's later word"), since a row names no entry, and `R-NEW` became `R-1257`. The new row's notes also give walk's file by its full path.
- **FACTS.** F-433, "A call that writes static arguments reaches only the declarations of its name whose static parameters take those arguments, in number and kinds", is new in "Landed semantics". No entry owned the subject: F-253 and F-405 hold walk's calls that write no static argument and its generic dotted methods.
- **PLAN.** The two items under "Climb batch 35b, listed for his review" are each one line, a default that informs him. Their earlier texts are in `PLAN-history.md`, "The owed checks of climb batch 35b, 2026-12-05".
- **The two points by reading only** (the overview's `XOR`, `Literal.rats:440-442`; section 5, "Defects") have no row. A worker reproduces them.
