// scenarios.js: read.js, ../failures/failures.js and ../understudy/understudy.js, parsed and run as the Workflow harness runs them, with stubbed agents.
// Every args file beside them has to start its script; study.py score is tried on made-up marks. Nothing is launched. The last line counts the problems; exit 1 if there are any.
const fs = require('fs'), path = require('path'), at = f => path.join(__dirname, f === 'read.js' ? '.' : '../' + f.slice(0, -3), f), AF = Object.getPrototypeOf(async function () {}).constructor
let bad = 0; const say = (ok, l) => { if (!ok) bad++; console.log((ok ? 'ok   ' : 'BAD  ') + l) }
const fits = (s, v, at) => { if (!s) return []; const t = s.type ? [].concat(s.type) : null, is = v === null ? 'null' : Array.isArray(v) ? 'array' : Number.isInteger(v) ? 'integer' : typeof v
  if (s.enum && !s.enum.includes(v)) return [at + ' is not one of the list']
  if (t && !t.includes(is) && !(is === 'integer' && t.includes('number'))) return [at + ' is ' + is + ', not ' + t]
  if (is === 'object') return (s.required || []).filter(k => !(k in v)).map(k => at + '.' + k + ' missing').concat(...Object.entries(s.properties || {}).filter(([k]) => k in v).map(([k, q]) => fits(q, v[k], at + '.' + k)))
  return is === 'array' && s.items ? [].concat(...v.map((x, i) => fits(s.items, x, at + '[' + i + ']'))) : [] }
const sane = (s, at) => !s || typeof s !== 'object' ? [] : (s.type === 'object' ? (s.required || []).filter(k => !(k in (s.properties || {}))).map(k => at + ' requires ' + k) : []).concat(...Object.entries(s.properties || {}).map(([k, q]) => sane(q, at + '.' + k)), sane(s.items, at + '[]'))
const run = async (file, args, answer, die) => {
  const src = fs.readFileSync(at(file), 'utf8').replace(/^export const meta/m, 'const meta'), calls = [], logs = [], stub = []; let now = 0, most = 0
  const wrap = p => p.catch(e => { if (e.stub) stub.push(e.message); return null })
  const parallel = ts => { if (ts.some(t => typeof t !== 'function')) throw new Error('parallel takes functions'); return Promise.all(ts.map(t => wrap(Promise.resolve().then(t)))) }
  const pipeline = (xs, ...st) => Promise.all(xs.map((x, i) => wrap(st.reduce((p, f) => p.then(v => f(v, x, i)), Promise.resolve(x)))))
  const titles = new Set(eval('(' + src.match(/^const meta = (\{[\s\S]*?^\})/m)[1] + ')').phases.map(p => p.title))
  const agent = async (prompt, o = {}) => { now++; most = Math.max(most, now); await new Promise(r => setTimeout(r, 1 + (calls.length * 7) % 5)); now--; calls.push({ prompt, o }); if (die && die(o.label)) return null
    const v = answer(o.label, o, prompt), e = fits(o.schema, v, o.label).concat(sane(o.schema, o.label)).concat(titles.has(o.phase) ? [] : [o.label + ': phase ' + o.phase + ' is not in meta']); if (e.length) throw Object.assign(new Error(e.join('; ')), { stub: 1 }); return v }
  let r; try { r = await new AF('args', 'agent', 'pipeline', 'parallel', 'log', 'phase', 'budget', 'workflow', src)(args, agent, pipeline, parallel, m => logs.push(m), t => { if (!titles.has(t)) stub.push('phase ' + t) }, { total: null }, null) } catch (e) { stub.push(e.stack.slice(0, 300)); r = {} }
  const undef = calls.filter(c => /undefined|\[object Object\]|NaN/.test(c.prompt)).map(c => c.o.label), no = calls.filter(c => !['sonnet', 'opus'].includes(c.o.model) || !['low', 'medium', 'high', 'xhigh'].includes(c.o.effort)).map(c => c.o.label)
  if (undef.length || no.length || stub.length) say(false, file + ': ' + JSON.stringify({ undefined_in: undef.slice(0, 4), no_model_or_effort: no.slice(0, 4), other: stub.slice(0, 4) }))
  return { r, calls, logs, most } }
