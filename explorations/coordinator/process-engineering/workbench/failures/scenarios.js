// scenarios.js: failures.js, parsed and run as the Workflow harness runs it, with stubbed agents. Nothing is launched. The last line
// counts the problems; exit 1 if there are any. The steps without tools have their test in ../reading/test_studies.py.
const fs = require('fs'), path = require('path'), at = f => path.join(__dirname, f), AF = Object.getPrototypeOf(async function () {}).constructor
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
  const src = fs.readFileSync(at('failures.js'), 'utf8'); let e = null; try { new AF('args', 'agent', src.replace(/^export const meta/m, 'const meta')) } catch (x) { e = x }
  say(!e && !/[^\x00-\x7f]/.test(src) && !/Date\.now|Math\.random|new Date\(\)/.test(src), 'failures.js parses as an async function body' + (e ? ': ' + e.message : ''))
  const kinds = Array.from({ length: 10 }, (_, i) => ({ key: 'a' + i, name: 'kind ' + i, definition: 'd', knowledge: i % 2 === 0, cases: i === 9 ? 3 : 140 - i })), studies = Array.from({ length: 6 }, (_, i) => ({ id: 's' + i, files: ['f' + i] }))
  const base = { out: '/o', tool: '/o/study.py', report: '/r', home: '/h', run: 'r1', kinds, studies }
  const answer = l => /^(needs|numbers)/.test(l) ? { ok: true, note: '' } : /^history/.test(l) ? { ok: true, remedies: 2, note: '' } : l === 'held lines' ? { lines: 31, found: 25, missed: ['3: x'], note: '' } : l === 'check the page' ? { wrong: ['x'], missing: [] } : { page: 'P', note: '' }
  let x = await run('failures.js', { ...base, part: 'knowledge' }, answer); say(x.calls.length === 5 + 6 + 1 && !x.r.hand.lost.length && /hand '/.test(x.r.then), 'knowledge: ' + by(x))
  say(x.calls.filter(c => /^needs/.test(c.o.label)).every(c => !/postmortem|HELD\.md|\/history|f0/.test(c.prompt.split('\nRead only what is named here')[0])), 'knowledge: whoever names the missing knowledge is not pointed to the earlier studies')
  x = await run('failures.js', { ...base, part: 'knowledge', history: false }, answer); say(x.calls.length === 5, 'knowledge, without the earlier studies: ' + by(x))
  x = await run('failures.js', { ...base, part: 'knowledge' }, answer, l => l === 'needs:a2'); say(x.r.hand.lost.join() === 'kind 2', 'knowledge, a lost search is told')
  x = await run('failures.js', { ...base, part: 'page' }, answer); say(x.r.page === 'P' && x.calls.length === 9 + 3 && /settle/.test(x.calls[9].prompt) && !/settle/.test(x.calls[11].prompt) && x.calls.slice(0, 9).every(c => !/postmortem|HELD\.md|\/history|f0/.test(c.prompt)), 'page: ' + by(x))
  x = await run('failures.js', { ...base, part: 'page' }, answer, l => l === 'numbers:a1'); say(x.r.lost.join() === 'kind 1' && /kind 1/.test(x.calls[9].prompt.split('for a fault of the run')[1] || ''), 'page, a lost attack is told, also to the writer')
  x = await run('failures.js', { ...base, part: 'page' }, answer, l => l === 'write the page'); say(!!x.r.stopped, 'page, no writer: stops')
  for (const g of ['args-trial.json', 'args-whole.json']) for (const part of ['knowledge', 'page']) { const j = JSON.parse(fs.readFileSync(at(g), 'utf8')); x = await run('failures.js', { ...j.args, kinds, part }, answer); say(!x.r.stopped && x.calls.length >= 5 && j.args.tool.endsWith('workbench/reading/study.py') && fs.existsSync(path.join(__dirname, '../reading/study.py')), g + ', ' + part + ': ' + by(x)) }
  console.log(bad ? bad + ' problem(s)' : '0 problems'); process.exit(bad ? 1 : 0)
})().catch(e => { console.log('BAD  ' + e.stack); process.exit(1) })
