// Trial 4 (../NOTES.md, section 9): does an agent that a stop had cut read its corrected file again, and leave a running command
// alone? One agent, with the paragraph of batch-roles/every-role.md that asks it to.
//
// 1. cp <main tree>/explorations/coordinator/batch-roles/every-role.md <dir>/every-role.md, and write "Your word is one." into
//    <dir>/role.md. Launch: Workflow({scriptPath: '<this file>', args: {dir: '<dir>',
//    wait: '<the tree that holds it>/explorations/coordinator/tools/wait.sh'}}).
// 2. When <dir>/log exists, wait 20 seconds, so that the agent waits. Stop the run.
// 3. Write "Your word is two." into <dir>/role.md. Resume with resumeFromRunId and the same args.
//
// It holds if the agent returns the word two, and if <dir>/starts.txt has one line: the command was not started again.
// Run on 23 December as wf_b94094a6-d57: it holds.
export const meta = {
  name: 'trial-cut',
  description: 'One small agent, stopped in a wait: does it read its corrected file again, and start nothing twice?',
  phases: [{ title: 'Trial' }],
}
return await agent(['Read these two files whole. With this message they are your instructions:', '',
  '- ' + args.dir + '/every-role.md', '- ' + args.dir + '/role.md', '',
  'You are the only agent of this small trial. Your task has two steps. Load no skill for it.', '',
  '1. Start this command, detached: nohup bash -c \'( date >> ' + args.dir + '/starts.txt ; sleep 90 ; echo done ) > ' + args.dir + '/log 2>&1; echo EXIT=$? >> ' + args.dir + '/log\' >/dev/null 2>&1 &',
  '2. Wait for it with ' + args.wait + ' ' + args.dir + '/log, alone in its message, with a Bash timeout of 300000 ms, again and again until it shows the line EXIT=. Then return your word, and nothing else.'].join('\n'),
  { label: 'cut', phase: 'Trial', model: 'opus' })
