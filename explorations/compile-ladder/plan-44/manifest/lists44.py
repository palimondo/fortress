# The manifest fields of climb batch 44's rungs that the record, explorations/coordinator/CLIMB-BATCH-44.md, does not
# hold: each rung's one line for the batch's table (blurb), its briefing, and for a finished patch the two fields that the
# script reads (finished, lands_only_with). The record's section 2 holds the rest (slug, title, phase, minutes), its section
# 3 each rung's section and points to report. gen44.py writes the block of climb-batch-workflow.js from both, and
# check44.js checks it.
# A briefing entry is a key of explorations/coordinator/tools/facts-extract.sh, one line on why it is there, and CHECK where
# the skeptic, a judge and a round of repair read it too. WAITS marks a key of a report that is not on main yet: it is a
# problem but with --open.
#   python3 -B lists44.py [--run N] [--open]    checks each key (one place each) and each text's form on this checkout
import os, re, subprocess, sys
CHECK, WAITS = 'check', 'waits'
SRC = 'code:ProjectFortress/src/com/sun/fortress/'
SCALA = SRC + 'scala_src/'
SPEC = 'doc:Specification/'
PROBE = 'doc:explorations/perf-probes/'
REVIEW = 'doc:explorations/reviews/'
DEBT = REVIEW + 'architecture-debt-2026-12-22/'
STORE = REVIEW + 'component-store-design-2026-12-23/NOTES.md#'
ONE_JVM = REVIEW + 'workflow-redesign-2026-12-23/evidence/09-queues/one-jvm/'
RATIONAL = PROBE + 'rational-compile/REPORT.md#'
MEET = 'doc:explorations/coordinator/evidence/climb-batch-44-rehearsal.md#Where the pieces meet'
EQUALS = PROBE + 'generic-equals/REPORT.md#'
TRIALS = PROBE + 'batch-44-trials/REPORT.md#'
TOGETHER = 'doc:explorations/coordinator/evidence/climb-batch-44-run-2-patches/README.md#'
DYING = PROBE + 'dying-programs/REPORT.md#'
SPEED = ('P-148', 'A rung that changes the checker makes its change fast.', CHECK)

R = {}
R['C'] = dict(
  finished=True,
  blurb="the disk caches become the team's store of components: a finished component never changes and is named by the hash of all that it was made from, so no old program, constant or half-written result is taken for a good one (R-757, R-1611 to R-1619, R-1576, R-1667); finished patches.",
  briefing=[('P-211', 'An incremental build is right by design, and what a repair must never do.', CHECK),
            ('P-210', "The team's code is studied and kept, and when a piece may go.", CHECK),
            ('ledger:757', 'The old program that runs, which closes.', CHECK),
            ('ledger:1611', 'The constant that outlives its source, which closes.', CHECK),
            (STORE + '1. The team', "What the store is by the team's texts and code."),
            (STORE + '2. The gaps, and what is put there', "Where the team's design is silent, and what stands there now.", CHECK),
            (STORE + '5. What is built', 'The patches, the parts, a fingerprint, and what a user notices.', CHECK),
            (STORE + '6. The tests', 'Each test with its row, and what has run.', CHECK),
            (STORE + '8. Decisions, each mine, each can be undone', 'The choices that the patches hold.', CHECK),
            (MEET, 'What the rehearsal found between the three rungs, and the test of each place.', CHECK),
            (STORE + '9. Hand-overs', 'The rows, the facts and the sentences of the skills, for your record.md.')])
R['J'] = dict(
  finished=True, lands_only_with=['C'],
  blurb="a compile leaves nothing for the next one in its JVM (R-1607, R-1299, R-882), a class name holds no part of its folder's name (R-1668), and the gate's last step compiles its 500 programs in one JVM, in about 15 minutes for 52; finished patches, and the order of testFast's tracks.",
  briefing=[('P-211', 'Nothing is cleared or compiled again in place of a repair.', CHECK),
            ('ledger:1299', 'The refused import that outlives its compile, which closes.', CHECK),
            ('ledger:882', "The switch of the natives' rewrite, which closes.", CHECK),
            ('ledger:1668', "The folder's name in a class, which closes.", CHECK),
            (ONE_JVM + 'RESULT.md#What a program can still see of its neighbours', 'The trial that found the first of them.'),
            (ONE_JVM + 'BUILT.md#What one compile left for the next', 'The twelve leaks, each with its repair.', CHECK),
            (ONE_JVM + 'BUILT.md#What stays from one compile to the next, and why it is right', 'What was looked at and left.', CHECK),
            (ONE_JVM + 'BUILT.md#The driver', 'What the driver does at a time-out, a full heap and a death.', CHECK),
            (MEET, 'What the rehearsal found between the three rungs, and the test of each place.', CHECK),
            (ONE_JVM + 'BUILT.md#The proof', 'The whole list in two orders and alone, and what was not run.', CHECK)])
