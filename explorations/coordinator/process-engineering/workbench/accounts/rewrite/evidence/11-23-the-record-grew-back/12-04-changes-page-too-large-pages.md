# The page "Worker skill changes", 4 and 5 December 2026

## The days, before the account was opened

**What the page is.** It shows the curator each landed change of the `fortress-repo` skill that they have not yet read. By the form of that time an item held its section's new text whole, with the old words struck through, and its reason. An item leaves only when the curator says that they have read up to it. If a later change touches the passage of an unread item, it is folded into that item. The curator had last read there on 22 and 23 November. Ten of the curator's comments from those two days stood open in their threads. They had been answered in chat on 23 November (833127c6-ed3d), and P-180 and climb batch 35 came from them.

**What brought it up.** On the evening of 4 December two of the curator's rules landed in both skills. A worker (adbd3b37f638e9e59) was to put them on the pages. It updated the page of skill drafts. It did not publish the page of `fortress-repo` changes, which had 790 KB, about 280K tokens. The Artifact tool counts a page that another session published as viewed only when every line of it was read, and the worker could not read that much. It built version 42 by a script and left it in the scratchpad. The coordinator reported this in two sentences and held the fix back behind another question (ae14f8c2-732c, 22:03). It named the fix again as the next ask on the 5th (636dac36-9967, 5b67eddb-28e9).

**The choice.** The curator asked at 11:10 what was the matter with the page and what the options were (af85e8c2-94c8). The coordinator gave three (2cd376aa-cc0d):
1. Freeze the page at its link and start a new one with the waiting items.
2. The curator names an item up to which they have read, and the next update drops the rest.
3. Each item shows only the changed sentences, not the section.

It recommended the first: about 100K tokens, nothing lost, "every later update stays small". Of the third it said that the page would shrink but keep growing. The curator answered "1." (af37499d-1e5a, 11:19).

**What was done.** A worker (a84b912df31af598b) published "Worker skill changes 2" with items 216 and 218 to 221. It numbers on from the old page and links it. The source went from the scratchpad into the repository, `explorations/coordinator/pages/fortress-repo-changes.html`, and the boot note's line "Pages", from which the landing's page stage takes the link, was changed (4fab5e3f2e). Item 222 followed at noon (c33682c936).

**The last exchange.** In the evening the curator asked whether there was a backup of the old page, or a changed workflow, and what became of the accumulated log (ad5eb569-0eb8, 19:49). The coordinator answered: neither. The old page stays readable at version 41, the new one goes on, and only the boot note's line changed (a5144ce3-7710).

**What came of it.** The new page did not stay small. The same evening the updates after climb batches 36b, 37 and 37b folded their changes into items that stood unread on the frozen page, and so brought those items over (40527945-70cf). The source had 29 KB at 11:28, 145 KB that night, 354 KB on 7 December and 761 KB on 13 December. What helped was near to option 3. On 7 December the curator asked for the diff alone, in a comment on the page of skill drafts (e807707a-8845). On 8 December they found the new page "extremely verbose and hard to review" (75120dd3-9579). A fixed frame with short reasons then cut it from 761 to 365 KB on 13 December, every diff kept (5b22bade-9ac6). On 26 December it was at 789 KB again.

**What was not said to the curator in those days:**
- The number was wrong. "221 items", of which "217 have piled up", are the items' numbers. The page held about 176 (the description of version 41).
- The page could have been updated. "No worker can hold 280K tokens" fits the evening's worker, which was refused a second part of the file as too much for its context. But on the morning of the same 4 December another worker (a5c4326c49782a669) had published version 41 of this page without reading it whole. The tool refused its publish, showed the differences line by line and counted the page as viewed with that. The evening's worker did not try to publish.

**For whoever takes this over.** A page that shows unread changes grows with what is unread and with the size of an item. A fresh page changes neither. Look first at what an item holds, and at whether the reader still comes to the page. Keep the source in the repository.

## The account against the days

