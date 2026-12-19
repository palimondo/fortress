# A document for the curator's yes opens with what it changes: a draft change to the coordinator skill, 2026-12-19

## What the change does

A document that the coordinator links in an ask, or that holds words for the curator's yes, will open with what the change achieves and what it changes in practice, in plain words. Next, it names the options of the ask. The exact words, passage by passage, come last, for checking.

Why: on 2026-12-19 the coordinator linked the draft `script-test-first-2026-12-18.md` in an ask. That draft opened with what was read. Its options were only in the chat message. The curator's words: "I skimmed the draft and it is not human readable. What are you trying to achieve there? What are the options? (Can't find them in the draft)".

This change touches the asks, so it waits for the curator's yes to its exact words. The skill is not changed until then.

## The options

1. Add the new words below to "An ask", after the paragraph that says to link the argument.
2. Add the same words to "Pages" instead, as a bullet after its first bullet.
3. Leave the skill as it is.

The writer recommends option 1. "An ask" is where the coordinator writes an ask and links its document. "Pages" gives the form of a page's items, and a linked document is often a pushed file, not a page.

## The change

Place: `.claude/skills/coordinator/SKILL.md`, "Talking to the curator", "An ask", the paragraph that starts "Give each decision a default" (line 181 at the time of writing).

Current words:

> Give each decision a default, the option that stands unless the curator picks another. Never tell the curator to take it unread: each ask is how the curator learns what the decision changes in the tree. Put the argument in a pushed review under `explorations/reviews/`, and link it. Offer no option that does nothing.

New words: the paragraph stays as it is. After it, add:

> Write a document that an ask links, or that holds words for the curator's yes, in this order:
>
> 1. What the change achieves, and what it changes in practice, in plain words.
> 2. The options of the ask.
> 3. The exact words, passage by passage, for checking.

`explorations/coordinator/tools/skills-lint.py` finds no new hit in a copy of the skill file with this change applied.
