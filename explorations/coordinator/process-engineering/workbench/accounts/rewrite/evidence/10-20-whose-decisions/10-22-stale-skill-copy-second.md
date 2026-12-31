# The boot after a compaction, 2026-10-22 to 10-23: my page from the days

Written before the account was opened. Times are UTC.

**What brought it up.** The coordinator had just been compacted at 16:38 on 10-22 and had booted light at the curator's word (c46c827b-7546), although the hook that fires after a compaction asked for the full boot. A light boot leaves FACTS, POSITIONS and INDEX unread. At 22:48 the curator wanted it in the skill as a mode of their choosing (76055bf8-6942). At 22:52 they asked how to make sure that the core of the worker skill, `fortress-repo`, loads before the core of the `coordinator` skill (baec8dc4-89a1).

**The order of the two skills.** No front-matter field makes one skill load another (4c7313ef-fb8c). The coordinator first wrote the prerequisite into the coordinator skill's own text and tested it with a headless boot (`617b0d94c`, d62ebf7b-eb4d). The curator objected at 23:05: inside that skill it is too late and only wastes tokens, because a model gives a glossary another meaning when it is loaded in the reverse order (12be11b5-9eb3). So the sentence moved into the skill's description, which every session sees before it loads anything (`0cbb4f5c9`, 37890d14-3613).

**The read errors.** At 23:08 the curator asked for the root cause of several boots that had tried to read `boot.md` (1915a740-1e1c). They took it for a wrong spelling of `BOOT.md`. It was another file: `references/boot.md`, a part of the coordinator skill deleted in the rewrite of 10-13. After each compaction Claude Code puts back a copy of a skill as the Skill tool last loaded it. The hook had the boot open the skill with Read, which does not renew that copy, so the version of 10-13 17:14 came back each time and named the deleted part. I count the same six failed reads, 10-13 22:54 to 10-19 21:15. A warning in the hook on 10-14 (`d2d12a1ec`) had treated the symptom: three of the six reads came after it. The fix (`4f2257485`, fdcde563-76a8): the hook has the boot load `fortress-repo`, then `coordinator`, with the Skill tool. The coordinator also loaded both once before the compaction, so that already the next copies were current.

**What else went out of the boot.**
- The step "`CLAUDE.md`, then this file": both are in context by then. The curator had to point it out, angrily (de2705ba-20ab; `3c8ee2acc`, `a38d1cd9c`).
- The second, stale copy of the boot list in `explorations/coordinator/README.md`. `CLAUDE.md` now names the two skills in order (`91461011e`, 4e43128f-fd87, yes at 01470a1c-c04e).
- `get_session` as the model check, 6K tokens for one field. `tools/model-now.sh` reads it from the transcript (`db2b751b1`, `404599414`; 0d7ffd79-cba7, 69d961ab-8510).

**What the boot costs.** After the compaction of 23:20 the curator saw 102K before their first message, where about 90K had been usual (65146d6e-5183.1). Measured, the full boot added 242K: INDEX 89K, FACTS 84K, POSITIONS 26K, boot note with held list and PLAN's first section 18K, the two skills 17K, `get_session` 6K (8b1203e0-c714). The coordinator first blamed two guides loaded in the last window, then took that back: the list of re-attached skills lasts for the whole session (91be042c-2857). The first call had gone from 93K to 110K, partly by a longer summary (27K to 38K) and partly by the copies (46K to 82K characters).

**The way out that was dropped.** The curator thought of `/clear` in place of `/compact` (b5ed7c1d-a555). The coordinator favoured it and began a hook for it, which the permission check refused (6e7e0496-9997). The curator then said that they did not want to switch, only to win back context, and asked for a scout on whether the behaviour was new (86e55264-cb35).

**What the scout found** (`3a7adac8f`, `skill-reattach-archaeology.md`; c5f8871e-2777). It is old: first seen 08-19, in 103 of 139 compactions. Each copy is cut at 20,000 characters, and a skill once on the list never left it within a session. The jump on 10-22 came from the evening's own fix: the stale coordinator copy of 4,751 characters became a current one of 20,000, and `fortress-repo` joined. So the larger start is the price of current copies, and the full load is still needed because the copies are cut. Not explained: 31 of 41 skill loads never reached the list.

**Where it ended.** The boots of 10-22 23:21, 10-23 01:42, 10:03 and 18:43 all loaded `fortress-repo`, then `coordinator`, with the Skill tool. At 08:24 on 10-23 the curator settled that preparing a batch takes the full boot, since the briefs cite the record (afa7760d-e676). Open: whether the boot reads INDEX whole or only its last 60 lines, about 80K tokens a boot (883c1fc6-aba2). Beside it, the evening made the curator impatient with a coordinator skill that grows by its own rules (071bd3d3-bd0a), and until they decide who may change it, the coordinator changes nothing there without their yes (d1ccb502-8f36).

