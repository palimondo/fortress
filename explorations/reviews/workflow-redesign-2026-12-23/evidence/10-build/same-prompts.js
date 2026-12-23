// same-prompts.js OLD NEW: runs both forms of the batch script through every scenario of workflow-scenarios.js (its
// --dump writes each brief as the agent has it, its files read and its names filled in) and compares them to the letter.
const fs = require('fs'), cp = require('child_process'), path = require('path'), os = require('os')
const [OLD, NEW] = process.argv.slice(2)
const SCEN = path.resolve(__dirname, '../../../../coordinator/tools/workflow-scenarios.js')
const dump = (script) => { const d = fs.mkdtempSync(path.join(os.tmpdir(), 'briefs-')); const r = cp.spawnSync('node', [SCEN, script, '--dump', d], { encoding: 'utf8', maxBuffer: 1 << 28 }); console.log(path.basename(script) + ': ' + r.stdout.trim().split('\n').pop()); return d }
const a = dump(OLD), b = dump(NEW), A = fs.readdirSync(a), B = fs.readdirSync(b)
let bad = 0
if (A.join() !== B.join()) { bad++; console.log('the briefs are not the same ones') }
for (const f of A) {
  if (!B.includes(f)) continue
  const x = fs.readFileSync(path.join(a, f), 'utf8'), y = fs.readFileSync(path.join(b, f), 'utf8')
  if (x === y) continue
  bad++
  let i = 0; while (x[i] === y[i]) i++
  if (bad < 8) console.log(f + ' differs at ' + i + ':\n  old ' + JSON.stringify(x.slice(i - 60, i + 120)) + '\n  new ' + JSON.stringify(y.slice(i - 60, i + 120)))
}
console.log(A.length + ' briefs compared, ' + bad + ' differ')
process.exit(bad ? 1 : 0)
