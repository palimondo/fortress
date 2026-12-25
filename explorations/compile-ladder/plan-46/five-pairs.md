<!-- For the curator, before climb batch 46: the five places where the ten finished pieces put a way of the revival's in the place of one of the Sun team's, each with both in a few lines of code (P-210: a solution of the team's is replaced only where the curator has seen both). It is one page to show him, by the coordinator. Made by the planner of climb batch 46 on 25 December 2026. The team's code is that of their last commit, `a874948ac`; ours is that of the ten pieces, `58288664f0`. The code is shortened, no word in it is changed. Which methods go: `explorations/perf-probes/dead-code/REPORT.md` on `origin/probe/dead-code`, section 5. -->

# Five ways of the team's, and what takes their place

Climb batch 46 takes out 38 methods of the team's that were in use. They are not 38 questions. They belong to six designs. **You have said yes to one of the six already**, the table of the types that cross into Java (24 December, 20:06 UTC). The other five are here. For three of them the team left a note in the code that asks for the change.

## 1. Which methods does a class hold? (piece 4, `ClassPlan`; 5 methods go)

**Theirs.** They walk over the inherited methods and write a forwarding method for each that is not there yet. Their own note stands in the middle:

    /* If the trait of the method being considered, and the trait of any name-matching
     * already included method match, then don't generate a wrapper.
     * DOES THIS HAVE A BUG IN IT?  WHAT ABOUT OVERLOADED METHODS?
     * Their names will match, but the parameter types need not. */
    if (!alreadyThere) generateForwardingFor(fnl, inst, currentTraitObjectType, tupTrait);

**Ours.** First a list of all methods that the class needs, each with the declaration that answers there. Then the class is written from the list.

    for (Member o : group)          // of all that take this call, the most specific one
        if (... v.takesAll(o, m) && v.takesAll(top, o) && !v.takesAll(o, top)) top = o;

**Why.** The answer to their note was yes: some programs ran a wrong method, without a word (R-1688, R-1740). The revival had put six more passes behind theirs, each for one such case. The list is the way of their own paper (`Papers/Dispatch/body.tex`, "Copy Inherited Methods and Assign Unique Integers").

## 2. How are the arguments of a call computed? (piece 5, `evalArguments`; 6 methods go)

**Theirs.** Five methods, one for each kind of call. One of them:

    } else if (arg instanceof TupleExpr) {
        // Why isn't this parallel???
        for (int i = 0; i < l; i++) { expr.accept(this); conditionallyCastParameter(expr, t); }
        paramCount = l;

**Ours.** One method for every call. It is told what the called method takes, and says what it left.

    private Taken evalArguments(ASTNode x, List<Expr> args, Taken at)

**Why.** Each of the five knew something that the others did not, and `paramCount` told the next one what was left. Now all of them can run side by side, as their note asks.

## 3. When does a value get a cast? (piece 10, `Conversion.convert`; 4 methods go)

**Theirs.** Nearly always, and Java's compiler is to remove what is too much:

    /* This will insert unnecessary casts, but the JIT should remove them ... */
    if (0 != NodeComparator.compare(apparent_type.unwrap(), domain_type))
        InstantiatingClassloader.generalizedCastTo(mv, cast_to);

**Ours.** Each expression says what it left, whoever takes it says what is wanted, and one place compares the two.

    public static Left convert(MethodVisitor mv, ..., Left left, Wanted wanted)
        if (!holds(types, api, left.type, wanted.type)) InstantiatingClassloader.generalizedCastTo(mv, ...);

**Why.** Where theirs was not asked, as at the end of a branch, no cast came and the program died. And this is the place where a number will later say that it stands there as a bare `double` and not as an object.

## 4. Where does the code of a declaration stand? (piece 1, `Entry`; 12 methods go)

**Theirs.** Whoever calls a function builds the name of its class and method again. There is one set of such methods for functions and one for methods:

    // TODO refactor, this is computed in another place.
    /* version for methods - for right now it is a copy of the original with extra logic ... */

**Ours.** One function, asked by all who write or call a method:

    public static Entry of(FnNameInfo d, Place place, List<StaticArg> at)     // class, name, signature, kind of call

**Why.** Their notes ask for it. Where two of the places differed, a valid program died.

## 5. How many errors does a compile show? (piece 8, `STAGES`; one method goes)

**Theirs.** The check ends after the first step that finds an error:

    errors.addAll(typeHierarchyChecker.checkHierarchy());
    if (! errors.isEmpty()) return new TypeCheckerResult(ast, errors);

**Ours.** The steps stand in a list, each with what it needs. A step whose needs are met still runs, and an error that only follows from another is not shown.

**Why.** A programmer sees all errors at once. Here their way was simpler, and nothing in it was wrong.

**What does not change.** No file of theirs is deleted. One, `SignatureParser.java`, moves to another folder. What nothing called before, stays.
