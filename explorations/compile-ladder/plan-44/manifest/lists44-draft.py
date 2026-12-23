# The manifest fields of climb batch 43's rungs that the record, explorations/coordinator/CLIMB-BATCH-43.md, does not
# hold: each rung's one line for the batch table (blurb), its points to report and its briefing. The record's section 2
# holds the rest (slug, title, size, phase, minutes), and its section 3 each rung's section. gen43.py writes the block of
# climb-batch-workflow.js from both, and check43.js checks it.
# A briefing entry is a key of explorations/coordinator/tools/facts-extract.sh, one line on why it is there, and CHECK
# where the skeptic, a judge and a repair round read it too. Made shorter than plan-42/manifest/lists42.py: the record is
# one run, a rung's section holds the design, and a key is here only where the worker must read more than the section says.
#   python3 -B lists43.py    checks each key (one place each) and each text's form on this checkout
import os, re, subprocess, sys
CHECK = True
SRC = 'code:ProjectFortress/src/com/sun/fortress/'
SCALA = SRC + 'scala_src/'
SPEC = 'doc:Specification/'
PROBE = 'doc:explorations/perf-probes/'
DEBT = 'doc:explorations/reviews/architecture-debt-2026-12-22/'
CACHES = 'doc:explorations/reviews/disk-caches-2026-12-22/REPORT.md#'

R = {}
R['N'] = dict(
  blurb="the curator's rule, a numeral beside a value takes the value's type at every call, in the checker and in walk (R-1628), and his decision on =, the library's 82 declarations between two number types gone for one generic = (R-1661); the finished patches of a probe, in order, and the specification's passages.",
  points=["Each patch as applied: its commit, and what differs from the probe's file.",
          "The answers of the report's section 3 table on your tree, both paths, and each that differs from the table.",
          "How a power's base, n SEQV 7 and the ten pairs with no common type are read, against the section's final form.",
          "Each passage of the specification changed, before and after.",
          "Each line of the team's changed.",
          "The programs that step 7's list gains."],
  briefing=[('P-173', "The rule, in the curator's words.", CHECK),
            ('P-165', 'The decision on the general =, and why the 82 were there.', CHECK),
            ('P-209', 'Both paths give one answer, and the one exception.', CHECK),
            ('ledger:1628', 'The numeral at another type than the value beside it, which closes.', CHECK),
            ('ledger:1661', 'The pairs of number types that = leaves out, which closes.', CHECK),
            (PROBE + 'generic-equals/REPORT.md#3. The answers that change', 'The table that your tree must print.', CHECK),
            (PROBE + 'generic-equals/REPORT.md#4. The patches', 'What each patch holds, its tests seen failing, the runs made.', CHECK),
            (PROBE + 'generic-equals/REPORT.md#7. Decisions', 'The readings that the patches take where the rule is silent.', CHECK),
            (PROBE + 'generic-equals/REPORT.md#8. Sentences of the specification made false', 'The new words of each passage.'),
            (PROBE + 'generic-equals/REPORT.md#6. The gaps', 'The rows cured, left and rewritten.')])
R['Q'] = dict(
  blurb="the checker asks three questions again at every use, so its work over the library grew by 57 % with the four small integer types; four audited patches take it from 603 to 130 million steps with every answer the same.",
  points=["Each patch as applied, and what differs from the probe's file.",
          "The unit tests of the amount: the count on the base and on your tree.",
          "The count stage on the base and on your tree: seconds, tables, outputs.",
          "The byte oracle's verdict, and each class that differs."],
  briefing=[('P-148', "The checker's speed comes right after its correctness.", CHECK),
            (PROBE + 'checker-library-growth/REPORT.md#1. In short', 'The three habits and what the patches take away.', CHECK),
            (PROBE + 'checker-library-growth/REPORT.md#5. The patches, and why the answers stay', 'Each patch, its risk and what shows it.', CHECK),
            (PROBE + 'checker-library-growth/REPORT.md#8. What I recommend to the rung', 'The tests of the amount.'),
            ('F-235', "The rule for the checker's memos, which patch 2 follows.", CHECK)])