R['D'] = dict(
  finished=True,
  blurb="the checker asks the same question at every call, 3,030 times in RationalTest for a few hundred different ones; the choice of a call's declaration becomes a module whose answers are kept, with every verdict and message the same; finished patches.",
  briefing=[SPEED,
            ('P-204', 'Each decision of the compiler in one place first.', CHECK),
            ('P-173', "The numeral's rule, which the choice holds.", CHECK),
            ('P-174', "A numeral's type exists only at compile time.", CHECK),
            ('F-235', "The rule for every kept answer of the checker.", CHECK),
            ('F-586', 'The answers that are kept already.', CHECK),
            (RATIONAL + '5. Which work the language asks for', 'What may be asked once and what may not.', CHECK),
            (RATIONAL + '6. The ways, and the target of one second', 'The design, the evidence that it is right, and the three answers that differed by their scope.', CHECK),
            (RATIONAL + '8.3 What is kept', 'The one rule that keeps every answer, and what is not kept.', CHECK),
            (RATIONAL + '8.4 What each step could break', 'Each step with the run that shows that it does not, and the audit.', CHECK),
            (MEET, 'What the rehearsal found between the three rungs, and the test of each place.', CHECK),
            (RATIONAL + '8.6 The degenerate case', 'The case that the curator asked to be run once.')])
R['P'] = dict(
  blurb="a pair, or the void value, passed compiled where a parameter has the type Any arrives in pieces or stops the code generator: println of a pair out of a list prints 4 for (3,4) (R-1166, R-1080, R-1679), and a function type or a dotted method over Any dies.",
  briefing=[('ledger:1166', 'The pair that arrives as its last element, which closes.', CHECK),
            ('ledger:1080', 'The pair written out, which closes.', CHECK),
            ('ledger:1679', 'The void value, which closes.', CHECK),
            ('F-378', "How a tuple stands in a method's JVM parameters.", CHECK),
            ('P-209', 'Both paths give the same answer.', CHECK),
            (SPEC + 'basic/types-vals-vars.tex#Tuple Types', 'A tuple type lies below Any.', CHECK),
            (SRC + 'compiler/codegen/CodeGen.java#    private void evalArg(ASTNode x, Type domain_type, Expr arg) {', 'The place where an argument is put on the stack.', CHECK),
            (SRC + 'compiler/codegen/CodeGen.java#    private boolean callTakesTupleBoxed(TraitType t, IdOrOp method, Type domain_type) {', 'The dotted call that passes a tuple as one value already.', CHECK)])
R['A'] = dict(
  blurb="four verdicts of the checker: a crate of strings taken for a crate of integers beside another interface's plain Crate (R-1604), tuples of numerals out of a typecase or a label refused (R-1608), a numeral out of range in a try with a finally (R-1609), covariant on an object's parameter (R-1620); a pair that holds the variable of a typecase clause dies as it loads (R-340, a route of R-559); and a check that runs three times at each refusal.",
  briefing=[SPEED,
            ('ledger:1604', 'A type compared through another of its bare name, which closes.', CHECK),
            ('ledger:1608', 'The two forms that tupleJoin lacks, which closes.', CHECK),
            ('ledger:340', 'The tuple clause that crashes the code generator, which closes.', CHECK),
            ('ledger:559', 'The instance at an intersection, of which step 6 repairs one route.', CHECK),
            (TOGETHER + 'What they do to each other', 'Why step 6 goes with step 2, and what stays refused.', CHECK),
            ('ledger:1609', 'The try with a finally, which closes.', CHECK),
            ('ledger:1620', "The modifier on an object's parameter, which closes.", CHECK),
            (SPEC + 'basic/expressions/literals.tex#Literals', 'A numeral outside its range is a static error.'),
            (SPEC + 'basic/inference.tex#A Numeral Whose Conversions Tie', 'The sentence that gains the typecase and the label.', CHECK),
            (TRIALS + '6. A3', 'The tuples of step 2, tried: the better place, and what else it cures.', CHECK),
            ('doc:explorations/representation-design/05-variance.md#5.1', "Why an object's parameters are invariant."),
            (SCALA + 'typechecker/impls/Functionals.scala#  def resultLeaves(e: Expr): List[Expr] = e match {', 'The forms that tupleJoin is to match.')])