const by = x => { const c = {}; for (const y of x.calls) { const k = y.o.phase + ' ' + y.o.model + '/' + y.o.effort; c[k] = (c[k] || 0) + 1 } return x.calls.length + ' agents ' + JSON.stringify(c).replace(/"/g, '') }
;(async () => {
  for (const f of ['read.js', 'failures.js', 'understudy.js']) { const s = fs.readFileSync(at(f), 'utf8'); let e = null; try { new AF('args', 'agent', s.replace(/^export const meta/m, 'const meta')) } catch (x) { e = x }
    say(!e && !/[^\x00-\x7f]/.test(s) && !/Date\.now|Math\.random|new Date\(\)/.test(s), f + ' parses as an async function body' + (e ? ': ' + e.message : '')) }
  const P = n => Array.from({ length: n }, (_, i) => ({ id: 'P' + String(i + 1).padStart(2, '0'), from: 'x', to: 'y', messages: 81, chars: 152000 }))
  const readA = l => l === 'collect' ? { messages: 10, cases: 3, coordinator_at_fault: 2, clear: 1, questions: 5, readers: {}, where_two_read: {}, same_request: 0.5 } : { ok: true, cases: 3, questions: 2, note: '' }
  const base = { out: '/o', tool: '/o/study.py' }
  let x = await run('read.js', { ...base, periods: P(54) }, readA); say(x.calls.length === 54 + 11 + 54 + 1 && !x.r.failed.length, 'read, whole: ' + by(x))
  x = await run('read.js', { ...base, periods: P(2), roles: { readers: [{ tag: 'a', model: 'sonnet', effort: 'medium' }, { tag: 'b', model: 'sonnet', effort: 'high' }, { tag: 'c', model: 'opus', effort: 'low' }] } }, readA); say(x.calls.length === 9, 'read, pilot with three readers: ' + by(x))
  x = await run('read.js', { ...base, periods: P(3) }, readA, l => /^read:P02/.test(l)); say(x.r.lost.join() === 'P02' && x.r.total, 'read, a period that nobody read is told as lost, the others go on')
  x = await run('read.js', { ...base, periods: P(2) }, readA, l => /^(read|check)/.test(l)); say(!!x.r.stopped, 'read, all lost: stops')
  const K = n => Array.from({ length: n }, (_, i) => ({ key: 'a' + i, name: 'kind ' + i, definition: 'd', cases: i === n - 1 ? 3 : 140 - i }))
  const fail = n => l => /^sort:|^count/.test(l) ? { ok: true, note: '' } : l === 'compare' ? { cases: 9, sorted_alike: 0.7, pairs_of_kinds: ['a / b: 3'], apart: 1 } : l === 'one set of kinds' ? { kinds: K(n), sorted_alike: 0.7, note: '' }
    : /^cause/.test(l) ? { causes: [1, 2].map(i => ({ cause: 'c' + i, evidence: 'e', predicts: 'p', replay: 'r' })) } : /^attack/.test(l) ? { verdicts: [{ n: 1, verdict: 'stands', why: 'w' }, { n: 2, verdict: /numbers/.test(l) ? 'falls' : 'stands', why: 'w' }] }
    : /^history/.test(l) ? { ok: true, remedies: 2, note: '' } : l === 'held lines' ? { lines: 31, found: 25, missed: ['3: x'], note: '' } : l === 'check the page' ? { wrong: ['x'], missing: [] } : { page: 'P', note: '' }
  const st = Array.from({ length: 6 }, (_, i) => ({ id: 's' + i, files: ['f' + i] })), fa = { ...base, report: '/r', studies: st }
  x = await run('failures.js', fa, fail(10)); const n = s => x.r.causes.filter(c => c.state === s).length; say(x.r.page === 'P' && n('stands') === 9 && n('the two attacks disagree') === 9, 'failures, whole: ' + by(x))
  { const i = x.calls.findIndex(c => /^history|^held/.test(c.o.label)), j = x.calls.findIndex(c => c.o.label === 'one set of kinds'), leak = x.calls.filter(c => /^(sort|one set|cause|attack)/.test(c.o.label) && /postmortem|HELD\.md|\/history|f0/.test(c.prompt)); say(j < i && !leak.length, 'failures: the earlier studies are opened only after the kinds stand, and nobody who sorts, proposes or attacks is pointed to them') }
  x = await run('failures.js', { ...fa, history: false }, fail(4)); say(!x.calls.some(c => /history|held/.test(c.o.label)) && x.r.page === 'P', 'failures, without the earlier studies: ' + by(x))
  x = await run('failures.js', { ...fa, studies: [] }, fail(4), l => /^attack:a0:words|^cause:a1/.test(l)); say(x.r.causes.some(c => c.state === 'not fully attacked') && x.logs.some(l => /no answer on the causes/.test(l)), 'failures, a lost attacker and a lost proposer are told, not passed off as standing')
  x = await run('failures.js', fa, fail(4), l => l === 'sort:2'); say(!!x.r.stopped, 'failures, one sorter lost: stops')
  const ids = (a, k) => Array.from({ length: k }, (_, i) => a + i)
  const und = (o, a, b, second) => (l, opts, p) => l === 'cut and keep back' ? { open: ids('o', o), A: ids('a', a), B: ids('b', b), left_out: {} } : /^judge/.test(l) ? { best: 'order', why: 'w', take_over: [] }
    : /^guess/.test(l) ? { answers: [...new Set(p.match(/situations\/(\w+)\.txt/g).map(z => z.slice(11, -4)))].map(id => ({ id, guesses: [l.split(':')[2]] })) }
    : /^grade/.test(l) ? { grades: [...p.split('fits every message.')[1].matchAll(/\n\n(\w+)\nX: (\(?\w+)[^\n]*\nY: (\(?\w+)[^\n]*\nZ: (\(?\w+)/g)].map(m => { const s = v => second && /second/.test(l) ? 0 : ({ nothing: 0, today: 1, model: 2 })[v] || 0; return { id: m[1], X: s(m[2]), Y: s(m[3]), Z: s(m[4]), spared: ['X', 'Y', 'Z'].filter((_, i) => m[i + 2] === 'model') } }) }
    : l === 'write the page' ? { page: 'P', note: '' } : { ok: true, note: '' }
  const ua = { ...base, report: '/r', today: ['t1', 't2'], a: 30, b: 30, open: 100 }
  x = await run('understudy.js', ua, und(100, 30, 30)); let s = x.r.tests.test_B_final_text; say(s && s.model.met === 30 && s.today.near === 30 && s.nothing.met === 0 && s.model.spared === 30 && s.graders_alike === undefined, 'understudy, whole, the shuffled lists come back to the right worker: ' + by(x))
  { const leak = x.calls.filter(c => !/^(grade|revise)/.test(c.o.label) && /kept-back/.test(c.prompt)).map(c => c.o.label); say(!leak.length, 'understudy: only the graders and the reviser are told where the kept-back words are' + (leak.length ? ', not: ' + leak : '')) }
  x = await run('understudy.js', { ...ua, a: 10, b: 10 }, und(20, 10, 10, true)); say(x.r.tests.test_B_final_text.graders_alike !== undefined, 'understudy: graders who part often both grade test B too')
  x = await run('understudy.js', ua, und(20, 10, 10), l => /^guess A:0:model|^draft:order|^read:1$/.test(l)); say(x.r.page === 'P' && x.r.tests.test_A_first_text.of === 10, 'understudy, a lost guesser, draft and batch: goes on')
  for (const [f, name] of [['.', 'read.js'], ['../failures', 'failures.js'], ['../understudy', 'understudy.js']]) for (const g of fs.readdirSync(path.join(__dirname, f)).filter(n => /^args-.*\.json$/.test(n))) {
    const j = JSON.parse(fs.readFileSync(path.join(__dirname, f, g), 'utf8')); if (name === 'read.js' && !j.args.periods.length) j.args.periods = P(3)   // the list comes from the base
    x = await run(name, j.args, name === 'read.js' ? readA : name === 'failures.js' ? fail(4) : und(20, 10, 10)); say(!x.r.stopped && x.calls.length > 5 && fs.existsSync(path.join(__dirname, 'study.py')) && j.args.tool.endsWith('workbench/reading/study.py'), g + ' starts ' + name + ': ' + by(x)) }
  { const d = fs.mkdtempSync(path.join(require('os').tmpdir(), 'score-')), w = (n, v) => { fs.mkdirSync(path.dirname(path.join(d, n)), { recursive: true }); fs.writeFileSync(path.join(d, n), typeof v === 'string' ? v : JSON.stringify(v)) }, t = i => '2026-01-01T0' + i + ':00:00Z'
    w('messages.json', [1, 2, 3, 4, 5].map(i => ({ id: 'm' + i, ts: t(i), period: i < 5 ? 'one' : 'calm' }))); const c = (id, ...others) => ({ id, others, strength: 'A', who: 'coordinator', did: 'did ' + id }), k = (n, kind, ...is) => ({ n, context: 'x', kind, messages: [], at: is.map(t), find: 'f', strength: 'A', ground: 'record', source: 's', shown: n !== 'M4' })
    w('key.jsonl', [k('M1', 'mistake', 1, 2), k('M2', 'mistake', 1), k('M3', 'mistake', 3), k('M4', 'mistake', 4), k('D1', 'decision', 2), { ...k('W1', 'may', 5), context: 'y' }, { kind: 'context', context: 'x', from: t(1), to: t(4) }, { kind: 'context', context: 'y', from: t(5), to: t(5) }].map(z => JSON.stringify(z)).join('\n'))
    w('marks/one.a.json', { cases: [c('m1'), c('m2')], questions: [{ id: 'm2', asks: 'q' }] }); w('marks/calm.a.json', { cases: [c('m5'), c('m5')], questions: [] }); w('marks/one.b.json', { cases: [c('m4', 'm3')], questions: [] })
    const o = require('child_process').spawnSync('python3', ['-I', path.join(__dirname, 'study.py'), 'score', d, path.join(d, 'key.jsonl')], { encoding: 'utf8' }); fs.rmSync(d, { recursive: true })
    say(/^a, 2 contexts: mistakes 2 of 3 .*decisions 1 of 1, with 1 questions marked; marks on no known mistake 1, of them in a calm context 1$/m.test(o.stdout) && /^b, 1 contexts: mistakes 1 of 3 .*decisions 0 of 1/m.test(o.stdout) && /^only a and not b: 3 \(M1 M2 D1\); only b and not a: 1 \(M3\)$/m.test(o.stdout), 'study.py score, on made-up marks' + (o.stderr ? ': ' + o.stderr.slice(-300) : '')) }
  console.log(bad ? bad + ' problem(s)' : '0 problems'); process.exit(bad ? 1 : 0)
})().catch(e => { console.log('BAD  ' + e.stack); process.exit(1) })
