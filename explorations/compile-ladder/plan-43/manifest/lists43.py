# The manifest fields of climb batch 43's rungs that the record, explorations/coordinator/CLIMB-BATCH-43.md, does not
# hold: each rung's one line for the batch table (blurb), its points to report and its briefing. The record's section 2
# holds the rest (run, slug, title, phase, minutes), and its section 3 each rung's section. gen43.py writes the block of
# climb-batch-workflow.js from both, and check43.js checks it.
# A briefing entry is a key of explorations/coordinator/tools/facts-extract.sh, one line on why it is there, and CHECK
# where the skeptic, a judge and a repair round read it too. Shorter than plan-42/manifest/lists42.py: a rung's section
# holds the design, and a key is here only where the worker must read more than the section says.
#   python3 -B lists43.py [--run N]    checks each key (one place each) and each text's form on this checkout
import os, re, subprocess, sys
CHECK = True
PROBE = 'doc:explorations/perf-probes/'
DEBT = 'doc:explorations/reviews/architecture-debt-2026-12-22/'
RECORD = 'doc:explorations/perf-probes/disk-cache-record/REPORT.md#'

R = {}
R['Q'] = dict(
  blurb="the checker asks three questions again at every use, so its work over the library grew by 57 % with the four small integer types; four audited patches take it from 603 to 130 million steps with every answer the same.",
  points=["Each patch as applied, and what differs from the probe's file.",
          "The two unit tests: the count on the base and on your tree.",
          "The count stage on the base and on your tree: seconds, tables, outputs."],
  briefing=[('P-148', "The checker's speed comes right after its correctness.", CHECK),
            (PROBE + 'checker-library-growth/REPORT.md#1. In short', 'The three habits and what the patches take away.'),
            (PROBE + 'checker-library-growth/REPORT.md#5. The patches, and why the answers stay', 'Each patch, its risk and what shows it.', CHECK),
            ('F-235', "The rule for the checker's memos, which patch 2 follows.", CHECK)])
R['D'] = dict(
  blurb="a compiled call runs the most specific declaration of any component also where it is a functional method (R-1307) or generic (R-1635), as walk does; one function decides the call's set, by the probe's patch, with three small faults of the same dispatch (R-1662 to R-1664).",
  points=["The patch as applied, and what differs from the probe's file.",
          "Each test promoted or written: its verdict on the base and on your tree.",
          "The count stage's seconds on the base and on your tree."],
  briefing=[('P-181', 'A compiled call dispatches over every visible declaration, as walk does.', CHECK),
            ('ledger:1307', 'The functional method that is not reached, which closes.', CHECK),
            ('ledger:1635', 'The generic declaration that is not reached, which closes.', CHECK),
            ('ledger:537', 'The set of two generic declarations, whose first half closes.', CHECK),
            (PROBE + 'dispatch-functional-methods/REPORT.md#1. The design', 'The design, whole.', CHECK),
            (PROBE + 'dispatch-functional-methods/REPORT.md#3. What the prototype shows', 'The programs and the lines to assert.', CHECK)])
R['N'] = dict(
  blurb="the curator's rule, a numeral beside a value takes the value's type at every call, in the checker and in walk (R-1628), and his decision on =, the library's 82 declarations between two number types gone for one generic = (R-1661); five finished patches, in order, and the specification's passages.",
  points=["Each patch as applied: its commit, and what differs from the probe's file.",
          "The answers of the report's section 3 table on your tree, both paths, and each that differs from it as section 14 corrects it.",
          "n SEQV 7 and the ten pairs with no common type: unchanged, shown by a run.",
          "Each test of the prelude whose verdict changed.",
          "Each passage of the specification changed, before and after.",
          "Each line of the team's changed.",
          "The count stage's seconds on the base and on your tree."],
  briefing=[('P-173', "The rule, in the curator's words.", CHECK),
            ('P-165', 'The decision on the general =, and why the 82 were there.', CHECK),
            ('P-209', 'Both paths give one answer, and the one exception.', CHECK),
            (PROBE + "generic-equals/REPORT.md#14. For the rung's worker: patches 1 to 4 and the second way", 'The brief of this rung: the order, the tests, what ran, the traps, the text.', CHECK),
            (PROBE + 'generic-equals/REPORT.md#3. The answers that change', 'The table that your tree must print, but for the powers and shifts.', CHECK),
            (PROBE + 'generic-equals/REPORT.md#4. The patches', 'What each patch holds, its tests seen failing, the runs made.', CHECK),
            (PROBE + 'generic-equals/REPORT.md#6. The gaps', 'The rows cured, left and narrowed.', CHECK),
            (PROBE + 'generic-equals/REPORT.md#7. Decisions', 'The readings that the patches take where the rule is silent.', CHECK),
            (PROBE + 'generic-equals/REPORT.md#8. Sentences of the specification made false', 'The new words of each passage.'),
            (PROBE + 'generic-equals/REPORT.md#9. What a rung does', 'The rows to close and to rewrite.')])
