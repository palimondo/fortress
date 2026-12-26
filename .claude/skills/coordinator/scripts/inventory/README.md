<!-- The inventory of the talk: how the hooks take it, by whom it is read, what it costs, what it found in its first runs, how to see that it works and what to do if not. -->

# The inventory

A fresh session reads the talk between the curator and the coordinator since the last inventory, with the reports of the workers, and holds it against the files. It lists what stands open: a question without an answer, an order not carried out, a promise, a trouble that somebody named. Each comes with its home, the place in the files that makes somebody take care of it, or "none". What has no home comes back at every inventory until a file holds it.

The curator asked for it on 26 December 2026: such a look "after compaction or a long break". They had asked for it by hand seven times that month.

- `inventory.py`: the program. Its header has the calls, by hand and as a hook.
- `reader.md`: what the reader is asked. `session.md`: what the coordinator is told, in four parts that lines of `---` divide.
- `test.sh`: the hooks with a made-up reader. It costs nothing and takes 20 seconds.

**When.** `.claude/settings.json` registers it. PreCompact starts the reader, also SessionEnd at a `/clear`. SessionStart hands the list to the new context. At the curator's first message after three hours without one, UserPromptSubmit runs it beside the turn, and the list reaches the session after some 50 seconds.

**What it costs.** The reader is Sonnet without tools. For a night or a day of talk it read 230,000 to 300,000 characters, took 45 to 55 seconds, and cost 25 to 30 cents at list price. That comes to three or four in a day, and the program takes no more than twelve.

**What it found.** In the night from 25 to 26 December, 25 things open, 20 of them without a home. A run over the same night named most of the same things again, in other words. In the day before it, 18 things, 14 without a home, among them the planner's missing record and the leftovers that nobody had written down. About one in five has a home after all, by the replay over December: the reader sees only what changed in the files. So the program looks up each home that the reader names, and for a thing without one gives the lines of the lists that hold its words.

**If something fails.** The hooks say nothing. `~/.claude/inventory/` has a file for each inventory, and `failed` with the errors. `inventory.py --log` shows when the last one was. The next one begins where the last one ended, so a failed run loses nothing.

**What to watch at a new version of Claude Code.** The hook at the curator's message relies on `asyncRewake`: it runs beside the turn, and exit code 2 wakes the session. Without it, exit code 2 would hold the message back. Tried on 2.1.358. A finding arrives as a `<task-notification>`, which the hook itself takes for no message of the curator's.
