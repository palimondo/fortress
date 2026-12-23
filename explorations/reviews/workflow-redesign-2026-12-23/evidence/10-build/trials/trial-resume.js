// Trial 1 of the rebuilt batch workflow, in its second form (../NOTES.md, section 9): run on 2026-12-23 as wf_86f37543-f81. Four
// small agents in the shape of the merged tree. No message changes between the launch and the resume. The first form, run
// wf_b7b5f21e-cc3, had a number in the first message, which another argument raised at the resume: every agent worked again.
//
// 1. Write "Return the word one." into <dir>/role.md. Launch: Workflow({scriptPath: '<this file>', args: {dir: '<dir>'}}).
// 2. When <dir>/record.txt exists, stop the run. The long agent is then cut, and so is the second short one if it has begun.
// 3. Resume with resumeFromRunId and the same args.
//
// What came out: "disk" and "record" came from the journal, though "gate", which had started before "record", had no result.
// "gate" and "review" went on.
export const meta = {
  name: 'trial-resume',
  description: 'Four small agents: does a resume replay a finished one beside a cut one?',
  phases: [{ title: 'Trial' }],
}
const small = (label) => ({ label, phase: 'Trial', model: 'haiku', effort: 'low' })
const disk = await agent('Return the word disk. Run no command.', small('disk'))
const gate = agent('Run the command: sleep 100. Then read the file ' + args.dir + '/role.md and do what it says.', small('gate'))
const record = await agent('Run the command: date >> ' + args.dir + '/record.txt. Return what the file then holds.', small('record'))
const review = await agent('Run the command: sleep 60 ; date >> ' + args.dir + '/review.txt. Return what the file then holds.', small('review'))
return { disk, gate: await gate, record, review }
