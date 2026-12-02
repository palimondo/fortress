# The openings of the 38 entries that the rules leave, judged under four candidate rules.
# One reader, judging once. For each entry:
#   letter   the path or area letter of candidate B; alt names a second letter that fits as well
#   changes  what in the body changes what a reader does ('' where nothing does)
#   mark     True where the body holds an open defect (an open row) or a choice the curator has not decided
#   limit    the words that candidate C adds: the main limit
#   words    the words that candidate D adds: the search words a lookup would use
#   sA, sC   safety under A and under C: from the opening alone, can a reader tell when the body changes
#            what to do? yes / partly / no. B and D add nothing a reader could act on here, so they score as A.
#   lA, lD   lookup under A and under D: from the opening alone, can a reader tell when the body is needed
#            for a task? yes / partly / no. B scores as A except where the letter says what the words do not;
#            C scores as A.
OPEN = []
def O(id, letter, alt, changes, mark, limit, words, sA, sC, lA, lD, lB=None):
    OPEN.append(dict(id=id, letter=letter, alt=alt, changes=changes, mark=mark, limit=limit, words=words,
                     sA=sA, sC=sC, lA=lA, lD=lD, lB=lB or lA))

O('F-19', 'S', '', "a program cannot count on parallel runs; `seq` makes a loop sequential; the programs' parallelism comes only from loops, tuples and arguments",
  False, "; a loop is sequential only where every generator is `seq`", "seq, sequential, also do, spawn, parallelism.tex",
  'no', 'partly', 'yes', 'yes')
O('F-new', 'W', '', '', False, '', 'TupleTask.worthSpawning, task, also do, tuple, arguments',
  'yes', 'yes', 'yes', 'yes')
O('F-44', 'C', 'L, W', "walk applies no exclusion (R-416); the `ANDCOND` of two relational predicates (R-458); P-43 keeps the rule",
  True, "; walk applies none (R-416)", "two instantiations, extends, IncompatibleClassChangeError, TotalComparison, AnyMaybe, ANDCOND",
  'no', 'partly', 'yes', 'yes')
O('F-67', 'C', '', "no inference of a `bool`, `dim` or `unit` static argument (R-307)",
  True, ", and refuses to infer a `bool`, `dim` or `unit` one (R-307)", "size, nat, int, Could not infer static argument, bool static parameter",
  'no', 'yes', 'partly', 'yes')
O('F-78', 'C', '', "the order of attempts, two of them an agent's choice; an instance at an intersection type dies as it loads (R-559)",
  True, "; an instance at an intersection type dies as it loads (R-559)", "expected type, order of attempts, coercion, untyped function argument, intersection",
  'no', 'partly', 'partly', 'yes')
O('F-90', 'L', '', "`SUFFIX_SUM` avoids a strided range, which the checker refuses (R-661)",
  True, "; `SUFFIX_SUM` avoids a strided range (R-661)", "__DefaultVector, __DefaultMatrix, TransposedMatrix, __immutableFactory1, __ImmutableSubArray1, Matrix mul, SUFFIX_SUM",
  'no', 'yes', 'partly', 'yes')
O('F-102', 'H', '', "the compiled corpora differ; a `.test` file only for a refusal at load; imports from `test_library/`; the message is not compared",
  False, "; the compiled corpora's rule differs (F-103)", "XXX, SystemJUTest, .test, test_library, expected failure, load_ keys",
  'no', 'partly', 'yes', 'yes')
O('F-103', 'H', '', "such a defect needs two `.test` files; a plain-named compile test is red on any error; a key whose program compiles is red",
  False, "; such a defect needs two `.test` files, one plain and one `XXX`", "XXX, link, run, compile_err_contains, Saw wrong failure",
  'no', 'partly', 'yes', 'yes')
O('F-111', 'H', '', "an edit of a helper of `nativeHelpers/` can move the counts",
  False, "; an edit of `nativeHelpers/` can", "checker count, distance, WorldFlip, PhaseOrder, nativeHelpers, glue",
  'no', 'yes', 'yes', 'yes')
O('F-130', 'L', 'C', "the compiler prelude's ∔ and ∸ saturate (R-348); one library body wraps where it should not (R-700)",
  True, "; the compiler prelude's ∔ and ∸ saturate (R-348)", "DOTPLUS, DOTMINUS, DOTTIMES, wrap, saturate, LinearCongruential",
  'no', 'partly', 'yes', 'yes')