R['F'] = dict(
  blurb="an object that never defines an inherited abstract field compiles and dies (R-1641), a getter of another type than its field is accepted (R-1639), a trait's field read without self dies (R-1640): each refused; and the specification's text on which fields have a setter (R-1638).",
  briefing=[SPEED,
            ('ledger:1641', 'The inherited field that nobody defines, which closes.', CHECK),
            (TRIALS + '5. F1', 'Step 1, tried: whom it refuses, and the imported trait that stays accepted.', CHECK),
            ('ledger:1639', "The getter's type, whose compiled half closes.", CHECK),
            ('ledger:1640', "The trait's field without self, which closes.", CHECK),
            ('ledger:1638', 'The setter that the text does not give, which closes.', CHECK),
            ('P-26', "The team's later decision wins, for the setter.", CHECK),
            (SPEC + 'basic/traits.tex#Abstract Field Declarations', 'A field in a trait declares an abstract getter.', CHECK),
            (SPEC + 'basic/declarations.tex#Reach and Scope of Declarations', "The rule on a field's getter and setter types.", CHECK),
            (SCALA + 'typechecker/AbstractMethodChecker.scala#  private def isAbstractMethod(meth: JavaFunctional, tt: TraitType): Boolean = {', 'The test that reads the modifier alone.', CHECK),
            (SCALA + 'typechecker/OverloadingChecker.scala#    private def checkSetters(ti: TraitIndex): Unit =', 'The neighbour of the new comparison.')])
R['Z'] = dict(
  blurb="three answers about sizes: the class loader makes an instance at a size that is not computed, as 2^-1 (R-1631); a reference with a written size is accepted where the only fitting declaration's condition fails (R-1632); a valid coercion is refused where its object's clause bounds a type (R-1633).",
  briefing=[SPEED,
            ('ledger:1631', 'The instance at an uncomputed size, which closes.', CHECK),
            ('ledger:1632', 'The reference to an overloaded name, which closes.', CHECK),
            ('ledger:1633', "The coercion under its object's clause, which closes.", CHECK),
            (SPEC + 'basic/trait-parameters.tex#Where Clauses', 'Where a size condition is decided, and when it is an error.', CHECK),
            (SRC + 'runtimeSystem/Naming.java#    public static String refusedInstance(String stem, XlationData xl, List<String> sargs) {', 'What the loader refuses today.', CHECK),
            (SRC + 'compiler/desugarer/CoercionLifter.scala#  protected def makeLiftedCoercion(f: FnDecl, t: TraitObjectDecl): FnDecl = {', "The lifted function, with the coercion's clause alone.", CHECK)])
R['G'] = dict(
  blurb="six kinds of valid programs die compiled: a getter of a number on a type variable, as in matrix[RR64,2,2](1.5) (R-1602), a sized method of a later supertrait (R-1603), a method's own operator parameter, each by finished patches; a typecase's name above its selector (R-1067), a function of a strict subtype assigned to a local (R-1637), an imported trait's opr parameter (R-1645).",
  briefing=[SPEED,
            ('ledger:1602', "The number's getter in a generic body, which closes.", CHECK),
            ('ledger:1603', 'The sized method of a later supertrait, which closes.', CHECK),
            ('ledger:1686', "The method's own operator parameter, which closes.", CHECK),
            ('ledger:1067', "The typecase's name, which closes.", CHECK),
            ('ledger:1637', 'The function assigned to a local, which closes.', CHECK),
            ('ledger:1645', "The imported trait's operator, which closes.", CHECK),
            ('ledger:818', 'The refusal that a call on a type variable now meets.', CHECK),
            ('ledger:764', 'The bool parameter, whose first half closes.'),
            (DYING + '2. Case 1', 'The first repair, the ways left, and what it does beside the row.', CHECK),
            (DYING + '3. Case 2', 'The second repair, and the operators.', CHECK),
            (DYING + '4. The programs', 'What the probe tried, so that the skeptic tries something else.', CHECK),
            (DYING + '5. The tests, failing and passing', 'The runs that you quote.', CHECK),
            (DYING + '6. What the rung', 'The three steps in the words of the probe.', CHECK),
            ('doc:explorations/compile-ladder/rung-compiled-template-rule-cell-names/REPORT.md#4. The cast after', "R-1637's programs, and why the two casts differ.", CHECK)])
