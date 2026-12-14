#!/usr/bin/env python3
"""classify.py <ProjectFortress> <out tsv> <full-run tsv>... -- <rerun tsv>...: probe X's classes, one line a program.

<full-run tsv>: failures.py's output for each whole track run (track.sh). <rerun tsv>: failures.py's output for the
reruns of the compiler track's failing programs outside the cascade (junit-list.sh, single.sh). A compiler-track
program that failed in the whole run and passes in every rerun is class f, R-1299's cascade. Every other failing
program takes the first rule below that matches its source (comments stripped) or its failing steps' messages,
else the hand table, whose entries each name what was read. The classes are the brief's:
  a1 R-348's reversed wrapping and saturating operators     a2 other names or declarations only the prelude has
  a3 a pinned diagnostic whose text the one library changes  a4 an XXX test whose pinned failure the one library lacks
  b  imports CompilerSystem                                  b2 compiles the prelude's own files or imports them by name
  c  the prelude-only types JavaString, ZZ32Vector, StringVector (and String's asJavaString)
  d  a value difference                                      e  a real gap of the one library (its row)
  f  harness or infrastructure
Writes program<TAB>track<TAB>class<TAB>steps<TAB>note, and prints the counts.
"""
import os, re, sys, collections
pf, out = sys.argv[1], sys.argv[2]
args = sys.argv[3:]; cut = args.index('--')
full_files, rerun_files = args[:cut], args[cut + 1:]
rd = lambda f: [l.rstrip('\n').split('\t') for l in open(f)]
OPS = re.compile(r"BOXPLUS|BOXMINUS|BOXDOT|BOXCROSS|BOXTIMES|DOTPLUS|DOTMINUS|DOTCROSS|DOTTIMES|[⊞⊟⊡⊠∔∸⨰⨱]")
def strip_comments(t):
    out, i, depth = [], 0, 0
    while i < len(t):
        if t.startswith("(*)", i) and depth == 0:
            j = t.find("\n", i); i = len(t) if j < 0 else j; continue
        if t.startswith("(*", i): depth += 1; i += 2; continue
        if t.startswith("*)", i) and depth: depth -= 1; i += 2; continue
        if depth == 0: out.append(t[i])
        i += 1
    return "".join(out)
DIRS = {'one-compiler': ['compiler_tests', 'parser_tests'], 'one-other': ['other_compiler_tests'], 'one-library': ['library_tests']}
def source(track, prog):
    for d in DIRS[track]:
        for ext in ('.fss', '.fsi', ''):
            p = os.path.join(pf, d, prog + ext)
            if os.path.isfile(p): return strip_comments(open(p, errors='replace').read())
    return ''
HAND = {  # program: (class, note), each read in its failure and its source
 'AlsoArmThrowsJoinsCompiled': ('a2', "nanoTime(): the prelude's answers RR64, the one library's ZZ64 (CompilerBuiltin.fsi:23, FortressLibrary.fsi:2716)"),
 'CallArgumentsForkCompiled': ('a2', 'nanoTime() at RR64, as above'),
 'GroupJoinsOnJvmErrorCompiled': ('a2', 'nanoTime() at RR64, as above'),
 'NumberObjectsCompiled': ('a2', "k.asRR64(): a getter called with parentheses; the prelude declares a method"),
 'NumeralStaticDesignCompiled': ('a2', "String.substring, the prelude's String method (CompilerBuiltin.fsi:42)"),
 'Compiled3.u': ('a2', '+ on two Strings, which the prelude declares'),
 'Compiled6.bi': ('a2', '+ on two Strings'),
 'Compiled7.Comprehensions1': ('a2', "StringConcatenation, a prelude-only type"),
 'ComparisonTest1': ('a2', "SQCAP on Comparison, the prelude's (CompilerBuiltin.fsi:671); the one library and the specification have LEXICO"),
 'IntegralOpsRungN': ('a2', "<< and >> on integers, the prelude's shifts; the one library's are LSHIFT and RSHIFT"),
 'ShiftTest': ('a2', '<<<, the prelude-only rotate'),
 'MaybeTest9': ('a2', "objects extend Equality without =, which the prelude's CompilerAlgebra gives; the one library's is abstract (FortressLibrary.fsi:74)"),
 'patternMatching1': ('a2', "the program's own CastError collides with the one library's"),
 'XXXNativeHelperOwnCharCompiled': ('a2', "the program's own Char collides with FortressBuiltin.Char"),
 'Compiled9.ad.fss': ('a3', "pinned compile_err_equals; the one library's Exception comprises its two kinds, so a direct subtype is refused first"),
 'Compiled9.ae.fss': ('a3', 'as Compiled9.ad'), 'Compiled9.af.fss': ('a3', 'as Compiled9.ad'), 'Compiled9.ag.fss': ('a3', 'as Compiled9.ad'),
 'Compiled6.at': ('a3', "XXX6at.test pins a refusal; the one library refuses at + on a String first"),
 'XXXIllFormedTypeAtDeclarationOnce': ('a3', 'pinned text; the one library reports the ill-formed type three times'),
 'XXXVarargsParamNotItsElement': ('a3', "pinned R-604's text; the one library declares ImmutableArray, and the body's type is refused instead"),
 'XXXWhileGeneratorClause': ('a3', "pinned text; the one library stops at the prelude's NothingObject spelling first"),
 'ExportVarRungX': ('e', "R-343: the exported variable collides with the library's shared (F-496)"),
 'RR64FunctionsRungF': ('e', "R-1000: the one library's RR64 declares round only in its component"),
 'XXXStridedRangeRungT': ('e', "R-661: a strided range is a Range[\\ZZ32\\], no generator; the test pins R-514's prelude text"),
 'XXXVarargsContractUse': ('e', "R-701: a function with a contract; the code generator refuses it once the one library's ImmutableArray lets the checker through"),
 'HelperRaiseMessageCompiled': ('c', "makeJavaBufferedReader at a String, which the one library binds at FlatString: the prelude's String is its JavaString"),
 'DefaultRenderRungS': ('c', "makeStringVector and the prelude's None"),
 'NumeralMostSpecificCompiled': ('d', "x^3 = x (x x) for x = 1.3: the one library's ^ is Math.pow's 2.197, the product 2.1970000000000005; walk answers as the compiled one library"),
 'TreapAndTest': ('d', "R-76: the prelude's string juxtaposition inserts spaces, and the test pins them"),
 'ComparisonTest2': ('d', "L CMP U: the prelude's CMP on Comparison answers L, the one library's another value"),
 'XXXRR32EqualityRungV': ('a4', "the XXX run's pinned failure (a StackOverflowError under the prelude) is gone"),
}
A4_COMPILE_OK = {'XXXIfGeneratorClause', 'XXXNNGcdLcmRungP', 'XXXNNShiftRungP', 'XXXNativeHelperLocalFunctionCompiled',
 'XXXNativeHelperOutsidePackageCompiled', 'XXXNativeHelperVarargsCompiled', 'XXXNumeralEqualsRR32Compiled',
 'NumeralNotEqualsFloatCompiled', 'XXXShiftDeclRungI', 'XXXVarargsBodyIterates', 'XXXVarargsCodeGeneration',
 'XXXVarargsFunctionExpressionUse', 'XXXVarargsMethodCodeGeneration', 'XXXZZNarrowRungP'}  # each compiles with no error alone under the one library
