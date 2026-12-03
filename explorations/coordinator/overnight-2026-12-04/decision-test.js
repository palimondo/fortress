export const meta = {
  name: 'decision-test-1204',
  description: 'The test of decisions for one chunk of the FACTS re-sort, or for the whole of FACTS: a setup agent makes two copies of the repository, the old entries and the new, and fills the scenarios for each; fresh Opus readers answer them, two in each copy by default, and for a pilot three more given only the openings of the new copy; a grader scores every answer file against the key, blind to the copies; a last agent removes the copies; nothing is applied, committed or pushed by the script',
  phases: [
    { title: 'Setup', detail: 'two copies, the filled scenarios, the blind letters', model: 'opus' },
    { title: 'Read', detail: 'fresh readers, side by side', model: 'opus' },
    { title: 'Grade', detail: 'every answer file against the key, blind', model: 'opus' },
    { title: 'Clean', detail: 'the two copies removed', model: 'sonnet' },
  ],
}

// args: { name: 'runtime', dir: '/abs/.../tests/runtime/', p: 'COMMIT',
//         apply: '/abs/chunk folder/'   (a chunk: copy q is p with the chunk's judged output applied)
//         q: 'COMMIT'                   (the whole record: copy q is that commit),
//         questions: ['/abs/questions.md', ...], key: ['/abs/key.md', ...]   (optional; default dir + questions.md and key.md),
//         readers: 2 (per copy), openings: true (a pilot: three more readers in copy q, given the openings only),
//         grader: 'opus' | 'fable' (optional, default opus) }
// The night of 2026-12-04 (PLAN.md beside this script) runs it for the pilot, for each chunk and for the whole. Its
// method is the pilot's test, process-engineering/record-test/2026-12-03/README.md; the setup's brief is
// T1-test-setup.md beside this script; the readers' brief is the kit's record-test/brief-reader.md and the grader's
// record-test/2026-12-03/brief-grader.md, both unchanged. The setup gives each answer file a letter at random and
// writes which is which where the grader does not look (/home/user/fortress/tmp/overnight-12-04/arms/NAME.txt).
// A run gives data, never rules.
const FABLE_MODEL = 'claude-fable-5-1'   // Claude Fable 5.1, by the curator's rule of 2026-11-30, until a newer Fable is released; then 'fable' again
const B = '/home/user/fortress/explorations/coordinator/overnight-2026-12-04/briefs/'
const KIT = '/home/user/fortress/explorations/coordinator/process-engineering/record-test/'
if (!args || !args.name || !args.dir || !args.p || (!args.apply && !args.q) || (args.apply && args.q)) {
  throw new Error('args: { name, dir, p, apply | q, questions, key, readers, openings, grader }')
}
const NAME = String(args.name)
const DIR = String(args.dir).endsWith('/') ? String(args.dir) : String(args.dir) + '/'
const list = (x, d) => (Array.isArray(x) && x.length ? x.map(String) : [d])
const QUESTIONS = list(args.questions, DIR + 'questions.md')
const KEY = list(args.key, DIR + 'key.md')
const READERS = Number.isInteger(args.readers) && args.readers > 0 ? args.readers : 2
const OPENINGS = args.openings === true
const GRADER = args.grader === 'fable' ? { model: FABLE_MODEL, effort: 'high' } : { model: 'opus', effort: 'xhigh' }
const cut = (s, n) => (s ? String(s).slice(0, n) : null)
const STR = { type: 'string' }
const LIST = { type: 'array', items: { type: 'object', properties: { copy: STR, filled: STR, answers: STR }, required: ['copy', 'filled', 'answers'] } }
const SETUP = {
  type: 'object',
  properties: { copyP: STR, copyQ: STR, readers: LIST, scenarios: { type: 'integer' }, notes: STR },
  required: ['copyP', 'copyQ', 'readers', 'scenarios', 'notes'],
}
phase('Setup')
const s = await agent([
  'Read your brief and follow it: ' + B + 'T1-test-setup.md',
  '',
  'Your test: ' + NAME + '. Its folder: ' + DIR,
  'Copy p, the old entries: commit ' + String(args.p) + '.',
  args.apply ? 'Copy q, the new entries: commit ' + String(args.p) + ' with the judged output of the chunk folder ' + String(args.apply) + ' applied.'
             : 'Copy q, the new entries: commit ' + String(args.q) + '.',
  'The scenarios: ' + QUESTIONS.join(', '),
  'The key: ' + KEY.join(', '),
  'Readers: ' + READERS + ' in each copy' + (OPENINGS ? ', and the three openings readers in copy q.' : '; no openings readers.'),
].join('\n'), { label: 'setup ' + NAME, phase: 'Setup', model: 'opus', effort: 'medium', schema: SETUP })
if (!s || !Array.isArray(s.readers) || !s.readers.length) throw new Error('the setup of ' + NAME + ' returned no readers; read its transcript, then resume the run')
phase('Read')
const answers = await parallel(s.readers.map((r, i) => () => agent([
  'Read your brief and follow it: ' + KIT + 'brief-reader.md',
  'In that brief, @DIR@ is ' + r.copy + ', @QUESTIONS@ is ' + r.filled + ', and @OUT@ is ' + r.answers + '.',
].join('\n'), { label: 'reader ' + NAME + ' ' + (i + 1), phase: 'Read', model: 'opus', effort: 'high' })))
phase('Grade')
const g = await agent([
  'Read your brief and follow it: ' + KIT + '2026-12-03/brief-grader.md',
  'In that brief, @DIR@ is ' + DIR + '. Read nothing under /home/user/fortress/tmp/.',
  'If the harness refuses your write of the grades file, put the whole of it in your final message instead, and say so in its first line.',
].join('\n'), { label: 'grader ' + NAME, phase: 'Grade', ...GRADER })
phase('Clean')
const c = await agent([
  'You remove two worktrees of the repository /home/user/fortress and report; you judge nothing and edit nothing else.',
  'Run: git -C /home/user/fortress worktree remove --force ' + s.copyP + ' ; git -C /home/user/fortress worktree remove --force ' + s.copyQ + ' ; git -C /home/user/fortress worktree prune',
  'Your final message: the output of `git -C /home/user/fortress worktree list`.',
].join('\n'), { label: 'clean ' + NAME, phase: 'Clean', model: 'sonnet', effort: 'low' })
return {
  test: NAME, dir: DIR, scenarios: s.scenarios, setup: cut(s.notes, 800),
  readers: answers.map(a => cut(a, 200)), grades: DIR + 'grade/grades.md', grader: cut(g, 1500), clean: cut(c, 400),
}
