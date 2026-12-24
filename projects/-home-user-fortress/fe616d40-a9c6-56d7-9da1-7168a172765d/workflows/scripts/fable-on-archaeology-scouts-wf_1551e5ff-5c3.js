export const meta = {
  name: 'fable-on-archaeology-scouts',
  description: 'Fable on an open question: what are the archaeology scouts to the workbench and to a memory',
  phases: [{ title: 'Think', detail: 'one Fable 5.1 worker; the coordinator\'s clone answers the same question apart' }],
}
phase('Think')
// claude-fable-5-1 is Fable 5.1; the Agent tool can start only 5.2, so it runs as a workflow of one
return await agent(`An open question from the curator of the Fortress revival (/home/user/fortress), who directs the project by dictating on a phone. Think it through and answer them. A clone of the coordinator answers the same question apart from you; if you meet its answer or the coordinator's own thoughts on this question in the conversation, leave them unread and say so.

Their words, about 14:58 UTC today:
"I don't know how to connect these two dots, but whenever I'm telling you to use an archaeology scout to retrieve the record, what should we do about that on the workbench? That's a valuable data point, to mark these events, and then what those workers do from the transcript, etc. I don't know whether that's a lens, but basically it could be a data point: if we build associative memory and we talk about a topic, then what those archaeology probes have dug up is something that the memory should retrieve. Or what could it be good for? This is an open-ended question."

An archaeology scout is a worker that the coordinator sends into the transcripts, the git history and the record, to find how something came about or what was said.

What to read, as much as you need:
- The workbench: git -C /home/user/fortress show wip/copy-hook:explorations/coordinator/process-engineering/workbench/REQUIREMENTS.md, and DESIGN.md beside it. The building blocks planned on it: /tmp/claude-0/s/942566632896/scratchpad/fable-building-blocks.md.
- Real scouts. python3 /home/user/fortress-workbench-studies/.claude/skills/coordinator/scripts/workbench.py --help prints and searches the conversation, lists workers (--workers DAY), and gives a worker's brief and report (--brief ID, --report ID, --inside ID). Take at least ten scouts from different months: what set each off, what it was asked, where it looked and how long, what it found, what became of the find, and whether the same thing was dug up again later.
- explorations/coordinator/tools/facts-extract.sh 'index:archaeology' in /home/user/fortress for the reports that some of them left.
Change nothing and commit nothing.

Then answer, in plain words to be listened to, no table, no codes, at most 6,000 characters:
1. What such an event is, seen from the workbench, and what it tells that nothing else tells.
2. What it could be good for: the memory, and whatever else you see. For each use one real case from the scouts that you read, and what would have gone differently.
3. What to store, in which form, and what not; what a script can find by itself, and what needs a model.
4. Which of these uses you would build first, and the cheapest way to see whether it is worth it.
5. Where the idea does not carry.
Say in one line at the end how many scouts you read and what share of finds you saw used, dug up twice, or lost.
Your final message is this text, and only this text.`, { label: 'Fable 5.1 on the scouts', phase: 'Think', model: 'claude-fable-5-1', effort: 'high' })