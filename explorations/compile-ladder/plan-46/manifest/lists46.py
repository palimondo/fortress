# The manifest fields of climb batch 46's rungs that the record, explorations/coordinator/CLIMB-BATCH-46.md, does not hold:
# each rung's one line for the batch's table (blurb), its briefing, the rungs that it lands only with (lands_only_with), and
# the unit tests that it takes away on purpose (counts), which the gate's comparison then tells and does not turn red over.
# The record's section 2 holds the rest (slug, title, phase, minutes), its section 4 each rung's section and points to
# report. gen46.py writes the block of climb-batch-workflow.js from both, and check46.js checks it.
# A briefing entry is a key of explorations/coordinator/tools/facts-extract.sh, one line on why it is there, and CHECK where
# the skeptic, a judge and a round of repair read it too. The rungs stand in the order of the stack (stack46.tsv). Piece 6
# of the ten, G, is no rung: the base holds it before the launch.
#   python3 -B lists46.py [--only E,J,P] [--without F]    checks each key of the run's rungs
import os, re, subprocess, sys
CHECK = 'check'
SRC = 'code:ProjectFortress/src/com/sun/fortress/'
SCALA = SRC + 'scala_src/'
SPEC = 'doc:Specification/'
PROBE = 'doc:explorations/perf-probes/'
SPEED = ('P-148', 'A rung that changes the checker makes its change fast.', CHECK)
ONE = ('P-204', 'Each decision of the compiler in one place.', CHECK)
KEPT = ('P-210', "The team's code is studied and kept, and when a piece may go.", CHECK)
BOTH = ('P-209', 'Both paths give the same answer.', CHECK)
FORM = ('P-191', "The code generator owns each value's representation.", CHECK)
TOGETHER = PROBE + 'together/REPORT.md#'
MERGED = (TOGETHER + '8.1 What git reports', 'Where the first five pieces met run 1 of climb batch 45, and what stands there.', CHECK)
UNSEEN = (TOGETHER + '8.2 What git does not show', 'Five places that git joined and that still needed an edit.', CHECK)
FIVE = (TOGETHER + '8.4 The runs of the five', 'What need not run again.', CHECK)
THREE = (TOGETHER + '8.6 The three later pieces', 'Where this piece met run 1, and what stands there.', CHECK)
EIGHT = (TOGETHER + '8.7 The runs of the three', 'What need not run again.', CHECK)

R = {}


def rung(rid, title, blurb, briefing, only=(), counts=()):
    R[rid] = dict(title=title, blurb=blurb, briefing=briefing, finished=True, **({'lands_only_with': list(only)} if only else {}),
                  **({'counts': [dict(zip(('suite', 'by', 'why'), c)) for c in counts]} if counts else {}))


R_E, R_J, R_N, R_P, R_A, R_R, R_S, R_F, R_C = [PROBE + d + '/REPORT.md#' for d in ('entry', 'tree-check', 'native-node', 'class-plan', 'one-evaluator', 'runtime-alone', 'all-errors', 'facts-fields', 'place-and-form')]
rung('E', 'The checker keeps the declaration that a call chose, and one function says where its code stands',
  "the checker finds which declaration a method call, a field read or an assignment to a field runs, and keeps only its type, so the code generator searches again: the tree now holds the declaration, and one function says in which JVM method its code stands.", [
  ONE, KEPT, MERGED, UNSEEN, FIVE, FORM,
  ('P-45', 'Which of two generic declarations is more specific.', CHECK),
  ('F-473', 'What the entry on a function as a value says today, which this piece makes false.', CHECK),
  ('ledger:1420', 'The overloaded function as a value, of which one half closes.', CHECK),
  ('ledger:1696', 'The inherited method of an imported trait, which closes.', CHECK),
  (R_E + '1. What the branch brings', "The piece's commits and what each brings.", CHECK),
  (R_E + '3. Piece 3', 'The function that says where the code stands, and what is deleted.', CHECK),
  (R_E + '4. Function values', 'What a program sees otherwise.', CHECK),
  (R_E + '6. The tests', 'Each test with its failure on the old code.', CHECK),
  (R_E + '8. For the coordinator', 'The rows, the decisions and the lines for your record.md.')])