Read after the page above was saved: `episodes/12-04-changes-page-too-large.yaml`. It keeps to what the coordinator told the curator in two messages (2cd376aa-cc0d and a5144ce3-7710). What they say, it gives correctly. Its faults are those of the two messages, and what lies outside them is missing. The weightiest first:

1. **It shows the remedy as one that worked, and it had failed by the same evening.** "worked" says that the changes of three landings went on the new page. It does not say how: the workers folded them into items that stood unread on the frozen page, and brought those items over (40527945-70cf; reports of a5b62ec586fa6ed64, a21b6e1a306b43da1 and a9f1073b87353ba57). The page went from 5 items to 38 and from 29 KB to 145 KB within the day, and to 761 KB by 13 December. "open" says that nothing keeps the page from growing in the same way. That is right and better than silence, but it reads as a risk, where it was a fact. A reader with a page too large would freeze it and begin anew, and have the same page a week later.

2. **It argues the reader out of what helped.** "not_taken" gives the coordinator's reason against items that show only the changed sentences, and leaves it standing. The curator asked for just this two days later on the page of skill drafts (e807707a-8845), and the coordinator made it the rule for both pages (3e76915c48). The fixed frame of 13 December, with short reasons, halved the page and kept every diff (5b22bade-9ac6). This lies after the account's days, but without it the field misleads. One sentence would do. That the page would still grow was also right: it had 789 KB again on 26 December.

3. **"Too large for any worker to load" is wrong, and so is the rule under "wrong".** The Artifact tool asks that every line be read before a page of another session is published anew. It has a second way: it refuses the publish, shows the differences, and then counts the page as viewed. By this way a worker (a5c4326c49782a669) published version 41 of the same page at 10:23 on 4 December, having read only parts of it. The evening's worker had the merged file ready and never tried. For the reader who was not there this is the most useful single fact, since the update itself was not blocked. The reader who was there does not know it either, since nobody told the curator.

4. **Withdrawn.** This point said that ten comments of the curator's went unanswered into the freeze. That was wrong: only their threads on the page were open. The coordinator had answered them in chat on 23 November (833127c6-ed3d), and the account of 23 November on the taught workarounds tells what came of them. The account here lacks nothing on this.

5. **The numbers are wrong.** "It held 221 items" and "217 had come since": these are the numbers of the items. The page held 176 (the description of version 41), from 42 to 217, and the four that waited were not on it. Nor had all come since the last reading: the curator commented on item 42 on 23 November. The account took this over from 2cd376aa-cc0d. It changes no decision, but somebody who checks it will trust the rest less.

6. **It does not say who chose.** "done" tells the freeze as an event. The coordinator offered three ways and recommended this one, and the curator answered "1." (af37499d-1e5a). The curator's question of the evening, whether the old page was backed up and what became of the log (ad5eb569-0eb8), is missing too. Only its answer is there. It shows that the choice had not been clear to the curator, and it is what somebody who was there would remember.

**What it has better than my page.** "matter" says in two sentences what the page is for, and that the skill's changes land without waiting for the curator. Mine leaves the second out. "why" puts the two causes, items that leave only by the curator's word and items that carry a whole section, side by side and at once. It is also much shorter. Nothing in it is foreign to these days.

**Would somebody who was there find the days again?** Yes, the talk of 5 December: the size, the three options, the freeze, the line of the boot note. They would miss their own question of the evening.

**What would somebody with the like work do differently because of it?** They would keep the page's source in the repository, and they would know that a page grows when items leave only by the reader's word. They would also freeze and begin anew, believe that this had worked, and pass over shorter items. The first two help. The rest leads to the same trouble again.

**Grade: 3.** It is true to the talk and easy to read. It is not yet of use as advice, because of points 1 to 3.

**What in its build brought this about.** Its sources (`from`) are five messages, all of them the coordinator's but one, the curator's "1.". No worker's report, no size of the file from git, and nothing after the evening of 5 December is among them. So the coordinator's untested statements ("no worker can hold", "221 items") became the account's facts. The field "worked" asks whether the remedy was carried out, and nobody has to ask whether the trouble came back. The field "not_taken" keeps a reason as it was given on the day, with no place for what became of the option later.
