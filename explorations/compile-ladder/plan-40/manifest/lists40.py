# The briefing and checks lists of climb batch 40's rungs (CLIMB-BATCH-40.md, section 1, "The manifest, rung by
# rung"), for the batch workflow (explorations/coordinator/climb-batch-workflow.md, "The manifest and the scatter"),
# made from plan-39/manifest/lists39.py: each list holds what the rung's section cites, the decisions, the ledger
# rows, the facts that name them, the probes' sections and the code they rest on, and no process position or harness
# fact, which the brief's role text and the fortress-repo skill carry. POSITIONS and FACTS entries are keyed by their
# numbers. Each briefing entry is its facts-extract.sh key, one line on why it is there, and CHECK where the record
# marks it (check): the checks list, read by the skeptic, a repair round and a judge, is those keys in order. No key
# holds a backslash, a backtick, a dollar sign or a double quote, which the script refuses; facts-extract matches a
# heading without its backticks.
# The record's two runs (section 6, "The generator"): run 1, climb batch 40, the rungs F, R, Y and M; run 2, climb
# batch 40b, the rungs D, C, N, W1 and W2, written on run 1's landed tree, and the optional Z, which a run holds only
# where gen40.py and check40.js are given --with Z (RUNS, OPTIONAL; gen40.py and check40.js take --run). A rung's id
# is a capital letter, or a capital and a digit (W1, W2).
# The keys are each rung's briefing bullets in section 1, in their order, each as the record writes it, its backticks
# dropped and REC, SPEC and SRC spelled out as section 1's opening paragraph gives them, each with the record's
# reason, its backticks dropped and its first letter capitalized but where it opens with a code name; a check is
# marked on its entry. The forks: the record's one forks key, REC "Forks the batch takes", section 3's forks whole,
# in every briefing once, as a check; M also reads REC "The consequential fork", fork M1.
# KEY_FIXES: a key of the record that this file holds in another form, each with the reason; check40.js reads the
# record's key through it. None in this record: no key of section 1 holds a backtick, a backslash or a double quote.
# The lists of run 2 were read again on run 1's landed tree at the record's amendment of 2026-12-10, W split into W1
# and W2 and Z added (the record's section 6, "Before the launch").
# After decision D (P-87), the same day: Z's list for both programs' diffs, N's for R-1428's binding case on the
# APL program's sized prototype, W2's for R-1433, and C's loaders' key where Z runs.
# lists(ids) gives the lists of the rungs ids; LISTS and REASONS are lists(IDS).
# `python3 -B lists40.py [--run 1|2]` checks every key with facts-extract.sh --check (each must match exactly one
# place) and every reason's form, in $FORTRESS_HOME (this checkout by default), for the rungs of that run with its
# optional ones, or of both runs without --run, and prints the bytes of each rung's forks key; it is run again on the tree the batch is cut from.
import os
SRC = 'ProjectFortress/src/com/sun/fortress/'
REC = "doc:explorations/coordinator/CLIMB-BATCH-40.md#"
SPEC = "doc:Specification/"
_ROOT = os.environ.get('FORTRESS_HOME', os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../..')))
CHECK = True
# The record's one forks key, section 3's "Forks the batch takes" whole, which every rung reads.
FORKS_SECTION = REC + 'Forks the batch takes'

F_BRIEFING = [
  ('ledger:448', "An overloaded function used as a value, met in C5's ArrayAlgebra at each(signum, a), which closes.", CHECK),
  ('ledger:564', "A trait's generic functional method inherited by an object, the trait form of R-1402, which closes where R-1402's fix cures it.", CHECK),
  ('ledger:594', "A generic functional method whose self is not first, run once after R-1402's fix."),
  ('ledger:565', "A generic trait's functional method whose wrapper class is written twice, run once after R-1402's fix."),
  ('ledger:996', "A component class's closure-table fields written in an order that the identity hashes set, the first of R-996's three remaining orders, which closes here where it takes one order.", CHECK),
  ('P-180', 'A defect fixed as the work goes, and its workaround dropped.'),
  (SPEC + 'basic/functions.tex#Function Applications', "A function's name as a value and as an applied function."),
  (SPEC + 'basic/traits.tex#Method Declarations', 'A functional method declared in a trait or an object, with static parameters of its own.', CHECK),
  ('code:' + SRC + 'compiler/codegen/CodeGen.java#public void forFnRef(FnRef x) {', "R-448's site; its non-generic branch chooses the overload set's signature.", CHECK),
  ('code:' + SRC + 'compiler/codegen/CodeGen.java#// tables to cache dynamic instantiations of generic functions', "R-996's closure-table site, a loop over the overload sets in their hash order.", CHECK),
  ("doc:explorations/reviews/batch-39d-review.md#R-996 at the curator's word, judged", "The curator's word, what run 4 met, the three orders it left, their sites, and the test and the measure recommended.", CHECK),
  ("doc:explorations/compile-ladder/plan-40/rows-to-file.md#D-2: a generic object's own generic functional method dies compiled", 'R-1402, its two small programs and their runs.', CHECK),
  ("doc:explorations/compile-ladder/plan-40/probes/recheck/notes.md#2. C5's walls, in the order met", 'Where C5 meets R-448 and R-1402, with the stacks.', CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

R_BRIEFING = [
  ('ledger:1279', "A class made from a tuple's run-time type named ConcreteTuple, met at C5's flat, which closes.", CHECK),
  ('ledger:1371', "Array at a tuple element type and an opened size, named at the tuple's run-time descriptor, run once after R-1279's fix.", CHECK),
  ('ledger:1388', 'The compiled ilk of a string literal and of a rational, which closes.', CHECK),
  ('ledger:1354', "An inherited generic arm beside an object's own plain method, which closes where small."),
  ('ledger:1368', "A dotted call at a pair's elements on a generic trait, which closes where small."),
  ('ledger:1300', "The RTTI's lazyInit at a tuple static argument, traced here and fixed in run 2."),
  ('P-180', 'A defect fixed as the work goes, and its workaround dropped.'),
  ('P-41', 'A size travels as a descriptor, which the names you repair carry.'),
  (SPEC + 'basic/types-vals-vars.tex#Tuple Types', "A tuple type is its elements' types, whatever class carries it."),
  ('code:' + SRC + 'compiler/runtimeValues/TupleRTTI.java#public String className() {', "The name that a tuple's run-time descriptor gives, ConcreteTuple.", CHECK),
  ('code:' + SRC + 'runtimeSystem/RTHelpers.java#static Object loadClosureClass(long l, BAlongTree t,', "Where a dispatcher's closure class is named from the static arguments it infers.", CHECK),
  ('doc:explorations/compile-ladder/plan-40/probes/rehearsal/REPORT.md#Wall 7: a tuple named ConcreteTuple from its run-time type (R-1279)', 'R-1279 met on C5 and its one-line hack.', CHECK),
  ("doc:explorations/compile-ladder/plan-40/probes/rehearsal/REPORT.md#Wall 8: R-1300 on the library's own CompactFullRange2D", 'What stood behind R-1279 at seq(m), and the lazyInit handler read in the code.'),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

Y_BRIEFING = [
  ('ledger:1172', "File's api against FileSupport's, the loaders' wall, which closes with the six causes behind it.", CHECK),
  ('ledger:1352', "A compiled list comprehension's unwrapping, met by C5's lines, which closes.", CHECK),
  ('ledger:1383', "SimpleMappedIndexed's two reverse getters at no meet, which closes where small."),
  ('ledger:1342', 'The scalar extension at a Vector losing its size; its Vector half closes here.'),
  ('ledger:1356', "A Matrix at a program's own number type raising CastError; traced first, closed where small."),
  ('ledger:1377', 'A walk test that the static rules refuse, respelled.'),
  ('ledger:1397', 'A walk test that the static rules refuse, respelled.'),
  ('ledger:1398', 'A walk test that the static rules refuse at seven calls, respelled.'),
  ('ledger:1419', 'Two walk tests that the static rules refuse at a fail of a ZZ32 in a loop over a Nothing, respelled.'),
  ('ledger:1360', "Walk's getter called with parentheses, which FileSupport's ten sites relied on; walk's fix is run 2's rung W."),
  ('P-27', 'A form that the library has for one rank or sibling and lacks for another goes into the library, in its own way.'),
  ('P-33', 'A component outside the distance is cleared before the first program that needs it.', CHECK),
  ('P-48', 'A type parameter that a call does not fix takes its bound, so a singleton made by a plain function is at Any.', CHECK),
  ('P-180', 'A defect fixed as the work goes, and its workaround dropped.'),
  ('F-290', "The checker's counts of File and FileSupport, which your fix brings to 0."),
  ('doc:explorations/compile-ladder/plan-40/probes/loaders/REPORT.md#3. The causes', "The seven causes of File's and FileSupport's errors, each by file and line.", CHECK),
  ('doc:explorations/compile-ladder/plan-40/probes/loaders/REPORT.md#4. The fix', "The prototype's fix of each cause, in the library's own way.", CHECK),
  ('code:Library/CovariantCollection.fss#CVSingleton(a:Any): AnyCovColl = Singleton(a)', "R-1352's site, the plain singleton that the comprehension uses.", CHECK),
  (SPEC + 'basic/expressions/comprehensions.tex#Comprehensions', 'What a list comprehension gives.'),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

M_BRIEFING = [
  ('doc:explorations/compile-ladder/plan-40/rows-to-file.md#D-1: a while clause that binds crashes the checker', 'R-1401, its site in the desugaring and in the checker, and its run.', CHECK),
  ('code:' + SRC + 'nodes_util/ExprFactory.java#public static While makeWhile(Span sp, Expr cond) {', "The node factory that writes the while's do of no block.", CHECK),
  ('code:' + SRC + 'scala_src/typechecker/impls/Misc.scala#case SDo(SExprInfo(span,parenthesized,_), fronts) => {', "The checker's do case, which reads the last block."),
  (SPEC + 'basic/expressions/while.tex#While Loops', "A while loop whose clause binds a generator's value."),
  ('P-87', "The model's text is the notation, and the vocabulary is repaired around it.", CHECK),
  ('P-156', "An indexed type's index parameter is bounded by Index.", CHECK),
  ('F-58', "C4's sites under the checker, by file and cause.", CHECK),
  ('P-180', 'A defect fixed as the work goes, and its workaround dropped.'),
  ("doc:explorations/compile-ladder/plan-40/probes/recheck/notes.md#4. The checker's sites (F-58's command)", "The three programs' sites on the base, by file, line and cause.", CHECK),
  ('doc:explorations/compile-ladder/plan-40/model-diff.md#1. Lines that need the curator whichever way fork M1 goes', "The loaders' parseRow, a model line that you do not change.", CHECK),
  ("doc:explorations/compile-ladder/plan-40/model-diff.md#2. Lines that need the curator only under fork M1's other way", "The models' sites that fork M1's default clears in the vocabularies."),
  ("doc:explorations/compile-ladder/plan-39/probes/static-hyperparameters/REPORT.md#3. C4's step in this route", "The four repairs of C4's vocabulary sites that an earlier probe made in a copy."),
  (REC + 'The consequential fork', 'Fork M1, the way you build and the other way.', CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

D_BRIEFING = [
  ('ledger:1300', "A generic dispatch at a tuple static argument dying in the object's lazyInit, the last wall of C5, its first error traced by run 1's rung R, which closes.", CHECK),
  ('ledger:1426', "The lazyInit handler's call of eep turning the first error into IllegalMonitorStateException, which closes with R-1300's step.", CHECK),
  ('ledger:996', "The bridges within one name and a generic function class's locals written in an order that the identity hashes set, which closes where both take one order.", CHECK),
  ('ledger:1357', "A payload object's class without its traits' bridges, a String read through Indexed, which closes.", CHECK),
  ('ledger:1353', "A dispatch method's generic arm whose member's one parameter is a pair, which closes.", CHECK),
  ('ledger:1369', 'A value that a call returns at a size it opens, which closes where small.'),
  ('ledger:1212', 'Two generic declarations whose type parameters share a name stopping on a duplicate jar entry, which closes where small.'),
  ('ledger:1389', "An object's two generic methods that differ only in where bounds writing one closure table twice, which closes where small."),
  ('ledger:1354', "An inherited generic arm beside a plain method dying in the class loader, its closure-table owner traced by run 1's rung R, which closes where small."),
  ('ledger:1430', "A list concatenation dying in an arrow class's static initializer for a type variable's RTTI class, the kind of the array's printing, run once after its fix."),
  ('ledger:1417', "The export section's sentence that lets a trait declare a method its api does not export, beside the 2012 rule that the export check builds, which closes with its sentence."),
  ('P-184', "A rank-3 array literal's layout, the team's, whose sentence you write in the revision form beside the rank-2 one.", CHECK),
  ('P-180', 'A defect fixed as the work goes, and its workaround dropped.'),
  ('P-41', "A size travels as a descriptor, which an opened size's value carries."),
  ("doc:explorations/reviews/batch-40-review.md#R-996 at the curator's word, judged", "The curator's word, what run 1's F met, the two orders left with their sites, and their place right after R-1300.", CHECK),
  ('doc:explorations/compile-ladder/rung-compiled-exits-tasks/REPORT.md#R-996: the two compiles under the two hash modes', 'How run 4 compiled the prelude and the one library under the two hash modes, and each class that still differs.'),
  ("doc:explorations/compile-ladder/rung-runtime-tuple-names/REPORT.md#R-1300: traced, for run 2's rung D (stays open)", "R-1300's first error, the handler's eep, and the scratch diff with which C5Step ran to its end.", CHECK),
  ('doc:explorations/compile-ladder/rung-runtime-tuple-names/REPORT.md#R-1354: an inherited generic arm beside a plain method (traced; not small for this rung; stays open)', "R-1354's closure-table owner, traced to its member."),
  ('code:' + SRC + 'compiler/codegen/CodeGen.java#PLACE_ORDER = new Comparator', "The order of a bridge's candidates within one name, whose ties keep the set's hash order.", CHECK),
  (SPEC + 'basic/expressions/aggregate.tex#Array Expressions', "The rank-2 layout beside which you state rank 3's."),
  ("doc:explorations/compile-ladder/plan-40/probes/recheck/notes.md#2. C5's walls, in the order met", "C5's walls in order, the one you remove last."),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

C_BRIEFING = [
  ('ledger:1382', 'The Meet Rule for dotted methods unread where one declaration takes a tuple, which closes.', CHECK),
  ('ledger:1391', "A self-typed trait's dotted method ordered by its self type, which closes.", CHECK),
  ('ledger:1395', 'A where-bounded generic method that implements an abstract one; its checker half closes.', CHECK),
  ('ledger:1366', "The checker's crash comparing a declaration with an opr static parameter, which closes."),
  ('ledger:1264', "The export check's leniency at an overload that the api does not export, which closes where small."),
  ('ledger:1404', 'A field initializer that names a later field which shadows a top-level name, accepted by the checker and dying when the object is built, which closes where small with R-1405.'),
  ('ledger:1405', 'Walk running a field initializer that names a field declared after it, which closes where small with R-1404.'),
  ('P-157', 'How the checker reads exclusion and the self type in its overloading check.', CHECK),
  ('P-151', "The where forms that are built, the method's condition among them."),
  ('P-87', "A loader's line is the worker's to fix, reported how and why, without a diff first.", CHECK),
  ('P-180', 'A defect fixed as the work goes, and its workaround dropped.'),
  ('F-58', "C4's and the APL program's sites under the checker, the loaders' four among them, and the command that counts them."),
  (SPEC + 'advanced/overloading.tex#Meet Rule', "The rule that R-1382's pair breaks.", CHECK),
  (SPEC + 'basic/traits.tex#Method Declarations', "A method that implements an abstract one, and a getter's form."),
  (SPEC + 'basic/objects.tex#Field Declarations', "Only the previous fields are in scope of a field's initial-value expression."),
  ('doc:explorations/reviews/batch-39c-review.md#compiler_tests/BridgeTieByPlaceCompiled, judged against P-102, P-103 and P-180', "Why the bridge tie's test becomes a test of R-1382's refusal.", CHECK),
  ('doc:explorations/compile-ladder/plan-40/model-diff.md#1. Lines that need the curator whichever way fork M1 goes', "The loaders' parseRow, its four sites and its one-line diff, which you make where this run holds no rung Z.", CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

N_BRIEFING = [
  ('ledger:1373', 'A numeral kept at its own type in an untyped join beside a value of another type, which closes.', CHECK),
  ('ledger:1381', 'A numeral through a generic identity into a declared type its default does not coerce into, which closes.', CHECK),
  ('ledger:1380', 'The order on pairs whose elements are numerals of two defaults, with its cases under the one library, which closes.', CHECK),
  ('ledger:1374', 'A folded quotient of integer numerals at a float type as an argument, which closes.'),
  ('ledger:1375', 'A folded negative constant with a radix point at RR32, which closes.'),
  ('ledger:1378', "A numerals' array literal at a wider element type, which closes."),
  ('ledger:1379', 'A generic call at a tuple parameter with a ZZ32 and a ZZ64, which closes.'),
  ('ledger:1362', "A generic function given where a generic object's functional method takes a function of its size, which closes where small."),
  ('ledger:1370', 'A call that opens a size as a juxtaposition operand, which closes where small.'),
  ('ledger:1372', 'An unreachable typecase tuple clause reported at a span outside the program, which closes.'),
  ('ledger:1396', 'A numeral refused as ambiguous between a declaration its default fits and one it does not, which closes where small.'),
  ('ledger:1390', 'A sized declaration passed over to one that only a coercion makes applicable, which closes where small.'),
  ('ledger:1415', 'An untyped array literal of typed values alone typed at the union of their types, converting none, which closes where small.'),
  ('ledger:1416', 'An array literal at a typed array place whose numerals convert and whose other elements keep their union, which closes where small.'),
  ('ledger:1411', 'A dotted call or a getter on a receiver assumed at a trait whose method is abstract, accepted with an argument that is no assumption, which closes where small.'),
  ('ledger:1428', 'A function expression whose parameter has no written type refused where it is applied where it stands, which closes where small, its parameters typed as a binding is typed.'),
  ('ledger:1410', "An array literal that writes its element type alone refused, the checker's half of the curator's rule, which closes.", CHECK),
  ('P-173', 'A numeral converts where it stands, and an expression of numerals alone folds exactly.', CHECK),
  ('P-185', "An array literal's written static arguments, its element type alone or the whole list that matches the literal, on both paths.", CHECK),
  ('P-48', 'A type parameter that a call does not fix takes its bound, narrowed by the expected type.'),
  ('P-51', "A call written as another call's argument takes each declaration's parameter type as its expected type."),
  ('P-180', 'A defect fixed as the work goes, and its workaround dropped.'),
  (SPEC + 'basic/inference.tex#The Static Arguments of a Call', "How a call's static arguments and its numerals meet.", CHECK),
  ('doc:explorations/compile-ladder/plan-40/decision-d/apl/REPORT.md#4. The checks', "The APL program's sized form, its one site R-1428's in its step and Adam, and its expansion with bindings at 0 sites, which R-1428's fix must reach.", CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

W1_BRIEFING = [
  ('ledger:1385', 'A top-level function more specific than a functional method loading under walk, which closes.', CHECK),
  ('ledger:1386', 'A written static argument of two generic functions that differ in bounds refused at the call, which closes.', CHECK),
  ('ledger:1367', 'A plain declaration run over a more specific bool or opr generic one, which closes where small.', CHECK),
  ('ledger:1392', 'Two generic declarations that overlap through an F-bound loading, which closes where small.'),
  ('ledger:1393', "A generic functional method's own where condition unread at a call, which closes where small."),
  ('ledger:1394', 'An object that redeclares a generic method without its where clause loading, which closes where small.'),
  ('ledger:1360', 'A getter called with parentheses answering its value, which closes.', CHECK),
  ('ledger:1395', 'A where-bounded generic method refused where it implements an abstract one; its walk half closes where small.'),
  ('ledger:1423', "A generic object's own generic functional method called with its static argument written stopping under walk, which closes where small."),
  ('ledger:1424', "Two generic traits' functional methods that exclude refused at load, which closes where small."),
  ('ledger:1425', "A program's function more specific than a library trait's functional method loading under walk, which closes where small."),
  ('ledger:1429', 'A number-by-array product at RR64 loading beside one generic in the element type over vectors, which closes where small.'),
  ('ledger:1427', "A program's operator over two arrays without sizes loading beside the library's, whose repair waits on decision D and which you leave."),
  ('P-45', 'Overloads may differ in their static parameters, read by declared domains.', CHECK),
  ('P-151', "The where forms that are built, and the method's condition checked at the call."),
  ('P-180', 'A defect fixed as the work goes, and its workaround dropped.'),
  (SPEC + 'basic/overloading.tex#Overloading Resolution', 'The declaration that a call runs.', CHECK),
  (SPEC + 'advanced/overloading.tex#Meet Rule', 'The rule that the pairs of R-1424, R-1425 and R-1429 are judged by.', CHECK),
  (SPEC + 'basic/traits.tex#Method Declarations', 'A getter invoked with the field access syntax only.'),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

W2_BRIEFING = [
  ('ledger:1361', "A generic object's extends clause with size arithmetic refused at load, which closes where small."),
  ('ledger:1433', "A generic operator whose declared return type computes a size stopping the program's first juxtaposition, at R-1361's site, run once after its fix, which closes where its test then passes or its own fix is small."),
  ('ledger:1376', 'A folded constant that rounds to an infinity at RR64, which closes.', CHECK),
  ('ledger:1399', "A folded quotient of integer numerals not converted at a float parameter, an array's init parameter among them, which closes.", CHECK),
  ('ledger:1384', "A numeral as a function expression's body not converted at its declared return type, which closes where small."),
  ('ledger:1400', "An untyped join of an integer numeral and a folded quotient taken at the integer's default, which closes where small."),
  ('ledger:1412', 'An untyped array literal whose elements are arrays stopping where the text pastes them, which closes where small.'),
  ('ledger:1413', 'An untyped array literal of a typed value beside a numeral that does not convert into its type built at their join, which closes where small.'),
  ('ledger:1431', 'A walk test line that reads a list comprehension typed at Any, respelled with its value kept, which closes.'),
  ('ledger:1410', "The checker's refusal of a literal's written element type, whose walk counterpart for the whole list you build."),
  ('P-173', 'A numeral converts where it stands, and its folded constant as a numeral does.', CHECK),
  ('P-185', "An array literal's written static arguments, its element type alone or the whole list that matches the literal, on both paths.", CHECK),
  ('P-48', "A type parameter that a call does not fix takes its bound, never the union of its arguments' types."),
  ('P-180', 'A defect fixed as the work goes, and its workaround dropped.'),
  ('F-368', "How walk builds an array literal, at its place's element type or the narrowest type of its elements."),
  (SPEC + 'basic/expressions/aggregate.tex#Array Expressions', "An array literal's type, its pasting and its written static arguments.", CHECK),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

Z_BRIEFING = [
  ('P-87', "Decision D, the curator's: C4 sized from its hyperparameters, the APL program's translation layer carrying the sizes, its APL text kept; the loaders' lines reported how and why.", CHECK),
  ('F-58', "C4's and the APL program's sites under the checker, by file and cause, and the command that counts them.", CHECK),
  ('F-478', 'The operators between two arrays without sizes that no vocabulary declaration can clear, and sized types do.'),
  ('F-479', "The vocabularies' declarations at the models' unsized types, which the two diffs remove."),
  ('ledger:1427', "Walk loading C4's product over two arrays without sizes beside the library's, whose repair waits on decision D."),
  ('ledger:1428', "The APL program's one site under the checker after its diff, in its step and Adam, which rung N fixes."),
  ('ledger:1063', "The compiled checker's crash on the APL program's grammar api, which stops its compiled link and which this run leaves."),
  ('ledger:1433', "A generic operator whose declared return type computes a size stopping walk, which the glue's component avoids by writing no return type."),
  ('doc:explorations/compile-ladder/plan-40/decision-d/REPORT.md#In short', "C4's diff, its form, and its checks under walk, under the checker and compiled.", CHECK),
  ('doc:explorations/compile-ladder/plan-40/decision-d/apl/REPORT.md#In short', "The APL program's diff, its APL text unchanged, its two templates, and its checks under walk, under the checker and compiled.", CHECK),
  ("doc:explorations/compile-ladder/rung-model-vocabularies-checker/REPORT.md#F-58's command, step by step", "How run 1's rung M ran F-58's command and what it counted.", CHECK),
  ("doc:explorations/compile-ladder/plan-40/model-diff.md#2. Lines that need the curator only under fork M1's other way", "The models' sites that only sized types clear."),
  (FORKS_SECTION, 'The defaults you build.', CHECK),
]

KEY_FIXES = {}

RUNS = {'1': ('F', 'R', 'Y', 'M'), '2': ('D', 'C', 'N', 'W1', 'W2')}
# The rungs that a run holds only where the coordinator asks for them, gen40.py's and check40.js's --with: rung Z,
# decision D's two diffs, which run 2 holds by the curator's decision (P-87), the record keeping run 2's form without it
# (the record's section 6, "Before the launch").
OPTIONAL = {'1': (), '2': ('Z',)}
ORDER = RUNS['1'] + RUNS['2'] + OPTIONAL['2']
_B = {'F': F_BRIEFING, 'R': R_BRIEFING, 'Y': Y_BRIEFING, 'M': M_BRIEFING, 'D': D_BRIEFING, 'C': C_BRIEFING, 'N': N_BRIEFING,
      'W1': W1_BRIEFING, 'W2': W2_BRIEFING, 'Z': Z_BRIEFING}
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
    assert run is None or run in RUNS, 'usage: lists40.py [--run 1|2]'
    CHECKED = RUNS[run] + OPTIONAL[run] if run else IDS
    print('rungs', ', '.join(CHECKED), '(run ' + run + (', with the optional ' + ', '.join(OPTIONAL[run]) if OPTIONAL[run] else '') + ')' if run else '(all runs)')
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
