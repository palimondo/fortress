# What a booting coordinator loads, and in what order

The curator asked whether the hook that fires after a compaction states the order of loading correctly: the `fortress-repo` skill and its parts before the `coordinator` skill and its parts. A Sonnet worker read the hook's text in `.claude/settings.json`, the coordinator skill's section "The boot", the `fortress-repo` skill's section "The parts" and `BOOT.md`, at `13de8727f`, and reported the order as the text gives it. Its answer, as written:

Sources: .claude/settings.json (SessionStart, matcher "compact"); coordinator SKILL.md "The boot"; fortress-repo SKILL.md "The parts"; BOOT.md.

1. Order of loads at a boot:
(a) fortress-repo SKILL.md, unconditional. Boot: "After a compaction, before step 0, load `fortress-repo`, then this skill, with the Skill tool."
(b) coordinator SKILL.md, unconditional, after (a), same sentence. Its description says: "Read `.claude/skills/fortress-repo/SKILL.md` first, before you load this skill, if it is not in your context".
(c) Step 0: model-now.sh, then the transcript backup check.
(d) Step 1: positions-facts.sh slices, then POSITIONS.md whole.
(e) Step 2: PLAN.md, first section.
(f) Step 3: BOOT.md, then the held list.
(g) Step 4: git log --oneline -15.
(h) Step 5, conditional: "If the boot note says that a batch runs, load `references/batch.md` and read what its 'While it runs' names."
(i) Step 6, unconditional: "Load `references/delegating.md`, `references/record.md` and `fortress-repo`'s `references/records.md`."
(j) Step 7: check-index.sh. Step 8: calibration check, only after a compaction and if the curator is not away.
Other: FACTS and INDEX stay unread except FACTS at a batch landing, or the "full boot" at the curator's word.
The "after a compaction" wording means (a) and (b) are stated as a post-compaction pre-step; the numbered steps themselves are "at session start and after each compaction".

2. The boot names one fortress-repo part, `references/records.md`, in step 6. That is after the coordinator main file and after boot steps 0 to 5. It comes in the same step as the coordinator's own parts delegating.md and record.md, listed after them. fortress-repo's "The parts" says "Every task needs `records.md`". Its other parts are loaded "that your task touches".

3. Under the text, the fortress-repo main file is loaded before the coordinator main file. The named fortress-repo part, records.md, is loaded after the coordinator main file. It is also after the boot's steps 0 to 5, and (listed last) after the coordinator parts delegating.md and record.md. It is before neither. batch.md, if loaded, comes before it.

4. The hook says to boot: "load the fortress-repo skill, then the coordinator skill, with the Skill tool, so that each is its current version and the worker skill's core comes first". It then says to follow "The boot, step by step", and "read each part from disk before its work". It is silent on records.md and on parts. The boot section is silent on the hook's "core comes first" wording. It also does not mention loading fortress-repo's parts except records.md at step 6. The two agree on main-file order. BOOT.md lists no skills or parts, only "Boot by the `coordinator` skill's section 'The boot', every step."

5. Reasons given: the coordinator description says "this skill builds on its terms". The hook says "so that each is its current version and the worker skill's core comes first". fortress-repo's description says to read the coordinator skill "after this file". No reason is given for placing records.md late in step 6.