full = collections.defaultdict(list)
for f in full_files:
    for r in rd(f): full[(r[0], r[1])].append(r)
rer = collections.defaultdict(list)
for f in rerun_files:
    for r in rd(f): rer[r[1]].append(r)
res = []
for (track, prog), rows in sorted(full.items()):
    steps = sorted({r[2] for r in rows})
    if track == 'one-compiler':
        if prog not in rer:
            res.append((prog, track, 'f', ','.join(steps), "R-1299: failed only in the whole track's JVM, after a failed Java-import link; passes in a rerun")); continue
        rows = rer[prog]; steps = sorted({r[2] for r in rows})
    msg = ' | '.join(r[4] for r in rows)
    src = source(track, prog)
    if prog in HAND: c, note = HAND[prog]
    elif re.search(r'^\s*import\b[^\n]*\bCompilerSystem\b', src, re.M) or 'CompilerSystem.fsi' in msg: c, note = 'b', 'imports CompilerSystem'
    elif re.search(r'^\s*import\b[^\n]*\bCompiler(Builtin|Library|Algebra)\b', src, re.M) or prog.startswith('Compiler') or 'may refer to: CompilerAlgebra' in msg: c, note = 'b2', "the prelude's own files, or one imported by name"
    elif OPS.search(src) and re.search(r'Operator (prefix )?\S+ is not defined', msg): c, note = 'a1', "R-348's operators: " + ' '.join(sorted(set(re.findall(r'Operator (?:prefix )?(\S+) is not defined', msg))))
    elif re.search(r'\b(JavaString|ZZ32Vector|StringVector) is undefined|asJavaString', msg): c, note = 'c', ' '.join(sorted(set(re.findall(r'\b(JavaString|ZZ32Vector|StringVector) is undefined|(asJavaString)', msg)[0])))
    elif prog in A4_COMPILE_OK: c, note = 'a4', 'the XXX compile now succeeds: its pinned refusal is gone'
    elif re.match(r'XXX', prog) and re.search(r'(^| \| )REACHED', msg): c, note = 'a4', 'the XXX run now reaches its end: its pinned failure is gone'
    elif re.search(r'Variable (makeCharacter|floorAverage|javaDigit|None) is not defined|Function NothingObject|Character is undefined|GeneratorZZ32 is undefined', msg):
        c, note = 'a2', ' '.join(sorted(set(re.findall(r'(makeCharacter|floorAverage|javaDigit|NothingObject|Character|GeneratorZZ32|None)\b', msg))))
    elif re.search(r'^GenMet\d', prog) and 'b cat' in msg: c, note = 'd', "R-76: the prelude's string juxtaposition inserts a space, and the test pins 'b cat'"
    else: c, note = '?', rows[0][3]
    res.append((prog, track, c, ','.join(steps), note))
with open(out, 'w') as f:
    for r in res: f.write('\t'.join(r) + '\n')
cnt = collections.Counter(r[2] for r in res)
for t in sorted({r[1] for r in res}):
    print(t, dict(sorted(collections.Counter(r[2] for r in res if r[1] == t).items())))
print('all', dict(sorted(cnt.items())), 'programs', len(res))
for r in res:
    if r[2] == '?': print('UNCLASSED', r)