rung('J', 'A check of the checked tree that counts, and a typecase of the right type',
  "what the later phases may rely on in the checked tree is written nowhere: one walk says for each node what it must hold, counts what breaks it, and refuses the kinds whose count is zero; a typecase gets its right type (R-1479).", [
  SPEED, ONE, MERGED, UNSEEN, FIVE,
  ('ledger:1479', 'The check that dies in place of its message, which closes.', CHECK),
  ('ledger:1481', 'The local function that the checker leaves unchecked, which the walk now names.', CHECK),
  ('F-377', 'What casts an arm of a conditional, to which a typecase now belongs.', CHECK),
  (R_J + '1. What the branch brings', 'Each file with what changes in it.', CHECK),
  (R_J + '2. What each node holds', 'The ten rules.', CHECK),
  (R_J + '4. The causes', 'The kinds that stay open, and why.', CHECK),
  (R_J + '9. For the record', 'The rows, the corrections and the fact for your record.md.'),
  (R_J + '10. Decisions', 'What the probe decided.', CHECK)], ['E'])
rung('P', 'A native operation is a node of its own, and one table says which types cross',
  "the parser turns a native binding into an import of Java and a call under a made-up name that four later parts take apart again; the tree now holds a node with the helper and its types, and one table and one rule say which helper fits, on both paths.", [
  ONE, KEPT, BOTH, MERGED, UNSEEN, FIVE,
  ('P-58', 'What the curator decided of a binding, all of which stays.', CHECK),
  ('F-298', 'What the entry on the rewrite says today, which this piece makes false.', CHECK),
  ('F-299', "Walk's words for a string that names no helper.", CHECK),
  ('ledger:849', 'The varargs binding, which closes by a refusal with its reason.', CHECK),
  (R_N + '2. How a rung takes it', 'Each file with the methods that change.', CHECK),
  (R_N + '3. The rows', 'Each row with its test and its failure on the old code.', CHECK),
  (R_N + '4. Decisions of piece 7', 'The rule, and what the probe decided.', CHECK),
  (R_N + '8. For the record', 'The corrections and the facts for your record.md.')], ['J'],
  [('fast-misc/NamingCzarJUTest', -2, 'testForeign and testForeignOneLibrary go with the tables that they read; their assertions stand in NativeTypesJUTest')])
rung('M', "One plan of a class's methods in place of seven passes",
  "seven passes decide one after another which methods the class of a trait or an object holds, each with a gap that the next one fills, and some programs run a wrong body in silence (R-1688, R-1740): one plan decides it from the checker's index.", [
  ONE, KEPT, BOTH, MERGED, UNSEEN, FIVE,
  ('P-45', 'The choice is made on the arguments, and static parameters line up place by place.', CHECK),
  ('ledger:1688', 'A wrong body in silence, which closes.', CHECK),
  ('ledger:1244', 'Two methods that meet at an instance, which closes with a program at last.', CHECK),
  ('ledger:1264', 'The hidden method beside an exported one, which stays.', CHECK),
  ('ledger:1695', 'The method that an api does not declare, which closes but for one shape.', CHECK),
  ('doc:explorations/compile-ladder/plan-46/ask-720.md#What the piece does', 'The chain of three methods at which the order of the lines decides, which is step 1 here.', CHECK),
  (SPEC + 'basic/traits.tex#Method Declarations', 'What a type inherits and what overrides.', CHECK),
  (SPEC + 'advanced/overloading.tex#Declarations with Static Parameters', 'Declarations are compared as they are written, over all their instances.', CHECK),
  (R_P + 'The plan', 'What the plan is.', CHECK),
  (R_P + 'The rows that the switch closes', 'Each row with its test, and those that stay open.', CHECK),
  (R_P + 'The design of the switch', 'The eleven decisions, with what is built of each.', CHECK),
  (R_P + 'How far the switch is', "The failing runs, what was compared, and the team's code that goes.", CHECK),
  (R_P + 'Drafts of new rows', 'The rows for your record.md.'),
  (R_P + 'For FACTS', 'The facts for your record.md.')], ['P'])
rung('A', "One evaluator of a call's arguments in place of five methods",
  "five methods of the code generator evaluate the arguments of a call, each a little otherwise, and a field tells one what another left: one evaluator, asked with what the called method takes, and one rule for the cast.", [
  ONE, KEPT, BOTH, MERGED, UNSEEN, FIVE, FORM,
  ('F-640', 'What casts a stored function or tuple.', CHECK),
  ('F-507', 'The arms that run in line.', CHECK),
  ('ledger:1056', 'The generic operator at a tuple, which closes.', CHECK),
  ('ledger:1420', 'The overloaded function as a value, whose other half this piece takes.', CHECK),
  (SPEC + 'basic/expressions/operator-app.tex#Operator Applications', "An operator's operands are evaluated in parallel.", CHECK),
  (R_A + '2. The evaluator', 'What asks, what answers, and what is gone.', CHECK),
  (R_A + '3. Decisions', 'What the probe decided.', CHECK),
  (R_A + '4. The tests', 'Each test with its failure on the old code.', CHECK),
  (R_A + '6. For the coordinator', "The rows, the corrections and the team's code that went.")], ['M'])