R['D'] = dict(
  blurb="a compiled call runs the most specific declaration of any component also where it is a functional method (R-1307) or generic (R-1635), as walk does; one function decides the call's set, by the probe's patch, with three small faults of the same dispatch (R-1662 to R-1664).",
  points=["The patch as applied, and what differs from the probe's file.",
          "Each program of the report's section 3 on your tree beside walk's lines.",
          "The byte oracle's differing jars and classes against the report's section 4.",
          "The count stage's seconds on the base and on your tree.",
          "Each test promoted, moved or written, and its home."],
  briefing=[('P-181', 'A compiled call dispatches over every visible declaration, as walk does.', CHECK),
            ('ledger:1307', 'The functional method that is not reached, which closes.', CHECK),
            ('ledger:1635', 'The generic declaration that is not reached, which closes.', CHECK),
            ('ledger:537', 'The set of two generic declarations, whose first half closes.', CHECK),
            (PROBE + 'dispatch-functional-methods/REPORT.md#1. The design', 'The design, whole.', CHECK),
            (PROBE + 'dispatch-functional-methods/REPORT.md#3. What the prototype shows', 'The programs and their lines.', CHECK),
            (PROBE + 'dispatch-functional-methods/REPORT.md#4. What it changes in the class files', "The byte oracle's expected answer.", CHECK),
            (SPEC + 'basic/overloading.tex#Overloading Resolution', 'Which declaration a call runs.', CHECK),
            (SPEC + 'basic/components/source-code.tex#Cross-Component Overloading', 'What a call sees of another component.')])
R['A'] = dict(
  blurb="five verdicts of the checker: a crate of strings taken for a crate of integers beside an api's plain Crate (R-1604), one component's variance error given to every later one (R-1607), tuples of numerals out of a typecase or a label (R-1608), a numeral out of range in a try with a finally (R-1609), covariant on an object's parameter (R-1620).",
  points=["Each program's verdict on the base and on your tree, its message where it is refused.",
          "Every other caller of declaredTypeCons, and what you did with it.",
          "The count stage's table and seconds, base and change.",
          "Each declaration of a library or a team test that a step refuses."],
  briefing=[('ledger:1604', 'A type compared through another of its bare name, which closes.', CHECK),
            ('ledger:1607', 'The errors kept in the singleton, which closes.', CHECK),
            ('ledger:1608', 'The two forms that tupleJoin lacks, which closes.', CHECK),
            ('ledger:1609', 'The try with a finally, which closes.', CHECK),
            ('ledger:1620', "The modifier on an object's parameter, which closes.", CHECK),
            (SPEC + 'basic/expressions/literals.tex#Literals', 'A numeral outside its range is a static error.'),
            ('doc:explorations/representation-design/05-variance.md#5.1', "Why an object's parameters are invariant."),
            (SCALA + 'typechecker/impls/Functionals.scala#  def resultLeaves(e: Expr): List[Expr] = e match {', 'The forms that tupleJoin is to match.')])
R['E'] = dict(
  blurb="the export check misses one function that satisfies two exported apis (R-1605), lists the first api's missing declarations under the second (R-1606), and ignores the where clause of a method (R-1656) and of an extends entry (R-1657); all in ExportChecker.scala.",
  points=["Each program's verdict and message, base and change.",
          "The one function for the six kinds of exported name.",
          "Each component of a library or team test that a step refuses.",
          "The count stage's table and seconds, base and change."],
  briefing=[('ledger:1605', 'One function for two apis, which closes.', CHECK),
            ('ledger:1606', "One api's errors in another's, which closes.", CHECK),
            ('ledger:1656', "A method's where clause, which closes.", CHECK),
            ('ledger:1657', "An extends entry's where clause, which closes.", CHECK),
            (SPEC + 'basic/components/source-code.tex#Export Statements', 'What satisfies an exported declaration.', CHECK),
            (SCALA + 'typechecker/ExportChecker.scala#  def checkExports(component: ComponentIndex,', 'The six blocks and the three lists.', CHECK)])
