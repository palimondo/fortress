<!-- What Claude Code 2.1.358 puts back of our skills after a compaction, and whether the boot can drop the second loading: since 14 December 2026 the copies come back whole, but always as they were last loaded, so 39 of 56 were older than the file; the Skill tool itself holds the file against the copy and sends the text only if they differ, so the boot goes on loading both skills and needs no hook for it. By a clone of the coordinating session, 31 December 2026. -->

# The skills after a compaction: is the second loading needed?

**The question,** the curator's of 31 December: does the app still put back "fragments of the skill only and an outdated version at that", and can the loading at the boot go?

**The answer.** The fragments are gone, the outdated versions are not. The loading stays, and costs next to nothing when a skill is unchanged, because the Skill tool makes the very check that was to be built. So nothing was built.

## What was known

`../skill-reattach-archaeology.md`, of 23 October: the app put back a copy of each loaded skill since August. Each was cut at 20,000 characters, and many loads never reached the list from which it puts them back. A `Read` of the file doesn't change that list. Between 13 and 19 October six boots tried to read a file that the outdated copy still named.

## What was measured

`explorations/coordinator/tools/skills-put-back.py TRANSCRIPT [SINCE]` holds each copy that the app put back, and each text that a new load brought, against the versions of `SKILL.md` in git. It was run on this session from 8 December, on the probe session, and on the 27 workers and headless sessions of this container that were compacted with a skill in hand. Only `coordinator` and `fortress-repo` are counted.

- **Whole.** From 8 to 13 December (versions 2.1.339 to 2.1.346) all 18 copies in this session were cut at 20,000 characters. Since 14 December, 21:49 UTC (2.1.347 to 2.1.358), all 56 are whole, up to 47,000 characters, and so are the six of the probe session and all of the workers'. What changed is not known. The documentation still says that the first 5,000 tokens of each skill are kept (https://code.claude.com/docs/en/skills.md, "Skill content lifecycle", read on 31 December), so it can turn back.
- **Outdated.** The app puts back what the session had loaded and does not look at the file. 39 of the 56 copies were older than the file, in 25 of 28 compactions. 15 were older even than the session's last load. In the case that was looked at, the machine had started again between the load and the compaction (22 December, 10:35 UTC). That this is the cause is a guess.
- **Missing.** At eight more compactions, from 15 to 19 December, neither skill came back, though both had been loaded.
- **A new load** brings one sentence, "was loaded earlier", if the file is as the copy, and the whole text if it isn't. It was right in all 67 loads that followed a copy: 26 sentences, 41 texts. The documentation says that it works so.

## What follows

- **The boot's step 1 stays as it is.** Its reason holds: a copy can be old, and once it was cut. The `BOOT CHECK` of the Stop hook sees the call and not its answer, so it is right in both cases.
- **What the boot pays twice for is a skill that has changed since it was last loaded.** On 31 December both had, and the two loads and the calls beside them took 27.6K tokens. No hook at the boot can spare that, since the old copy stands in the context before anything of ours runs.
- **What could spare it:** load both skills once more just before a compaction that the curator asks for. The coordinator did so once, on 22 October, and it became no rule. The text then falls into the context that is thrown away, and the app puts back the current one. The probe session shows that a load two minutes before is what comes back (10:04 and 10:06 UTC on 31 December). It does nothing for a compaction that comes by itself.
