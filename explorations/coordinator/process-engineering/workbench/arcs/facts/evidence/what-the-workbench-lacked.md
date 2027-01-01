# What the workbench lacked for the arc on FACTS

`E`, `K`, `W`, `A` are the programs as the brief names them.

## 1. It could have told me, and I had passed it over

**In episodes that I had read and cited.** The loss came while shortening, when I kept steps and dropped refusals.

- The cut of 24 November, run without a yes: `E --text 11-24-facts-grew-back`.
- The 48 other faults that the sharper check found: `E --text 12-25-record-landing-cost`.
- A fact in hand is not heeded, 5 of 17: `E --text 09-27-mission-briefings`.
- Rules of work leave FACTS for the skills: `E --text 12-04-what-goes-into-the-record`.

**In episodes that `E --on` had listed and I had not opened.** I took them for the matter of the boot, or of the curator's orders.

- The weeks of starts without the record, and the fair pair of 12 in 28 and 22 in 25: `E --text 11-02-light-and-full-boots 11-16-boot-and-skill-parts`. I had taken 33 in 192 from a later episode that retells it.
- Instructions lose orders when they are rewritten: `E --text 12-25-orders-lost-from-the-texts`.

**In messages that I had read.** I took them for details.

- The curator refused limits of length: `K --topic 'length limit of an entry' --who curator`. I had asked whether the limit worked, and not whether it is still allowed.
- 12 of 35 facts shaped later work, the shares of the growth, and the line numbers that came back: `W 2026-12-25T16:34 2026-12-25T21:10 --who coordinator --grep fact`.

**By commands that I had not used so far.**

- What the limit did for each rung: `W --trail FILE FROM TO --all`. I had read only its daily sums, and wrote "two days later 300K". That misled, since no batch had landed in the five days before.
- The order to consolidate that went out on 2 November: `W --origin 'Run it on FACTS before each batch launches'` names the commit that dropped it.
- A test already keeps a repair's fact out: `git show a5a2c8e23f`. I had cited the message about this commit and not opened it. `W --file-at FILE TIME` gives an instruction as it stands.

**For the brief of the next writer:**

1. Open every episode in the first group of `E --on`, or say in a line why not.
2. For each point that "works", search for the curator's later word on it.
3. Before you write "nobody has tried", read today's instruction with `W --file-at`.
4. Take a number from the episode of its own day.
5. At the end, go through the cited episodes once more for what was refused, and see whether the arc says it.

## 2. It could not tell, or only by hand

- **Which episodes an arc leaves out.** Smallest remedy: `A --unused FILE` prints the first group of `E --on` without those that the arc cites. It would have shown the three episodes that I had not opened.
- **Episodes by their kind.** `E --list` ends with kinds, such as "rule lost in a rewrite (8)". `E --on` with these words finds none. Smallest remedy: let `--on` search the kinds too.
- **How often a pattern stands in a file over time,** such as entries with a line number. The talk gives three values. Smallest remedy: `W --trail FILE --count REGEX`, a number for each day.
- **New, longer and removed entries apart.** `--trail` gives one sum. A reader had to count by hand that new facts brought most of the growth after 4 December and that old ones grew as well. Smallest remedy: split each day's sum by the entries' numbers.
- **The life of one fact.** The record's own tool has it, `facts-extract.sh 'history:F-35'`, and `W --named F-35` points there. I was not allowed to run it here. What is missing is only a word in the brief.
- **Counts that somebody made once with care.** Examples are the faults of rungs with and without a fact in the briefing, and five texts of the clarity workflow that its judges held back. The talk has such counts in round words or not at all, and `K --figures` reads only the talk. Smallest remedy: a lens `counts`, a line for each count in a report, with what was counted, of how many, by whom, its limits and its path.
- **What is in force today.** No lens says it, so a remedy that was replaced looks alive. Smallest remedy: a field `today` for each remedy in `known`, with the file that holds it.

## 3. What only the arc has, or what INDEX would not have led to

- **The words behind a fault.** The curator read "earns" as a condition, the workers as a duty. The report on this lies among the evidence files of 25 December. By the readers, INDEX does not name these singly.
- **What the curator was not told:** that the landing does not consolidate, and that the facts had left the briefings.
- **A false fact that cost a batch.** INDEX has the case under runs of workflows, and not under facts.
- **Who began a thing.** The starts without the record began with an order of the curator's for one time, on 20 October.
- **The false Σ of August** as the first fact that proved wrong, before the file existed.
- **For each step, whether it began from what was known.**
- **No figure that had been taken back.** The report repeats that eleven workers had never opened the facts. The coordinator took that back at once (`c11448d5-e9a6.1`), and the episode says so. So the arc does not have it.

## 4. What I did not do

I did not count anew what the readers and the check had counted. Where the arc gives a figure, it is the one that an episode, a message or the trail holds. The growth for each rung I added up myself, from the lines of `W --trail --all`, over 4 rungs before the limit, 12 under it and 14 after it.
