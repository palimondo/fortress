<!-- The orientation workflow's queue, update mode, for climb batch 39c: one item for the one held section, "Traits and objects", in the form of explorations/coordinator/review-queue.md, unnumbered, for the coordinator to file or to route. -->

# Queue: climb batch 39c's orientation update

**For the coordinator, before filing.** Since the triage of 2026-11-23, the queue takes only consequential items (`review-queue.md`, header). The item below does none of the things that make an item consequential:

- it reverses no decision of the curator;
- it touches no line of microGPT;
- it chooses among no ways that the record leaves open, since P-60 already decides it.

It concerns two sentences of skill text that the fix round changed, one of which misstates P-60. Its home may be the input list of the orientation's next update or consolidation, not the queue. The coordinator decides.

- **(new). The orientation's `comprises` sentence (P-60) and `override` sentence, as climb batch 39c's fix round rewrote them.** The fix round made two changes in "Traits and objects":
  - **`:40`.** "Unlike Java's `permits`, the clause need not name each direct subtype" became "it need not name a direct subtype that lies below a listed type" (`cold-read.md` item 15). The new words narrow P-60:
    - P-60 lets a trait stand between a closed trait and its listed types (`POSITIONS.md:60`), and such a trait lies above a listed type, not below one.
    - The library's `Integral[\I\]` is one: it stands between `AnyIntegral` and its five listed types (`Library/FortressLibrary.fsi:468`, `:473`; `interpreter.md:71`).
    - The second cold reader took the narrowed rule as its action (`cold-read-2.md:30`).
  - **`:38`.** "To replace one at its own parameter types" became "To replace an inherited declaration at the same parameter types" (`cold-read.md` item 14). That is wording only, and it was held with its section.

  The item:
   - Landed: the skill's "Traits and objects", as on `main` at `8ea78b8dc7`, beside the six sections that install. Default: the skill's text, as held.
   - The other way:
     - Install `:38`'s words alone, after a run of key case 11. That case rests on "`override` widens" (`key.md:180`) and was not run on the new words. The second cold reader asks whether the redeclaration is one of `:21`'s duplicates (`cold-read-2.md:131`, item 10).
     - If the next update wants to answer cold read 1's item 15 at `:40`, it can do so in P-60's own terms, such as "it need not name each direct subtype: a trait may stand between it and its listed types (P-60)". Check that wording against `interpreter.md:71`.
   - Its cost:
     - Under the default, nothing. `:38` and `:40` stay as climb batch 39b installed them. Cold read 1's items 14 and 15, both medium-low, stay unanswered.
     - Under the other way, one quiz round of case 11, and about 40 characters for `:38`, on a part that is 6,942 characters over its budget.
   - Home:
     - `compile-ladder/climb-batch-39c/orientation/judgement.md`, "The verdict for each section", "Traits and objects";
     - `cold-read.md` items 14 and 15, and `:62`;
     - `cold-read-2.md:30` and item 10;
     - `writer-2.log`, the `override` and `comprises` lines;
     - `sources-mapping.md:39-40`;
     - P-60;
     - `interpreter.md:71`;
     - `Library/FortressLibrary.fsi:468` and `:473`;
     - regression `key.md:171-182` (case 11).
   - Needed by: no planned work. The orientation's next update or consolidation reads it. The skill's `:38-40` is right as held.