R['F'] = dict(
  blurb="an object that never defines an inherited abstract field compiles and dies (R-1641), a getter of another type than its field is accepted (R-1639), a trait's field read without self dies (R-1640); each refused; and the specification's text on which fields have a setter (R-1638).",
  points=["Each program's verdict and message on each path, base and change.",
          "Each declaration of a library, a team test or a demo that a step refuses, and what you did with it.",
          "What stays of R-1639 under walk.",
          "The text of R-1638, before and after.",
          "The count stage's table and seconds, base and change."],
  briefing=[('ledger:1641', 'The inherited field left undefined, which closes.', CHECK),
            ('ledger:1639', "The getter's type, whose compiled half closes.", CHECK),
            ('ledger:1640', "The trait's field without self, which closes.", CHECK),
            ('ledger:1638', 'The setter that the text does not give, which closes.', CHECK),
            ('P-26', "The team's later decision wins, for the setter.", CHECK),
            (SPEC + 'basic/traits.tex#Abstract Field Declarations', 'A field in a trait declares an abstract getter.', CHECK),
            (SPEC + 'basic/declarations.tex#Reach and Scope of Declarations', "The rule on a field's getter and setter types.", CHECK),
            (SCALA + 'typechecker/AbstractMethodChecker.scala#  private def isAbstractMethod(meth: JavaFunctional, tt: TraitType): Boolean = {', 'The test that reads the modifier alone.', CHECK),
            (SCALA + 'typechecker/OverloadingChecker.scala#    private def checkSetters(ti: TraitIndex): Unit =', 'The neighbour of the new comparison.')])
R['M'] = dict(
  blurb="a program's own type named Character, JavaString, ZZ32Vector, StringVector or FlatString dies compiled, since a table knows types by bare name (R-1495); its own function named as an imported variable is accepted and dies (R-1629); a size named twice is accepted (R-1592).",
  points=["Each program on each path, base and change.",
          "Every reader of the table of special types, before and after, and what each now asks.",
          "The byte oracle's verdict after step 2, and each Id that had lost its api.",
          "Each program of the suites or the demos that step 4 or 5 refuses.",
          "Which cases of an own name beside an import are refused and which accepted, one line each."],
  briefing=[('ledger:1495', 'The type taken for a run-time class, which closes.', CHECK),
            ('ledger:1629', 'The function named as an imported variable, which closes.', CHECK),
            ('ledger:1592', "The size variable named again, which closes.", CHECK),
            ('P-190', 'No name of the library decides anything in the compiler.', CHECK),
            (SPEC + 'basic/components/source-code.tex#Import Statements', 'What an explicit and an on-demand import bring, and when.', CHECK),
            (SPEC + 'basic/declarations.tex#Reach and Scope of Declarations', 'Two declarations of one name whose reaches overlap.', CHECK),
            ('doc:explorations/reviews/batch-42d-review.md#Corrections of the list on PLAN, before a brief takes it', "The reading of an own name beside an import, function against variable.", CHECK),
            (SRC + 'compiler/NamingCzar.java#    private static String[] payloadObjectRow(String api, String name) {', 'The look-up that already checks the api.', CHECK),
            (SRC + 'compiler/disambiguator/TypeDisambiguator.java#    private void refuseDeclaredInReach(List<? extends IdOrOp> names) {', 'Where a name taken in its reach is refused.')])