rung('R', 'The run time without the compiler, and a result whose type is a union',
  "a compiled program loads a thousand classes of the compiler's syntax tree before its first line, and a function whose result is a union or an intersection does not load (R-365, R-1421, R-1562): the run time names no class of the compiler, and an instance's class is made by one function.", [
  ONE, KEPT, THREE, EIGHT,
  ('F-385', 'The fall-back that goes.', CHECK),
  ('F-521', 'The register of class headers, whose writer moves.', CHECK),
  ('ledger:365', 'The union result that does not verify, which closes.', CHECK),
  ('ledger:1421', 'The captured overloaded function, which closes.', CHECK),
  ('ledger:559', 'The intersection that stays open, with its new cause.', CHECK),
  (R_R + '1. What the branch brings', 'What moved, and what stamping is.', CHECK),
  (R_R + '4. R-1421', 'The rule for a union in a template, and each test with its failure on the old code.', CHECK),
  (R_R + '5. Defects', 'The new row and the rows that stay.', CHECK),
  (R_R + '9. Decisions', 'What the probe decided.', CHECK),
  (R_R + '10. For the record', 'The facts and the corrections for your record.md.')], ['A'])
rung('S', 'Every error of a compile',
  "the check ends at the first step that finds an error, and the code generator at the first declaration that it refuses, so a programmer repairs one error to learn of the next (R-1286, R-1292): the steps stand in a list, each with what it needs, and errors that only follow from another are left out.", [
  SPEED, ONE, KEPT, THREE, EIGHT,
  ('F-408', 'The held ties, which go.', CHECK),
  ('F-42', 'How the check stops today, which this piece makes false.', CHECK),
  ('ledger:1286', 'The call that is told in place of its cause, which closes.', CHECK),
  ('ledger:1292', 'The error that was never reached, which closes.', CHECK),
  (R_S + '1. What the branch brings', 'Each file with what changes in it, and what stays open.', CHECK),
  (R_S + '3. How the check goes on', 'The stages, what each needs, and what counts as a follow-up.', CHECK),
  (R_S + '4. The tests', 'Each test with its failure on the old code, and four tests whose expected text changed.', CHECK),
  (R_S + '5. What shows that nothing else changed', 'What need not run again.', CHECK),
  (R_S + '8. Decisions', 'What the probe decided.', CHECK),
  (R_S + '7. For the record', 'The rows and the corrections for your record.md.')], ['R'])
rung('F', 'What a component publishes of its classes, and a run that refuses parts that do not fit',
  "a class file depends on which jars happen to lie in the cache (R-1610), a run starts parts that were not made for each other, and since the store came the imported components are not initialized before run, so a program can stop for good: a component publishes its classes' headers, a run checks its parts, and a build empties no cache.", [
  ONE,
  ('P-211', 'An incremental build is right by design, and nothing is cleared in place of a repair.', CHECK),
  ('P-200', 'One register answers for the common class of two classes, with the exception that this piece names.', CHECK),
  ('F-100', 'What the entry on the build and the caches says today, which this piece makes false.', CHECK),
  ('F-589', 'What the name of a kept result covers, and what a run judges.', CHECK),
  ('F-348', 'The start that initializes the imported components, which holds again.', CHECK),
  ('ledger:1610', 'The class file that depends on the order of two compiles, which closes.', CHECK),
  ('ledger:1797', 'The program that stops for good, which closes.', CHECK),
  (TOGETHER + '8.8', 'Where this piece met the eight, and six things that git does not show.', CHECK),
  (TOGETHER + '8.9', 'What need not run again.', CHECK),
  ('doc:explorations/reviews/batch-45-review.md#1.2', 'The program that stops for good on the landed code.', CHECK),
  (R_F + '1. What the branch brings', 'Each file with what changes in it.', CHECK),
  (R_F + '3. The check at', 'What fits, the message, and what a start costs.', CHECK),
  (R_F + '4. Decisions', 'What the probe decided, and the two defaults that the curator hears of.', CHECK),
  (R_F + '5. Evidence', 'Each test with its failure on the old code.', CHECK),
  (R_F + '6. What I found', 'How much the caches grow.', CHECK),
  (R_F + '8. For the record', 'The rows and the facts for your record.md.')], ['S'])
