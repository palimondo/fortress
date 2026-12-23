// Trial 1 of the rebuilt batch workflow (../NOTES.md, "What only the Workflow tool can show"). Four small agents, in the shape
// of the merged tree: a first one, then one that runs long, and beside it two short ones, one after the other.
//
// 1. Launch it: Workflow({scriptPath: '<this file>', args: {dir: '<an empty folder>'}}), after writing the line
//    "Return the word one." into <dir>/role.md.
// 2. When <dir>/record.txt exists, stop the run. The long agent is then cut, and so is the second short one if it has begun.
// 3. Write "Return the word two." into <dir>/role.md. Resume with resumeFromRunId and args {dir: the same, resumed: 1}.
//
// It holds if, on the resume: "disk" runs again, since its message has a new number; "record" comes back from the journal,
// though "gate", which had started before it, runs again; "gate" returns the word two.
export const meta = {
  name: 'trial-resume',
  description: 'Four small agents: does a resume replay a finished one beside a cut one, with a corrected file and a changed first message?',
  phases: [{ title: 'Trial' }],
}
const n = (args && args.resumed) || 0
const small = (label) => ({ label, phase: 'Trial', model: 'haiku', effort: 'low' })
const disk = await agent('This is check ' + (n + 1) + ' of the run. Return the word disk and that number. Run no command.', small('disk'))
const gate = agent('Run the command: sleep 100. Then read the file ' + args.dir + '/role.md and do what it says.', small('gate'))
const record = await agent('Run the command: date >> ' + args.dir + '/record.txt. Return what the file then holds.', small('record'))
const review = await agent('Run the command: sleep 60 ; date >> ' + args.dir + '/review.txt. Return what the file then holds.', small('review'))
return { disk, gate: await gate, record, review }