R['Z'] = dict(
  blurb="three answers about sizes: the class loader makes an instance at a size that is not computed, as 2^-1 (R-1631); a reference with a written size is accepted where the only fitting declaration's condition fails (R-1632); a valid coercion is refused where its object's clause bounds a type (R-1633).",
  points=["Each program on each path, base and change, its message where it is refused.",
          "How the loader tells an uncomputed size from an open one.",
          "Whether one of the two readings of an object's clause in a coercion went.",
          "The count stage's table and seconds, base and change."],
  briefing=[('ledger:1631', 'The instance at an uncomputed size, which closes.', CHECK),
            ('ledger:1632', 'The reference to an overloaded name, which closes.', CHECK),
            ('ledger:1633', "The coercion under its object's clause, which closes.", CHECK),
            (SPEC + 'basic/trait-parameters.tex#Where Clauses', 'Where a size condition is decided, and when it is an error.', CHECK),
            (SRC + 'runtimeSystem/Naming.java#    public static String refusedInstance(String stem, XlationData xl, List<String> sargs) {', 'What the loader refuses today.', CHECK),
            (SRC + 'compiler/desugarer/CoercionLifter.scala#  protected def makeLiftedCoercion(f: FnDecl, t: TraitObjectDecl): FnDecl = {', "The lifted function, with the coercion's clause alone.", CHECK)])
R['G'] = dict(
  blurb="five valid programs that walk runs and that die compiled: a getter of a number on a type variable, as in matrix[RR64,2,2](1.5) (R-1602), a sized method of a later supertrait (R-1603), a typecase's name above its selector (R-1067), a function of a strict subtype assigned to a local (R-1637), an imported trait's opr parameter (R-1645).",
  points=["Each program on each path, base and change.",
          "Which calls now go through a bound's trait, and which stay.",
          "Whether the finder of step 2 needed more than the parameter's place.",
          "The one cast after a cell's read.",
          "A line of microGPT whose code now casts or calls otherwise."],
  briefing=[('ledger:1602', "The number's getter in a generic body, which closes.", CHECK),
            ('ledger:1603', 'The sized method of a later supertrait, which closes.', CHECK),
            ('ledger:1067', "The typecase's name, which closes.", CHECK),
            ('ledger:1637', 'The function assigned to a local, which closes.', CHECK),
            ('ledger:1645', "The imported trait's operator, which closes.", CHECK),
            ('doc:explorations/compile-ladder/rung-compiled-template-rule-cell-names/REPORT.md#4. The cast after', "R-1637's programs, and why the two casts differ.", CHECK),
            (SRC + 'compiler/codegen/CodeGen.java#    private TraitType typeVariableMethodOwner(ASTNode x, VarType v, IdOrOp method,', 'The owner that step 1 asks for more calls.', CHECK),
            (SRC + 'compiler/codegen/CodeGen.java#    private String parameterTypesAtInstance(Functional f, StaticTypeReplacer inst) {', 'Where a size gives null.', CHECK)])
R['W'] = dict(
  blurb="walk refuses a valid set whose meet only a varargs declaration gives (R-1514) and accepts two pairs whose calls can answer two types (R-1648; R-1651, on both paths); override with a parameter of type Any works on neither path (R-1650, R-1652).",
  points=["Each program on each path, base and change.",
          "Each declaration of the library, a team test or a demo that walk now refuses.",
          "The walk programs run through the harness, their count and verdict.",
          "The count stage's table and seconds, base and change."],
  briefing=[('ledger:1514', 'The meet by an expansion, which closes.', CHECK),
            ('ledger:1648', 'Two functions, one of no parameters, which closes.', CHECK),
            ('ledger:1651', 'The varargs method beside a lone Any, which closes.', CHECK),
            ('ledger:1650', 'The override under walk, which closes.', CHECK),
            ('ledger:1652', 'The override compiled, which closes.', CHECK),
            ('ledger:1647', 'The dotted pair that stays unread, and why.', CHECK),
            (SPEC + 'advanced/overloading.tex#Subtype Rule', 'The rule that the two pairs break.', CHECK),
            (SPEC + 'basic/overloading.tex#Applicability for Functionals with Varargs and Keyword Parameters', 'A varargs declaration as its expansions.', CHECK),
            (SPEC + 'basic/overloading.tex#Applicability to Dotted Method Calls', "A dotted call's arguments as one tuple."),
            (SRC + 'interpreter/evaluator/values/OverloadedFunction.java#    static private DomainReading acrossLengths(SingleFcn f, SingleFcn g, boolean receivers) {', 'The reading across lengths.', CHECK)])
