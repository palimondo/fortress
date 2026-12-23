<!-- Why the two suites never run at once: their shared folders, named when the tracks were made, with no incident on record. -->
- 2026-08-21, commits 4b1e500ca9 and e0f550094e. `explorations/test-suite-speedup.md`: "The two targets share the same `test-caches` root, so they must run sequentially". The same document: the cache layer has no lock, and a jar is written in place, not to a second name and then renamed.
- Today: `build.xml:1287` and `:1544`: each suite deletes the whole of `ProjectFortress/test-caches` when it starts; `:1325` and `:1551`: each deletes `ProjectFortress/test-tmp` when it ends. `ant testSpecData` (`:1473-1498`) writes its temporary files into the same `test-tmp`.
- 2026-09-17, `explorations/coordinator/iteration-cost.md`, D-T5: the two at once priced at a floor of 445.9 s against 583 s, a saving of 29 s in practice, and refused, since both use the same folders and four tracks filled four cores.
- No run of both suites at once in one tree was found in any review, record or transcript that was searched.
- The skill's source map gives the same reason and no event: `.claude/skills/fortress-repo/references/sources.md:110`.
