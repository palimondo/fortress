<!-- The brief of the Opus worker that updates the curator's two pages of skill changes after the night's skill changes have landed: the page of fortress-repo changes and the page of skill drafts. -->

# The pages of the skills' changes, updated

Read `explorations/coordinator/overnight-2026-12-02/briefs/00-common.md` first. Tier: Opus, effort high. You update and publish two pages; you commit nothing.

## The problem

The curator follows every change to the two project skills that bind the work on two pages, claude.ai artifacts that he reads on a phone and listens to with iOS Speak. A page holds only the landed changes that he has not read, so that no change lands unseen while he is away. Tonight three kinds of change landed in the skills, and your launch message names the commits that bound them:

1. **The citation form.** The rewrite of row citations (from the commit before it, G1, to its landing, G2) changed every citation of a gap-ledger row in the skills from the form "row N" to `R-N`, and nothing else. Give it one item per skill: what changed, how many passages, two examples, and the reason: the curator's decision of 2026-12-01 that a row is cited as `R-307`, as an entry is cited `F-87`, so that a search finds every citation of a row.
2. **The splits' repoints.** Tonight's splits of rows that held several defects repointed some citations in the skills (G2 to the splits' last commit). One item per skill: each passage repointed, the old row and the new, and the reason: one defect per row.
3. **The skill writer's changes**, landed from its branch: one item per change, by the form below. Its reports are the `result` fields of the JSON files in `/home/user/fortress-skills/tmp/skill-writer/`, and the cold readers' reports are `/home/user/fortress-skills/tmp/overnight/skills/cold-read-*.md`. A change that waits for the curator's yes did not land: its draft is in `/home/user/fortress-skills/tmp/overnight/skills/drafts.md`, and it goes under "Proposed changes" on the page of skill drafts.

Separate the three kinds by their commits: `git log --format='%h %s' <G1>..HEAD -- .claude/skills/`.

## The pages

- The page of `fortress-repo` changes, https://claude.ai/artifact/4MiaAx2EmfK59E8d4DP9J3 . Its brief is `explorations/coordinator/tools/record-landing/page.md`: follow it, with this brief's commits in place of a batch's, and with this difference: its source in the coordinating session's scratchpad (`/tmp/claude-0/-home-user-fortress/fe616d40-a9c6-56d7-9da1-7168a172765d/scratchpad/fortress-repo-page/page.html`) may be older than the published page; read the published page by its URL, and build on the newer.
- The page of skill drafts, for the `coordinator` skill, https://claude.ai/artifact/9tX3rwtAgYHgbu8XZQtNhr (its source of 2026-11-24 in the same scratchpad, `skill-drafts-page/page-2.html`; the same caution). Its form: the `coordinator` skill's `SKILL.md`, the part "**Pages.**" of "Talking to the curator", and `references/skill-rewrite.md`, "The method", step 7. It has two sections, "Landed changes" and "Proposed changes".

Before you change either page, read every comment thread on it, resolved ones included, sent to Claude or not, with the ArtifactComments tool (a deferred tool: load it with ToolSearch, `select:ArtifactComments`), page by page of its listing. A comment that says the curator read the page up to an item drops that item and every older one, as step 7 says.

Publish each page by its URL, never without it. Write each page's source under `/home/user/fortress/tmp/overnight/pages/`. If a publish is refused, or you have no Artifact tool, leave the source there and say so.

## Your final message

For each page: the URL, the version that the publish gave, the source's path, the items added and dropped, the newest word of the curator's that he read up to an item, with its time, and every other comment of his, quoted with its item and time.
