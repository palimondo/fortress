<!-- The text of the page "C5 by Fable", which build.py beside this file sets around explorations/run-c5/fable/src/MicroGpt.fss: the opening, then one note for each block of the file, drawn from the report's section 3 ("What changed against C4 and C5"). Written 2026-12-08. -->

<!--
The markup, read by build.py:
  @intro Title          the opening section
  @block N-M | Title    a block of the file, lines N to M, with the note above it; the blocks together hold every line
  @refs                 the section's sources, at its bottom; the Select button leaves them out
Paragraphs are separated by a blank line; "- " starts a list item. Inside a line: `code` is Fortress code in the
three notations, ``word`` stays as typed, **strong**, [text](address).
-->

@intro How to read this page

This page shows Fable's microGPT whole: the running form, [MicroGpt.fss](https://github.com/palimondo/fortress/blob/main/explorations/run-c5/fable/src/MicroGpt.fss), 76 lines in order. The running form is the text that walk runs and the compiled checker accepts.

The control at the top switches the code between three notations, as in the [microGPT walk-through](https://palimondo.github.io/fortress/microgpt/):

- **Typeset** is Fortify's rendering, the form of the specification and the team's papers. A long line scrolls sideways inside its box.
- **Unicode** is the file as it is typed.
- **ASCII** is the same file on a plain keyboard. It is the specification's ASCII conversion read backwards: ``⟦ ⟧`` become ``[\ \]``, ``·`` becomes ``DOT``, ``θ`` becomes ``theta``. Where the Unicode has no space beside a word, an ``&`` joins the word to its neighbour, so ``x&DOT&x`` converts back to ``x·x``.

Comments and strings stay as typed in every notation. Each block starts with the file's own comment, where it has one. The note above a block says what changed against C4 and C5. C4 is the flat microGPT that the walk-through explains. C5 is the shorter rewrite of C4 made earlier today, in three variants. The notes come from section 3 of [Fable's report](https://github.com/palimondo/fortress/blob/main/explorations/run-c5/fable/REPORT.md).

The sizes are static parameters of `Gpt`. A `nat` parameter is a size that the type carries. `d` is the width of a row (16), `n` the positions of a document (16), `H` the heads (4) and `c` the width of each head (4), `V` the tokens (27). `B` is the documents of a batch, and `s` the number of weights.

@block 1-13 | The header and the imports

The comment says what the file holds: one layer of a transformer, its gradient written out by hand, and Adam.

The sizes are single letters, as the library names its own sizes, such as `nat n` and `nat m`. C5 keeps Karpathy's names, from `nEmbd` to `vocabSize`. Here they would stand 67 times.

`ArrayAlgebra` is the library candidate that this model stands on. It adds the operators and the kinds of matrix that the model needs beyond the library.

@refs
- Report, section 3, "What changed against C4 and C5": "The sizes are single letters". Section 2 for the library candidate.

@block 15-16 | The constants

The hyperparameters have their Greek names: `ε` for the norm, `η0` the first learning rate, `β1` and `β2` Adam's two decay rates, `εA` the small number in Adam's quotient. `steps` is the number of steps over which the learning rate falls to 0.

Adam computes its own learning rate from `η0`, `steps` and the step `t`, in `η(t)` at the end of the file.

The two paths name the corpus and the folder of the starting weights.

@refs
- Report, section 3, "What changed against C4 and C5": "Adam updates m, v and θ where they are, and computes its own learning rate from t".

@block 18-22 | The norm and the softmax, and their adjoints

`rmsn` scales a row so that the mean of its squares is about 1. `sm` is the softmax: it turns a row of scores into weights that are positive and add up to 1. An adjoint carries a gradient back through its function: it takes the gradient at the output, `dy`, and gives the gradient at the input.

The two adjoints take their arguments in one order, `rmsn'(dy, x)` and `sm'(dy, p)`. C4's are `rmsn_b(dy, x)` and `sm_b(p, dy)`.

`⊙` is the element-by-element product: each element times the element at the same place. C4 and C5 write `×`. The specification gives `×` between two vectors to the cross product.

`s` is a size, and `(x·x)/s` reads it as a number.

@refs
- Report, section 3, "What changed against C4 and C5": "The two adjoints take their arguments in one order" and "⊙ for the element-by-element product". Section 1, principle 3, for the cross product.

@block 24-27 | The model object and its weights

`Gpt` takes the five sizes as static parameters. The line `run` at the end of the file writes them once. No other line writes a number for a size.

`θ0` loads all the weights as one vector of `2 V d + n d + 12 d d` numbers: the nine matrices, row by row, in the order of the names. At these sizes that is 4.2K numbers.

The short form leaves out the type of the field: `docs = corpus⟦n,V⟧(corpusPath)`. The short form is the text that the language should allow.

@refs
- Report, section 3, the sizes after the model text, and "How the short form differs", the field of `Gpt`.

@block 29-35 | The step: the batch and the weights

`step` is the model. It gives the loss of the documents `b` at the weights `θ`, and the gradient.

`docs[b]` gives the batch: three selections and the validity. C5 calls `corpus.tokens(b, 0)`, `corpus.tokens(b, 1)`, `corpus.valid(b)` and `corpus.positions(b)`.

A selection is a matrix of 0s and 1s with one 1 in each row. Row `i` of `tok` is row `k[i]` of the identity matrix, where `k[i]` is the token of row `i`. `pos` does the same for positions, and `tgt` for the next tokens. `vm` marks which rows count in the loss.

The weights are a chain of windows into `θ`. `wte = window⟦V,d⟧(θ)` is the first, and each `next` starts where the window before it ends. C5's chain needs a second trait, `Cut`. Here `next` is a method of the window, so that trait goes.

@refs
- Report, section 3, "What changed against C4 and C5": "docs[b] gives the batch", "An embedding is a product by a selection" (the selection) and "The layout is a chain of windows".

@block 36-40 | The heads and the mask

The heads are rows. C4 and C5 cut the activations into one plane of `n` by `c` for each document and head: an array of rank 3, with its own product, transpose, sum and quotient.

Here `h` reshapes the matrix instead. A reshape keeps the numbers in their order and reads them in another shape. With `d = 16` and `c = 4`, a row of 16 becomes 4 rows of 4, one row for each head. `u` puts them back.

So attention is one product of matrices, `q k^T`, over all the rows. The mask keeps each row to its own head, `(i - j) MOD H = 0`, its own document, `i ÷ (n H) = j ÷ (n H)`, and the past, `j ≤ i`. A masked score is `-(10.0^10)`, so it is exactly 0 after the softmax. The values are the planes' values.

The whole rank-3 vocabulary goes: ten declarations, 1.7K characters of C5's arrays file and 0.9K of its api, for one `reshape`. The cost is in run time: each product of attention does `B H` times the multiplications, 4 times at one document.

The short form writes `h(m)` and `u(m)` without the parameter's type.

@refs
- Report, section 3, "What changed against C4 and C5": "The heads are rows"; "How the short form differs", the functions of `step`. Section 7, item 1, for the cost.

@block 41-46 | Forward

An embedding is a product by a selection: `x = tok wte + pos wpe`. For each row, `tok wte` takes the row of `wte` for that row's token. C4 and C5 write `gather(wte, ids)`. A selection has its own product, the gather, as the diagonal matrix has its own.

Juxtaposition is the product of matrices: `x1 wq^T` is `x1` times the transpose of `wq`.

`mr = 0 MAX m0` is the rectifier: each element below 0 becomes 0.

The running form writes `sm⟦V⟧` in the line of `p`. The short form writes `sm`, and the size is inferred.

@refs
- Report, section 3, "What changed against C4 and C5": "An embedding is a product by a selection"; "How the short form differs", the line of `p`.

@block 47-55 | Backward

Each line computes the gradients of one forward line, from the last line to the first.

`signum mr` is the derivative of the rectifier. `mr` is `0 MAX m0`, so its sign is 1 where `m0 > 0` and 0 elsewhere. C4 and C5 write `(m0 > 0.0)`, a comparison that gives an array of 0s and 1s. In Fortress, `>` gives one Boolean.

The gradients of the two embeddings are `tok^T dX` and `pos^T dX`, and the gradient of the loss starts from `p - tgt`. C4 and C5 write `onehot(ids, N[\vocabSize\])` and pass a size at each call of `onehot`.

The step returns the loss and the gradient as one vector, laid out as `θ` is.

@refs
- Report, section 3, "What changed against C4 and C5": "signum mr for the derivative of the rectifier" and "An embedding is a product by a selection".

@block 57-66 | Training

`train` runs five steps, one document each. `0 θ` is a vector of zeros as long as `θ`.

Adam changes `m`, `v` and `θ` where they are, so the loop keeps no copies of them. C4's and C5's Adam returns three new vectors, and the loop declares three mutable vectors, `p`, `m` and `v`, to hold them.

The loop prints no time. Walk's speed is not judged.

`println "step " t " loss " loss` juxtaposes text and numbers, as the team's own programs do.

@refs
- Report, section 3, "What changed against C4 and C5": "Adam updates m, v and θ where they are" and "The loop prints no time". Section 1, principle 13, for the juxtaposed text.

@block 68-73 | Adam

Adam updates `m`, `v` and `θ` where they are, with `:=`, as the team's numeric programs update their arrays. `m[:] := β1 m + (1 - β1) g` writes every element of `m`.

It computes its own learning rate, `η(t)`, which falls in a straight line from `η0`. C4's and C5's flat Adam returns three new vectors.

The short form updates `θ` with `-=`. Walk refuses that line, so the running form writes `:=` and repeats `θ` on the right.

@refs
- Report, section 3, "What changed against C4 and C5": "Adam updates m, v and θ where they are"; "How the short form differs", the line of `adam`. Section 1, principle 12.

@block 75-76 | The run

`run` writes the five sizes, once: `d = 16`, `n = 16`, `H = 4`, `c = 4`, `V = 27`. Every array carries them in its type from there.

The running form passes the quick check against C4 under walk, 14 of 14. Its five training losses are C5's, digit for digit.

@refs
- Report, section 1, principle 5, and "In short", "Values".
