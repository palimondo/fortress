# The briefing and checks lists of climb batch 39's rungs (CLIMB-BATCH-39.md, section 1, "The manifest, rung by
# rung"), for the batch workflow (explorations/coordinator/climb-batch-workflow.md, "The manifest and the scatter"),
# made from plan-38/manifest/lists38.py: each list holds what the rung's section cites, the decisions, the ledger
# rows, the facts that name them and the code they rest on, and no process position or harness fact, which the
# brief's role text and the fortress-repo skill carry. POSITIONS and FACTS entries are keyed by their numbers. Each
# briefing entry is its facts-extract.sh key, one line on why it is there, and CHECK where the record marks it
# (check): the checks list, read by the skeptic, a repair round and a judge, is those keys in order. No key holds a
# backslash, a backtick, a dollar sign or a double quote, which the script refuses; facts-extract matches a heading
# without its backticks.
# The record's two runs (section 6, "The generator"): run 1, climb batch 39, the rungs G, P, L and K; run 2, climb
# batch 39b, the rung S, written on run 1's landed tree (RUNS; gen39.py and check39.js take --run).
# The keys are each rung's briefing bullets in section 1, in their order, each as the record writes it, its backticks
# dropped and REC, SPEC and SRC spelled out as section 1's opening paragraph gives them, each with the record's
# reason, its backticks dropped and its first letter capitalized but where it opens with a code name; a check is
# marked on its entry. The forks: the record's one forks key, REC "Forks the batch takes", section 3's forks whole,
# in every briefing once, as a check.
# KEY_FIXES: a key of the record that this file holds in another form, each with the reason; check39.js reads the
# record's key through it. None in this record: no key of section 1 holds a backtick, a backslash or a double quote.
# Run 2's lists are read again on run 1's landed tree before its launch (the record's section 6, "Before the launch").
# lists(ids) gives the lists of the rungs ids; LISTS and REASONS are lists(IDS).
# `python3 -B lists39.py [--run 1|2]` checks every key with facts-extract.sh --check (each must match exactly one
# place) and every reason's form, in $FORTRESS_HOME (this checkout by default), for the rungs of that run, or of all
# runs without --run, and prints the bytes of each rung's forks key; it is run again on the tree the batch is cut from.
import os
SRC = 'ProjectFortress/src/com/sun/fortress/'
REC = "doc:explorations/coordinator/CLIMB-BATCH-39.md#"
SPEC = "doc:Specification/"
_ROOT = os.environ.get('FORTRESS_HOME', os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../..')))
CHECK = True
# The record's one forks key, section 3's "Forks the batch takes" whole, which every rung reads.
FORKS_SECTION = REC + 'Forks the batch takes'

G_BRIEFING = [
  ('ledger:1169', "A nullary big operator as another call's argument, which closes.", CHECK),
  ('ledger:643', "An inherited generic method called by name inside another trait, as a Vector's + and -, which closes.", CHECK),
  ('ledger:1170', "An array's generic map or ivmap called through the type Array, which closes.", CHECK),
  ('ledger:1234', "The write m[i,j] := on the library's Matrix at offset of a pair, which closes.", CHECK),
  ('ledger:1281', "An override bridge reached through a supertrait not the first, run once after R-1234's fix.", CHECK),
  ('ledger:1140', "A failing assert with a message, run once after R-1170's fix."),
  ('ledger:1280', "A rank-2 range's every at BoundedRange's descriptor, run once after R-1234's fix."),
  ('P-180', 'A defect fixed as the work goes, and its workaround dropped.'),
  ('F-436', 'The bridges at a narrower return type, and the limits that your rows remove.', CHECK),
  ('F-378', 'A compiled method takes a declared tuple parameter as its elements, and the bridges join them.', CHECK),
  (SPEC + 'basic/traits.tex#Method Declarations', "Which declarations a trait's extenders inherit."),
  (SPEC + 'basic/expressions/reductions.tex#Summations and Other Reduction Expressions', "The big operators whose nullary form R-1169's site compiles."),
  ('code:' + SRC + 'compiler/codegen/CodeGen.java#public void forOpExpr(OpExpr x) {', "R-1169's site; evaluateSubExprsAppropriately follows it.", CHECK),
  ('code:' + SRC + 'compiler/codegen/CodeGen.java#private void narrowingBridges(TraitType tt) {', 'The object pass of the bridges, which leaves out generic methods.', CHECK),
  (REC + 'The probe: bridges not forwarded through a later supertrait', "The cause of R-1170 and R-1234 in the library's classes and in two pairs of small programs.", CHECK),
  (REC + "The probe: the call names the finder by the subtrait's instance", "R-643's two names."),
  (REC + 'The probe: a unit operand of a nullary operator', "R-1169's bytecode."),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

P_BRIEFING = [
  ('ledger:1054', "An object's dotted method overloaded at a pair and at another type, and its form in the library's Array2 and Array3, which closes.", CHECK),
  ('ledger:1278', "A dispatch method's generic arm cast at the arm's own static parameters, which closes where small.", CHECK),
  ('ledger:1171', "The read at the pair's elements, which stands behind your arm on the library's matrices and is run 2's."),
  ('P-180', 'A defect fixed as the work goes, and its workaround dropped.'),
  ('F-378', 'A compiled method takes a declared tuple parameter as its elements, and the bridges join them.', CHECK),
  (SPEC + 'basic/overloading.tex#Applicability to Dotted Method Calls', 'The rule your dispatch builds.'),
  (REC + 'The probe: the arm of a dispatch method for a pair', "The arm's bytecode in Array2's class.", CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

L_BRIEFING = [
  ('ledger:1343', "strToFloat takes an exponent's characters for digits, which closes.", CHECK),
  ('ledger:1342', 'The scalar extension answers the unsized Array, which closes once the sized declarations land.', CHECK),
  ('ledger:1263', "The api's String lacks the component's || at tuples of four to six, which closes.", CHECK),
  ('P-27', 'A form that the library has for one rank and lacks for another goes into the library, in its own way.', CHECK),
  ('P-157', "The arrays' scalar + and - stand beside the vectors' own, and the exclusion test that reads it.", CHECK),
  ('P-180', 'A defect fixed as the work goes, and its workaround dropped.'),
  ('P-172', "A decimal converts into RR64 with one rounding, the reading strToFloat's exact sum keeps."),
  ('code:Library/FortressLibrary.fss#strToFloat(s: String): RR64 = do', "R-1343's site.", CHECK),
  ('doc:explorations/perf-probes/self-type-exclusion/REPORT.md#In short', 'How the exclusion test came to accept the array block, and where it reads the self type and the bounds.', CHECK),
  (REC + 'The probe: the sized scalar extension under the checker', "The sixteen declarations, walk's run and the checker's refusal.", CHECK),
  (REC + "The check's probe: the shape of fork L1's refusal", 'The shape that the refusal needs and the one that passes, on the base build.', CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

K_BRIEFING = [
  ('ledger:837', "An object's field declared without a type, which closes.", CHECK),
  ('ledger:1174', 'A rank-2 subscripted assignment on the unsized Array, which closes.', CHECK),
  ('ledger:1341', 'An exported varargs function without its return type, which closes.', CHECK),
  ('ledger:1339', "A generic function passed beside a generic call, which closes at fork K1's default.", CHECK),
  ('ledger:1332', "The export check's cover reads no return clause at a generic declaration, which closes.", CHECK),
  ('ledger:1333', "The code generator's half under the same reading of the cover, run 2's."),
  ('P-51', "The checker retries a call written as another call's argument, to unify inference across contexts.", CHECK),
  ('P-156', 'A tuple of Index types is an Index, so m[i, j] passes one index.', CHECK),
  ('P-182', "The export check keeps the 2012 cover, a wider declaration satisfying the api's narrower ones.", CHECK),
  ('P-180', 'A defect fixed as the work goes, and its workaround dropped.'),
  ('F-370', "The checker takes each type a declaration leaves out from the exported api's declaration of it.", CHECK),
  (SPEC + 'basic/objects.tex#Field Declarations', 'A field declaration is syntactically a variable declaration.'),
  (SPEC + 'basic/inference.tex#The Static Arguments of a Call', "How a call's static arguments are inferred, R-1339's citation."),
  (SPEC + 'basic/components/source-code.tex#Export Statements', 'The cover and its return clause.'),
  ('code:' + SRC + 'scala_src/typechecker/Thunker.scala#Must provide type for initializer', "R-837's first site.", CHECK),
  ('code:' + SRC + 'scala_src/typechecker/impls/Operators.scala#case SSubscriptExpr(info @ SExprInfo(span, paren, _), obj, subs, Some(op), sargs) =>', "R-1174's site, where the subscripts and the value become the arguments.", CHECK),
  ('code:' + SRC + 'scala_src/typechecker/impls/Functionals.scala#private def retypedApplication(preCandidates: List[PreAppCandidate],', "The argument retry of P-51, R-1339's site.", CHECK),
  ('code:' + SRC + 'scala_src/typechecker/ExportChecker.scala#private def returnBelow(ta: TypeAnalyzer, g: JavaFunction, f: JavaFunction): Boolean =', "R-1332's site.", CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

S_BRIEFING = [
  ('ledger:1171', 'The read w[i,j] below Matrix, which closes.', CHECK),
  ('ledger:1173', 'A call that opens a reflected size dies at load, which closes.', CHECK),
  ('ledger:1335', 'A closure that captures a sized local it does not read, which closes.', CHECK),
  ('ledger:983', 'The unread capture of a variable named as a static parameter, which closes with R-1335.'),
  ('ledger:1333', 'An api declaration that a generic one covers, called compiled, which closes.', CHECK),
  ('ledger:1332', "The checker's half under the same reading, run 1's."),
  ('P-41', 'A size travels at run time as a descriptor, as a type argument does.', CHECK),
  ('P-85', "The array design's questions, which this rung leaves as they are."),
  ('P-182', 'The export check keeps the 2012 cover.'),
  ('P-180', 'A defect fixed as the work goes, and its workaround dropped.'),
  ('F-378', 'A compiled method takes a declared tuple parameter as its elements, and the bridges join them.', CHECK),
  ('F-270', 'The checker opens a value of a trait whose comprises clause lists a type at a where-clause size.', CHECK),
  ('F-129', 'A size travels as a descriptor, and a reflected size runs compiled when dispatched on.', CHECK),
  ('F-451', "Sized vectors run compiled, and the walls that this rung's rows are."),
  ('F-444', "A compiled call names an api's uncovered declaration where the cover drops one."),
  (SPEC + 'basic/trait-parameters.tex#Nat and Int Parameters', 'The opening of a NatParam to its size.'),
  ('code:' + SRC + 'compiler/codegen/CodeGen.java#public void forFnExpr(FnExpr x) {', "R-1335's site, the closure's class and its captures."),
  ('code:' + SRC + 'compiler/codegen/CodeGen.java#Function apiDeclarationAbove(APIName api, Functional d) {', "R-1333's site.", CHECK),
  (REC + "The probe: the subscript at the pair's elements", 'Which classes answer the subscript, and at which descriptors.', CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

# A key of the record's section 1 that this file holds in another form: {record's key: (this file's key, reason)}.
KEY_FIXES = {}

# The two runs of the record, each in the manifest's order (section 1's table).
RUNS = {'1': ('G', 'P', 'L', 'K'), '2': ('S',)}
ORDER = RUNS['1'] + RUNS['2']
_B = {'G': G_BRIEFING, 'P': P_BRIEFING, 'L': L_BRIEFING, 'K': K_BRIEFING, 'S': S_BRIEFING}
IDS = tuple(r for r in ORDER if _B[r])
assert all([e[0] for e in _B[r]].count(FORKS_SECTION) == 1 for r in IDS), 'each briefing names the forks once'


def lists(ids=IDS):
    """(LISTS, REASONS) for the rungs ids: LISTS[r] is (briefing keys, checks keys), REASONS[r] the (key, reason) pairs."""
    assert all(r in IDS for r in ids), ids
    out_l, out_r = {}, {}
    for r in ids:
        es = [(e[0], e[1], len(e) > 2 and e[2]) for e in _B[r]]
        out_l[r] = ([k for k, _, _ in es], [k for k, _, c in es if c])
        out_r[r] = [(k, why) for k, why, _ in es]
    return out_l, out_r


LISTS, REASONS = lists(IDS)


def reason_problems(rid, reasons=None):
    out = []
    for k, r in (reasons or REASONS)[rid]:
        if not r or not r.strip():
            out.append((k, 'no reason'))
        elif '\n' in r or '`' in r or any(ord(c) > 127 for c in r):
            out.append((k, 'a reason is one ASCII line with no backtick'))
        elif not r.endswith('.') or len(r) > 240:
            out.append((k, 'a reason ends with a full stop and is at most 240 characters'))
    return out


if __name__ == '__main__':
    import subprocess, re, sys
    root = _ROOT
    bad = 0
    print('tree', root)
    run = sys.argv[sys.argv.index('--run') + 1] if '--run' in sys.argv else None
    assert run is None or run in RUNS, 'usage: lists39.py [--run 1|2]'
    CHECKED = RUNS[run] if run else IDS
    print('rungs', ', '.join(CHECKED), '(run ' + run + ')' if run else '(all runs)')
    LISTS, REASONS = lists(IDS)

    def check(keys):
        r = subprocess.run(['bash', 'explorations/coordinator/tools/facts-extract.sh', '--check'] + list(keys), capture_output=True, text=True, cwd=root)
        return r, [int(x) for x in re.findall(r'\[([0-9]+) bytes\]', r.stdout)]
    # Each fixed key and the record's key it stands for: the same one place, file and lines.
    def place(key):
        r, _ = check([key])
        m = re.search(r'\s(\S+:[0-9]+-[0-9]+)\s+\[[0-9]+ bytes\]', r.stdout)
        return m.group(1) if r.returncode == 0 and m else None
    for rk, (lk, why) in KEY_FIXES.items():
        pr, pl = place(rk), place(lk)
        print('key fixed:', rk, '->', lk, '|', pr, 'and', pl, '|', why)
        if not pr or pr != pl:
            print('   PROBLEM the fixed key and the record\'s key are not one place'); bad += 1
    for rid in CHECKED:
        b, c = LISTS[rid]
        rp = reason_problems(rid, REASONS)
        print(rid, 'reasons', len(REASONS[rid]), 'for', len(b), 'briefing keys |', 'problems', len(rp))
        for k, why in rp: print('   PROBLEM', why, ':', k[:200])
        if rp: bad += 1
        for name, keys in (('briefing', b), ('checks', c)):
            if len(set(keys)) != len(keys):
                print('   PROBLEM duplicate key in', rid, name); bad += 1
            badk = [k for k in keys if not k.strip() or k.startswith('-') or re.search(r'["`$\\\n]', k) or any(ord(ch) > 127 for ch in k)]
            if badk:
                print('   PROBLEM keys the script refuses', rid, name, badk); bad += 1
            if name == 'checks':
                stray = [k for k in keys if k not in b]
                if stray:
                    print('   PROBLEM checks keys not in the briefing', rid, stray); bad += 1
            r, _ = check(keys)
            lines = r.stdout.strip().splitlines()
            probs = [l for l in lines if 'not one' in l or 'NOT FOUND' in l or 'no match' in l.lower() or 'no line of' in l or 'no such file' in l]
            total = [l for l in lines if l.startswith('Total')]
            print(rid, name, 'keys', len(keys), 'exit', r.returncode, '|', total[0] if total else r.stderr.strip()[:200])
            for l in probs: print('   PROBLEM', l[:300])
            if r.returncode or probs:
                bad += 1
                if os.environ.get('VERBOSE'): print(r.stdout)
        # The forks key alone: what the rung reads of section 3.
        fk = [k for k in b if k == FORKS_SECTION]
        r, sizes = check(fk)
        total = [l for l in r.stdout.strip().splitlines() if l.startswith('Total')]
        print(rid, 'forks', ', '.join(k.split('#')[-1] for k in fk), '(whole) |', ' + '.join(map(str, sizes)), '=', sum(sizes), 'bytes |', total[0] if total else r.stderr.strip()[:200])
        if r.returncode or len(sizes) != len(fk) or len(fk) != 1:
            print('   PROBLEM the forks key is not held once, or matches no one place'); bad += 1
    print('bad lists', bad)
    sys.exit(1 if bad else 0)
