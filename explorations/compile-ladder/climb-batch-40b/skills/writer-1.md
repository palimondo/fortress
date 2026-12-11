I've brought the `fortress-repo` skill in line with climb batch 40b's landing, in two commits. I installed the orientation update, rewrote the four area sentences the landing made false, and added the inference sentence the judge asked for. The lint passes on every file I changed, and nothing is pushed.

## Commits

- `331632274b`: installs the orientation update in `revival-changes.md`, with its lines in `sources.md`.
- `33f98ee7d6`: brings `compiler.md` and `interpreter.md` in line, with their lines in `sources.md`.

## Sections installed from the orientation

The judge held no section. Two sections changed and five did not. The part is now 20,614 characters, up from 20,488, and still over its budget.

- **"Dispatch and overloading":** The old text said that walk loads a top-level function more specific than a functional method, apart from one case named elsewhere. That was false: within one component, walk now refuses such a function. The line now gives the silent defect only beside a method of `FortressLibrary`. It also says that walk refuses such a function beside a trait of the same component.
- **"Implementation limits":** The old text said "Inference of a parameter's type is not built". That was too wide, because a function expression applied where it stands now takes its parameter's type from its argument. It now says "Inference of a declaration's parameter type is not built." The object expression's sentence is reworded so that it reads one way only.

I changed one installed sentence. The orientation's new sentence in "Dispatch and overloading" was 29 words and failed the lint. I split it in two, using the words that the judge's condition 3 gives:

> Beside a trait of the same component, walk refuses it at load: 'the top-level function is more specific than the functional method'. A pair that another rule refuses keeps that rule's message.

## Sentences changed in the area parts

`interpreter.md` went from 29,748 to 29,579 characters. `compiler.md` went from 47,457 to 47,411.

1. **`compiler.md`, "What the compiled path cannot compile yet":**
   - **Was:** a call could die at run time with `IllegalMonitorStateException` where an object extends a generic trait at a tuple or arrow type. That defect is fixed.
   - **Now:** "A tuple or an arrow type as that static argument compiles too, and a generic dispatch that reads it runs."
   - **Ground:** F-268 and F-481, row R-1300.
2. **`compiler.md`, "The checker's gaps", the "Inference:" bullet:** this sentence is new.
   - **Why:** the narrowed sentence in "Implementation limits" no longer covers function expressions. The admission names this bullet as the home of that case, so I added it here.
   - **Now:** "A function expression's untyped parameter takes its type from an expected arrow type. Applied where it stands, as `(fn x => x + 1)(3)`, it takes it from its argument. The checker refuses that form where a grammar's template wrote it (ledger R-1441)."
   - **Ground:** rows R-1428 and R-1441, F-58 and F-493. I checked the claim in `Functionals.scala:2403-2414`.
3. **`interpreter.md`, "How walk evaluates a program":**
   - **Was:** `fn (u: ZZ32): RR64 => 8` answers the `ZZ32` 8. Walk now converts the body.
   - **Now:** "A numeral body converts, also in a function expression."
   - **Ground:** F-341, row R-1384.
4. **`interpreter.md`, "What walk checks", the list of pairs that keep the team's check:**
   - **Was:** the list left out two kinds of pair that walk now reads on declared domains:
     - two functional methods of generic traits;
     - such a method beside a declaration without static parameters.
   - **Now:** "a pair that is neither two generic declarations nor a generic one beside a plain one. Here a generic trait's or object's functional method without static parameters of its own counts as a generic declaration;"
   - **Ground:** F-486, row R-1424, and `OverloadedFunction.validOnDeclaredDomains`.
5. **`interpreter.md`, "What walk checks", the bullet on a top-level function more specific than a functional method:**
   - **Was:** walk loads such a function, except in one generic case. That was false. This is the judge's condition 2, and it removes the contradiction with the installed orientation.
   - **Now:** "Beside a functional method of `FortressLibrary`, it loads a top-level function, plain or generic, more specific than the method. A call that both fit runs the method (ledger R-1425). Beside a trait of the same component, it refuses such a function: 'the top-level function is more specific than the functional method'. A pair that another rule refuses keeps that rule's message." The checker's two sentences that follow are unchanged.
   - **Ground:** F-486 and F-318, rows R-1385 and R-1425.

## Data lines already true or not placed

- **The two `revival-changes.md` lines (`:19` and `:122`):** the orientation install already made these true.
- **The changed decisions (P-17 and P-185):** no skill sentence rests on the cut words, so nothing changed.

Every other line in the data was placed.

## Choices and decisions not taken

- **The lint split:** I installed the orientation word for word, then split the one sentence above.
  - **Alternative:** keep the 29-word sentence and explain the lint hit.
- **Where a functional method fits in the pairs list:** I counted a generic trait's functional method without its own static parameters as "a generic declaration".
  - **Alternative:** list the three new kinds of pair one by one. That reads more exactly but is longer.
  - In both versions, a pair with a generic method that has its own static parameters stays unclear, as it was before.
- **The new bullet still sits under "Walk departs from the rules".** The refusal within one component is no longer a departure; I kept it there as the contrast to the library case.
  - **Alternative:** move that refusal to the "It refuses:" list.

## Points for the coordinator

- **Departures to add, with no owed item:** the admission's item 3 also lists departures for `interpreter.md`. They are R-1446, R-1395, R-1445 and walk's half of R-470. My data did not ground them, so I added nothing.
- **Other admission items outside this task:** these also have no owed item, so I did not make them.
  - Item 6: `compiler.md` should state that compiled dispatch goes through a first supertrait (R-1457, F-490).
  - Item 7: `build-and-caches.md:35` says "The library and microGPT import no DSL grammar". The APL program imports one, so that sentence is false.
  - Item 8: the parts' rows that this landing closed or opened.
- **R-342's scope:** probes saw the refusal within one component with a filled cache too. R-342's ledger claim and `interpreter.md`'s R-342 paragraph still say the refusal appears only on an empty cache.
- **Walk beside a non-library component's trait:** what walk does beside a trait of another component of the program, one that is not the library, is not known. One probe settles it.
- **`key.md`, case 23:** in the regression key, case 23's **Skill** quotes old words of `:19` and `interpreter.md:90`. The file is modified and not committed, and I did not touch it.
- **A fault of the data (C107):** the review stage's grep for R-1300 missed `compiler.md:88`. That is about how the review checks the skill, not about the tree.
- **No other skill is affected:** no sentence in another skill names these rows or the cut words.
---
session 83ed9093-1a5f-4f65-9a49-25560f9c1832 turns 39 cache writes 74926 reads 2759919 output 17380 labels {'ephemeral_1h_input_tokens': 74860, 'ephemeral_5m_input_tokens': 0}