rung('C', 'Whoever compiles an expression says what is wanted, and is told what was left',
  "the code generator leaves each value on the stack and whoever asked casts it, by eight functions with a rule each, so a branch, a try or a closure can lack its cast or its stack (R-322, R-526), and a call over a branch of pairs runs the wrong function in silence: one function converts what was left into what is wanted.", [
  ONE, KEPT, BOTH, FORM,
  ('P-173', 'A numeral beside a value takes its type, which says which of two declarations a call of pairs runs.', CHECK),
  ('F-377', 'What casts an arm of a conditional.', CHECK),
  ('F-640', 'What casts a stored function or tuple.', CHECK),
  ('ledger:322', 'The atomic block as an argument, which closes.', CHECK),
  ('ledger:526', 'The try as an operand, which closes.', CHECK),
  ('ledger:1796', 'The wrong declaration for a branch of pairs, which closes.', CHECK),
  ('ledger:1705', 'The written pair of numerals whose choice stays wrong.', CHECK),
  (TOGETHER + '8.10', 'Where this piece met the nine, and what of run 1 it takes the place of.', CHECK),
  (TOGETHER + '8.11', 'The rows.', CHECK),
  (TOGETHER + '8.12', 'What need not run again.', CHECK),
  ('doc:explorations/reviews/batch-45-review.md#1.1', 'The wrong declaration on the landed code, call by call.', CHECK),
  (SPEC + 'basic/conversions-coercions.tex#Coercion Resolution', 'Which declaration such a call runs.', CHECK),
  (R_C + '2. The form of the visitor', 'The 28 kinds of expression, each one method.', CHECK),
  (R_C + '3. The decisions', 'What the probe decided.', CHECK),
  (R_C + '4. The function that converts', 'When a cast comes.', CHECK),
  (R_C + '5. The proof', 'What need not run again.', CHECK),
  (R_C + '6. The rows', 'Each test with its failure on the old code, and the drafts for your record.md.', CHECK),
  (R_C + '11. What is open', 'What stays open, and for whom.')], ['S'],
  [('fast-misc/ArmInLineJUTest', -1, 'testAnArmWithATryKeepsItsTask goes, since an arm with a try runs in line now, which the two other tests ask of it')])


def chosen(argv):
    def flag(name):
        ids = argv[argv.index(name) + 1].split(',') if name in argv else []
        if any(r not in R for r in ids):
            sys.exit('%s names no rung: %s' % (name, ids))
        return ids
    only, out = flag('--only'), flag('--without')
    return [r for r in R if (r in only or not only) and r not in out]


def problems(ids):
    root = os.environ.get('FORTRESS_HOME') or os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../..'))
    out = []
    for rid in ids:
        f = R[rid]
        keys = [b[0] for b in f['briefing']]
        if len(set(keys)) != len(keys):
            out.append((rid, 'a key twice'))
        for t in [f['blurb']] + [b[1] for b in f['briefing']]:
            if not t.endswith('.') or any(ord(c) > 127 for c in t) or '`' in t or '\n' in t:
                out.append((rid, 'a text that is not one ASCII sentence line: ' + t[:80]))
        size = 0
        for b in f['briefing']:
            k = b[0]
            if re.search(r'["`$\\\n]', k) or k.startswith('-') or '.claude/skills/' in k:
                out.append((rid, 'a key that the script refuses: ' + k))
                continue
            r = subprocess.run(['bash', 'explorations/coordinator/tools/facts-extract.sh', '--check', k], capture_output=True, text=True, cwd=root)
            found = re.findall(r'\[([0-9]+) bytes\]', r.stdout)
            if r.returncode or len(found) != 1:
                out.append((rid, 'a key that is not one place: ' + k + ' | ' + (r.stdout + r.stderr).strip()[-300:]))
            size += sum(map(int, found))
        print(rid, len(keys), 'keys,', sum(CHECK in b for b in f['briefing']), 'checks,', size, 'bytes')
    return out


if __name__ == '__main__':
    ids = chosen(sys.argv)
    bad = problems(ids)
    for b in bad:
        print('PROBLEM', *b)
    print('rungs', ', '.join(ids), 'problems', len(bad))
    sys.exit(1 if bad else 0)