R['W'] = dict(
  blurb="walk refuses a valid set whose meet only a varargs declaration gives (R-1514) and accepts two pairs whose calls can answer two types (R-1648; R-1651, on both paths); override with a parameter of type Any works on neither path (R-1650, R-1652).",
  briefing=[SPEED,
            ('ledger:1514', 'The meet by an expansion, which closes.', CHECK),
            ('ledger:1648', 'Two functions, one of no parameters, which closes.', CHECK),
            ('ledger:1651', 'The varargs method beside a lone Any, which closes.', CHECK),
            ('ledger:1650', 'The override under walk, which closes.', CHECK),
            ('ledger:1652', 'The override compiled, which closes.', CHECK),
            (TRIALS + '2. W5', 'The compiled half of step 4, tried, and what its test cannot call.', CHECK),
            ('ledger:1647', 'The dotted pair that stays unread, and why.', CHECK),
            (SPEC + 'advanced/overloading.tex#Subtype Rule', 'The rule that the two pairs break.', CHECK),
            (SPEC + 'basic/overloading.tex#Applicability for Functionals with Varargs and Keyword Parameters', 'A varargs declaration as its expansions.', CHECK),
            (SPEC + 'basic/overloading.tex#Applicability to Dotted Method Calls', "A dotted call's arguments as one tuple."),
            (SRC + 'interpreter/evaluator/values/OverloadedFunction.java#    static private DomainReading acrossLengths(SingleFcn f, SingleFcn g, boolean receivers) {', 'The reading across lengths.', CHECK),
            (SRC + 'compiler/codegen/CodeGen.java#    private void tupleElementsMethods(TraitType tt, Set<Functional> viaFirst) {', 'The body that makes a tuple of parameters, for another case.', CHECK)])
R['M'] = dict(
  blurb="a program's own type named Character, JavaString, ZZ32Vector, StringVector, FlatString or Boolean dies compiled, since a table knows types by their bare name (R-1495); a method's size parameter named as a size variable of its trait's where clause is accepted (R-1592).",
  briefing=[SPEED,
            ('ledger:1495', 'The type taken for a run-time class, which closes.', CHECK),
            ('ledger:1592', 'The size variable named again, which closes.', CHECK),
            (TRIALS + '3. M1', 'Step 1, tried: the callers, and that no type of the library had lost its interface.', CHECK),
            ('P-190', 'No name of the library decides anything in the compiler.', CHECK),
            (SPEC + 'basic/declarations.tex#Reach and Scope of Declarations', 'Two declarations of one name whose reaches overlap.', CHECK),
            (SRC + 'compiler/NamingCzar.java#    private static String[] payloadObjectRow(String api, String name) {', 'The look-up that already checks the interface.', CHECK),
            (SRC + 'compiler/disambiguator/TypeDisambiguator.java#    private void refuseDeclaredInReach(List<? extends IdOrOp> names) {', 'Where a name taken in its reach is refused.', CHECK)])
R['E'] = dict(
  blurb="the export check misses one function that satisfies two exported interfaces (R-1605), lists the first interface's missing declarations under the second (R-1606), and ignores the where clause of a method (R-1656) and of an extends entry (R-1657).",
  briefing=[SPEED,
            ('ledger:1605', 'One function for two interfaces, which closes; the repair that its row proposes is not the one.', CHECK),
            (TRIALS + '4. E1', 'Step 1, tried: by the definition, and the cases that stay accepted.', CHECK),
            ('ledger:1606', "One interface's errors in another's, which closes.", CHECK),
            ('ledger:1656', "A method's where clause, which closes.", CHECK),
            ('ledger:1657', "An extends entry's where clause, which closes.", CHECK),
            (SPEC + 'basic/components/source-code.tex#Export Statements', 'What satisfies an exported declaration.', CHECK),
            (SCALA + 'typechecker/ExportChecker.scala#  def checkExports(component: ComponentIndex,', 'The six blocks and the three lists.', CHECK)])