# The account held against the days

I read the account after the page above was saved, and then checked its claims that went beyond my page. I found nothing false that would mislead a reader. In the one point where the two differ, the account is right and my page is wrong.

## Where the account is better than my page

- **The repair did not make the copies current for good.** My page says that the bigger start is "the price of current copies". The account says that the copies put back on 10-23 at 01:21, 08:29 and 18:42 were still those loaded on 10-22 at 23:11. I looked at the attachments in the transcript, and it is so. All three copies of the coordinator skill hold the step on `CLAUDE.md` and the old `get_session` check. The copy of 23:20 and the one of 10-24 04:37 hold them too. This is the most useful finding of the account, because neither the coordinator's message (fdcde563-76a8) nor the commit `4f22574857` knows it. Both say that loading with the Skill tool keeps the copy current.
- **Why the first three boots failed although the hook said to load the skill.** The hook of 10-13 said "load the coordinator skill", and only the one of 10-14 said to open it with Read. The coordinator's own explanation that evening had Read in use from the start. The account corrects this without saying so.
- **How a boot is tested without a compaction.** My page only mentions the tests. The account says how they were made, what they cost and what went wrong with them, so that somebody can repeat one.
- **When to boot light.** It gives the size after a light boot (155K) beside that of the full one, and the reason for the full boot before a batch.

## What the account lacks or could do better, the weightiest first

1. **What to do about the copies stands late and is never said as advice.** The course ends its passage on `boot.md` with the hook changed "so that the copies put back would be new ones". Somebody who stops there takes away that the Skill tool renews the copy. That it does not do so reliably comes five paragraphs later, in the part `copies`. The sentence that a reader needs, "What makes the boot right is that it loads the present text itself", is the last but one there. The headline has the same fault: it gives the repair and not its limit. One clause in the course and one in the headline would mend it.
2. **What loading any skill costs is not drawn out.** The account says that a skill once put back comes again at every later compaction. It does not say that this holds for skills that have nothing to do with the boot. The guides for page design and for workflows came back in this session every time, about 37K of the 82K characters. The coordinator had first said that they came only from the last window, and took it back (91be042c-2857). A coordinator who reads this would think before loading a large skill once in a long session.
3. **The finding on the later copies has no source.** The list `from` names for `copies` only two messages of the coordinator's, and neither holds it. It rests on the `invoked_skills` attachments in the transcript at the three times. Without that note, a later reader who finds the opposite in the commit message cannot tell which to believe.
4. **`/clear` is left at what the coordinator supposed.** That it empties the list of copies was unconfirmed when it was proposed. The scout then found it in the code of the installed version 2.1.309. The account has "would save some 50K tokens" and does not say which it is. This matters to somebody who takes up `/clear` again.
5. **A small thing for the one who was there.** The curator took `boot.md` for a wrong spelling of `BOOT.md`, and asked in those words. The account says only that boots "had failed to open a file `boot.md`". The mix-up of the two names is what one would remember, and a later reader could fall into it as well.

Nothing in it is foreign to the matter. It rightly leaves out the evening's quarrel over brief files and evidence folders, and keeps of it only the promise that touches changes to the boot.

## The three things

**Would somebody who was there find the days again?** Yes. The course follows the evening in its order, with the curator's objections as the turns: too late inside the skill, `CLAUDE.md` read for nothing, `get_session`, `/clear` declined. The anger is toned down to "objected" and "annoyed", but what it was about is kept.

**What would somebody with the like work do differently?** They would put an order between skills where it is read before the load, in the description, `CLAUDE.md` or the hook, and not inside the skill. They would load the skills anew at each boot and trust no copy that Claude Code puts back. They would look for a deleted part in an old copy before they blame a spelling. They would test a change of the boot with a headless session that has its own session ID. They would not trust that one load with the Skill tool renews the copy, if they read as far as `copies`.

**Grade: 4.** It is correct and complete in what matters, and it goes beyond what the people in the talk knew.

**What in its build brought the shortfalls about.** The course tells the evening as it was understood that evening, and the later finding was put into a part of its own. So the course still carries the belief that the finding overturns, and nothing at that place points on. The same split leaves the advice to be drawn from three parts, `copies`, `test` and `outcome`, by a reader who first goes through seven paragraphs of course.