O('F-141', 'W', '', "the lone parameter, the function-domain parameter and the F-bound each take another instance; six open rows; two defaults of a rung",
  True, "; an F-bounded one stays open", "type parameter, bound, join, meet, F-bound, OPEN, Bottom, inference, D3, D5",
  'no', 'partly', 'partly', 'yes')
O('F-157', 'L', 'W', "the override was measured under walk only; views through the library cost more (R-298, R-299)",
  False, "; under walk, views through the library cost more (R-298, R-299)", "view, slice, TransposedMatrix, override of mul, DOT, cost",
  'no', 'partly', 'partly', 'yes')
O('F-163', 'S', 'T', "on some topics the team's restart is later (F-166)",
  False, "; on some topics the team's restart is later (F-166)", "Specification-1.0-frozen, Appendix I, fortress.pdf, note boxes, cite",
  'no', 'yes', 'yes', 'yes')
O('F-174', 'S', '', "a restriction stated as the compiled path's; neither path runs every set; five open rows",
  True, "; neither path runs every set that the rules allow (Appendix I)", "No Duplicates, Return Type, Meet, T extends Any, Appendix I",
  'no', 'partly', 'yes', 'yes')
O('F-179', 'B', 'T', "a fix in one copy does not reach the other",
  False, "; a fix in one does not reach the other", "tasks, transactions, runtimeSystem, interpreter/evaluator",
  'no', 'yes', 'yes', 'yes')
O('F-228', 'W', '', "the contexts that direct it; the fallback where a type does not fit; three open rows; the coordinator's call",
  True, "; a clause form that is a call's argument gets no declared type (R-510, R-705)", "SUM, comprehension, reduction, join, __elemsOf, big operator, declared type",
  'no', 'partly', 'yes', 'yes')
O('F-237', 'C', '', "a type ill-formed where written is reported at the declaration; R-776",
  True, "; a type ill-formed where it is written is reported at the declaration", "TypeWellFormedChecker, static argument bound, error place, call",
  'no', 'partly', 'yes', 'yes')
O('F-240', 'H', '', "the distance stage ran under a suite's load; times compare only under a like load",
  False, "; times compare only under a like load", "gate time, count stage, distance stage, seconds, load average",
  'no', 'yes', 'yes', 'yes')
O('F-252', 'W', '', "the pairs that are not read again, the exclusion and its withdrawal, two open rows",
  True, "; walk finds no exclusion between instances at different ground arguments (R-416)", "generic pair, load check, declared domains, exclusion, withdrawal, Meet Rule, refused at load",
  'no', 'partly', 'partly', 'yes')
O('F-256', 'C', '', "three cases not read; a type `where`-clause variable refused at name binding on both paths",
  True, "; both paths refuse a function's type `where`-clause variable at name binding", "where clause, trait constraint, dotted call, comprises, not applicable, E is undefined",
  'no', 'partly', 'partly', 'yes')
O('F-279', 'W', 'L', "compiled, a shifted `Array2`'s column or row subscript is refused (R-1161)",
  True, "; compiled, a shifted `Array2`'s column or row subscript is refused (R-1161)", "Array2, Array3, subarray, slice, shift, SubArray2",
  'no', 'yes', 'yes', 'yes')
O('F-280', 'L', '', "another type's own `=` is reached only through a `FortressLibrary` trait, else identity (R-807)",
  True, "; another type's own `=` reaches them only through a `FortressLibrary` trait (R-807)", "=/=, assert, Equality, List equality, identity",
  'no', 'yes', 'yes', 'yes')
O('F-286', 'L', '', '', False, '', "String, abstract, api, FlatString, CatString, EmptyString, SubString, export",
  'yes', 'yes', 'yes', 'yes')
O('F-291', 'C', '', "measured once; shapes not run; `()` fails (R-339); a generic operator on a tuple fails (R-1056); no gated test",
  True, "; `()` fails whatever the bound (R-339)", "bound Any, tuple static argument, arrow, unit type, class loader, javap",
  'no', 'partly', 'yes', 'yes')
