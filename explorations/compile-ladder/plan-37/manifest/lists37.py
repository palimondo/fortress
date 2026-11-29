# The briefing and checks lists of climb batch 37's rungs (CLIMB-BATCH-37.md, section 1, "The manifest, rung by
# rung"), for the batch workflow (explorations/coordinator/climb-batch-workflow.md, "The manifest and the scatter"),
# made from plan-36/manifest/lists36.py: each list holds what the rung's section cites, the decisions, the ledger
# rows, the facts that name them and the code they rest on, and no process position or harness fact, which the
# brief's role text and the fortress-repo skill carry. POSITIONS and FACTS entries are keyed by their numbers. Each
# briefing entry is its facts-extract.sh key, one line on why it is there, and CHECK where the record marks it
# (check): the checks list, read by the skeptic, a repair round and a judge, is those keys in order. No key holds a
# backslash, a backtick, a dollar sign or a double quote, which the script refuses; facts-extract matches a heading
# without its backticks.
# The record's two runs (section 6, "The generator"): run 1, climb batch 37, the rungs K, G, A and P; run 2, climb
# batch 37b, the rungs W, L, U and N, written on run 1's landed tree (RUNS; gen37.py and check37.js take --run).
# The keys are each rung's briefing bullets in section 1, in their order, each as the record writes it, its backticks
# dropped and REC, SPEC and SRC spelled out as section 1's opening paragraph gives them, each with the record's
# reason, its backticks dropped and its first letter capitalized but where it opens with a code name; a check is
# marked on its entry. The forks: the record's one forks key, REC "Forks the batch takes", section 3's forks whole,
# in every briefing once, as a check.
# KEY_FIXES: a key of the record that this file holds in another form, each with the reason; check37.js reads the
# record's key through it. None in this record: no key of section 1 holds a backtick, a backslash or a double quote.
# Both runs' lists are read again on the tree each run is cut from: run 1's on the tree that run 2 of climb batch 36
# lands, run 2's on run 1's landed tree (the record's section 6, "Before the launch").
# lists(ids) gives the lists of the rungs ids; LISTS and REASONS are lists(IDS).
# `python3 -B lists37.py [--run 1|2]` checks every key with facts-extract.sh --check (each must match exactly one
# place) and every reason's form, in $FORTRESS_HOME (this checkout by default), for the rungs of that run, or of both
# runs without --run, and prints the bytes of each rung's forks key; it is run again on the tree the batch is cut from.
import os
SRC = 'ProjectFortress/src/com/sun/fortress/'
REC = "doc:explorations/coordinator/CLIMB-BATCH-37.md#"
SPEC = "doc:Specification/"
_ROOT = os.environ.get('FORTRESS_HOME', os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../..')))
CHECK = True
# The record's one forks key, section 3's "Forks the batch takes" whole, which every rung reads.
FORKS_SECTION = REC + 'Forks the batch takes'

K_BRIEFING = [
  ('ledger:842', 'The getter refused for an api field, which closes.', CHECK),
  ('ledger:768', 'The bool static argument that no export matches, which closes.', CHECK),
  ('ledger:839', "The value parameters' names that the export check ignores, which closes.", CHECK),
  ('ledger:1074', 'The try that ends in numerals at an untyped binding, which closes.', CHECK),
  ('ledger:1075', 'The tuple binding to a case or a try of numeral tuples, which closes.', CHECK),
  ('ledger:1043', "The atomic expression's numeral arms, which closes.", CHECK),
  ('ledger:1129', 'The array literal whose every element fails, which closes.', CHECK),
  ('P-180', 'A defect fixed as the work goes, and its workaround dropped.'),
  ('F-294', "The export rule, and the check's four departures from it.", CHECK),
  ('F-297', 'The abstract members, and an api field met by a getter.'),
  ('F-380', "A numeral at a block's end converts where it stands, and the try and case forms that do not.", CHECK),
  (SPEC + 'basic/components/source-code.tex#Export Statements', 'What satisfies an exported declaration.', CHECK),
  ('code:' + SRC + 'scala_src/typechecker/ExportChecker.scala#private def equalMember(inAPI: Decl, inComp: Decl): Boolean =', 'Where an api field is matched only by a field.'),
  ('code:' + SRC + 'scala_src/typechecker/impls/Functionals.scala#private def joinNumerals(e: Expr): Option[List[Expr]] = {', 'The numeral joins, the precedent of each case to add.', CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

G_BRIEFING = [
  ('ledger:790', 'The repeated parent that fails at class load, which closes.', CHECK),
  ('ledger:396', 'The local variable of tuple type, which closes.', CHECK),
  ('ledger:413', 'The dispatched arm with a generic bound, which closes.', CHECK),
  ('ledger:889', 'The tuple that holds Any in an extends clause, which closes.', CHECK),
  ('ledger:368', "The private helper method that stops the wrapper generator, which closes in part.", CHECK),
  ('ledger:366', 'The object with only an opr static parameter, which closes.', CHECK),
  ('P-180', 'A defect fixed as the work goes, and its workaround dropped.'),
  ('F-39', 'An opr static argument, and the change to MethodInstantiater measured for row 366.', CHECK),
  ('F-129', "A size carried as a descriptor, and row 413's two forms."),
  ('F-268', 'Any as a static argument in an extends clause, and the tuple that crashes.', CHECK),
  ('F-106', 'The native-wrapper generator wraps every method, private ones included.'),
  ('code:' + SRC + 'compiler/OverloadSet.java#private void generateRTTIfromStaticType(MethodVisitor mv, Type t) {', "Row 413's first site.", CHECK),
  ('code:' + SRC + 'runtimeSystem/MethodInstantiater.java#public void rttiReference(String owner) {', "Row 366's site, the factory called where no parameter is left.", CHECK),
  ('code:' + SRC + 'compiler/NamingCzar.java#public static String [] extendsClauseToInterfaces(', "Row 790's loop."),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

A_BRIEFING = [
  ('ledger:808', "The shifted Array2's slice, which closes.", CHECK),
  ('ledger:607', "FlatString's rangeContains, which closes.", CHECK),
  ('ledger:603', "The mapped sequential range's reverse, which closes.", CHECK),
  ('ledger:109', "Matrix's missing pmul, which closes.", CHECK),
  ('ledger:824', "The pure list's strided subscript, which closes.", CHECK),
  ('ledger:355', "PureList's api header, which closes.", CHECK),
  ('ledger:674', "The api's advice on a range subscript, which closes."),
  ('ledger:932', "The native arrays' unchecked subscripts, which closes.", CHECK),
  ('P-180', 'A defect fixed as the work goes, and its workaround dropped.'),
  ('F-279', "A shifted Array2's slice under walk, and row 808.", CHECK),
  ('F-83', "FlatString's rangeContains, and the test that pins its answers.", CHECK),
  ('F-82', "The ranges' map, and row 603's reverse."),
  ('F-264', 'The Vector and Matrix operators typed through cast, the form of pmul.'),
  ('F-285', "The clause forms' static arguments, and PureList's at row 824."),
  ('code:Library/FortressLibrary.fss#object SimpleMappedSeqIndexed', "Row 603's object, which declares no reverse."),
  ('code:Library/FortressLibrary.fss#offset(i:ZZ32):ZZ32 = do', "ReadableArray1's checked offset, which row 932's subscripts take."),
  ('code:ProjectFortress/LibraryBuiltin/NativeArray.fss#object PrimitiveArray', "Row 932's first object."),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

W_BRIEFING = [
  ('ledger:1006', 'The postfix operator after a power, which closes.', CHECK),
  ('ledger:1068', "A typecase tuple pattern's names, which closes.", CHECK),
  ('ledger:1065', "A typecase arm's name beside a type, which closes.", CHECK),
  ('ledger:1022', 'The block array literal of another size, which closes.', CHECK),
  ('ledger:1024', 'The block var bound to an array literal, which closes.', CHECK),
  ('ledger:920', 'The tuple under a type assumption, which closes.', CHECK),
  ('ledger:119', 'The bare ensures that crashes the desugarer, which closes.', CHECK),
  ('P-180', 'A defect fixed as the work goes, and its workaround dropped.'),
  ('F-368', "A top-level array literal built at its declared type, and the block's two departures.", CHECK),
  ('F-325', "A type assumption, and row 920's tuple."),
  (SPEC + 'basic/operators/juxtameaning.tex#Juxtaposition', 'Which items may follow an exponentiation.', CHECK),
  ('code:' + SRC + 'interpreter/evaluator/Evaluator.java#public FValue forTypecase(Typecase x) {', 'Where a typecase binds its names.', CHECK),
  ('code:' + SRC + 'interpreter/evaluator/LHSEvaluator.java#public Voidoid forLValue(LValue x) {', 'Where a block binds an array literal.', CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

L_BRIEFING = [
  ('ledger:372', 'The cyclic trait hierarchy that overflows the stack, which closes.', CHECK),
  ('ledger:761', 'The method over a bool static argument, which closes.', CHECK),
  ('ledger:1135', "The numeral type as a bound or a typecase arm's type, which closes.", CHECK),
  ('ledger:1019', 'The immutable top-level variable of arrow type, which closes.', CHECK),
  ('ledger:938', 'The spawned thread that throws, which closes.', CHECK),
  ('ledger:1045', "The team's test that fails before its check, which closes.", CHECK),
  ('P-180', 'A defect fixed as the work goes, and its workaround dropped.'),
  ('P-174', "A numeral type written only as a coercion's or an operator's parameter type.", CHECK),
  ('F-367', 'A generic function received at an arrow type, and row 1019.', CHECK),
  ('F-341', "Walk's numeral, and the numeral types written that it refuses at load."),
  (SPEC + 'basic/evaluation/parallelism.tex#Threads and Parallelism', 'What val, wait and ready do with an abrupt completion.', CHECK),
  ('code:' + SRC + 'nodes_util/NodeComparator.java#private static int subtypeCompareTo(StaticArg left, StaticArg right) {', "Row 761's site, the bool case left out.", CHECK),
  ('code:' + SRC + 'interpreter/evaluator/values/Coercions.java#public static FValue coerceToDeclared(Type t, Environment e, FValue v) {', "Row 1019's site."),
  ('code:' + SRC + 'interpreter/evaluator/tasks/SpawnTask.java#public void compute() {', "Row 938's site."),
  ('code:' + SRC + 'interpreter/evaluator/BuildEnvironments.java#public static void checkNumeralTypesWritten(List<? extends CUWrapper> units) {', "Row 1135's load check, the forms it reads."),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

P_BRIEFING = [
  ('ledger:27', 'The dim without a default clause, which closes.', CHECK),
  ('ledger:128', 'The getter in an object expression inside a do block, which closes.', CHECK),
  ('ledger:127', "An object expression's fields read as top-level names, which closes.", CHECK),
  ('ledger:1118', 'The undeclared operator as a link of a chain, which closes.', CHECK),
  ('ledger:125', 'The property after a method, which closes.', CHECK),
  ('ledger:702', "The grammar parser's folder that no run deletes, which closes.", CHECK),
  ('ledger:1116', "The two sweeps that run the one library's suite without its selection, which closes.", CHECK),
  ('P-180', 'A defect fixed as the work goes, and its workaround dropped.'),
  ('F-403', 'An undeclared operator in a chain, row 1118.'),
  ('F-203', "The setup script's removal of old parser folders, which row 702's fix makes needless."),
  (SPEC + 'basic/expressions/object.tex#Object Expressions', "An object expression's members are its own.", CHECK),
  ('code:' + SRC + 'parser_util/SyntaxChecker.java#public void forObjectExpr(ObjectExpr that) {', "Row 128's site."),
  ('code:' + SRC + 'scala_src/disambiguator/ExprDisambiguator.scala#case SOpExpr(info, op, args) =>', "The model of row 1118's case."),
  ('code:' + SRC + 'syntax_abstractions/rats/RatsUtil.java#public static String getTempDir() {', "Row 702's site."),
  ('code:' + SRC + 'nodes_util/NodeHashJUTest.java#private static String print(int identityHashesFirst) throws Exception {', "A JUnit test that runs a child JVM, the model of row 702's test."),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

U_BRIEFING = [
  ('ledger:925', 'The short character names that begin with two hexadecimal digits, which closes.', CHECK),
  ('ledger:924', 'The character literal past U+FFFF, which closes.', CHECK),
  ('ledger:872', "A Char's asString past U+FFFF, which closes.", CHECK),
  ('ledger:915', 'The concatenation of a Char past U+FFFF, which closes.', CHECK),
  ('ledger:927', 'The Writer that writes 16 bits of such a Char, which closes.', CHECK),
  ('ledger:887', "ZZ's CHOOSE out of range, which closes.", CHECK),
  ('P-180', 'A defect fixed as the work goes, and its workaround dropped.'),
  ('F-329', "A Char's asExprString, which the parser reads back, and row 924.", CHECK),
  ('F-323', 'The helpers that keep the low 16 bits.'),
  ('F-316', "The fixed widths' CHOOSE answers 0 out of range, ZZ's does not.", CHECK),
  (SPEC + 'basic/lexical-structure.tex#Character Literals', 'A character literal, by its character, its name or its code.', CHECK),
  ('code:' + SRC + 'nodes_util/ExprFactory.java#public static CharLiteralExpr makeCharLiteralExpr(Span span, String s) {', "Where a literal's text becomes its code point."),
  ('code:' + SRC + 'nativeHelpers/simpleChar.java#public static String charToString(int x) {', "Row 872's helper."),
  ('code:' + SRC + 'nativeHelpers/simpleArbitraryPrecisionArith.java#public static BigInteger choose(BigInteger n, BigInteger k) {', "Row 887's helper."),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

N_BRIEFING = [
  ('ledger:881', 'DIVREM and DIVMOD, which closes.', CHECK),
  ('ledger:579', "Integral's api without its brackets and round, which closes.", CHECK),
  ('ledger:456', "LessThan's and GreaterThan's CMP, which closes.", CHECK),
  ('ledger:457', 'A total comparison LEXICO Unordered, which closes.', CHECK),
  ('ledger:140', "strToFloat's sign and long mantissa, which closes.", CHECK),
  ('ledger:332', "Maybe's isNothing, which closes.", CHECK),
  ('ledger:431', "genZZ's perturb, which closes.", CHECK),
  ('ledger:905', "Appendix I's citations of the library by line, which closes."),
  ('P-180', 'A defect fixed as the work goes, and its workaround dropped.'),
  ('P-37', 'The prelude gains no declaration.'),
  (SPEC + 'basic/operators/opr-overview.tex#Multiplication, Division, Modulo, and Remainder Operators', 'DIVREM and DIVMOD as specified.', CHECK),
  (SPEC + 'advanced-lib/comparison.tex#Top-level Total Comparison Values', "The comparison values and LEXICO's table.", CHECK),
  (SPEC + 'basic-lib/convenience.tex#Convenience Types', "Maybe's isNothing."),
  ('code:Library/FortressLibrary.fss#object LessThan extends TotalComparison', "Row 456's first object.", CHECK),
  ('code:Library/FortressLibrary.fss#strToFloat(s: String): RR64 = do', "Row 140's function."),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

# A key of the record's section 1 that this file holds in another form: {record's key: (this file's key, reason)}.
KEY_FIXES = {}

# The two runs of the record, each in the manifest's order (section 1's table).
RUNS = {'1': ('K', 'G', 'A', 'P'), '2': ('W', 'L', 'U', 'N')}
ORDER = RUNS['1'] + RUNS['2']
_B = {'K': K_BRIEFING, 'G': G_BRIEFING, 'A': A_BRIEFING, 'P': P_BRIEFING, 'W': W_BRIEFING, 'L': L_BRIEFING, 'U': U_BRIEFING, 'N': N_BRIEFING}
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
    assert run is None or run in RUNS, 'usage: lists37.py [--run 1|2]'
    CHECKED = RUNS[run] if run else IDS
    print('rungs', ', '.join(CHECKED), '(run ' + run + ')' if run else '(both runs)')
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