R['B'] = dict(
  blurb="the library answers in one order of the operands only: DIVREM, DIVMOD and DIVIDES of two integer types (R-1681), CMP of an integer with a QQ (R-1654); n SEQV 7 is false for a ZZ64 7; = between two numbers that no type holds is false at equal values, so that a generic Euclid dies compiled; and tests that climb batch 43 owes.",
  briefing=[SPEED,
            ('ledger:1681', 'The three operators, which closes.', CHECK),
            ('ledger:1654', 'The CMP that QQ lacks, which closes.', CHECK),
            ('ledger:1016', 'What stays of the difference between the paths, which is written again.', CHECK),
            ('ledger:1676', 'A test that the static rules refuse, which closes.'),
            ('ledger:1677', 'The getter that an interface leaves out, which closes.'),
            ('P-209', 'Both paths give the same answer.', CHECK),
            ('P-47', "An operator's operands take the type that both convert into.", CHECK),
            ('P-74', 'An exact conversion is implicit.', CHECK),
            ('P-173', 'A numeral beside a value takes its type.', CHECK),
            ('P-165', 'What = and SEQV do between number types.', CHECK),
            ('doc:explorations/compile-ladder/rung-library-small-integers-rr64-ranges/JUDGE.md', 'The ruling on a body in Integral against one on each type.', CHECK),
            (TOGETHER + 'Which patch for which rung', 'The fitted patches, and what a kept answer reads.', CHECK),
            (EQUALS + '15.1', 'n SEQV 7: the reading, its two limits and its harm.', CHECK),
            (EQUALS + '15.2', 'The = by the exact value: why it stands so, and what stays of the exception.', CHECK),
            (EQUALS + '15.5', 'The new words of each passage.', CHECK),
            (REVIEW + 'equality-across-types-2026-12-23.md#3. How the revival came', 'What the changes of 7 November and 23 December took, and what gives it back.', CHECK),
            (REVIEW + 'equality-across-types-2026-12-23.md#9. What is ready', 'The patches, the test that is owed, and the words.', CHECK),
            (REVIEW + 'equality-across-types-2026-12-23/evidence/fable-review-2.md#3. Right for this library now', 'The grounds of the exact value, and its cost.', CHECK)])
R['K'] = dict(
  blurb="a class that failed to load forgets its first error, every raised exception is kept for ever, the first array of each new length makes 83 classes, the code generator builds a text for nobody at each instruction, and a grammar read back from the caches loses its template's parentheses (R-1468).",
  briefing=[('P-210', "The team's lines that stop running stay readable.", CHECK),
            (DEBT + 'evidence/runtime.md#T9. Failures and exceptions are kept badly', 'The failed class and the kept exceptions.', CHECK),
            (DEBT + 'evidence/runtime.md#T1. Making an instance is far too expensive, and arrays make many', 'The cost of a length, and the witness.', CHECK),
            ('F-624', 'What a new length costs since climb batch 43.'),
            ('F-229', 'Why array1 and array2 test a witness, and what must stay.', CHECK),
            ('ledger:417', 'What the loader does at a class that failed.', CHECK),
            ('ledger:1468', "The template's parentheses, which closes.", CHECK),
            (SRC + 'runtimeSystem/InstantiatingClassloader.java#    private Class loadClassHoldingLock(String name, boolean resolve)', 'The history that a name enters too early.', CHECK)])
RUNS = {'1': ('C', 'J', 'D'), '2': ('P', 'A', 'F', 'Z', 'G', 'W', 'M', 'E', 'B', 'K')}
assert [r for rs in RUNS.values() for r in rs] == list(R)


def problems(ids, open_places):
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
        waiting = 0
        for b in f['briefing']:
            k = b[0]
            if re.search(r'["`$\\\n]', k) or k.startswith('-') or '.claude/skills/' in k:
                out.append((rid, 'a key that the script refuses: ' + k))
                continue
            r = subprocess.run(['bash', 'explorations/coordinator/tools/facts-extract.sh', '--check', k], capture_output=True, text=True, cwd=root)
            if r.returncode or len(re.findall(r'\[([0-9]+) bytes\]', r.stdout)) != 1:
                if WAITS in b and open_places:
                    waiting += 1
                    print(rid, 'waits for a report:', k)
                    continue
                out.append((rid, 'a key that is not one place: ' + k + ' | ' + (r.stdout + r.stderr).strip()[-200:]))
        print(rid, len(keys), 'keys,', sum(CHECK in b for b in f['briefing']), 'checks' + (', %d waiting' % waiting if waiting else ''))
    return out


if __name__ == '__main__':
    runs = [sys.argv[sys.argv.index('--run') + 1]] if '--run' in sys.argv else list(RUNS)
    total = 0
    for run in runs:
        bad = problems(RUNS[run], '--open' in sys.argv)
        for b in bad:
            print('PROBLEM', *b)
        print('run', run, 'problems', len(bad))
        total += len(bad)
    sys.exit(1 if total else 0)
