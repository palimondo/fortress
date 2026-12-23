<!-- The guard against the full disk was itself a danger to every run beside it; foreseen on 2026-09-17, shown and repaired on 2026-10-08. -->
- 2026-09-17, `explorations/coordinator/batched-climb-review.md`, finding 7: sourcing `env.sh` deleted every `/tmp/fortress*rats`, another agent's live one too.
- 2026-10-08, `explorations/coordinator/process-engineering/testing-practices.md`, practice 4: about 300 sourcings in the transcripts, and no break seen.
- 2026-10-08, `explorations/coordinator/process-engineering/build-efficiency.md`, section 5.5: the break made on purpose: exit 1, "file not found" for a `TemplateParser23.java`.
- Guard: commit 4e0f344216: `env.sh` removes only folders that no live run can use. The stages keep their temporary files in folders of their own: `tools/distance/run.sh`, `tools/checker-count/run.sh`, step 7's driver (`run-subset.sh`, `LADDER_TMP`).
- Left: the gate's sweep by hand under 1 GB free still reaches live folders (`.claude/skills/fortress-repo/references/sources.md:490`: "deletes other live runs' directories too. The skill keeps the step and warns before it.").