R['T'] = dict(
  blurb="seventeen of the revival's test programs read asString on an Any, which the compiled checker refuses, so no gated compiled test holds the integer operations of climb batch 42d; one clause respelled in each (R-1293), and one DOT of two arrays (R-1653).",
  points=["Each of the eighteen files: its verdict under walk and compiled against the one library.",
          "Each line that still stops a file compiled."],
  briefing=[('ledger:1293', "The seventeen programs' line, which closes.", CHECK),
            ('ledger:1653', 'The DOT of two arrays, which closes.', CHECK)])
R['X'] = dict(
  blurb="19 source files with no caller, about 1,800 lines, and two cache folders that no code reads are deleted, by a patch whose names were searched and whose tree builds.",
  points=["Each name's search on your base, and any hit beyond the patch's edits.",
          "The build's verdict and MethodSizeJUTest's."],
  briefing=[(DEBT + 'phases.md#4. What is dead, and can go', 'The list that most of the files come from, with its searches.', CHECK),
            ('F-591', 'The cache folders that serve nothing.', CHECK)])
R['K'] = dict(
  blurb="the class loader spends two thirds of its time in ten lines that compile regular expressions and search a list; nine become plain replacements and the list a set.",
  points=["The names compared: how many, and that none differs.",
          "The size program's seconds on the base and on your tree."],
  briefing=[(DEBT + 'runtime.md#T1. Making an instance is far too expensive, and arrays make many', 'The cost and the lines.', CHECK),
            (DEBT + 'runtime.md#Appendix: the programs', 'The size program.')])
R['S'] = dict(
  blurb="a run uses the program that was just compiled: each cache entry gets a record of what it was made from, that one function judges (R-757, R-1612 to R-1619); then a compiled component publishes the facts that other components' code rests on, and a use of them is recorded (R-1576, R-1611, R-1667).",
  points=["Whether both series landed, and if not, where the first ends.",
          "Each patch as applied, and what differs from the probe's file.",
          "Each row's test and its verdict on your tree.",
          "The byte oracle: each class that differs, by its kind.",
          "What a compile checks for the facts of another component, over an empty folder and over a filled one, with each library.",
          "The manual's sentences that go."],
  briefing=[(RECORD + '1. The record', 'The lines of a record, and when each holds.', CHECK),
            (RECORD + '2. The rows, each with its test', 'Each fault, its test and what the base said.', CHECK),
            (RECORD + '3. What went, and what stays', 'The eight places that judged an entry, and why two things stay.', CHECK),
            (RECORD + '6. S2 on top', 'What the second series takes from the first, and what it needs still.', CHECK),
            (RECORD + '7. The series, and the rung', 'The patches, their order and the traps.', CHECK),
            (RECORD + '8. What was run', 'What you do not run again.'),
            (RECORD + '9. Hand-overs', 'The rows, the facts, the decisions taken and the sentences that go.'),
            (PROBE + 'component-summary/REPORT.md#4. The road', "How a component's facts are asked for.", CHECK),
            (PROBE + 'component-summary/REPORT.md#7. The rung', 'The traps that the prototype met.'),
            ('ledger:1540', "Why the base's own class files can differ from run to run.", CHECK)])
RUNS = {'1': ('Q', 'D', 'N', 'T', 'X', 'K'), '2': ('S',)}
assert [r for rs in RUNS.values() for r in rs] == list(R)


def problems(ids):
    root = os.environ.get('FORTRESS_HOME') or os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../..'))
    out = []
    for rid in ids:
        f = R[rid]
        keys = [b[0] for b in f['briefing']]
        if len(set(keys)) != len(keys):
            out.append((rid, 'a key twice'))
        for t in [f['blurb']] + f['points'] + [b[1] for b in f['briefing']]:
            if not t.endswith('.') or any(ord(c) > 127 for c in t) or '`' in t or '\n' in t:
                out.append((rid, 'a text that is not one ASCII sentence line: ' + t[:80]))
        for k in keys:
            if re.search(r'["`$\\\n]', k) or k.startswith('-') or '.claude/skills/' in k:
                out.append((rid, 'a key that the script refuses: ' + k))
                continue
            r = subprocess.run(['bash', 'explorations/coordinator/tools/facts-extract.sh', '--check', k], capture_output=True, text=True, cwd=root)
            if r.returncode or len(re.findall(r'\[([0-9]+) bytes\]', r.stdout)) != 1:
                out.append((rid, 'a key that is not one place: ' + k + ' | ' + (r.stdout + r.stderr).strip()[-200:]))
        print(rid, len(keys), 'keys,', sum(len(b) > 2 for b in f['briefing']), 'checks')
    return out


if __name__ == '__main__':
    run = sys.argv[sys.argv.index('--run') + 1] if '--run' in sys.argv else '1'
    bad = problems(RUNS[run])
    for b in bad:
        print('PROBLEM', *b)
    print('run', run, 'problems', len(bad))
    sys.exit(1 if bad else 0)
