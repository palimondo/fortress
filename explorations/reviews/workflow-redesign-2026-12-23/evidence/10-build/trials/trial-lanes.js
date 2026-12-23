// Trial 3 (../NOTES.md, section 9): may a resume have another number of lanes? Three rungs of two small agents each, in lanes as
// the batch script makes them. The first worker is the slowest, so the skeptics start in another order than the workers.
//
// 1. Launch: Workflow({scriptPath: '<this file>', args: {dir: '<an empty folder>', lanes: 3}}).
// 2. When <dir>/done.txt has five lines, or after 40 seconds, stop the run: the skeptic of A is then at work, all others are done.
// 3. Resume with resumeFromRunId and args {dir: the same, lanes: 1}.
//
// It holds if only "skeptic:A" and "last" work after the resume, and <dir>/done.txt then has seven lines.
// Run on 23 December as wf_7733766f-67f: it holds.
export const meta = {
  name: 'trial-lanes',
  description: 'Three rungs of two small agents, in lanes: does a resume on another number of lanes replay the finished ones?',
  phases: [{ title: 'Trial' }],
}
const small = (label) => ({ label, phase: 'Trial', model: 'haiku', effort: 'low' })
let free = args.lanes
const queue = []
const inLane = async (work) => {
  if (free > 0) free--
  else await new Promise(resolve => queue.push(resolve))
  try { return await work() } finally { const next = queue.shift(); if (next) next(); else free++ }
}
const say = (what, seconds) => 'Run this one command: sleep ' + seconds + ' ; echo ' + what + ' >> ' + args.dir + '/done.txt. Then return the word ' + what + '.'
const rungs = await pipeline([['A', 12, 60], ['B', 1, 1], ['C', 5, 1]],
  ([id, s]) => inLane(() => agent(say('worker-' + id, s), small('rung:' + id))),
  (worker, [id, , s]) => inLane(() => agent(say('skeptic-' + id, s) + ' The worker returned: ' + worker, small('skeptic:' + id))))
const last = await agent(say('last', 1) + ' The rungs returned: ' + rungs.join(', '), small('last'))
return { rungs, last }
