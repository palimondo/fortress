export const meta = {
  name: 'dry-run-c',
  description: 'Dry run, three of three side by side: how many agents run at once in one workflow and in several. Each agent only waits 45 seconds',
  phases: [{ title: 'Wait' }],
}
const F = '/tmp/claude-0/s/942566632896/scratchpad/dryrun/times.txt', RUN = 'C'
await parallel(Array.from({ length: 14 }, (_, i) => () => agent(`A dry run that counts how many agents work at once. Run exactly this one Bash command, load no skill, read nothing, and then answer "done":
echo "$(date +%s) start ${RUN}${i}" >> ${F}; sleep 45; echo "$(date +%s) end ${RUN}${i}" >> ${F}`, { label: `waits ${RUN}${i}`, phase: 'Wait', model: 'haiku', effort: 'low' })))
return 'ended'