R['S'] = dict(
  blurb="a run uses the program that was just compiled: each cache entry gets a record of what it was made from, written last, that one function judges (R-757, R-1612 to R-1619); then a compiled component publishes the facts that other components' code rests on, and a use of them is recorded (R-1576, R-1611, R-1667), by the probe's two patches.",
  points=["Whether both parts landed, and if not, where part one ends.",
          "The record's form, one real example of it, and the settings that it names.",
          "Each of the eight places that judged an entry, and what it calls now.",
          "Each fault's script or test, base and change.",
          "The byte oracle after each part, and each class that differs after the second.",
          "What each tool that copies, renames or prunes entries does with the record.",
          "The time of a second compile of an unchanged program, base and change, one run each."],
  briefing=[('ledger:757', 'The old program that runs, which closes.', CHECK),
            ('ledger:1576', 'One source, two sets of class files, which closes.', CHECK),
            ('ledger:1611', 'The constant that outlives its source, which closes.', CHECK),
            (CACHES + '2. How it works', 'Who writes, who reads, the names, and the eight places that judge an entry.', CHECK),
            (CACHES + '3. Where a result depends on the folder', 'Each fault, with its script.', CHECK),
            (CACHES + '4. What it should be', 'The four rules, the ways, and what the record holds.', CHECK),
            (PROBE + 'component-summary/REPORT.md#2. The form', 'The facts, their keys and their digests.', CHECK),
            (PROBE + 'component-summary/REPORT.md#4. The road', "How a component's facts are asked for and recorded.", CHECK),
            (PROBE + 'component-summary/REPORT.md#5. What was run', 'What the two patches showed, and what they did not run.'),
            (PROBE + 'component-summary/REPORT.md#7. The rung', 'The steps, the files and the four traps.', CHECK),
            ('F-354', 'What makes a compile reproducible, and its limits.')])
R['K'] = dict(
  blurb="the first array of each new length costs 112 ms and 83 classes, since ten lines of the class loader compile regular expressions and search a list, and each factory clause makes classes that hold the length; and a class that failed to load forgets its first error.",
  points=["The program of the review's appendix, base and change: its seconds and its count of classes.",
          "The byte oracle's verdict after step 1.",
          "The witness as written, and which clause matches at each element type, Bottom among them, on each path.",
          "What a second request for a failed class says, base and change."],
  briefing=[(DEBT + 'runtime.md#T1. Making an instance is far too expensive, and arrays make many', 'The cost, the lines and the witness.', CHECK),
            (DEBT + 'runtime.md#T9. Failures and exceptions are kept badly', 'The failed class and the kept exceptions.', CHECK),
            ('F-229', 'Why array1 and array2 test a witness, and what must stay.', CHECK),
            ('ledger:417', 'What the loader does at a class that failed.'),
            (SRC + 'runtimeSystem/InstantiatingClassloader.java#    private Class loadClassHoldingLock(String name, boolean resolve)', 'The history that a name enters too early.', CHECK)])
