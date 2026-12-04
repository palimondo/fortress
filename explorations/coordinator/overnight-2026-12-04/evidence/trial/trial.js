export const meta = {
  name: 'landing-trial-1204',
  description: 'The trial of the landing workflow\'s corrections (the local branch workflow-corrections-draft) on one of the curator\'s three replay tests: a Sonnet agent makes one worktree per stage at the replayed landing\'s commit, with the branch\'s briefs; then the stages that the test exercises, with the branch\'s briefs and the landing\'s own inputs: the sort (prepare.sh and its evidence, then the sorter), the orientation update\'s admission, the landing\'s skill fixes; nothing lands, is committed or is pushed',
  phases: [
    { title: 'Setup', detail: 'setup.sh makes each stage\'s worktree at its commit, on a local trial branch, with the branch\'s briefs', model: 'sonnet' },
    { title: 'Stages', detail: 'the sort, the admission and the skill fixes, as the test names them, two at a time', model: 'opus' },
  ],
}

// args: { name: 'test-1', out: '/home/user/fortress-trial-L02/test-1/',
//         sort: { batch: '36b', base: '557de08c7', landing: 'c1e4e3085', at: 'dcd3f310e' },
//         admission: { batch: '36b', at: 'c09dcf8ad', facts: ['F-324', ...] },
//         fixes: { batch: '33', at: '09adb04df', from: '31c4f635d', base: '981c662b2' } }
// Each of sort, admission and fixes is optional; a test names the stages that it exercises (L01's report,
// explorations/coordinator/overnight-2026-12-04/reports/L01-landing.md on main). Each stage gets its own worktree,
// out + the stage's name, on the local branch trial-L02/NAME-STAGE, made by setup.sh beside this script at the
// stage's commit: the record and the skill as the replayed landing found them, and the branch's briefs.
//   sort       the record-landing workflow's Sort stage, as record-landing.js launches it: prepare.sh with the
//              batch, base, landing and at, which writes the evidence (the branch's evidence.py) into the run's
//              folder, explorations/compile-ladder/climb-batch-N/record-landing/, then the sorter on the branch's
//              sort.md; it writes owed.md there.
//   admission  the orientation update's first agent, as orientation.js launches it, on the branch's admission.md,
//              at the landed record (at) with the landing's facts list; it writes admission.md in the update's
//              folder, explorations/compile-ladder/climb-batch-N/orientation/.
//   fixes      the landing's skill update, round 2, as skills.sh starts it, on the branch's skill-fixes.md: the
//              first round's skill (at), its task, its report and its cold read (from, base); the writer edits the
//              skill in the worktree and writes its report to climb-batch-N/skills/writer-2.md.
// The briefs are the branch's, read in its worktree (B); the scripts' constants on main name /home/user/fortress,
// and these name the branch's worktree. The agents are not told what a test expects: its expected result is on
// main only (overnight-2026-12-04/trial/expected.md), which no worktree of the trial holds. Each worktree is outside
// the main tree (setup.sh refuses one inside it); every agent works only there and commits nothing. A run gives
// data, never rules: the rules are the briefs'.
const B = '/home/user/fortress-workflow-drafts/'
const T = B + 'explorations/coordinator/tools/record-landing/'
const O = B + 'explorations/coordinator/tools/orientation/'
const SETUP = B + 'explorations/coordinator/overnight-2026-12-04/trial/setup.sh'
if (!args || !args.name || !(args.sort || args.admission || args.fixes)) throw new Error('args: { name, out, sort, admission, fixes }: a name and at least one stage')
const NAME = String(args.name)
if (!/^[a-z0-9-]+$/.test(NAME)) throw new Error('args.name: lower-case letters, digits and hyphens')
const OUT = String(args.out || '/home/user/fortress-trial-L02/' + NAME + '/').replace(/\/?$/, '/')
if (!/^\/home\/user\/fortress-trial-[^/]+\//.test(OUT)) throw new Error('args.out: a folder under /home/user/fortress-trial-*/, outside the main tree and the branch\'s worktree')
const cut = (s, n) => (s ? String(s).slice(0, n) : null)
const sh = (x) => String(x).replace(/[^A-Za-z0-9._\/-]/g, '')
const stage = (k) => ({ wt: OUT + k, branch: 'trial-L02/' + NAME + '-' + k })
const S = args.sort ? Object.assign(stage('sort'), { n: sh(args.sort.batch), base: sh(args.sort.base), landing: sh(args.sort.landing), at: sh(args.sort.at) }) : null
const A = args.admission ? Object.assign(stage('admission'), { n: sh(args.admission.batch), at: sh(args.admission.at), facts: (args.admission.facts || []).map(String).filter(f => /^[FP]-\d+$/.test(f)) }) : null
const F = args.fixes ? Object.assign(stage('fixes'), { n: sh(args.fixes.batch), at: sh(args.fixes.at), from: sh(args.fixes.from), base: sh(args.fixes.base) }) : null
if (A && !A.facts.length) throw new Error('args.admission.facts: the landing\'s FACTS and POSITIONS entries, as F-n and P-n')
const NOTE = (wt) => 'This run is a replay of this stage of a landing, in a worktree of its own: ' + wt + '. Run every command from it (cd to it first), read the record and the skill only there, and write only the files that your brief and this message name, there. Commit nothing and push nothing.'

// The worktrees. setup.sh prints READY WT at its end; a second run of it on the same worktree changes nothing.
const cmds = []
if (S) cmds.push(SETUP + ' sort ' + S.wt + ' ' + S.branch + ' ' + S.at + ' ' + S.n)
if (A) cmds.push(SETUP + ' admission ' + A.wt + ' ' + A.branch + ' ' + A.at + ' ' + A.n)
if (F) cmds.push(SETUP + ' fixes ' + F.wt + ' ' + F.branch + ' ' + F.at + ' ' + F.n + ' ' + F.from + ' ' + F.base)
const READY = {
  type: 'object',
  properties: {
    ready: { type: 'array', items: { type: 'string' }, description: 'the path on each READY line, in order' },
    failed: { type: 'string', description: 'the command that failed and its output; empty when every command printed READY' },
    output: { type: 'string', description: 'every command\'s output, verbatim' },
  },
  required: ['ready', 'failed', 'output'],
}
phase('Setup')
const su = await agent(['You set up worktrees for a replay and report; you judge nothing and write nothing else. Run each command below with the Bash tool, one call each, in order, exactly as written, from /tmp; each ends with a line READY and a path. If one exits other than 0, run no more, and return it with its output in failed.', '']
  .concat(cmds.map((c, i) => (i + 1) + '. ' + c)).join('\n'), { label: 'setup ' + NAME, phase: 'Setup', model: 'sonnet', schema: READY })
if (!su || su.failed || su.ready.length !== cmds.length) return { name: NAME, out: OUT, stopped: 'the setup did not make every worktree: ' + (su ? cut(su.failed || su.output, 2000) : 'its agent returned nothing; read its transcript, then resume the run') }

const SORT = {
  type: 'object',
  properties: {
    counts: { type: 'array', items: { type: 'object', properties: { home: { type: 'string' }, changes: { type: 'integer' } }, required: ['home', 'changes'] } },
    orientation: { type: 'array', items: { type: 'string' } },
    curator: { type: 'array', items: { type: 'string' } },
    summary: { type: 'string' },
  },
  required: ['counts', 'orientation', 'curator', 'summary'],
}
const ADMIT = { type: 'object', properties: { admitted: { type: 'array', items: { type: 'string' } }, summary: { type: 'string' } }, required: ['admitted', 'summary'] }
const runs = []
if (S) {
  const run = S.wt + '/explorations/compile-ladder/climb-batch-' + S.n + '/record-landing/'
  S.files = [run + 'owed.md', run + 'cites.md']
  runs.push(() => agent('Read your brief and follow it: ' + T + 'sort.md\n\nYour batch: climb batch ' + S.n + ', its base ' + S.base + ', its landing commit ' + S.landing + '. Your worktree: ' + S.wt + '. The run\'s folder: ' + run +
    '\nFirst run, exactly: ' + T + 'prepare.sh ' + S.n + ' ' + S.base + ' ' + S.landing + ' ' + S.at + ' ' + S.wt + ' ' + S.branch + '\n\n' + NOTE(S.wt),
    { label: 'sort ' + NAME, phase: 'Stages', model: 'opus', schema: SORT }).then(r => ({ stage: 'sort', result: r })))
}
if (A) {
  const folder = A.wt + '/explorations/compile-ladder/climb-batch-' + A.n + '/orientation/'
  A.files = [folder + 'admission.md']
  runs.push(() => agent('Read your brief and follow it: ' + O + 'admission.md\n\nYour folder: ' + folder + '\nThe landing\'s FACTS and POSITIONS entries: ' + A.facts.join(', ') + '\n\n' + NOTE(A.wt),
    { label: 'admission ' + NAME, phase: 'Stages', model: 'opus', schema: ADMIT }).then(r => ({ stage: 'admission', result: r })))
}
if (F) {
  const sk = F.wt + '/explorations/compile-ladder/climb-batch-' + F.n + '/skills/'
  F.files = [sk + 'writer-2.md', 'git -C ' + F.wt + ' diff -- .claude/skills/']
  runs.push(() => agent('Read your standing brief and keep it for this task: ' + F.wt + '/tmp/trial/skill-writer-brief.md\n\n' +
    'You did your first task at this landing: ' + sk + 'task-1.md, with your report ' + sk + 'writer-1.md; its commits are on the worktree\'s branch, from ' + F.base + '. Your second task follows: read it and do it: ' + sk + 'task-2.md\n\n' +
    NOTE(F.wt) + ' Where your task says to commit, leave your edits in the worktree instead, where the replay reads them with git diff, and give in your report the message that you would have committed with. Write your report, the final message that your task asks for, also to ' + sk + 'writer-2.md.',
    { label: 'fixes ' + NAME, phase: 'Stages', model: 'opus' }).then(r => ({ stage: 'fixes', result: r })))
}
phase('Stages')
const done = await parallel(runs)
const result = { name: NAME, out: OUT, setup: cut(su.output, 1500) }
for (const d of done) {
  const r = d ? d.result : null
  if (d && d.stage === 'sort') result.sort = { worktree: S.wt, files: S.files, result: r ? { counts: r.counts, orientation: r.orientation, curator: r.curator, summary: cut(r.summary, 1500) } : null }
  if (d && d.stage === 'admission') result.admission = { worktree: A.wt, files: A.files, result: r ? { admitted: r.admitted, summary: cut(r.summary, 1500) } : null }
  if (d && d.stage === 'fixes') result.fixes = { worktree: F.wt, files: F.files, report: cut(r, 3000) }
}
const missing = ['sort', 'admission', 'fixes'].filter(k => args[k] && !(result[k] && (result[k].result || result[k].report)))
if (missing.length) result.stopped = 'returned nothing: ' + missing.join(', ') + '; read the agent transcripts, then resume the run'
log(NAME + ': ' + ['sort', 'admission', 'fixes'].filter(k => args[k]).map(k => k + (missing.includes(k) ? ' (nothing)' : ' done')).join(', '))
return result
