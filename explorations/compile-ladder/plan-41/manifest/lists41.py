# The briefing and checks lists of climb batch 41's rungs (CLIMB-BATCH-41.md, section 1, "The manifest, rung by
# rung"), for the batch workflow (explorations/coordinator/climb-batch-workflow.md, "The manifest and the scatter"),
# made from plan-40/manifest/lists40.py: each list holds what the rung's section cites, the decisions, the ledger
# rows, the facts that name them, the probes' sections and the code they rest on, and no process position or harness
# fact, which the brief's role text and the fortress-repo skill carry. POSITIONS and FACTS entries are keyed by their
# numbers. Each briefing entry is its facts-extract.sh key, one line on why it is there, and CHECK where the record
# marks it (check): the checks list, read by the skeptic, a repair round and a judge, is those keys in order. No key
# holds a backslash, a backtick, a dollar sign or a double quote, which the script refuses; facts-extract matches a
# heading without its backticks.
# The record is one run, climb batch 41, the rungs K, C, A, T, P and G in that order (RUNS); no rung is optional.
# The keys are each rung's briefing bullets in section 1, in their order, each as the record writes it, its backticks
# dropped and REC, SPEC and SRC spelled out as section 1's opening paragraph gives them, each with the record's
# reason, its backticks dropped and its first letter capitalized but where it opens with a code name; a check is
# marked on its entry. The forks: the record's one forks key, REC "Forks the batch takes", section 3's forks whole,
# in every briefing once, as a check.
# KEY_FIXES: a key of the record that this file holds in another form, each with the reason; check41.js reads the
# record's key through it. None in this record.
# Draft row D-2, filed before the launch as R-1461, is cited by its heading of compile-ladder/plan-41/rows-to-file.md,
# which holds its runs and stays, its reason naming the row's number; D-4, filed as R-1463, is no key (the record's
# section 6, "Before the launch", step 1).
# lists(ids) gives the lists of the rungs ids; LISTS and REASONS are lists(IDS).
# `python3 -B lists41.py` checks every key with facts-extract.sh --check (each must match exactly one place) and
# every reason's form, in $FORTRESS_HOME (this checkout by default), and prints the bytes of each rung's forks key;
# it is run again on the tree the batch is cut from.
import os
SRC = 'ProjectFortress/src/com/sun/fortress/'
REC = "doc:explorations/coordinator/CLIMB-BATCH-41.md#"
SPEC = "doc:Specification/"
_ROOT = os.environ.get('FORTRESS_HOME', os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../..')))
CHECK = True
# The record's one forks key, section 3's "Forks the batch takes" whole, which every rung reads.
FORKS_SECTION = REC + 'Forks the batch takes'

K_BRIEFING = [
  ('ledger:1435', "C4's wall, two ranges of one shape unequal compiled, which closes.", CHECK),
  ('ledger:1457', 'The general gap, an overload reached through a later supertrait; its plain half closes, its generic half where small.', CHECK),
  ('ledger:1460', "A fresh instance table at each call at an opened size, 21 % of C4's step, which closes.", CHECK),
  ('ledger:1455', "An RTTI writer that takes no size computed from the object's sizes, which closes where small."),
  ('P-180', 'A defect fixed as the work goes, and its workaround dropped.'),
  ('F-490', "The compiled class's dispatch, and the first supertrait.", CHECK),
  ('F-456', 'A call at an opened size and how the code generator instantiates its callee.'),
  (SPEC + 'basic/overloading.tex#Overloading Resolution', 'The most specific declaration runs, whatever the order of an extends clause.', CHECK),
  (SPEC + 'basic/expressions/if.tex#If Expressions', "An if without else has clauses of type (), the full checks' line."),
  ('code:' + SRC + 'compiler/codegen/CodeGen.java#    private Map<IdOrOpOrAnonymousName, MultiMap<Integer, Functional>> dumpOverloadedMethodChaining(String [] superInterfaces, boolean includeCurrent) {', "R-1435's site, the dispatch written only for the type's own names.", CHECK),
  ('code:' + SRC + 'compiler/codegen/CodeGen.java#    private boolean openedSizeCall(_RewriteFnApp x, FnRef fn, Expr arg) {', "R-1460's site, the fresh table at the call.", CHECK),
  ('doc:explorations/compile-ladder/plan-41/probes/r1435/REPORT.md#4. The fix', "The probe's fix, its scope and its size.", CHECK),
  ('doc:explorations/compile-ladder/plan-41/probes/r1435/REPORT.md#8. What the fix leaves', 'The generic half and its probe program.'),
  ('doc:explorations/perf-probes/naive-costs/REPORT.md#2. Cost (a): a fresh table of instances at every call at an opened size', "The cause, the team's static tables, the fix and its gain.", CHECK),
  ("doc:explorations/compile-ladder/plan-41/probes/composition/notes.md#3. The full checks and C5's check beside C4, on the same tree", "The full checks' line under the checker and its respelling.", CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

C_BRIEFING = [
  ('ledger:1436', "C5's wall, a generic functional method's own static argument captured by the type's lifted parameter, which closes.", CHECK),
  ('ledger:1458', "Its sibling, a receiver's static argument named like the method's own parameter, which closes.", CHECK),
  ('ledger:470', 'A written static argument at a top-level call unchecked against its bound, which closes where small.'),
  ('P-180', 'A defect fixed as the work goes, and its workaround dropped.'),
  ('F-474', 'How a generic functional method of a generic type compiles and is named.', CHECK),
  (SPEC + 'basic/traits.tex#Method Declarations', 'A functional method with static parameters of its own, in a generic trait or object.', CHECK),
  ('code:' + SRC + 'scala_src/useful/STypesUtil.scala#  def isDynamicallyApplicable(overloading: Overloading,', "R-1436's site, the two substitutions.", CHECK),
  ('code:' + SRC + 'scala_src/useful/STypesUtil.scala#  def inferLiftedStaticParams(fnType: ArrowType, argType: Type,', "R-1458's site.", CHECK),
  ('code:' + SRC + 'scala_src/useful/STypesUtil.scala#  private def instantiateMethodApart(m: Method, as: JList[StaticArg]): Method = {', "The renaming apart that R-627's dotted form took, the precedent for R-1458."),
  ('doc:explorations/compile-ladder/plan-41/probes/r1436/REPORT.md#3. The fix and its test', "The probe's fix, its test and its neighbours.", CHECK),
  ("doc:explorations/compile-ladder/plan-41/probes/r1436/REPORT.md#5. The sibling: a receiver's argument named as the method's own parameter", "R-1458's program and its place.", CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

A_BRIEFING = [
  ('ledger:1063', "The checker's crash on a grammar api's Id gap, the APL program's first wall, which closes.", CHECK),
  ('ledger:1441', 'The binding template refused, the parentheses round a gap lost in the expansion, which closes.', CHECK),
  ('ledger:291', "A template naming the program's function, which closes with R-1063's test under the one library."),
  ('ledger:1202', "A typed lambda in a template, which closes with R-1063's test under the one library."),
  ('ledger:290', 'A whole template unparenthesized, which closes where small.'),
  ('ledger:1177', 'A name read through an Id gap, which closes where small.'),
  ('P-180', 'A defect fixed as the work goes, and its workaround dropped.'),
  ('F-492', "The checker's three walks of an api, and the Walker's template gap.", CHECK),
  ('F-493', "A template's parenthesized gap at the parse and at the expansion.", CHECK),
  ('code:' + SRC + 'syntax_abstractions/phases/Transform.java#    public Node forTemplateGapOnly(TemplateGap that,', 'Where the expansion gives a gap its value.', CHECK),
  ('doc:explorations/compile-ladder/plan-41/probes/apl-compiled/REPORT.md#2. Wall 1: R-1063', 'The cause, the fix and its test.', CHECK),
  ('doc:explorations/compile-ladder/plan-41/probes/apl-compiled/REPORT.md#3. Wall 2: R-1441', 'The cause, the fix and its test, and the walk runs.', CHECK),
  ('doc:explorations/compile-ladder/plan-41/probes/composition/notes.md#2. The base, and the four wall fixes together', 'The APL program 7 of 7 compiled with the four fixes and no hack.'),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

T_BRIEFING = [
  ('doc:explorations/compile-ladder/plan-41/rows-to-file.md#D-2: every arm after the first is made a task before it is offered', 'The row that you close, R-1461, its runs and its probe.', CHECK),
  ('P-187', 'The pedigree stays, and an arm run in place keeps its place in it.', CHECK),
  ('P-176', 'A numeral at a place denotes one value, made once.', CHECK),
  ('P-175', "The compiled path forks a call's arguments and a group's arms, and the range stops at a grain."),
  ('ledger:640', "A deep forked recursion that overflows a worker's stack at four threads, run once after your fix."),
  ('F-350', 'How each path forks its groups, its tuples and its arguments.', CHECK),
  (SPEC + 'basic/evaluation/parallelism.tex#Threads and Parallelism', 'Implicit threads, and a group that completes abruptly.'),
  ('code:' + SRC + 'compiler/codegen/CodeGen.java#    private void genParallelExprs(List<? extends Expr> args, Type domain_type, List<VarCodeGen> vcgs, boolean clearStackAtEnd) {', "The site, the arms' tasks made at the group's start.", CHECK),
  ('code:' + SRC + 'runtimeSystem/BaseTask.java#    private static boolean unsafeWorthSpawning() {', 'The question that forkIfProfitable asks.'),
  ('doc:explorations/perf-probes/naive-costs/REPORT.md#3. Cost (b): a task object for every arm, also where nothing forks', "The cause, the team's reasons, the fix and the pedigree's order.", CHECK),
  ('doc:explorations/perf-probes/naive-costs/REPORT.md#6. What a rung could take test first', 'The tests that (b) needs and its open points.', CHECK),
  ('code:ProjectFortress/compiler_tests/DrandomScheduleFreeCompiled.fss#draws(d: ZZ32): ZZ32 =', "The pedigree's test, at four threads in the suite."),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

P_BRIEFING = [
  ('P-188', "The comparison's flip named CONVERSE, and INVERSE renamed everywhere.", CHECK),
  ('P-187', 'Drandom and drandomZZ32 into the one library, with the pedigree that they read.', CHECK),
  ('F-350', "How each path forks, which decides each task's place in its path's fork tree."),
  ('code:Library/FortressLibrary.fsi#    abstract opr INVERSE(self): Comparison', 'The first of the names that you rename, in the api.', CHECK),
  ('code:ProjectFortress/library_tests/ComparisonTest1.fss#component ComparisonTest1', "The team's test that then runs on the one library as written.", CHECK),
  ('code:ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss#drandom(i : RR64) : RR64 = jDeterministicRandomDouble(i)', "The prelude's binding that the one library takes.", CHECK),
  ('code:' + SRC + 'nativeHelpers/DeterministicRandom.java#    public static double deterministicRandomDouble(double exclusiveMax) {', "The helper, which reads the compiled task's pedigree.", CHECK),
  ('code:' + SRC + 'runtimeSystem/BaseTask.java#    public BaseTask(BaseTask parent) {', "The compiled pedigree, taken in the child's constructor.", CHECK),
  ('code:' + SRC + 'interpreter/evaluator/tasks/BaseTask.java#    public BaseTask(BaseTask p) {', "Walk's task, which has no pedigree yet."),
  ('code:' + SRC + 'interpreter/evaluator/Evaluator.java#    <T extends Expr> List<FValue> evalExprListParallel(List<T> exprs) {', "Walk's elements in parallel or in sequence, by worthSpawning."),
  ('code:ProjectFortress/compiler_tests/DrandomScheduleFreeCompiled.fss#draws(d: ZZ32): ZZ32 =', "The compiled test of the pedigree's schedule-freedom."),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

G_BRIEFING = [
  ('P-186', 'One run-time grain knob, read on both paths, which the scalar ranges, the strided ranges and mul take.', CHECK),
  ('P-175', "The one library's parallel range stops its split at a grain, not at single elements.", CHECK),
  ('ledger:609', 'An implicit strided subscript completed from the wrong end, which closes where small.'),
  ('ledger:522', 'A strided range that overflows at its construction, which closes where small.'),
  ('F-350', "How each path forks, and the range's grain of 16.", CHECK),
  ('F-489', "Where the compiled step's time goes, the product first."),
  ('code:' + SRC + 'nativeHelpers/runtime.java#    public static int loopChunk()  { return FortressExecutable.loopChunk;}', "The knob's reader, which P-186 names.", CHECK),
  ('code:' + SRC + 'runtimeSystem/FortressExecutable.java#    static int getLoopChunk() {', "The knob's environment variable and its default of 1 today.", CHECK),
  ('code:Library/CompilerLibrary.fss#    loopChunk = jLoopChunk()', "The prelude's parloop, which reads the same knob."),
  ('code:Library/RangeInternals.fss#private grainSize: ZZ32 = 16', "The scalar range's constant grain.", CHECK),
  ('code:Library/FortressLibrary.fss#        mm(a:ZZ32,i:ZZ32,b:ZZ32,j:ZZ32,c:ZZ32,k:ZZ32):() =', "The product's recursion that the leaf stops.", CHECK),
  (SPEC + 'advanced/parallelism-locality/defining-generators.tex#Use and Definition of Generators', 'The blocked range, whose blocks below a size run in sequence.'),
  ('doc:explorations/perf-probes/microgpt-compiled/REPORT.md#8. Follow-up: a leaf for the matrix product, on walk and compiled', 'The leaf, its order of additions, its gains, the strided grain.', CHECK),
  ('doc:explorations/compile-ladder/plan-41/probes/composition/notes.md#4. Every planned code change together', 'The leaf at 16 a dimension with every other change, its values unchanged compiled.'),
  ("doc:explorations/compile-ladder/plan-41/probes/prelude-harvest/REPORT.md#1.5 The run time's knobs", "The run time's knobs that the prelude's code reads."),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

KEY_FIXES = {}

RUNS = {'1': ('K', 'C', 'A', 'T', 'P', 'G')}
OPTIONAL = {'1': ()}
ORDER = RUNS['1']
_B = {'K': K_BRIEFING, 'C': C_BRIEFING, 'A': A_BRIEFING, 'T': T_BRIEFING, 'P': P_BRIEFING, 'G': G_BRIEFING}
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
    CHECKED = IDS
    print('rungs', ', '.join(CHECKED), '(the one run)')
    LISTS, REASONS = lists(IDS)

    def check(keys):
        r = subprocess.run(['bash', 'explorations/coordinator/tools/facts-extract.sh', '--check'] + list(keys), capture_output=True, text=True, cwd=root)
        return r, [int(x) for x in re.findall(r'\[([0-9]+) bytes\]', r.stdout)]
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
