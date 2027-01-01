# The decision record: a member states its condition itself

The full reasoning behind the amendment of 31 December 2026 in `Specification/appendices/changes.tex`, "Conditional extension" (`revival-conditional`). The passage is `Specification/basic/trait-parameters.tex`, "Where Clauses".

## Original

The Working Draft of February 2011 has no such paragraph. The revival's text before this change, at `d1bbbfa4ca`, `Specification/basic/trait-parameters.tex:455-462`:

```latex
The constraints hold while the entry itself and the declaration's
members are checked, as if they were in the
declaration's own \KWD{where} clause.
The rest of the declaration holds at every instance and is checked
without them: its static parameters, an object's value parameters, its
own \KWD{where} clause, its
\KWD{throws} clause and contract, its \KWD{excludes} and \KWD{comprises}
clauses, and the other entries of its \KWD{extends} clause.
```

and in the paragraph on size conditions, lines 435-441:

```latex
A member of a trait or object whose own size condition is false at an
instance does not exist at that instance: none of its declared types is
formed there, and a call of it there is a static error.
So in an object \EXP{W\llbracket\KWD{nat}\;b\rrbracket} with a method
\EXP{\VAR{low}()\COLON W\llbracket{}b-1\rrbracket \KWD{where} \{b > 0\}},
the instance \EXP{W\llbracket{}0\rrbracket} is made, and \VAR{low} cannot be
called on it.
```

## New text

`Specification/basic/trait-parameters.tex:448-485`. The entry alone is checked with its constraints holding, and the members are in the list of what is checked without them. One paragraph after it says for a trait constraint and for a size condition alike what a member's own clause means: the member is checked with it, and does not exist at an instance where it is false. The sentence on sizes and its example moved there. It says two things that the sentence on sizes left out: such a member neither implements nor overrides a method at that instance.

## What was wrong

Every member was checked with the entry's condition holding, and every member was there at every instance. So a member could be called where the condition fails, and its body then did what the check had allowed only under the condition: `lt` of a list of functions compared two functions. That is a hole in the type system, and no repair of the checker alone closes it. The text has to say either that such a member is not there, or that its body is checked without the condition.

## The ways

- **(a) A member that redeclares only what the conditional entries bring is there under their condition, and is checked under it.** Every other member is always there. No text of the team's has this rule. It takes away members that need no condition: a `size` that answers a constant, or an `isEmpty` that calls it. A method that is added to the conditional supertype takes the method of its name from every subtype, at each instance where the condition fails.
- **(b) Every member is there only where the condition holds.** The specification's own list refutes it: its `=` stands outside the condition, so that a list of pairs is compared element by element.
- **(c) The text as it was.**
- **(d) Every member is always there and is checked without the condition, unless its own `where` clause states it.** The curator chose this one on 31 December 2026.

## Why (d)

- It is the team's form. `Specification-1.0-frozen/appendices/internal-document.tex:418-480`, "`where` Clauses on Methods", writes conditions on a trait's own parameters at the member, in three traits: `opr SQRT(self): RationalValueTimesSqrt[\magnitude\] where { NOT negative }` in `IntegerValue[\bool negative, nat magnitude\]`, and `coercion[\nat b\](x: BinaryLinearSequence[\b,n\]) where {T extends BinaryWord[\b\]}` in `LinearSequence[\T extends Object, nat n\]`.
- The specification read a member's size condition so already. The text counts a boolean constraint among the size conditions now, since the team's example `where { NOT negative }` is one.
- What a type has at an instance can be read off its declaration, member by member.

The price is that a member which needs the entry's condition repeats it. In the gated programs that was 23 members and one field, and in the two libraries none.

## What follows from it

- **An override.** A member that does not exist at an instance overrides nothing there, so the inherited method is the one that the instance has. The same holds for an abstract member with a clause: where its clause fails, there is nothing to implement.
- **A field** has no `where` clause in the grammar, so a field whose initial value needs the condition becomes a getter.
- **A constraint whose bound names a static parameter of the member itself,** as `T extends BinaryWord[\b\]` above, is decided at the call, where `b` is known.

## A reversal

To go back to (c) opens the hole again. To go to (a) or (b), the paragraph on a member's own clause can stay, and the sentence that lists what is checked without the condition loses the members. Route C: the same.