O('F-299', 'W', '', "15 names run walk's own operations; the `FlatString` carrier; the refusals at load; three departures in the skill",
  True, "; 15 names run walk's own operations instead", "builtinPrimitive, nativeHelpers, StaticNativeApp, OWN_OPERATIONS, carrier, refused at load",
  'no', 'partly', 'yes', 'yes')
O('F-314', 'W', 'L', "`ZZ`'s `CHOOSE` out of range answers otherwise; `nanoTime`'s type (R-75)",
  True, "; `ZZ`'s `CHOOSE` out of range answers as F-316 states", "GCD, LCM, CHOOSE, partitionL, cmp, nanoTime, simpleIntArith",
  'no', 'partly', 'yes', 'yes')
O('F-332', 'W', 'L', "`FileWriteStream` makes no flush after a non-flat write, a judge's choice; `uncheckedReadChar` answers -1 at the end",
  False, "; `FileWriteStream` does not flush after a non-flat write", "file, reader, stdIn, FileWriteStream, flush, FileNotFoundException, IOFailure",
  'no', 'partly', 'yes', 'yes')
O('F-343', 'B', '', "`'a' || 'b'` is refused; a string built at run time is a new object; a test that needs a rope joins a literal with a variable",
  False, "; `'a' || 'b'` is refused", "SEQV, intern, ldc, ||, rope, string tests",
  'no', 'partly', 'partly', 'yes')
O('F-351', 'C', '', "the atomic expression's limits (R-322); a nested block sees another thread's plain write (R-984)",
  True, "; a nested block sees another thread's plain write (R-984)", "atomic, transaction, abort, validation, nested, leaveTransaction, forAtomicBlock",
  'no', 'partly', 'yes', 'yes')
O('F-365', 'C', '', "the model's row-lift form is not tested; four open rows, two accepted and dead at run time",
  True, "; no test compiles the model's row-lift form", "generic function as value, arrow type, rows, retypable, instantiatedReference",
  'no', 'partly', 'yes', 'yes')
O('F-374', 'C', '', "a `value` object with a `var` field (R-112, `Lazy`); every access pays a check (R-641); the planner's choice, not decided",
  True, "; every access pays a transaction check (R-641)", "var field, MutableFValue, inATransaction, value object, Lazy, atomic",
  'no', 'partly', 'partly', 'yes')
O('F-383', 'H', '', "a `fail` is asserted only as a stop at load; a syntax check's refusal counts as 'Failed after load' (R-1160)",
  True, "; a syntax check's refusal counts as 'Failed after load' (R-1160)", "load_exception_contains, thrownAtLoad, refusal at load, fail, FAIL",
  'no', 'partly', 'partly', 'yes')
O('F-388', 'C', 'L', "a program's object below a number type is refused; R-1081; R-1082",
  True, "; a program's object below a number type is refused", "ZZ32, value object, payload class, FZZ32, LibraryNames, typecase",
  'no', 'partly', 'yes', 'yes')
O('F-395', 'W', '', "`ReflectCollection()` and `ReflectMethod()` register only when called",
  False, "; `ReflectCollection()` and `ReflectMethod()` register only when called", "native singleton, BuildNativeEnvironment, constructor, FlatString",
  'no', 'yes', 'yes', 'yes')
O('F-404', 'T', '', "a seed without `build-one` empties both caches and stops a compiled run",
  False, "; without `build-one` the first target empties both caches", "seed-worktree, build-one, caches-one, stamp, compileAll",
  'no', 'yes', 'yes', 'yes')
O('F-407', 'B', '', "two departures on the compiled path (R-1131, R-1132)",
  True, "; compiled, two departures (R-1131, R-1132)", "numeral coercion, coerce, ZZ, Byte, Numerals.java",
  'no', 'yes', 'yes', 'yes')
O('F-408', 'C', '', "the order by place, which P-181 rejects where it decides (R-1136, R-1143, R-1145); a kept tie",
  True, "; a tie among a unit's own declarations keeps the first by place (R-1136)", "overload choice, tie, Ambiguous call, declaration order, P-181",
  'no', 'partly', 'yes', 'yes')
O('F-63', 'L', '', "the forms are a worker's choice",
  True, "; a worker's choice, by the specification's export rules", "zip, ZeroIndexed, Condition.map, QQ comprises, Ratio, export",
  'no', 'yes', 'partly', 'yes')

# The current openings of the same entries, for the size of each candidate. Filled by the build from the new texts.