R['X'] = dict(
  blurb="a grammar's template read back from the cache keeps its parentheses (R-1468); a class file holds no part of its folder's name (R-1668); work whose result is thrown away is no longer done; no unused piece of the team's code is deleted before a study shows where its idea lives on (P-210).",
  points=["The lines deleted, by file, each with the revival's commit that wrote it.",
          "The byte oracle's verdict and the count stage's table.",
          "Each tool, script or test list that changed with a deletion.",
          "What the round trip of a grammar compares."],
  briefing=[(DEBT + 'phases.md#4. What is dead, and can go', 'The first list, with its searches.', CHECK),
            (DEBT + 'checker.md#3. Dead code', 'The second.', CHECK),
            (DEBT + 'codegen.md#5. Dead code, with the searches', 'The third.', CHECK),
            (DEBT + 'runtime.md#5. Dead code, with the searches', 'The fourth.', CHECK),
            (DEBT + 'RANKED.md#9. The dead code, as one item', 'The work done for nothing; its deletions of the team\'s code are off (P-210).', CHECK),
            ('ledger:1468', "The template's parentheses, which closes.", CHECK),
            ('ledger:1668', "The folder's name in a class file, which closes.", CHECK)])
R['B'] = dict(
  blurb="CMP of an integer with a QQ answers in one order only (R-1654); DIVIDES, DIVREM and DIVMOD of two integer types are checked first, then declared on each type; = on tuples of four compares the elements (R-923); and respelled lines let step 7 run the tests of run 4's integer operations (R-1293, R-1653).",
  points=["The check of step 1: each call, each order, each path, and whether step 2 was needed.",
          "Each declaration added, and the form that it follows.",
          "Each of the four files compiled against the one library, and each line that still stops one.",
          "Each test line respelled, before and after."],
  briefing=[('ledger:1654', 'The CMP that QQ lacks, which closes.', CHECK),
            ('ledger:923', 'The tuples of four, which narrows.', CHECK),
            ('ledger:1293', "The seventeen programs' line, which closes.", CHECK),
            ('ledger:1653', 'The DOT of two arrays, which closes.', CHECK),
            ('P-47', "An operator's operands take the type that both convert into.", CHECK),
            ('P-74', 'An exact conversion is implicit.', CHECK),
            ('doc:explorations/compile-ladder/rung-library-small-integers-rr64-ranges/JUDGE.md', "The ruling on a body in Integral against one on each type.", CHECK),
            ('P-203', "A new case goes into its family's file.")])
R['L'] = dict(
  blurb="nothing checks that the compiled classes fit together, so a call to a method that is not there is found when a program runs into it; a tool that reads the jars and the stamped classes names each one in seconds, from the trial of the run-time review, report-only.",
  points=["The command, what it reads, and its seconds on each set of jars.",
          "The findings by shape: each rule with its reason, each row, each program that dies.",
          "How the stamped classes reach the tool.",
          "Whether R-1603's shape is among the findings."],
  briefing=[(DEBT + 'RANKED.md#1. Nothing checks that the class files fit together', 'What the tool is for, and its design.', CHECK),
            (DEBT + 'runtime.md#T3. Nothing checks that stamped classes link', 'The trial and what it found.', CHECK),
            (DEBT + 'runtime.md#Appendix: the programs', 'The program to start from.'),
            (DEBT + 'codegen.md#G3. Nothing checks that the written classes link', 'The same for the classes in the jars.', CHECK),
            ('ledger:1603', "The trial's finding, which the tool must see on the base.", CHECK)])
IDS = tuple(R)


def problems():
    root = os.environ.get('FORTRESS_HOME') or os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../..'))
    out = []
    for rid, f in R.items():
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
        size = subprocess.run(['bash', 'explorations/coordinator/tools/facts-extract.sh', '--check'] + keys, capture_output=True, text=True, cwd=root).stdout
        total = [l for l in size.split('\n') if l.startswith('Total')]
        print(rid, len(keys), 'keys,', sum(len(b) > 2 for b in f['briefing']), 'checks', '|', total[0] if total else '')
    return out


if __name__ == '__main__':
    bad = problems()
    for b in bad:
        print('PROBLEM', *b)
    print('problems', len(bad))
    sys.exit(1 if bad else 0)
