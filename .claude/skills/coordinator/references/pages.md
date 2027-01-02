# Pages for the curator

A page is a text that the curator reads on his phone, or has read aloud to him, and comments on. An Opus worker builds it. Its brief names this part.

**He hears a piece from its start to its end.** He starts the reading with a button, for just the piece that he wants. So each piece makes sense when it is only heard: the matter, then why. Its sentences keep to the style in the coordinator skill's `SKILL.md`, "Talking to the curator", first paragraph. Sources, numbers and pointers stand at the end of the section, where no button takes them in.

**What he finds there is what he needs, and nothing of how it came about.** On a page of changes that is the difference and the reason, in plain facts. What a reader flagged, how a fault was found and what the makers call things is noise for him.

**The look is the one that he knows.** A strange one irritates him.

- A page is made with the Artifact tool. Update it by its URL: a publish without the URL makes a second page. The links stand in the boot note, "Pages". The sources lie in `explorations/coordinator/pages/`. A lost source is rebuilt from the page, with the tool's `read`.
- The revival page, the one that tells where the revival stands, has its source elsewhere: `explorations/coordinator/process-engineering/revival-story.md`, with the rendered `revival-story.html` beside it. `explorations/coordinator/tools/revival-page/update.py` brings its state up to date at a landing, holds its URL as `PAGE_URL`, and writes the copy for GitHub Pages under `docs/revival-story/`.
- House style: the CSS of `https://claude.ai/artifact/FoTnH7KzXt5MtGk3tTcZ8W`. The script for the buttons is the one at the end of `explorations/coordinator/pages/fortress-repo-changes.html`. It puts a button beside the heading of each larger section and one beside each item, and stops before the references. A section's button takes in its items.
- The references stand at the bottom of the section, numbered by item.
- The glossary reads like a dictionary: the term, then a noun phrase with no article.
- "You" on a page is the curator. The session is "the coordinator" there.
- A line that explains the marks is short, such as "Struck: cut. Underlined: added.", or is left out.
- Comments: the ArtifactComments tool lists them in portions, with a cursor, and the newest can be in the last. A comment that he did not send to Claude wakes no session, and counts all the same.
- On every page where changed texts wait for his yes or his look, one rewritten entry or section is one item: its place, the changed sentences with the cut and the added words marked, and the reasons. `explorations/coordinator/tools/record-landing/page.md` has the form whole. When the two pages of skill changes are updated: `references/skill-rewrite.md`, "The method".
