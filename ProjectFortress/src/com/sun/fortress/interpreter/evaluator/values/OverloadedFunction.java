/*******************************************************************************
    Copyright 2008,2010, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

 ******************************************************************************/

package com.sun.fortress.interpreter.evaluator.values;

import com.sun.fortress.exceptions.FortressException;
import static com.sun.fortress.exceptions.InterpreterBug.bug;
import com.sun.fortress.exceptions.ProgramError;
import static com.sun.fortress.exceptions.ProgramError.error;
import static com.sun.fortress.exceptions.ProgramError.errorMsg;
import com.sun.fortress.interpreter.evaluator.Environment;
import com.sun.fortress.interpreter.evaluator.EvalType;
import com.sun.fortress.interpreter.evaluator.EvaluatorBase;
import com.sun.fortress.interpreter.evaluator.InstantiationLock;
import com.sun.fortress.interpreter.evaluator.types.*;
import com.sun.fortress.nodes.AbstractNode;
import com.sun.fortress.nodes.AnyType;
import com.sun.fortress.nodes.BaseType;
import com.sun.fortress.nodes.BoolRef;
import com.sun.fortress.nodes.Decl;
import com.sun.fortress.nodes.FnDecl;
import com.sun.fortress.nodes.Id;
import com.sun.fortress.nodes.IdOrOpOrAnonymousName;
import com.sun.fortress.nodes.IntRef;
import com.sun.fortress.nodes.NamedType;
import com.sun.fortress.nodes.NodeDepthFirstVisitor_void;
import com.sun.fortress.nodes.Op;
import com.sun.fortress.nodes.Param;
import com.sun.fortress.nodes.StaticArg;
import com.sun.fortress.nodes.StaticParam;
import com.sun.fortress.nodes.Type;
import com.sun.fortress.nodes.TraitDecl;
import com.sun.fortress.nodes.TupleType;
import com.sun.fortress.nodes.TypeOrPattern;
import com.sun.fortress.nodes.VarType;
import com.sun.fortress.nodes.WhereClause;
import com.sun.fortress.nodes.WhereConstraint;
import com.sun.fortress.nodes.WhereExtends;
import com.sun.fortress.nodes_util.NodeUtil;
import com.sun.fortress.parser_util.IdentifierUtil;
import com.sun.fortress.useful.*;
import edu.rice.cs.plt.tuple.Option;

import java.io.IOException;
import java.util.*;

public class OverloadedFunction extends Fcn implements Factory1P<List<FType>, Fcn, HasAt> {

    private final static boolean debug = false;
    private final static boolean debugMatch = false;
    /**
     * Disables ALL consistency checking of overloaded functions.
     */
    private final static boolean noCheck = false;

    protected volatile List<Overload> overloads = new ArrayList<Overload>();
    protected List<Overload> pendingOverloads = new ArrayList<Overload>();
    private Map<Overload, Overload> allOverloadsEver = new Hashtable<Overload, Overload>();
    private volatile boolean needsInference;

    /**
     * This set's pairs are checked in the set that joins it with the unit's
     * imported declarations of its name, not here (checkedWithImports()).
     */
    private volatile boolean checkedWithImports;

    protected volatile boolean finishedFirst = true; // an empty overload is consistent
    protected volatile boolean finishedSecond = true;
    protected IdOrOpOrAnonymousName fnName;

    static final boolean DUMP_EXCLUSION = false;
    static int excl_skip = 100000;

    public static void exclDump(Object... os) {
        if (DUMP_EXCLUSION && excl_skip <= 0) {
            for (Object o : os) {
                System.out.print(o);
            }
        }
    }

    public static void exclDumpln(Object... os) {
        if (DUMP_EXCLUSION && excl_skip <= 0) {
            for (Object o : os) {
                System.out.print(o);
            }
            System.out.println();
        } else {
            excl_skip--;
        }

    }

    public static void exclDumpSkip() {
        if (DUMP_EXCLUSION && excl_skip > 0) {
            System.out.print("excl_skip = " + excl_skip + "; ");
        }
    }

    BATreeEC<List<FValue>, List<FType>, SingleFcn> cache =
            new BATreeEC<List<FValue>, List<FType>, SingleFcn>(Numerals.keys);

    @Override
    public boolean needsInference() {
        return needsInference;
    }

    public String getString() {
        if (pendingOverloads.size() > 0) {
            return Useful.listInDelimiters("{\n\t", overloads, " PENDING BELOW", "\n\t") + Useful.listInDelimiters(
                    "\n*\t",
                    pendingOverloads,
                    "}",
                    "\n*\t");
        }
        return Useful.listInDelimiters("{\n\t", overloads, "}", "\n\t");
    }

    public boolean getFinished() {
        return finishedFirst;
    }

    /**
     * Leaves the check of this overload set's pairs to the set that joins
     * it with the unit's imported declarations of its name, which checks
     * them with those declarations among the ones that cover a meet: the
     * declarations that a unit declares or imports form one overload set
     * (Specification/basic/components/source-code.tex, "Import
     * Statements").
     */
    public void checkedWithImports() {
        checkedWithImports = true;
    }

    public boolean getFinishedSecond() {
        return finishedSecond;
    }

    public IdOrOpOrAnonymousName getFnName() {
        return fnName;
    }

    public boolean seqv(FValue v) {
        return false;
    }

    public boolean hasSelfDotMethodInvocation() {
        return false;
    }

    public void finishInitializing() {
        finishInitializingFirstPart();
        finishInitializingSecondPart();
        return;
    }

    /**
     * The first part of finishing makes sure that all the
     * Closures in the overload have their types assigned.
     * It is not possible to Determine the goodness or badness
     * of an overloading until actual types are known.
     */
    public void finishInitializingFirstPart() {
        if (finishedFirst) return;

        Overload ol;
        for (int i = 0; i < pendingOverloads.size(); i++) {
            // Cannot be an iterator -- will get comodification exception
            // iteration to the growing end is perfectly ok.
            ol = pendingOverloads.get(i);
            SingleFcn sfcn = ol.getFn();

            String ps = ol.ps != null ? String.valueOf(ol.ps) + " " : "";

            if (sfcn instanceof FunctionClosure) {
                FunctionClosure cl = (FunctionClosure) sfcn;
                if (!cl.getFinished()) cl.finishInitializing();
                // A member whose size condition fails at its instance does not exist there.
                if (cl.unmetCondition != null) pendingOverloads.remove(i--);

                if (debug) {
                    System.err.println("Overload " + ps + cl);
                }

            } else if (sfcn instanceof Constructor) {
                Constructor cl = (Constructor) sfcn;
                if (!cl.getFinished()) cl.finishInitializing();

                if (debug) {
                    System.err.println("Overload " + ps + cl);
                }

            } else if (sfcn instanceof GenericConstructor) {
                if (debug) {
                    System.err.println("Overload " + ps + sfcn);
                }

            } else if (sfcn instanceof Dummy_fcn) {
                if (debug) System.err.println("Overload primitive " + ps + sfcn);

            } else if (sfcn instanceof FGenericFunction) {
                if (debug) System.err.println("Overload generic " + ps + sfcn);

            } else {
                bug(errorMsg("Expected a closure or primitive, instead got ", sfcn));
            }

            if (ol.ps != null) ol.ps.close();
        }
        finishedFirst = true;
    }

    /**
     * The second part of finishing ensures that the overloadings
     * are consistent, and assigns a type to the value.
     */
    @SuppressWarnings ("unchecked")
    public synchronized boolean finishInitializingSecondPart() {

        boolean change = false;

        if (finishedSecond) return change;

        while (true) {

            List<Overload> old_pendingOverloads = pendingOverloads;
            pendingOverloads = new ArrayList<Overload>();
            List<Overload> new_overloads = new ArrayList<Overload>();

            for (Overload overload : old_pendingOverloads) {
                // Duplicate detector
                if (allOverloadsEver.containsKey(overload)) {
                    SingleFcn thisFn = overload.getFn();
                    SingleFcn otherFn = allOverloadsEver.get(overload).getFn();
                    // Debugging output
                    if (debug) {
                        String ps = overload.ps != null ? String.valueOf(overload.ps) + " " : "";
                        System.err.println("Not putting " + ps + overload + "\n   equal to " + otherFn);
                    }
                    continue;
                } else {
                    change = true;
                    new_overloads.add(overload);
                    allOverloadsEver.put(overload, overload);
                }
            }

            if (new_overloads.size() == 0) {
                bless();
                return change;
            }

            new_overloads.addAll(overloads);

            // Put shorter parameter lists first (it's a funny sort order).
            // TODO I don't understand what's "unchecked" about the next line.
            java.util.Collections.<Overload>sort(new_overloads);
            ArrayList<FType> ftalist = new ArrayList<FType>(new_overloads.size());

            OverloadComparisonResult ocr = new OverloadComparisonResult();

            for (int i = 0; i < new_overloads.size(); i++) {
                Overload o1 = new_overloads.get(i);
                Fcn fn = o1.getFn();
                if (fn instanceof GenericFunctionOrConstructor) {
                    needsInference = true;
                } else {
                    FType ty = fn.type();
                    if (ty != null) ftalist.add(ty);
                }

                if (!noCheck && !checkedWithImports && !o1.guaranteedOK) {

                    if (new_overloads.size() > 1 && singleParameterBoundAny(o1)) {
                        error(o1, within, errorMsg("A functional which takes a single parameter of a parametric type bound by Any cannot be overloaded: ",
                                                   o1));
                    }

                    for (int j = i - 1; j >= 0; j--) {

                        Overload o2 = new_overloads.get(j);
                        if (o2.guaranteedOK) continue;
                        SingleFcn f1 = o1.getFn();
                        SingleFcn f2 = o2.getFn();

                        if (genericFMAndInstance(f1, f2) || genericFMAndInstance(f2, f1)) continue;

                        ocr.reset();
                        ocr.completeOverloadingCheck(o1, o2, new_overloads, within);

                    }
                }
            }
            FType ftoa = FTypeOverloadedArrow.make(ftalist);
            this.setFtypeUnconditionally(ftoa);
            //String ftoas = ftoa.toString();
            //System.err.println(ftoas);
            this.overloads = new_overloads;

            if (!finishedFirst) {
                // Come here if we generated MORE overloads as a side-effect.
                finishInitializingFirstPart();
            }

        }
    }

    // FUTURE REFACTORING -- the static methods below will
    // become methods of this class.  The intent is to allow
    // function-by-function queries from within a trait,
    // to permit correctness/overlap checking of overrides.
    public static class OverloadComparisonResult {
        private int p1better; // set to index where p1 is subtype
        private int p2better; // set to index where p2 is subtype
        private boolean meetOk;

        boolean distinct; // known to exclude
        private int unrelated; // neither subtype nor exclude nor identical
        private boolean unequal;
        private boolean sawSymbolic1;
        private boolean sawSymbolic2;
        private int selfIndex;
        private int min;
        private boolean allObjInstance1;
        private boolean allObjInstance2;
        private boolean result1Subtype2Failure;
        private boolean result2Subtype1Failure;

        private int l1;
        private int l2;
        ;

        private boolean rest1;
        private boolean rest2;

        /* The number of positions compared where two varargs declarations are read at their expansions to
           fewer positions than the one with more parameters has; -1 otherwise. */
        private int expansion;

        /* The last number of positions at which a declaration on the overlap is looked for, from min on:
           min, but for two varargs declarations read at one argument past the fewest, which stand for every
           larger number, one position more than the longest parameter list of the set has, past which every
           declaration of the set reads each further argument as it reads the last. */
        private int most;

        public OverloadComparisonResult() {
            reset();
        }

        public void reset() {
            p1better = -1; // set to index where p1 is subtype
            p2better = -1; // set to index where p2 is subtype

            distinct = false; // known to exclude
            unrelated = -1; // neither subtype nor exclude nor identical
            unequal = false;
            sawSymbolic1 = false;
            sawSymbolic2 = false;
            selfIndex = -1;
            min = Integer.MAX_VALUE;
            most = Integer.MAX_VALUE;
            allObjInstance1 = true;
            allObjInstance2 = true;
            result1Subtype2Failure = false;
            result2Subtype1Failure = false;

            l1 = -1;
            l2 = -2;
            rest1 = false;
            rest2 = false;
            meetOk = false;
            expansion = -1;

        }

        /**
         * Checks o1 beside o2, o1 having as many parameters as o2 or more.  Two
         * varargs declarations are compared at their expansions at each number
         * of arguments that both reach (Specification/basic/overloading.tex,
         * section "Applicability for Functionals with Varargs and Keyword
         * Parameters"): first at the fewest, where o1 takes no varargs
         * argument, then at one more, which stands for every larger number.
         */
        public void completeOverloadingCheck(Overload o1,
                                             Overload o2,
                                             Collection<Overload> new_overloads,
                                             Environment within) {
            if (hasRest(o1.getParams()) && hasRest(o2.getParams())) {
                expansion = o1.getParams().size() - 1;
                compare(o1, o2, new_overloads, within);
                reset();
            }
            compare(o1, o2, new_overloads, within);
            if (hasRest(o1.getParams()) != hasRest(o2.getParams())) {
                refuseExpansionsAcrossLengths(o1, o2, new_overloads, within);
            }
        }

        private void compare(Overload o1,
                             Overload o2,
                             Collection<Overload> new_overloads,
                             Environment within) {

            //OverloadComparisonResult ocr = this;

            List<FType> pl1 = o1.getParams();
            List<FType> pl2 = o2.getParams();

            {
                l1 = pl1.size();
                l2 = pl2.size();

                rest1 = (l1 > 0 && pl1.get(l1 - 1) instanceof FTypeRest);
                rest2 = (l2 > 0 && pl2.get(l2 - 1) instanceof FTypeRest);

                // by construction, l1 is bigger.
                // (see sort order above)
                // possibilities
                // rest1 l2 can be no smaller than l1-1; iterate to l2
                // rest2 test out to l1
                // both  test out to l1
                // neither = required


                if (expansion >= 0) {
                    // both, at the expansions to fewer positions than l1
                    min = expansion;
                } else if (rest2) {
                    // both, rest2
                    min = l1;
                } else if (rest1) {
                    // rest1
                    if (l2 < l1 - 1) return;
                    min = l2;
                } else {
                    // neither
                    if (l1 != l2) {
                        /* An own generic of one parameter has instances at tuple types, at which it is read
                           beside a declaration of more parameters (validOnDeclaredDomains). */
                        refuseOnDeclaredDomains(o1, o2, new_overloads, within);
                        return;
                    }
                    min = l1;
                }
                most = rest1 && rest2 && expansion < 0 ? Math.max(min, pastLongest(new_overloads)) : min;

                //    if (!do_continue) {


                //                  int p1better = -1; // set to index where p1 is subtype
                //                  int p2better = -1; // set to index where p2 is subtype

                //                  boolean distinct = false; // known to exclude
                //                  int unrelated = -1; // neither subtype nor exclude nor identical
                //                  boolean unequal = false;
                //                  boolean sawSymbolic1 = false;
                //                  boolean sawSymbolic2 = false;
                //                  int selfIndex = -1;

                /* This is a hack for dealing with cases like
                *
  trait Bar[\A,nat n\]
      get():ZZ32 = n
  end

  object Baz[\A,nat n\]() extends Bar[\A,n\]
  end

  f[\A\](x:Bar[\A,17\]) = 20
  g[\A\](x:Baz[\A,17\]) = 21
  h[\A\](x:Bar[\A,17\]) = 22
  h[\A\](x:Baz[\A,17\]) = 23



                */
                //                  boolean allObjInstance1 = true;
                //                  boolean allObjInstance2 = true;

                /* Two own generics: each parameter type of o2 is also read over o2's own instances, its
                   static parameters apart from o1's (apart, made on first need). */
                boolean ownPair = ownGeneric(o1.getFn()) && ownGeneric(o2.getFn());
                Apart apart = null;

                exclDumpln("Checking exclusion of ", pl1, " and ", pl2, ":");
                for (int k = 0; k < min; k++) {
                    FType p1 = pl1.get(k);
                    FType p2 = k < l2 ? pl2.get(k) : pl2.get(l2 - 1);
                    exclDump(k, ": ", p1, " and ", p2, ", ", p1.getExtends(), " and ", p2.getExtends(), ", ");

                    p1 = deRest(p1);
                    p2 = deRest(p2);

                    if (p1 == p2 && !p1.isSymbolic() && !p2.isSymbolic()) {
                        exclDumpln("equal.");
                        continue;
                    }

                    /* Instances of one generic type whose static arguments may be equal: no object type for
                       the shortcut below, which takes two object types to exclude. */
                    boolean coincide = ownPair && instancesMayCoincide(p1, p2);

                    allObjInstance1 &= p1 instanceof FTypeObject && !coincide;
                    allObjInstance2 &= p2 instanceof FTypeObject && !coincide;

                    unequal = true;

                    if (o1.getSelfParameterIndex() == k && o1.getSelfParameterIndex() == o2.getSelfParameterIndex()) {
                        exclDumpln("self params.");
                        // ONLY set this when the self indices coincide -- otherwise, they obey the same rules.
                        selfIndex = k;
                        /*
                        * Somebody Else's Problem -- if self parameters are different,
                        * any problems will be flagged at the object level.
                        */
                        if (!p1.equals(p2)) distinct = true; // This seems wrong/unnecessary
                    }

                    if ( o1.getFn().getFnName() instanceof Op &&
                         o2.getFn().getFnName() instanceof Op &&
                         ((Op)o1.getFn().getFnName()).getFixity() !=
                         ((Op)o2.getFn().getFnName()).getFixity() )
                        distinct = true;

                    boolean excludes = p1.excludesOther(p2);
                    /* Read each at a symbolic instantiation of its static parameters, shared where both
                       declare the same ones, two own generics' parameter types can exclude where instances
                       of each do not: the exclusion is withdrawn there. */
                    boolean withdrawnHere = false;
                    if (excludes && ownPair) {
                        if (apart == null) apart = Apart.of(o1, o2);
                        List<FType> d = apart.domain;
                        withdrawnHere = !excludesOverInstances(p1, deRest(k < l2 ? d.get(k) : d.get(l2 - 1)), apart);
                    }
                    if (withdrawnHere) {
                        exclDumpln("not distinct over the instances of each.");
                        excludes = false;
                    }
                    if (excludes) {
                        exclDumpln("distinct.");
                        distinct = true;
                    } else {

                        boolean local_unrelated = true;
                        // Check for subtype constraint.
                        boolean p1subp2 = p1.subtypeOf(p2);
                        boolean p2subp1 = p2.subtypeOf(p1);
                        if (p1subp2 && !p2subp1) {
                            p1better = k;
                            local_unrelated = false;
                            exclDumpln(" left better.");
                        } else if (p2subp1 && !p1subp2) {
                            p2better = k;
                            local_unrelated = false;
                            exclDumpln(" right better.");
                        } else if (selfIndex != k) {
                            if (p1.isSymbolic() || withdrawnHere) sawSymbolic1 = true;

                            if (p2.isSymbolic() || withdrawnHere) sawSymbolic2 = true;
                        }
                        if (local_unrelated && unrelated == -1) {
                            // Here we check for self parameters!
                            if (selfIndex != k) {
                                unrelated = k;
                                exclDumpln("Unrelated.");
                            }
                        }
                    }
                }

                /* Two lists that differ only at object types of one of them are taken to exclude.  Not so an
                   own generic beside a declaration without static parameters whose domain lies inside the
                   generic's declared domain: its object types are instances of the generic's parameter types,
                   and the pair is read on its declared domains, where a rule that refuses it is named.  The
                   Return Type Rule is not read for a more specific declaration that writes no return type,
                   whose body has no type here. */
                boolean differAtObjects = unequal && (allObjInstance1 || allObjInstance2);
                if (differAtObjects && !distinct && plainInsideGeneric(o1, o2)) {
                    refuseOnDeclaredDomains(o1, o2, new_overloads, within);
                }
                distinct |= differAtObjects;
            }
            //      }

            if (!distinct) {
                if (p1better >= 0 && p2better >= 0) {
                    meetOk = meetExistsIn(o1, o2, new_overloads, min, most);
                } else {
                    FType r1 = o1.getFn().getRange();
                    FType r2 = o2.getFn().getRange();
                    if (p1better >= 0) {
                        // subtype rule applies
                        result1Subtype2Failure = !r1.subtypeOf(r2);
                    } else if (p2better >= 0) {
                        // subtype rule applies
                        result2Subtype1Failure = !r2.subtypeOf(r1);
                    }
                }
            }


            if (!distinct && !overloadOk()) {
                DomainReading read = validOnDeclaredDomains(o1, o2, new_overloads);
                if (read == DomainReading.VALID
                    || read == DomainReading.NOT_READ && (unrelated != -1 || p1better >= 0 && p2better >= 0)
                       && !sawSymbolic1 && !sawSymbolic2 && overlapCovered(o1, o2, new_overloads, min, most)) {
                    refuseTopLevelInsideMethod(o1, o2, within);
                    return;
                }
                if (read != DomainReading.NOT_READ) {
                    exclDumpSkip();
                    error(o1, o2, within, ruleFailure(read, o1, o2));
                }
            } else if (!distinct && sameDeclaredDomains(o1, o2)) {
                exclDumpSkip();
                error(o1, o2, within, ruleFailure(DomainReading.NO_DUPLICATES, o1, o2));
            }

            describeOverloadingFailure(o1, o2, within, pl1, pl2);
            refuseTopLevelInsideMethod(o1, o2, within);

            return;
        }

        /**
         * Refuses a pair that no rule above refused where one is a top-level
         * function more specific than the other, a functional method
         * (topLevelInsideFunctionalMethod), so that a rule that refuses the
         * pair names itself first.
         */
        private void refuseTopLevelInsideMethod(Overload o1, Overload o2, Environment within) {
            if (topLevelInsideFunctionalMethod(o1, o2) || topLevelInsideFunctionalMethod(o2, o1)) {
                exclDumpSkip();
                error(o1, o2, within, ruleFailure(DomainReading.TOP_LEVEL_INSIDE_METHOD, o1, o2));
            }
        }

        /**
         * Refuses o1 beside o2 where their reading on declared domains
         * (validOnDeclaredDomains) names a rule that they break.
         */
        private void refuseOnDeclaredDomains(Overload o1, Overload o2, Collection<Overload> all, Environment within) {
            refuseRead(validOnDeclaredDomains(o1, o2, all), o1, o2, within);
        }

        /**
         * The words that follow a refusal at two varargs declarations'
         * expansions to fewer positions, counting the arguments of a call: a
         * method's functional form reads its parameter types without self,
         * which the call passes.
         */
        private String atExpansion(Overload o1) {
            if (expansion < 0) return "";
            int arguments = o1 instanceof Overload.MethodOverload ? expansion - 1 : expansion;
            if (o1.getFn() instanceof MethodClosure && ((MethodClosure) o1.getFn()).selfParameterIndex >= 0) arguments++;
            return " at their expansions to " + arguments + (arguments == 1 ? " argument" : " arguments");
        }

        public boolean overloadOk() {

            // exclusion is good.
            if (distinct) return true;

            // non-ground types need exclusion
            if (sawSymbolic1 || sawSymbolic2 || unrelated != -1) {
                return false;
            }

            // meet rule
            if (p1better >= 0 && p2better >= 0 && !meetOk) return false;

            // neither is better, not a functional method
            if (p1better < 0 && p2better < 0 && selfIndex < 0) return false;

            if (result1Subtype2Failure || result2Subtype1Failure) return false;

            return true;
        }

        private void describeOverloadingFailure(Overload o1,
                                                Overload o2,
                                                Environment within,
                                                List<FType> pl1,
                                                List<FType> pl2) {
            if (distinct) return;
            //OverloadComparisonResult ocr = this;
            if (sawSymbolic1 || sawSymbolic2) {
                exclDumpSkip();
                String explanation;
                if (sawSymbolic1 && sawSymbolic2) explanation = errorMsg("\n", o1, " and\n", o2, " have parameters\n");
                else if (sawSymbolic1) explanation = errorMsg("\n", o1, " has a parameter\n");
                else explanation = errorMsg("\n", o2, " has a parameter\n");
                explanation =
                        explanation + "with generic type, at least one pair of parameters must have excluding types";
                error(o1, o2, within, explanation + atExpansion(o1));
            }

            if (unrelated != -1) {
                exclDumpSkip();
                String s1 = positionName(unrelated, o1);
                String s2 = positionName(unrelated, o2);

                String explanation = errorMsg(Ordinal.ordinal(unrelated + 1),
                                              " parameters ",
                                              s1,
                                              ":",
                                              pl1,
                                              " and ",
                                              s2,
                                              ":",
                                              pl2,
                                              " are unrelated (neither subtype, excludes, nor equal) and no excluding pair is present");
                error(o1, o2, within, explanation + atExpansion(o1));
            }

            if (p1better >= 0 && p2better >= 0 && !meetOk) {
                exclDumpSkip();
                error(o1, o2, within, errorMsg("Overloading of\n\t(first) ",
                                               o1,
                                               " and\n\t(second) ",
                                               o2,
                                               " fails because\n\t",
                                               formatParameterComparison(p1better, o1, o2, "more"),
                                               " but\n\t",
                                               formatParameterComparison(p2better, o1, o2, "less"),
                                               atExpansion(o1)));
            }
            if (p1better < 0 && p2better < 0 && selfIndex < 0) {
                exclDumpSkip();
                String explanation = null;
                if (l1 == l2 && rest1 == rest2 || expansion >= 0) {
                    if (unequal) explanation = errorMsg("Overloading of ",
                                                        o1,
                                                        " and ",
                                                        o2,
                                                        " fails because their parameter lists have potentially overlapping (non-excluding) types");
                    else explanation = errorMsg("Overloading of ",
                                                o1,
                                                " and ",
                                                o2,
                                                " fails because their parameter lists have the same types");
                } else explanation = errorMsg("Overloading of ",
                                              o1,
                                              " and ",
                                              o2,
                                              " fails because of ambiguity in overlapping rest (...) parameters");
                error(o1, o2, within, explanation + atExpansion(o1));
            }

            if (result1Subtype2Failure) {
                String explanation = errorMsg("Overloading of ",
                                              o1,
                                              " and ",
                                              o2,
                                              " fails because the first parameter list is a subtype of the second, but the first result is not a subtype of the second");
                // System.err.println("FAIL " + explanation);
                error(o1, o2, within, explanation + atExpansion(o1));
            }
            if (result2Subtype1Failure) {
                String explanation = errorMsg("Overloading of ",
                                              o1,
                                              " and ",
                                              o2,
                                              " fails because the second parameter list is a subtype of the first, but the second result is not a subtype of the first");
                // System.err.println("FAIL " + explanation);
                error(o1, o2, within, explanation + atExpansion(o1));
            }

        }
    }

    /**
     * A function, not a method, whose one parameter, neither varargs nor
     * keyword, is declared with a type parameter of its own whose bound is
     * written Any, as T extends Any; a type parameter without an extends
     * clause does not count.
     */
    static private boolean singleParameterBoundAny(Overload o) {
        if (o instanceof Overload.MethodOverload || o.getSelfParameterIndex() >= 0) return false;
        SingleFcn f = o.getFn();
        if (!(f instanceof GenericFunctionOrMethod)) return false;
        GenericFunctionOrMethod g = (GenericFunctionOrMethod) f;
        List<Param> ps = g.getParams();
        if (ps.size() != 1) return false;
        Param p = ps.get(0);
        if (NodeUtil.isVarargsParam(p) || p.getDefaultExpr().isSome() || p.getIdType().isNone()) return false;
        Type ty = NodeUtil.optTypeOrPatternToType(p.getIdType()).unwrap();
        if (!(ty instanceof VarType)) return false;
        String v = NodeUtil.nameString(((VarType) ty).getName());
        for (StaticParam sp : g.getStaticParams()) {
            if (!NodeUtil.isTypeParam(sp) || !NodeUtil.getName(sp).equals(v)) continue;
            for (BaseType b : sp.getExtendsClause()) {
                if (b instanceof AnyType) return true;
            }
        }
        return false;
    }

    private boolean genericFMAndInstance(SingleFcn f1, SingleFcn f2) {
        if (f1 instanceof GenericFunctionalMethod && f2 instanceof FunctionalMethod) {
            GenericFunctionalMethod gfm = (GenericFunctionalMethod) f1;
            FunctionalMethod fm = (FunctionalMethod) f2;
            FTraitOrObjectOrGeneric tgfm = gfm.getSelfParameterType();
            FTraitOrObjectOrGeneric tfm = fm.getSelfParameterType();
            return tgfm.getDecl() == tfm.getDecl();
        }
        return false;
    }

    static private String formatParameterComparison(int i, Overload o1, Overload o2, String how) {
        String s1 = positionName(i, o1);
        String s2 = positionName(i, o2);
        return "(first) " + s1 + " is " + how + " specific than (second) " + s2;
    }

    /**
     * The name of the parameter of o at position i of its parameter types: of
     * a dotted method read with its receiver (Overload.MethodOverload),
     * position 0 is the receiver, self.
     */
    static private String positionName(int i, Overload o) {
        if (!(o instanceof Overload.MethodOverload)) return parameterName(i, o);
        return i == 0 ? "self" : parameterName(i - 1, o);
    }

    /**
     * @param i
     * @param f1
     */
    static private String parameterName(int i, Overload o) {
        SingleFcn f1 = o.getFn();
        String s1;
        if (f1 instanceof NonPrimitive) {
            NonPrimitive np = (NonPrimitive) f1;
            s1 = np.getParameters().get(i).getName();
        } else {
            s1 = "parameter " + (i + 1);
        }
        return s1;
    }

    /**
     * Computes a conservative meet of o1 and o2, read at each number of
     * positions from the first given to the last, and checks for its
     * existence there: some declaration of overloads2, a varargs one read at
     * its expansion (expandedTo), has the meet's parameter types.
     *
     * @param o1
     * @param o2
     * @param overloads2
     * @return
     */
    static private boolean meetExistsIn(Overload o1, Overload o2, Collection<Overload> overloads2, int from, int to) {
        for (int n = from; n <= to; n++) {
            Set<List<FType>> meet_set = FTypeTuple.meet(expandedTo(o1.getParams(), n), expandedTo(o2.getParams(), n));

            if (meet_set.size() != 1) return false;

            List<FType> meet = meet_set.iterator().next();

            boolean exists = false;
            for (Overload o : overloads2) {
                if (meet.equals(expandedTo(o.getParams(), n))) {
                    exists = true;
                    break;
                }
            }
            if (!exists) return false;
        }
        return true;
    }

    /**
     * The parameter types d of a declaration, as they are read at n
     * positions: d itself where it has n types; where its last is a varargs
     * parameter's, its expansion to n (Specification/basic/overloading.tex,
     * section "Applicability for Functionals with Varargs and Keyword
     * Parameters"); null where the declaration takes no n arguments.
     */
    static List<FType> expandedTo(List<FType> d, int n) {
        if (!hasRest(d)) return d.size() == n ? d : null;
        return n < d.size() - 1 ? null : expansion(d, n);
    }

    /** The parameter types d, whose last is a varargs parameter's, that one repeated or left out to n types. */
    static private List<FType> expansion(List<FType> d, int n) {
        List<FType> expansion = new ArrayList<FType>(n);
        for (int j = 0; j < n; j++) expansion.add(Useful.clampedGet(d, j).deRest());
        return expansion;
    }

    /** One more than the most parameters that a declaration of all has, a varargs one counted as one. */
    static private int pastLongest(Collection<Overload> all) {
        int longest = 0;
        for (Overload o : all) longest = Math.max(longest, o.getParams().size());
        return longest + 1;
    }

    static private FType deRest(FType p1) {
        if (p1 instanceof FTypeRest) p1 = ((FTypeRest) p1).getType();
        return p1;
    }

    /**
     * A pair of one own generic and one declaration without static
     * parameters that the parameter-by-parameter check refuses, or passes
     * only because the two lists differ at object types (plainInsideGeneric),
     * read on the two declared domains: valid when one lies strictly inside
     * the other and the inner one's return type is below the outer one's for
     * every instance of the generic, its type parameters standing for
     * themselves, or, the plain one inside, at every instance of the generic
     * that applies to an argument of the plain one
     * (returnRuleAtObjectArguments);
     * or when neither lies inside the other and declarations below both
     * cover their overlap (genericOverlapCovered) or the two declared
     * domains exclude each other read whole (domainsExcludeTogether).  A pair of two own
     * generics that the check refuses is read on the two declared domains,
     * each over its own instances (genericPairValid), whether or not some
     * pair of its parameter types excluded in the check's reading of each
     * at a symbolic instantiation of its static parameters.  A pair of an
     * own generic and a functional method of a generic trait, without static
     * parameters of its own, is read as two own generics are, the trait's
     * static parameters standing for the method's own (traitMethodPairValid).
     * A pair of two generic traits' functional methods, neither with static
     * parameters of its own, is read as two own generics are, each trait's
     * static parameters standing for the method's own.  A functional method
     * of a generic trait, without static parameters of its own, beside a
     * declaration without static parameters is read as an own generic is,
     * the trait's static parameters standing for the method's own.
     * A pair of two dotted methods, each read with its receiver
     * (Overload.MethodOverload), or of two generic methods' symbolic
     * instances that an object holds, functional ones among them, is read
     * by the rules for dotted methods (methodPairValid).  An own generic of
     * one parameter beside a declaration without static parameters of more
     * parameters is read at the generic's instance at the tuple of the
     * other's parameter types, where one holds them, its parameter's type
     * being a type parameter that a tuple type may instantiate; where none
     * does, the two domains do not meet.  Two top-level functions without
     * static parameters of different numbers of parameters, neither a varargs
     * one, are read across their lengths (acrossLengths).
     * The reading names the rule that refuses the pair, or says that the
     * pair is not read on its declared domains.
     */
    static private DomainReading validOnDeclaredDomains(Overload o1, Overload o2, Collection<Overload> all) {
        SingleFcn f1 = o1.getFn();
        SingleFcn f2 = o2.getFn();
        if (ownGeneric(f1) && ownGeneric(f2)) return genericPairValid(o1, o2, all);
        if (o1 instanceof Overload.MethodOverload && o2 instanceof Overload.MethodOverload
            || DottedMethodApplication.isSymbolicInstance(f1) && DottedMethodApplication.isSymbolicInstance(f2)) {
            return methodPairValid(o1, o2, all);
        }
        if (topLevelFunction(o1) && topLevelFunction(o2) && !(f1 instanceof GenericFunctionOrMethod)
            && !(f2 instanceof GenericFunctionOrMethod) && o1.getParams().size() != o2.getParams().size()) {
            List<FType> d1 = f1.getNormalizedDomain();
            List<FType> d2 = f2.getNormalizedDomain();
            return hasRest(d1) || hasRest(d2) ? DomainReading.NOT_READ : acrossLengths(o1, d1, o2, d2, all, false);
        }
        if (ownGeneric(f1) && traitMethod(f2)) return traitMethodPairValid(o1, o2, all, false);
        if (ownGeneric(f2) && traitMethod(f1)) return traitMethodPairValid(o2, o1, all, true);
        if (traitMethod(f1) && traitMethod(f2)) return genericPairValid(o1, o2, all);
        Overload gen;
        Overload plain;
        if ((ownGeneric(f1) || traitMethod(f1)) && !(f2 instanceof GenericFunctionOrMethod)) {
            gen = o1;
            plain = o2;
        } else if ((ownGeneric(f2) || traitMethod(f2)) && !(f1 instanceof GenericFunctionOrMethod)) {
            gen = o2;
            plain = o1;
        } else {
            return DomainReading.NOT_READ;
        }
        if (hasRest(gen.getParams()) || hasRest(plain.getParams())) return DomainReading.NOT_READ;
        List<FType> dPlain = plain.getParams();
        boolean atTuple = gen.getParams().size() != dPlain.size();
        if (atTuple) {
            if (gen.getParams().size() != 1 || dPlain.size() < 2 || !ownGeneric(gen.getFn())
                || !(deRest(gen.getParams().get(0)) instanceof SymbolicType)) return DomainReading.NOT_READ;
            dPlain = Collections.<FType>singletonList(FTypeTuple.make(dPlain));
        }
        try {
            SingleFcn g = gen.getFn();
            SingleFcn p = plain.getFn();
            SingleFcn holding = instanceHolding(g, dPlain, true);
            boolean plainInside = holding != null;
            if (atTuple && !plainInside) return DomainReading.VALID;
            boolean genInside = !atTuple && declaredBelow(g, null, p, p, true);
            if (plainInside && genInside) return DomainReading.NO_DUPLICATES;
            if (plainInside) return p.getRange().subtypeOf(g.getRange())
                                    || returnRuleAtObjectArguments(p, dPlain, g, gen.getParams(), holding) ?
                                    DomainReading.VALID : DomainReading.returnTypeRule(plain == o1);
            if (genInside) return g.getRange().subtypeOf(p.getRange()) ? DomainReading.VALID :
                                  DomainReading.returnTypeRule(gen == o1);
            return genericOverlapCovered(gen, plain, all) || domainsExcludeTogether(gen, plain) ? DomainReading.VALID :
                   DomainReading.MEET;
        }
        catch (FortressException ex) {
            return DomainReading.NOT_READ;
        }
    }

    /**
     * One of o1 and o2 is an own generic and the other a declaration without
     * static parameters, of as many parameters and neither with a varargs
     * parameter, and some instance of the generic holds the other's declared
     * domain.
     */
    static private boolean plainInsideGeneric(Overload o1, Overload o2) {
        SingleFcn f1 = o1.getFn();
        SingleFcn f2 = o2.getFn();
        Overload gen;
        Overload plain;
        if (ownGeneric(f1) && !(f2 instanceof GenericFunctionOrMethod)) {
            gen = o1;
            plain = o2;
        } else if (ownGeneric(f2) && !(f1 instanceof GenericFunctionOrMethod)) {
            gen = o2;
            plain = o1;
        } else {
            return false;
        }
        if (hasRest(gen.getParams()) || hasRest(plain.getParams())) return false;
        if (gen.getParams().size() != plain.getParams().size()) return false;
        try {
            return instanceHolding(gen.getFn(), plain.getParams(), true) != null;
        }
        catch (FortressException ex) {
            return false;
        }
    }

    /** Whether the declaration of f writes a return type; a declaration that is not read is taken to. */
    static boolean writesReturnType(SingleFcn f) {
        return !(f instanceof FunctionClosure) || NodeUtil.getReturnType(((FunctionClosure) f).getDef()).isSome();
    }

    /**
     * The Return Type Rule for the declaration inner without static
     * parameters, whose declared domain dIn lies inside that of the own
     * generic outer, at every instance of outer that applies to an argument
     * of inner; holding is the instance of outer that holds dIn.  Each static
     * parameter of outer that its return type mentions is fixed by a static
     * argument of one of its parameter types dOut, since no type extends two
     * instances of one generic type, and is then what it is in holding; or
     * outer returns that type parameter itself and inner has, at a parameter
     * whose type in outer is that type parameter, an object type below which
     * its return type lies: an argument there has the object type itself, so
     * every instance of outer that applies returns a type at or above it.
     * A tuple result is read element by element, as tuple types are
     * covariant (belowAtObjectArguments).
     * Below a trait type an argument of a lower type selects a lower instance
     * of outer, as a Circle selects ident[\T extends Shape\](x: T): T at
     * Circle beside ident(x: Round): Round; a comprises clause is not read.
     */
    static private boolean returnRuleAtObjectArguments(SingleFcn inner, List<FType> dIn,
                                                       SingleFcn outer, List<FType> dOut, SingleFcn holding) {
        List<FType> outArgs = symbolicStatics(outer);
        if (outArgs == null || dIn.size() != dOut.size()) return false;
        FType rOut = outer.getRange();
        FType rIn = inner.getRange();
        for (FType p : outArgs) {
            if (!mentions(rOut, p)) continue;
            boolean fixed = false;
            for (FType t : dOut) fixed |= fixedByArgument(deRest(t), p);
            if (fixed) continue;
            if (!belowAtObjectArguments(rIn, rOut, p, dIn, dOut)) return false;
        }
        return rIn.subtypeOf(holding.getRange());
    }

    /**
     * Where the return type rOut of outer mentions its static parameter p,
     * which no argument fixes: rOut is p itself and inner has, at a parameter
     * whose type dOut in outer is p, an object type dIn, or a tuple type of
     * object types (objectsOnly), below which inner's return type rIn lies;
     * or rOut and rIn are tuple types of as many
     * elements, none of them varargs, each element of rIn so below the element
     * of rOut that mentions p.  An element that does not mention p is left
     * to the comparison with the instance that holds dIn.
     */
    static private boolean belowAtObjectArguments(FType rIn, FType rOut, FType p,
                                                  List<FType> dIn, List<FType> dOut) {
        if (!mentions(rOut, p)) return true;
        if (rOut == p) {
            for (int k = 0; k < dIn.size(); k++) {
                FType t = deRest(dIn.get(k));
                if (deRest(dOut.get(k)) == p && objectsOnly(t) && rIn.subtypeOf(t)) return true;
            }
            return false;
        }
        if (!(rOut instanceof FTypeTuple) || !(rIn instanceof FTypeTuple)) return false;
        List<FType> outs = ((FTypeTuple) rOut).getTypes();
        List<FType> ins = ((FTypeTuple) rIn).getTypes();
        if (outs.size() != ins.size()) return false;
        for (int j = 0; j < outs.size(); j++) {
            if (outs.get(j) instanceof FTypeRest || ins.get(j) instanceof FTypeRest) return false;
            if (!belowAtObjectArguments(ins.get(j), outs.get(j), p, dIn, dOut)) return false;
        }
        return true;
    }

    /**
     * An object type, or a tuple type, without varargs, of such types: a
     * value of it has that type itself, as no type extends an object type.
     */
    static private boolean objectsOnly(FType t) {
        if (t instanceof FTypeObject) return true;
        if (!(t instanceof FTypeTuple)) return false;
        for (FType e : ((FTypeTuple) t).getTypes()) {
            if (e instanceof FTypeRest || !objectsOnly(e)) return false;
        }
        return true;
    }

    /**
     * A functional method of a generic trait or object, declared without
     * static parameters of its own: generic in the static parameters of its
     * trait alone, which its self argument instantiates.
     */
    static private boolean traitMethod(SingleFcn f) {
        return f instanceof GenericFunctionalMethod
               && NodeUtil.getStaticParams(((GenericFunctionalMethod) f).getFnDecl()).isEmpty();
    }

    /**
     * The own generic gen beside the functional method meth of a generic
     * trait, read as genericPairValid reads two own generics, gen first, the
     * trait's static parameters standing for the method's own, renamed apart
     * from gen's (Apart).  swapped: meth is the first of the pair as the
     * check met it, so a Return Type Rule reading is turned to that order.
     * A top-level gen whose declared domain lies strictly inside meth's,
     * which the three rules do not refuse, is refused: no top-level
     * function may be more specific than a functional method
     * (Specification/basic/components/source-code.tex, section "Import
     * Statements"), also within one component.
     */
    static private DomainReading traitMethodPairValid(Overload gen, Overload meth, Collection<Overload> all,
                                                      boolean swapped) {
        DomainReading read = genericPairValid(gen, meth, all);
        if ((read == DomainReading.VALID || read == DomainReading.NOT_READ)
            && gen.getFn() instanceof FGenericFunction && topLevelInsideMethod(gen, meth)) {
            return DomainReading.TOP_LEVEL_INSIDE_METHOD;
        }
        if (!swapped) return read;
        if (read == DomainReading.FIRST_RETURN_TYPE) return DomainReading.SECOND_RETURN_TYPE;
        if (read == DomainReading.SECOND_RETURN_TYPE) return DomainReading.FIRST_RETURN_TYPE;
        return read;
    }

    /**
     * fn is a top-level function, with or without static parameters, and
     * meth a functional method whose declared domain holds fn's: an
     * instance of meth holds fn's declared domain where meth is generic, in
     * its trait's static parameters or its own, and otherwise fn's declared
     * domain, each static parameter of fn standing for itself, is a subtype
     * of meth's.  No top-level function may be more specific than a
     * functional method (Specification/basic/components/source-code.tex,
     * section "Import Statements"), also within one component.  The pair is
     * read whatever its parameter-by-parameter reading, which takes an
     * object type to exclude a type that it extends, once no other rule has
     * refused it.
     */
    static private boolean topLevelInsideFunctionalMethod(Overload fn, Overload meth) {
        if (!topLevelFunction(fn) || meth instanceof Overload.MethodOverload || meth.getSelfParameterIndex() < 0) {
            return false;
        }
        List<FType> df = fn.getParams();
        List<FType> dm = meth.getParams();
        if (hasRest(df) || hasRest(dm) || df.size() != dm.size()) return false;
        SingleFcn m = meth.getFn();
        try {
            return m instanceof GenericFunctionOrMethod ? instanceHolding(m, df, true) != null :
                   FTypeTuple.make(df).subtypeOf(FTypeTuple.make(dm));
        }
        catch (FortressException ex) {
            return false;
        }
    }

    /** o is a top-level function's declaration, with or without static parameters, and no method. */
    static private boolean topLevelFunction(Overload o) {
        if (o instanceof Overload.MethodOverload || o.getSelfParameterIndex() >= 0) return false;
        SingleFcn f = o.getFn();
        if (f instanceof HasSelfParameter || f instanceof MethodClosure) return false;
        return f instanceof FGenericFunction || f instanceof FunctionClosure;
    }

    /**
     * The declared domain of the top-level own generic gen lies strictly
     * inside that of the functional method meth of a generic trait: an
     * instance of meth holds gen's declared domain, and no instance of gen
     * holds meth's.
     */
    static private boolean topLevelInsideMethod(Overload gen, Overload meth) {
        List<FType> dg = gen.getParams();
        List<FType> dm = meth.getParams();
        if (hasRest(dg) || hasRest(dm) || dg.size() != dm.size()) return false;
        try {
            return instanceHolding(meth.getFn(), dg, true) != null && instanceHolding(gen.getFn(), dm, true) == null;
        }
        catch (FortressException ex) {
            return false;
        }
    }

    /**
     * The static parameter X, among args, the symbolic static arguments of
     * the functional method m of a generic trait at which d is its declared
     * domain, by which the trait is self-typed: the trait has no comprises
     * clause, or one that lists only ..., and X is bounded by the trait at
     * X, as T in AdditiveGroup[\T extends AdditiveGroup[\T\]\].  In the
     * trait's bodies a value of the self parameter has both the trait's type
     * and X.  Null where there is none; a parameter bounded by another
     * self-typed trait that the trait extends at it is not read.
     */
    static private FType selfTypeParameter(GenericFunctionalMethod m, List<FType> args, List<FType> d) {
        int k = m.getSelfParameterIndex();
        if (k < 0 || k >= d.size()) return null;
        if (!(m.getSelfParameterTypeAsGeneric().getDef() instanceof TraitDecl)) return null;
        TraitDecl td = (TraitDecl) m.getSelfParameterTypeAsGeneric().getDef();
        Option<List<NamedType>> comprises = td.getComprisesClause();
        if (comprises.isSome() && !(comprises.unwrap().isEmpty() && td.isComprisesEllipses())) return null;
        FType self = deRest(d.get(k));
        if (!(self instanceof GenericTypeInstance)) return null;
        List<FType> selfArgs = ((GenericTypeInstance) self).getTypeParams();
        if (selfArgs.size() != args.size()) return null;
        for (int j = 0; j < args.size(); j++) {
            FType x = args.get(j);
            if (!(x instanceof SymbolicType) || selfArgs.get(j) != x) continue;
            for (FType b : x.getExtends()) {
                if (b instanceof GenericTypeInstance && sameGeneric(b, self)
                    && ((GenericTypeInstance) b).getTypeParams().size() == args.size()
                    && ((GenericTypeInstance) b).getTypeParams().get(j) == x) return x;
            }
        }
        return null;
    }

    /**
     * A pair's reading on its declared domains (validOnDeclaredDomains): valid;
     * refused by one of the three rules of Specification/advanced/overloading.tex,
     * section "Declarations with Static Parameters" (the No Duplicates Rule,
     * the Return Type Rule with the first or the second of the pair the more
     * specific, the Meet Rule); or not read there, which leaves the
     * parameter-by-parameter check's refusal and its message.
     */
    enum DomainReading {
        VALID, NO_DUPLICATES, FIRST_RETURN_TYPE, SECOND_RETURN_TYPE, MEET, TOP_LEVEL_INSIDE_METHOD, NOT_READ;

        static DomainReading returnTypeRule(boolean firstInside) {
            return firstInside ? FIRST_RETURN_TYPE : SECOND_RETURN_TYPE;
        }
    }

    /** The message that refuses o1 beside o2 by the rule that read names. */
    static private String ruleFailure(DomainReading read, Overload o1, Overload o2) {
        switch (read) {
            case NO_DUPLICATES:
                return errorMsg("Overloading of ", o1, " and ", o2,
                                " fails because their parameter lists have the same types");
            case FIRST_RETURN_TYPE:
            case SECOND_RETURN_TYPE: {
                boolean first = read == DomainReading.FIRST_RETURN_TYPE;
                return errorMsg("Overloading of ", o1, " and ", o2,
                                " fails the Return Type Rule: the ", first ? "first" : "second",
                                " is more specific, and its return type is not found to be a subtype of the",
                                " return type of every instance of the ", first ? "second" : "first",
                                " that applies to its arguments");
            }
            case MEET:
                return errorMsg("Overloading of ", o1, " and ", o2,
                                " fails the Meet Rule: neither is found to be more specific than the other",
                                " or to exclude it, and no declaration is found that is more specific than both",
                                " and applies to every call to which both apply");
            case TOP_LEVEL_INSIDE_METHOD:
                return errorMsg("Overloading of ", o1, " and ", o2,
                                " fails: the top-level function is more specific than the functional method");
            default:
                return bug("No rule refuses a pair read " + read);
        }
    }

    /**
     * A pair that the parameter-by-parameter check passes without an
     * excluding parameter, of which one at least is an own generic and the
     * other an own generic or a declaration without static parameters, whose
     * declared domains, each generic's over its own instances, each lie
     * inside the other: the No Duplicates Rule refuses it.  The check reads
     * a type parameter as strictly below its bound, so it orders a generic
     * whose parameter types are its type parameters before one whose
     * parameter types are their bounds, though each is applicable to every
     * call to which the other is.
     */
    static private boolean sameDeclaredDomains(Overload o1, Overload o2) {
        SingleFcn f1 = o1.getFn();
        SingleFcn f2 = o2.getFn();
        boolean g1 = ownGeneric(f1);
        boolean g2 = ownGeneric(f2);
        if (!(g1 && g2 || g1 && !(f2 instanceof GenericFunctionOrMethod)
              || g2 && !(f1 instanceof GenericFunctionOrMethod))) return false;
        List<FType> d1 = o1.getParams();
        List<FType> d2 = o2.getParams();
        if (hasRest(d1) || hasRest(d2) || d1.size() != d2.size()) return false;
        try {
            return declaredInside(d1, f2, d2) && declaredInside(d2, f1, d1);
        }
        catch (FortressException ex) {
            return false;
        }
    }

    /**
     * The types ts lie inside the declared domain d of f: some instance of f
     * holds them where f is an own generic, and otherwise they are a subtype
     * of d.
     */
    static private boolean declaredInside(List<FType> ts, SingleFcn f, List<FType> d) {
        if (ownGeneric(f)) return instanceHolding(f, ts, true) != null;
        return FTypeTuple.make(ts).subtypeOf(FTypeTuple.make(d));
    }

    /**
     * Two own generics read on their declared domains, each over its own
     * instances: refused where each lies inside the other (the No
     * Duplicates Rule); valid where one lies inside the other and its return
     * type is below the other's at the instance that holds it, where that
     * instance stands for every instance of the other applicable to an
     * argument of the inner one (returnRuleAtEveryInstance; the Return Type
     * Rule); otherwise valid where a third declaration below both holds
     * their overlap (genericMeetCovered) or the two domains exclude each
     * other read whole (domainsExcludeTogether), the Meet Rule.  A pair that is not
     * valid is read as refused by the rule that it breaks.
     */
    static private DomainReading genericPairValid(Overload o1, Overload o2, Collection<Overload> all) {
        List<FType> d1 = o1.getParams();
        List<FType> d2 = o2.getParams();
        if (hasRest(d1) || hasRest(d2) || d1.size() != d2.size()) return DomainReading.NOT_READ;
        SingleFcn f = o1.getFn();
        SingleFcn g = o2.getFn();
        try {
            SingleFcn gHolding = instanceHolding(g, d1, true);
            SingleFcn fHolding = instanceHolding(f, d2, true);
            if (gHolding != null && fHolding != null) return DomainReading.NO_DUPLICATES;
            if (gHolding != null) {
                return f.getRange().subtypeOf(gHolding.getRange()) && returnRuleAtEveryInstance(f, d1, g, d2) ?
                       DomainReading.VALID : DomainReading.FIRST_RETURN_TYPE;
            }
            if (fHolding != null) {
                return g.getRange().subtypeOf(fHolding.getRange()) && returnRuleAtEveryInstance(g, d2, f, d1) ?
                       DomainReading.VALID : DomainReading.SECOND_RETURN_TYPE;
            }
            return genericMeetCovered(o1, o2, all) || domainsExcludeTogether(o1, o2) ? DomainReading.VALID :
                   DomainReading.MEET;
        }
        catch (FortressException ex) {
            return DomainReading.NOT_READ;
        }
    }

    /**
     * Two dotted methods, each read with its receiver, the type that declares
     * it, as the rules for dotted methods read a dotted method's declared
     * domain (Specification/advanced/overloading.tex): either two generic
     * methods' symbolic instances that an object holds, functional ones among
     * them, each read over the instances of its
     * generic method, as a call reads them (preferredDeclaration), or two
     * dotted methods without static parameters.  One declared domain lies
     * inside the other where its receiver is below the other's and some
     * instance of the other holds its parameter types, or, without static
     * parameters, they are below the other's.  Refused where each
     * lies inside the other (the No Duplicates Rule); where one lies inside
     * the other, valid where its return type is below the other's at the
     * instance that holds it, and, for two generic methods, that instance
     * stands for every instance of the other applicable to an argument of
     * the inner one (returnRuleAtEveryInstance; the Return Type Rule); where
     * neither lies inside the other, valid where a third declaration below
     * both holds their overlap (genericMeetCovered, methodOverlapCovered),
     * and otherwise refused (the Meet Rule).  Two dotted methods without
     * static parameters of different numbers of parameters are read across
     * their lengths (acrossLengths), but where one has no parameters.  A
     * generic method of one parameter that has a type parameter's type is
     * read beside a method of another number of parameters at the one tuple
     * that a call passes (atOneTuple).  Any other generic
     * method beside one without static parameters, any other two generic
     * methods' instances of different numbers of parameters, and a pair with
     * a varargs parameter (refuseExpansionsAcrossLengths), are not read here.
     */
    static private DomainReading methodPairValid(Overload o1, Overload o2, Collection<Overload> all) {
        SingleFcn f = o1.getFn();
        SingleFcn g = o2.getFn();
        List<FType> d1 = f.getNormalizedDomain();
        List<FType> d2 = g.getNormalizedDomain();
        if (hasRest(d1) || hasRest(d2)) return DomainReading.NOT_READ;
        boolean generic = DottedMethodApplication.isSymbolicInstance(f);
        if (d1.size() != d2.size() && takesOneTuple(f, d1)) return atOneTuple(f, d1, g, d2, false);
        if (d1.size() != d2.size() && takesOneTuple(g, d2)) return atOneTuple(g, d2, f, d1, true);
        if (generic != DottedMethodApplication.isSymbolicInstance(g)) return DomainReading.NOT_READ;
        if (!generic && !(plainDottedMethod(f) && plainDottedMethod(g))) return DomainReading.NOT_READ;
        if (d1.size() != d2.size()) {
            /* The desugarer makes a field's getter val() and setter val(x: T) methods, which walk cannot tell
               from two others: a method of no parameters is not read beside one of one parameter. */
            return generic || d1.isEmpty() || d2.isEmpty() ? DomainReading.NOT_READ
                   : acrossLengths(o1, d1, o2, d2, all, true);
        }
        try {
            FType r1 = Overload.MethodOverload.receiver((MethodClosure) f);
            FType r2 = Overload.MethodOverload.receiver((MethodClosure) g);
            SingleFcn gHolding = r1.subtypeOf(r2) ? methodHolding(g, d2, d1) : null;
            SingleFcn fHolding = r2.subtypeOf(r1) ? methodHolding(f, d1, d2) : null;
            if (gHolding != null && fHolding != null) return DomainReading.NO_DUPLICATES;
            if (gHolding != null) {
                return f.getRange().subtypeOf(gHolding.getRange())
                       && (!generic || returnRuleAtEveryInstance(f, d1, g, d2)) ?
                       DomainReading.VALID : DomainReading.FIRST_RETURN_TYPE;
            }
            if (fHolding != null) {
                return g.getRange().subtypeOf(fHolding.getRange())
                       && (!generic || returnRuleAtEveryInstance(g, d2, f, d1)) ?
                       DomainReading.VALID : DomainReading.SECOND_RETURN_TYPE;
            }
            boolean covered = generic ? genericMeetCovered(o1, o2, all) : methodOverlapCovered(o1, d1, o2, d2, all);
            return covered ? DomainReading.VALID : DomainReading.MEET;
        }
        catch (FortressException ex) {
            return DomainReading.NOT_READ;
        }
    }

    /**
     * f is a generic dotted method's symbolic instance, of the parameter
     * types d: one parameter, whose type is a static parameter of its own.
     */
    static private boolean takesOneTuple(SingleFcn f, List<FType> d) {
        List<FType> own = symbolicStatics(f);
        return own != null && d.size() == 1 && own.contains(d.get(0));
    }

    /**
     * The generic dotted method g, whose one parameter has the type of a
     * static parameter, dg (takesOneTuple), beside the dotted method f of the
     * parameter types df, none or more than one: a dotted call passes its
     * arguments as one tuple, () where there are none
     * (Specification/basic/overloading.tex, "Applicability to Dotted Method
     * Calls"), so f's declared domain lies inside g's where f's receiver is
     * below g's and an instance of g holds that tuple, and the Return Type
     * Rule reads the pair there, as validOnDeclaredDomains reads two
     * functions so, and for a generic f at its declared types.  Any other
     * such pair is not read.  first: f is the first of the pair.
     */
    static private DomainReading atOneTuple(SingleFcn g, List<FType> dg, SingleFcn f, List<FType> df, boolean first) {
        try {
            if (!Overload.MethodOverload.receiver((MethodClosure) f)
                    .subtypeOf(Overload.MethodOverload.receiver((MethodClosure) g))) return DomainReading.NOT_READ;
            List<FType> tuple = Collections.<FType>singletonList(FTypeTuple.make(df));
            SingleFcn holding = methodInstanceHolding(g, tuple);
            if (holding != null) holding = withinWhere(genericOf(g), holding);
            if (holding == null) return DomainReading.NOT_READ;
            boolean below = symbolicStatics(f) != null ? f.getRange().subtypeOf(holding.getRange()) :
                            f.getRange().subtypeOf(g.getRange())
                            || returnRuleAtObjectArguments(f, tuple, g, dg, holding);
            return below ? DomainReading.VALID : DomainReading.returnTypeRule(first);
        }
        catch (FortressException ex) {
            return DomainReading.NOT_READ;
        }
    }

    /**
     * Two declarations without static parameters, o1 of the parameter types
     * d1 and o2 of d2, a varargs declaration's its expansion to some number
     * of arguments (expandedTo), one of one parameter and the other of none
     * or of more, read as a call reads them (atCall), with their receivers
     * where receivers: the one parameter takes a call's arguments as one
     * tuple, () where there are none, so the other's declared domain lies
     * inside its own where the tuple of the other's parameter types lies
     * below its parameter type, and the Return Type Rule then reads the
     * pair.  Where neither lies inside the other, two dotted methods meet
     * where the one parameter's type may hold a tuple (mayHoldTuples), as Any
     * or a static parameter bounded by Any read over every instance does, and
     * the pair is refused by the Meet Rule, but where the type is Any and
     * methods of all hold the overlap, the other's parameter types
     * (methodOverlapCovered); any other such pair is not read.
     */
    static private DomainReading acrossLengths(Overload o1, List<FType> d1, Overload o2, List<FType> d2,
                                               Collection<Overload> all, boolean receivers) {
        if (d1.size() == d2.size() || d1.size() != 1 && d2.size() != 1) return DomainReading.NOT_READ;
        SingleFcn f = o1.getFn();
        SingleFcn g = o2.getFn();
        try {
            FType t1 = FTypeTuple.make(atCall(f, f, d1.size(), receivers));
            FType t2 = FTypeTuple.make(atCall(g, g, d2.size(), receivers));
            if (t1.subtypeOf(t2)) {
                return f.getRange().subtypeOf(g.getRange()) ? DomainReading.VALID : DomainReading.FIRST_RETURN_TYPE;
            }
            if (t2.subtypeOf(t1)) {
                return g.getRange().subtypeOf(f.getRange()) ? DomainReading.VALID : DomainReading.SECOND_RETURN_TYPE;
            }
            FType single = (d1.size() == 1 ? d1 : d2).get(0);
            if (!receivers || !mayHoldTuples(single)) return DomainReading.NOT_READ;
            List<FType> other = d1.size() == 1 ? d2 : d1;
            return single == FTypeTop.ONLY && methodOverlapCovered(o1, other, o2, other, all) ? DomainReading.VALID
                   : DomainReading.MEET;
        }
        catch (FortressException ex) {
            return DomainReading.NOT_READ;
        }
    }

    /**
     * One of o1 and o2 is a varargs declaration and the other is not.  Where
     * the other has one parameter, and the two are functions or dotted
     * methods, neither with static parameters, refuses them if they break a
     * rule at some number of arguments that the varargs one takes, its
     * expansion there read beside the one parameter, which takes the
     * arguments as one tuple (acrossLengths).  The comparison of the two
     * parameter lists reads them at one argument (OverloadComparisonResult).
     * One number past the longest parameter list of the set stands for every
     * larger one (pastLongest).
     */
    static private void refuseExpansionsAcrossLengths(Overload o1, Overload o2, Collection<Overload> all,
                                                      Environment within) {
        SingleFcn f1 = o1.getFn();
        SingleFcn f2 = o2.getFn();
        boolean methods = o1 instanceof Overload.MethodOverload && o2 instanceof Overload.MethodOverload;
        if (methods ? !plainDottedMethod(f1) || !plainDottedMethod(f2)
                    : !topLevelFunction(o1) || !topLevelFunction(o2) || f1 instanceof GenericFunctionOrMethod
                      || f2 instanceof GenericFunctionOrMethod) return;
        List<FType> d1 = f1.getNormalizedDomain();
        List<FType> d2 = f2.getNormalizedDomain();
        List<FType> varargs = hasRest(d1) ? d1 : d2;
        if ((varargs == d1 ? d2 : d1).size() != 1) return;
        for (int n = varargs.size() - 1; n <= pastLongest(all); n++) {
            if (n == 1) continue;
            List<FType> at = expandedTo(varargs, n);
            refuseRead(varargs == d1 ? acrossLengths(o1, at, o2, d2, all, methods)
                                     : acrossLengths(o1, d1, o2, at, all, methods), o1, o2, within);
        }
    }

    /**
     * Refuses o1 beside o2 where read names a rule that they break.  The
     * Return Type Rule is not read for a more specific declaration that
     * writes no return type, whose body has no type here.
     */
    static private void refuseRead(DomainReading read, Overload o1, Overload o2, Environment within) {
        boolean noReturnType = read == DomainReading.FIRST_RETURN_TYPE && !writesReturnType(o1.getFn())
                               || read == DomainReading.SECOND_RETURN_TYPE && !writesReturnType(o2.getFn());
        if (read != DomainReading.VALID && read != DomainReading.NOT_READ && !noReturnType) {
            exclDumpSkip();
            error(o1, o2, within, ruleFailure(read, o1, o2));
        }
    }

    /**
     * A tuple may be a value of the type t: t is Any, or a static parameter
     * read symbolically whose every bound is Any, which a tuple type may
     * instantiate.
     */
    static private boolean mayHoldTuples(FType t) {
        if (t == FTypeTop.ONLY) return true;
        if (!(t instanceof SymbolicType)) return false;
        for (FType b : t.getExtends()) {
            if (b != FTypeTop.ONLY) return false;
        }
        return true;
    }

    /**
     * Refuses the dotted methods ms of one name, without static parameters
     * of their own, that an object with static parameters declares, read on
     * the type that stands for every instance of the object
     * (BuildEnvironments.symbolicInstance), so that a parameter type that
     * mentions a static parameter is read over every instance: each with its
     * receiver (Overload.MethodOverload), a pair of them that mentions a
     * static parameter is read by the rules for dotted methods
     * (methodPairValid), two of different numbers of parameters across
     * their lengths, and refused where they refuse it.  A pair that
     * excludes at some position at every instance (excludesAtSomePosition)
     * is valid; a pair whose parameter types mention none is the same at
     * every instance and is checked at each instance made
     * (finishInitializingSecondPart).
     */
    public static void refuseOverInstances(List<MethodClosure> ms, Environment within) {
        List<Overload> all = new ArrayList<Overload>(ms.size());
        for (MethodClosure m : ms) all.add(new Overload.MethodOverload(m));
        for (int i = 0; i < all.size(); i++) {
            for (int j = 0; j < i; j++) {
                Overload o1 = all.get(i);
                Overload o2 = all.get(j);
                List<FType> d1 = o1.getFn().getNormalizedDomain();
                List<FType> d2 = o2.getFn().getNormalizedDomain();
                if (!mentionsSymbolic(FTypeTuple.make(d1)) && !mentionsSymbolic(FTypeTuple.make(d2))) continue;
                if (excludesAtSomePosition(d1, d2)) continue;
                DomainReading read = methodPairValid(o1, o2, all);
                if (read != DomainReading.VALID && read != DomainReading.NOT_READ) {
                    exclDumpSkip();
                    error(o1, o2, within, ruleFailure(read, o1, o2));
                }
                if (hasRest(d1) != hasRest(d2)) refuseExpansionsAcrossLengths(o1, o2, all, within);
            }
        }
    }

    /**
     * At some position of the parameter types d1 and d2, of one length, the
     * two types exclude each other at every instance: two types that mention
     * no static parameter exclude each other, or a static parameter's bound
     * excludes the other type (SymbolicType's exclusion), unless the other is
     * a tuple or an arrow type, which an unbounded static parameter may be.
     * An instance of a generic type over a static parameter is not read
     * here, but where the rules for dotted methods read the pair
     * (methodPairValid).
     */
    static private boolean excludesAtSomePosition(List<FType> d1, List<FType> d2) {
        if (d1.size() != d2.size()) return false;
        for (int k = 0; k < d1.size(); k++) {
            FType a = deRest(d1.get(k));
            FType b = deRest(d2.get(k));
            if (a == b) continue;
            if (b instanceof SymbolicType && !(a instanceof SymbolicType)) {
                FType t = a;
                a = b;
                b = t;
            }
            try {
                if (a instanceof SymbolicType) {
                    if (!(b instanceof FTypeTuple) && !(b instanceof FTypeArrow) && a.excludesOther(b)) return true;
                } else if (!mentionsSymbolic(a) && !mentionsSymbolic(b) && a.excludesOther(b)) {
                    return true;
                }
            }
            catch (FortressException ex) {
                // not known to exclude
            }
        }
        return false;
    }

    /**
     * The dotted method g, of parameter types dg, or the instance of it that
     * holds the types ts: g itself where it has no static parameters and ts
     * are below dg, the instance that methodInstanceHolding finds where it is
     * a generic dotted method's symbolic instance; null where none holds
     * them.
     */
    static private SingleFcn methodHolding(SingleFcn g, List<FType> dg, List<FType> ts) {
        if (DottedMethodApplication.isSymbolicInstance(g)) return methodInstanceHolding(g, ts);
        return FTypeTuple.make(ts).subtypeOf(FTypeTuple.make(dg)) ? g : null;
    }

    /**
     * The overlap of two dotted methods without static parameters, o1 of the
     * parameter types d1 and o2 of d2, as many, their receivers apart, each
     * read with its receiver (Overload.MethodOverload), neither inside
     * the other, is held by dotted methods of all without static parameters
     * whose receivers are below both receivers, as the Meet Rule for Dotted
     * Methods asks of a declaration on the meet, and whose parameter types
     * are below both: the overlap of the two lists of parameter types, read
     * through comprises clauses, is covered as overlapCoveredBy covers it.
     */
    static private boolean methodOverlapCovered(Overload o1, List<FType> d1, Overload o2, List<FType> d2,
                                                Collection<Overload> all) {
        FType r1 = Overload.MethodOverload.receiver((MethodClosure) o1.getFn());
        FType r2 = Overload.MethodOverload.receiver((MethodClosure) o2.getFn());
        List<Overload> below = new ArrayList<Overload>();
        for (Overload o : all) {
            if (o == o1 || o == o2 || !(o instanceof Overload.MethodOverload)) continue;
            SingleFcn h = o.getFn();
            if (h instanceof GenericFunctionOrMethod || DottedMethodApplication.isSymbolicInstance(h)) continue;
            FType rh = Overload.MethodOverload.receiver((MethodClosure) h);
            try {
                if (rh.subtypeOf(r1) && rh.subtypeOf(r2)) below.add(new Overload(h));
            }
            catch (FortressException ex) {
                // not known to be below
            }
        }
        return overlapCoveredBy(new Overload(o1.getFn()), eachAlone(d1), new Overload(o2.getFn()), d2, below);
    }

    /**
     * The instance of the generic dotted method whose symbolic instance is g
     * that holds the types ts, as walk's inference finds it from values that
     * carry only those types; null where none holds them.
     */
    static private SingleFcn methodInstanceHolding(SingleFcn g, List<FType> ts) {
        List<FValue> dummies = new ArrayList<FValue>(ts.size());
        for (FType t : ts) dummies.add(new TypeOnly(t.deRest()));
        try {
            SingleFcn inst = EvaluatorBase.inferByUnification(dummies, genericOf(g), inferenceEnv(g));
            return FTypeTuple.make(ts).subtypeOf(FTypeTuple.make(inst.getDomain())) ? inst : null;
        }
        catch (FortressException ex) {
            return null;
        }
        catch (EmptyLatticeIntervalError ex) {
            return null;
        }
    }

    /**
     * The symbolic static arguments at which the declared domain of f is
     * read: an own generic's, or those of a generic dotted method's symbolic
     * instance; null for another declaration.
     */
    static private List<FType> symbolicStatics(SingleFcn f) {
        if (f instanceof GenericFunctionOrMethod) {
            return GenericFunctionOrMethod.FunctionsAndState.symbolicStaticsByPartition.get((GenericFunctionOrMethod) f);
        }
        return DottedMethodApplication.isSymbolicInstance(f) ? ((FunctionClosure) f).instArgs : null;
    }

    /**
     * The declared domains of an own generic function, or a generic trait's
     * functional method, f (o1) and an own generic function or such a method
     * or a declaration without static parameters g (o2),
     * each over its own static parameters (Apart), exclude each other read
     * whole, by existential reduction: a value of both has, at each position,
     * one instance of each generic type that the two parameter types there
     * both are or extend (no type extends two instances of one generic type),
     * so their static arguments are equal (matchApart).  The domains exclude
     * where two such instances cannot be equal (argsMayBeEqual), where the
     * equalities of every position together make one static parameter two
     * types that cannot be equal, or where, each class of static parameters
     * so made equal read as one (meetParams), the two parameter types at some
     * position exclude at every instance of the static parameters they still
     * mention (excludesAtMeet).  Static arguments that may be equal but do not
     * match so are left apart, which shows less.  Where f or g is a functional
     * method of a self-typed trait (selfTypeParameter), its self parameter
     * type at the meet is the intersection of the trait's instance and the
     * self-type parameter X there, which excludes a type where one of its
     * members does.
     */
    static private boolean domainsExcludeTogether(Overload o1, Overload o2) {
        if (!(o1.getFn() instanceof FGenericFunction)) return false;
        FGenericFunction f = (FGenericFunction) o1.getFn();
        boolean plain = !(o2.getFn() instanceof GenericFunctionOrMethod);
        if (!plain && !(o2.getFn() instanceof FGenericFunction)) return false;
        /* A declaration without static parameters is read as g with none, f standing for it in meetParams. */
        FGenericFunction g = plain ? f : (FGenericFunction) o2.getFn();
        if (NodeUtil.getWhereClause(f.getFnDecl()).isSome() || NodeUtil.getWhereClause(g.getFnDecl()).isSome()) {
            return false;
        }
        try {
            Apart apart = plain ? null : Apart.of(o1, o2);
            List<FType> fArgs = GenericFunctionOrMethod.FunctionsAndState.symbolicStaticsByPartition.get(f);
            List<FType> gArgs = plain ? Collections.<FType>emptyList() : apart.fresh != null ? apart.fresh :
                                GenericFunctionOrMethod.FunctionsAndState.symbolicStaticsByPartition.get(g);
            List<FType> d1 = o1.getParams();
            List<FType> d2 = plain ? o2.getParams() : apart.domain;
            if (fArgs == null || gArgs == null || d1.size() != d2.size() || hasRest(d1) || hasRest(d2)) return false;
            if (fArgs.size() != f.getStaticParams().size() || !plain && gArgs.size() != g.getStaticParams().size()) {
                return false;
            }
            Map<FType, FType> parent = new IdentityHashMap<FType, FType>();
            for (int k = 0; k < d1.size(); k++) {
                for (FType t1 : withSupertypes(d1.get(k))) {
                    if (!(t1 instanceof GenericTypeInstance)) continue;
                    for (FType t2 : withSupertypes(d2.get(k))) {
                        if (!(t2 instanceof GenericTypeInstance) || !sameGeneric(t1, t2)) continue;
                        if (!argsMayBeEqual(((GenericTypeInstance) t1).getTypeParams(),
                                            ((GenericTypeInstance) t2).getTypeParams())) return true;
                        Map<FType, FType> tried = new IdentityHashMap<FType, FType>(parent);
                        if (matchApart(t1, t2, tried)) parent = tried;
                    }
                }
            }
            Map<FType, List<FType>> classes = new IdentityHashMap<FType, List<FType>>();
            for (FType t : new ArrayList<FType>(parent.keySet())) {
                FType r = root(t, parent);
                List<FType> c = classes.get(r);
                if (c == null) classes.put(r, c = new ArrayList<FType>());
                c.add(t);
            }
            Set<FType> params = Collections.newSetFromMap(new IdentityHashMap<FType, Boolean>());
            params.addAll(fArgs);
            params.addAll(gArgs);
            for (List<FType> c : classes.values()) {
                FType one = null;
                for (FType t : c) {
                    if (params.contains(t)) continue;
                    if (one == null) one = t;
                    else if (!mayBeEqual(one, t)) return true;
                    else if (!one.equals(t)) return false;
                }
            }
            List<FType> gMeet = new ArrayList<FType>(gArgs.size());
            List<FType> fMeet = meetParams(f, fArgs, g, gArgs, parent, o1, o2, gMeet);
            if (fMeet == null) return false;
            /* meetParams makes one only of type parameters; a class of size parameters alone is read as
               one of them, f's where it holds one. */
            for (List<FType> c : classes.values()) {
                FType rep = null;
                for (FType t : c) {
                    if (!(t instanceof SymbolicNat) || !params.contains(t)) continue;
                    if (rep == null || fArgs.contains(t) && !fArgs.contains(rep)) rep = t;
                }
                if (rep == null) continue;
                for (int i = 0; i < fArgs.size(); i++) {
                    if (fMeet.get(i) == fArgs.get(i) && c.contains(fArgs.get(i))) fMeet.set(i, rep);
                }
                for (int j = 0; j < gArgs.size(); j++) {
                    if (gMeet.get(j) == gArgs.get(j) && c.contains(gArgs.get(j))) gMeet.set(j, rep);
                }
            }
            List<FType> m1 = f.typeApply(fMeet).getNormalizedDomain();
            List<FType> m2 = plain ? d2 : g.typeApply(gMeet).getNormalizedDomain();
            if (m1.size() != m2.size()) return false;
            int selfAt = -1;
            FType selfX = null;
            if (g instanceof GenericFunctionalMethod) {
                FType x = selfTypeParameter((GenericFunctionalMethod) g, gArgs, d2);
                if (x != null) {
                    selfAt = ((GenericFunctionalMethod) g).getSelfParameterIndex();
                    selfX = gMeet.get(gArgs.indexOf(x));
                }
            }
            int fSelfAt = -1;
            FType fSelfX = null;
            if (f instanceof GenericFunctionalMethod) {
                FType x = selfTypeParameter((GenericFunctionalMethod) f, fArgs, d1);
                if (x != null) {
                    fSelfAt = ((GenericFunctionalMethod) f).getSelfParameterIndex();
                    fSelfX = fMeet.get(fArgs.indexOf(x));
                }
            }
            for (int k = 0; k < m1.size(); k++) {
                if (excludesAtMeet(deRest(m1.get(k)), deRest(m2.get(k)))) return true;
                if (k == selfAt && excludesAtMeet(deRest(m1.get(k)), selfX)) return true;
                if (k == fSelfAt && excludesAtMeet(fSelfX, deRest(m2.get(k)))) return true;
            }
            return false;
        }
        catch (FortressException ex) {
            return false;
        }
        catch (EmptyLatticeIntervalError ex) {
            return false;
        }
    }

    /**
     * Whether a and b, the parameter types at one position of the meet that
     * domainsExcludeTogether makes, exclude each other at every instance of
     * the static parameters they still mention.  Where they mention none, as
     * excludesOther reads them.  Otherwise: instances of one generic type
     * where their static arguments cannot be equal (argsMayBeEqual); a static
     * parameter where one of its bounds does, or where its bounds and the
     * other type meet in no value through a bound's comprises clause
     * (boundsMeetNoValue); two object types, of different
     * generic types, always; an object type and another type where neither
     * the object type nor any type it extends may be the other (mayBeEqual),
     * since a value of an object type has no other type; two trait types
     * without a comprises clause where excludesOther finds an excludes clause
     * that separates them.  A comprises clause is not read.  excludesOther
     * reads an object type apart from every type not among its supertypes as
     * written, and a static parameter can make the other type one of them,
     * as an Ob[U] that extends R[ZZ32] is an R[U] at U = ZZ32; it reads a
     * comprises clause through such object types.
     */
    static private boolean excludesAtMeet(FType a, FType b) {
        if (a == b) return false;
        if (!mentionsSymbolic(a) && !mentionsSymbolic(b)) return a.excludesOther(b);
        if (a instanceof GenericTypeInstance && b instanceof GenericTypeInstance && sameGeneric(a, b)) {
            return !argsMayBeEqual(((GenericTypeInstance) a).getTypeParams(),
                                   ((GenericTypeInstance) b).getTypeParams());
        }
        if (a instanceof SymbolicType || b instanceof SymbolicType) {
            FType s = a instanceof SymbolicType ? a : b;
            FType other = s == a ? b : a;
            for (FType bound : s.getExtends()) {
                if (excludesAtMeet(bound, other)) return true;
            }
            return boundsMeetNoValue(new ArrayList<FType>(s.getExtends()), other);
        }
        if (a.cannotBeExtended() && b.cannotBeExtended()) return a.excludesOther(b);
        if (a.cannotBeExtended() || b.cannotBeExtended()) {
            FType obj = a.cannotBeExtended() ? a : b;
            FType other = obj == a ? b : a;
            for (FType t : withSupertypes(obj)) {
                if (mayBeEqual(t, other)) return false;
            }
            return true;
        }
        if (a.getComprises() != null || b.getComprises() != null) return false;
        return a.excludesOther(b);
    }

    /**
     * Whether no value lies in all the bounds of a static parameter and in
     * the type other at once, read through a comprises clause: some bound is
     * a trait whose comprises clause lists types, without an ellipsis, each of
     * which excludes other or another of the bounds (excludesAtMeet).  A
     * comprises clause speaks of values: every value of the trait is a value
     * of a listed type (P-60).  So the checker's reduction, which reads a
     * static parameter at the meet as its bounds, finds the meet empty
     * (P-157).
     */
    static private boolean boundsMeetNoValue(List<FType> bounds, FType other) {
        if (bounds.size() < 2) return false;
        for (FType k : bounds) {
            Set<FType> listed = k.getComprises();
            if (listed == null || listed.isEmpty() || !(k instanceof FTraitOrObjectOrGeneric)) continue;
            AbstractNode d = ((FTraitOrObjectOrGeneric) k).getDecl();
            if (!(d instanceof TraitDecl) || ((TraitDecl) d).isComprisesEllipses()) continue;
            boolean none = true;
            for (FType c : listed) {
                boolean out = excludesAtMeet(c, other);
                for (FType b : bounds) {
                    if (out) break;
                    if (b != k) out = excludesAtMeet(c, b);
                }
                if (!out) {
                    none = false;
                    break;
                }
            }
            if (none) return true;
        }
        return false;
    }

    /**
     * The instance of the own generic outer that holds the declared domain
     * dIn of the own generic inner, either of them also a generic dotted
     * method's symbolic instance (symbolicStatics), stands, for the Return Type Rule, for
     * every instance of outer applicable to an argument of inner: each static
     * parameter of outer that its return type mentions is fixed by a static
     * argument of one of its parameter types dOut, since no type extends two
     * instances of one generic type; or outer returns that type parameter
     * itself, whose least instance at an argument is the join of the
     * argument's types at the parameters it is the type of, and inner either
     * returns a type parameter of its own that is the type of none but such
     * parameters, or has at one of them an object type below which its
     * return type lies.  A tuple result is read element by element, as tuple
     * types are covariant (belowAtEveryInstance).  Otherwise an argument below
     * dIn can select an instance of outer below the one that holds dIn, as two
     * Circles select f[\T extends Shape\](x: T, y: T): T at Circle beside
     * f[\U extends Round\](x: U, y: Round): Round.
     */
    static private boolean returnRuleAtEveryInstance(SingleFcn inner, List<FType> dIn,
                                                     SingleFcn outer, List<FType> dOut) {
        List<FType> outArgs = symbolicStatics(outer);
        List<FType> inArgs = symbolicStatics(inner);
        if (outArgs == null || inArgs == null || dIn.size() != dOut.size()) return false;
        FType rOut = outer.getRange();
        FType rIn = inner.getRange();
        for (FType p : outArgs) {
            if (!mentions(rOut, p)) continue;
            boolean fixed = false;
            for (FType t : dOut) fixed |= fixedByArgument(deRest(t), p);
            if (fixed) continue;
            if (!belowAtEveryInstance(rIn, rOut, p, dIn, dOut, inArgs)) return false;
        }
        return true;
    }

    /**
     * Where the return type rOut of outer mentions its static parameter p,
     * which no argument fixes: rOut is p itself and inner either returns, as
     * rIn, a type parameter of its own, among inArgs, that is the type of none
     * but parameters whose type dOut in outer is p, or has at one of those an
     * object type dIn below which rIn lies; or rOut and rIn are tuple types of
     * as many elements, none of them varargs, each element of rIn so below the
     * element of rOut that mentions p, as at object arguments
     * (belowAtObjectArguments).  An element that does not mention p is left
     * to the comparison with the instance that holds dIn.
     */
    static private boolean belowAtEveryInstance(FType rIn, FType rOut, FType p, List<FType> dIn,
                                                List<FType> dOut, List<FType> inArgs) {
        if (!mentions(rOut, p)) return true;
        if (rOut == p) {
            boolean ownReturn = false;
            for (FType a : inArgs) ownReturn |= a == rIn;
            boolean holds = false;
            if (ownReturn) {
                boolean some = false;
                boolean only = true;
                for (int k = 0; k < dIn.size(); k++) {
                    FType t = deRest(dIn.get(k));
                    if (t == rIn) {
                        some = true;
                        only &= deRest(dOut.get(k)) == p;
                    } else if (mentions(t, rIn)) {
                        only = false;
                    }
                }
                holds = some && only;
            }
            for (int k = 0; !holds && k < dIn.size(); k++) {
                FType t = deRest(dIn.get(k));
                holds = deRest(dOut.get(k)) == p && t instanceof FTypeObject && rIn.subtypeOf(t);
            }
            return holds;
        }
        if (!(rOut instanceof FTypeTuple) || !(rIn instanceof FTypeTuple)) return false;
        List<FType> outs = ((FTypeTuple) rOut).getTypes();
        List<FType> ins = ((FTypeTuple) rIn).getTypes();
        if (outs.size() != ins.size()) return false;
        for (int j = 0; j < outs.size(); j++) {
            if (outs.get(j) instanceof FTypeRest || ins.get(j) instanceof FTypeRest) return false;
            if (!belowAtEveryInstance(ins.get(j), outs.get(j), p, dIn, dOut, inArgs)) return false;
        }
        return true;
    }

    /**
     * Whether a value of the parameter type t fixes p: p is or is held by a
     * static argument of an instance of a generic type that t is or that a
     * component of the tuple type t is.
     */
    static private boolean fixedByArgument(FType t, FType p) {
        if (t instanceof GenericTypeInstance) {
            for (FType a : ((GenericTypeInstance) t).getTypeParams()) if (mentions(a, p)) return true;
        } else if (t instanceof FTypeTuple) {
            for (FType a : ((FTypeTuple) t).getTypes()) if (fixedByArgument(a, p)) return true;
        }
        return false;
    }

    /**
     * The overlap of two own generic functions f (o1) and g (o2), neither
     * inside the other, is held by a third declaration whose declared domain
     * lies inside both.  The overlap is read where the two declared domains,
     * each over its own static parameters (Apart), match position by
     * position (matchApart): static parameters that match a type that is no
     * static parameter become that type, and type parameters that match each
     * other become one type parameter made afresh (meetParams), below the
     * bounds of each, read as createSymbolicInstantiation reads them; the
     * overlap is f's domain at those static arguments, where g holds it.
     * Two generic dotted methods' symbolic instances are read so too, each
     * generic method over the static arguments of its symbolic instance, its
     * bounds read in the environment of its types (GenericMethod.getTypeEnv);
     * the third declaration is a method whose receiver is below both of
     * theirs (methodPairValid).  Domains that do not match so, declarations
     * with a where clause, and two symbolic instances that share a static
     * argument, are not read: such a pair is refused.
     */
    static private boolean genericMeetCovered(Overload o1, Overload o2, Collection<Overload> all) {
        SingleFcn f1 = o1.getFn();
        SingleFcn f2 = o2.getFn();
        boolean methods = DottedMethodApplication.isSymbolicInstance(f1) && DottedMethodApplication.isSymbolicInstance(f2);
        if (!methods && (!(f1 instanceof FGenericFunction) || !(f2 instanceof FGenericFunction))) return false;
        GenericFunctionOrMethod f = genericOf(f1);
        GenericFunctionOrMethod g = genericOf(f2);
        if (whereOf(f).isSome() || whereOf(g).isSome()) return false;
        Apart apart = Apart.of(o1, o2);
        List<FType> fArgs = symbolicStatics(f1);
        List<FType> gArgs = apart.fresh != null ? apart.fresh : symbolicStatics(f2);
        /* A dotted method's parameter types, its receiver apart (Overload.MethodOverload). */
        List<FType> d1 = f1.getNormalizedDomain();
        List<FType> d2 = methods ? f2.getNormalizedDomain() : apart.domain;
        if (fArgs == null || gArgs == null || d2.size() != d1.size()) return false;
        if (fArgs.size() != f.getStaticParams().size() || gArgs.size() != g.getStaticParams().size()) return false;
        if (methods && !Collections.disjoint(fArgs, gArgs)) return false;
        Map<FType, FType> parent = new IdentityHashMap<FType, FType>();
        for (int k = 0; k < d1.size(); k++) {
            if (!matchApart(deRest(d1.get(k)), deRest(d2.get(k)), parent)) return false;
        }
        try {
            List<FType> meetArgs = meetParams(f, fArgs, g, gArgs, parent, o1, o2, null);
            if (meetArgs == null) return false;
            List<FType> meet = f.typeApply(meetArgs).getNormalizedDomain();
            if (methods) return methodInstanceHolding(f2, meet) != null && methodMeetCovered(o1, o2, meet, all);
            if (instanceHolding(f2, meet, true) == null) return false;
            for (Overload o : all) {
                if (o == o1 || o == o2 || o instanceof Overload.MethodOverload) continue;
                SingleFcn h = o.getFn();
                List<FType> hd = o.getParams();
                if (hd.size() != meet.size() || hasRest(hd)) continue;
                boolean holds;
                if (ownGeneric(h)) holds = instanceHolding(h, meet, true) != null;
                else if (!(h instanceof GenericFunctionOrMethod)) holds = FTypeTuple.make(meet).subtypeOf(FTypeTuple.make(hd));
                else continue;
                if (holds && declaredBelow(h, null, f1, null, true) && declaredBelow(h, null, f2, null, true)) {
                    return true;
                }
            }
            return false;
        }
        catch (FortressException ex) {
            return false;
        }
        catch (EmptyLatticeIntervalError ex) {
            return false;
        }
    }

    /**
     * Of all, a method other than the generic dotted methods' symbolic
     * instances of o1 and o2, whose receiver is below both of theirs, whose
     * declared domain lies inside both of theirs (methodInstanceHolding), and
     * that holds their overlap meet: a symbolic instance some instance of
     * whose generic method holds it, or a method without static parameters
     * whose parameter types are above it.
     */
    static private boolean methodMeetCovered(Overload o1, Overload o2, List<FType> meet, Collection<Overload> all) {
        SingleFcn f = o1.getFn();
        SingleFcn g = o2.getFn();
        FType r1 = Overload.MethodOverload.receiver((MethodClosure) f);
        FType r2 = Overload.MethodOverload.receiver((MethodClosure) g);
        for (Overload o : all) {
            if (o == o1 || o == o2) continue;
            SingleFcn h = o.getFn();
            List<FType> hd = h.getNormalizedDomain();
            if (!(h instanceof MethodClosure) || hd.size() != meet.size() || hasRest(hd)) continue;
            FType rh = Overload.MethodOverload.receiver((MethodClosure) h);
            if (!rh.subtypeOf(r1) || !rh.subtypeOf(r2)) continue;
            boolean holds;
            if (DottedMethodApplication.isSymbolicInstance(h)) holds = methodInstanceHolding(h, meet) != null;
            else if (!(h instanceof GenericFunctionOrMethod)) holds = FTypeTuple.make(meet).subtypeOf(FTypeTuple.make(hd));
            else continue;
            if (holds && methodInstanceHolding(f, hd) != null && methodInstanceHolding(g, hd) != null) return true;
        }
        return false;
    }

    /** The where clause of the generic declaration f. */
    static private Option<WhereClause> whereOf(GenericFunctionOrMethod f) {
        if (f instanceof GenericMethod) return NodeUtil.getWhereClause(((GenericMethod) f).getDef());
        return NodeUtil.getWhereClause(((FGenericFunction) f).getFnDecl());
    }

    /**
     * The environment in which the generic declaration f reads the types it
     * writes: a generic method's type environment, else the declaration's.
     */
    static private Environment typeEnvOf(GenericFunctionOrMethod f) {
        return f instanceof GenericMethod ? ((GenericMethod) f).getTypeEnv() : f.getWithin();
    }

    /**
     * The static arguments of f at the overlap of f and g, whose symbolic
     * static arguments fArgs and gArgs the classes of parent match: each of
     * f's that matches a type that is no static parameter, that type; each
     * class of two type parameters or more, one type parameter made afresh,
     * whose bounds are every bound of each, each read in an environment where
     * its declaration's static parameters stand for their arguments at the
     * overlap, as createSymbolicInstantiation reads a declaration's bounds;
     * any other static parameter of f, itself.  Null where a class holds two
     * different types.  Where gOut is not null, g's static arguments at the
     * overlap, read so, are added to it.
     */
    static private List<FType> meetParams(GenericFunctionOrMethod f, List<FType> fArgs, GenericFunctionOrMethod g,
                                          List<FType> gArgs, Map<FType, FType> parent, HasAt atF, HasAt atG,
                                          List<FType> gOut) {
        Map<FType, List<FType>> classes = new IdentityHashMap<FType, List<FType>>();
        for (FType t : new ArrayList<FType>(parent.keySet())) {
            FType r = root(t, parent);
            List<FType> c = classes.get(r);
            if (c == null) classes.put(r, c = new ArrayList<FType>());
            c.add(t);
        }
        Map<FType, StaticParam> declOf = new IdentityHashMap<FType, StaticParam>();
        Map<FType, Boolean> ofF = new IdentityHashMap<FType, Boolean>();
        List<StaticParam> fps = f.getStaticParams();
        List<StaticParam> gps = g.getStaticParams();
        for (int i = 0; i < fArgs.size(); i++) {
            declOf.put(fArgs.get(i), fps.get(i));
            ofF.put(fArgs.get(i), true);
        }
        for (int j = 0; j < gArgs.size(); j++) {
            declOf.put(gArgs.get(j), gps.get(j));
            ofF.put(gArgs.get(j), false);
        }
        Environment geF = typeEnvOf(f).extendAt(atF);
        Environment geG = typeEnvOf(g).extendAt(atG);
        Map<FType, FType> valueOf = new IdentityHashMap<FType, FType>();
        Map<FType, List<FType>> made = new IdentityHashMap<FType, List<FType>>();
        for (Map.Entry<FType, List<FType>> e : classes.entrySet()) {
            FType ground = null;
            List<FType> params = new ArrayList<FType>();
            for (FType t : e.getValue()) {
                if (t instanceof SymbolicType && declOf.containsKey(t)) params.add(t);
                else if (t.isSymbolic()) continue;
                else if (ground == null) ground = t;
                else if (!ground.equals(t)) return null;
            }
            FType v;
            if (ground != null) v = ground;
            else if (params.size() >= 2) {
                StaticParam sp = declOf.get(params.get(0));
                v = new SymbolicInstantiatedType(NodeUtil.getName(sp), geF, sp);
                made.put(v, params);
            } else continue;
            for (FType t : e.getValue()) valueOf.put(t, v);
        }
        List<FType> meetArgs = new ArrayList<FType>(fArgs.size());
        for (int i = 0; i < fArgs.size(); i++) {
            FType a = fArgs.get(i);
            FType v = valueOf.containsKey(a) ? valueOf.get(a) : a;
            meetArgs.add(v);
            geF.putType(NodeUtil.getName(fps.get(i)), v);
        }
        for (int j = 0; j < gArgs.size(); j++) {
            FType a = gArgs.get(j);
            FType v = valueOf.containsKey(a) ? valueOf.get(a) : a;
            geG.putType(NodeUtil.getName(gps.get(j)), v);
            if (gOut != null) gOut.add(v);
        }
        Map<FType, List<FType>> bounds = new IdentityHashMap<FType, List<FType>>();
        for (Map.Entry<FType, List<FType>> e : made.entrySet()) {
            List<FType> bs = new ArrayList<FType>();
            for (FType p : e.getValue()) {
                StaticParam sp = declOf.get(p);
                EvalType et = new EvalType(ofF.get(p) ? geF : geG);
                for (FType b : et.getFTypeListFromList(sp.getExtendsClause())) {
                    if (b != FTypeTop.ONLY && !bs.contains(b)) bs.add(b);
                }
            }
            bounds.put(e.getKey(), bs);
        }
        for (Map.Entry<FType, List<FType>> e : bounds.entrySet()) {
            ((SymbolicInstantiatedType) e.getKey()).setExtendsAndExcludes(e.getValue(), null);
        }
        return meetArgs;
    }

    /**
     * Match the parameter types a and b of two own generics, each over its
     * own static parameters: equal types; a static parameter against any
     * type, the two put in one class of parent; or instances of one generic
     * type whose static arguments match so.  False for any other pair.
     */
    static private boolean matchApart(FType a, FType b, Map<FType, FType> parent) {
        if (a == b) return true;
        if (a instanceof SymbolicType || b instanceof SymbolicType || a instanceof SymbolicNat
            || b instanceof SymbolicNat) {
            FType ra = root(a, parent);
            FType rb = root(b, parent);
            if (ra != rb) parent.put(ra, rb);
            return true;
        }
        if (a instanceof GenericTypeInstance && b instanceof GenericTypeInstance && sameGeneric(a, b)) {
            List<FType> xa = ((GenericTypeInstance) a).getTypeParams();
            List<FType> xb = ((GenericTypeInstance) b).getTypeParams();
            if (xa.size() != xb.size()) return false;
            for (int i = 0; i < xa.size(); i++) {
                if (!matchApart(xa.get(i), xb.get(i), parent)) return false;
            }
            return true;
        }
        return !mentionsSymbolic(a) && !mentionsSymbolic(b) && a.equals(b);
    }

    /** The representative of t's class in parent, t itself where t is in none. */
    static private FType root(FType t, Map<FType, FType> parent) {
        if (!parent.containsKey(t)) parent.put(t, t);
        FType r = t;
        while (parent.get(r) != r) r = parent.get(r);
        return r;
    }

    /**
     * The parameter types of the own generic o2 over static parameters of
     * its own, apart from o1's (domain): o2's declared domain, unless o1 and
     * o2 share their symbolic static arguments (shared), as two generic
     * functions of one name and one list of static parameters do
     * (GenericComparer), when it is o2 at symbolic static arguments made
     * afresh (fresh).
     */
    static private final class Apart {
        final List<FType> shared;
        final List<FType> fresh;
        final List<FType> domain;

        private Apart(List<FType> shared, List<FType> fresh, List<FType> domain) {
            this.shared = shared;
            this.fresh = fresh;
            this.domain = domain;
        }

        static Apart of(Overload o1, Overload o2) {
            SingleFcn f = o1.getFn();
            SingleFcn g = o2.getFn();
            Apart declared = new Apart(null, null, o2.getParams());
            if (!(f instanceof GenericFunctionOrMethod) || !(g instanceof FGenericFunction)) return declared;
            GenericFunctionOrMethod gg = (GenericFunctionOrMethod) g;
            if (GenericFunctionOrMethod.genComparer.compare((GenericFunctionOrMethod) f, gg) != 0) return declared;
            List<FType> shared = GenericFunctionOrMethod.FunctionsAndState.symbolicStaticsByPartition.get(gg);
            if (shared == null) return declared;
            FGenericFunction fg = (FGenericFunction) g;
            FnDecl d = fg.getFnDecl();
            /* getStaticParams: a functional method of a generic trait is generic in its trait's. */
            List<FType> fresh = SingleFcn.createSymbolicInstantiation(fg.getWithin(), fg.getStaticParams(),
                                                                      NodeUtil.getWhereClause(d), d);
            return new Apart(shared, fresh, fg.typeApply(fresh, d).getNormalizedDomain());
        }
    }

    /**
     * Whether a and b, parameter types of two own generics, are instances of
     * one generic type, one of them over a static parameter, whose static
     * arguments may be equal at some instance of each (mayBeEqual): some
     * value then has both types.
     */
    static private boolean instancesMayCoincide(FType a, FType b) {
        if (!(a instanceof GenericTypeInstance) || !(b instanceof GenericTypeInstance) || !sameGeneric(a, b)) {
            return false;
        }
        if (!mentionsSymbolic(a) && !mentionsSymbolic(b)) return false;
        return argsMayBeEqual(((GenericTypeInstance) a).getTypeParams(), ((GenericTypeInstance) b).getTypeParams());
    }

    /**
     * Whether a and b, parameter types of two own generics, each over its own
     * static parameters (b read through apart), exclude at every instance of
     * each.  Instances of one generic type, one of them over a static
     * parameter, exclude where their static arguments cannot be equal, since
     * no type extends two instances of one generic type.  Any other pair
     * excludes as excludesOther reads it; or, where the two declarations
     * share their symbolic static arguments, where it excluded read at that
     * one instantiation and every value of both a and b has it
     * (oneInstance).
     */
    static private boolean excludesOverInstances(FType a, FType b, Apart apart) {
        if (a instanceof GenericTypeInstance && b instanceof GenericTypeInstance && sameGeneric(a, b)
            && (mentionsSymbolic(a) || mentionsSymbolic(b))) {
            return !argsMayBeEqual(((GenericTypeInstance) a).getTypeParams(),
                                   ((GenericTypeInstance) b).getTypeParams());
        }
        if (a.excludesOther(b)) return true;
        return apart.fresh != null && oneInstance(a, b, apart);
    }

    /**
     * Whether a value of both a, over the shared symbolic static arguments,
     * and b, over the fresh ones, has the shared instance of b: each generic
     * type that both extend is extended at one instance only, so the static
     * arguments of its two instances match (matchApart), and that puts each
     * fresh static argument b mentions with its shared one.  True too where
     * two such instances cannot match: no value has both types.
     */
    static private boolean oneInstance(FType a, FType b, Apart apart) {
        Map<FType, FType> parent = new IdentityHashMap<FType, FType>();
        for (FType t1 : withSupertypes(a)) {
            if (!(t1 instanceof GenericTypeInstance)) continue;
            for (FType t2 : withSupertypes(b)) {
                if (!(t2 instanceof GenericTypeInstance) || !sameGeneric(t1, t2)) continue;
                if (!matchApart(t1, t2, parent)) return true;
            }
        }
        for (int i = 0; i < apart.fresh.size(); i++) {
            FType x = apart.fresh.get(i);
            if (!mentions(b, x)) continue;
            if (root(x, parent) != root(apart.shared.get(i), parent)) return false;
        }
        return true;
    }

    /** The type t, then every type it extends. */
    static private List<FType> withSupertypes(FType t) {
        List<FType> l = new ArrayList<FType>();
        l.add(t);
        l.addAll(t.getTransitiveExtends());
        return l;
    }

    /** Whether the type t is or holds the static parameter x. */
    static private boolean mentions(FType t, FType x) {
        if (t == x) return true;
        if (t instanceof FTypeRest) return mentions(((FTypeRest) t).getType(), x);
        if (t instanceof GenericTypeInstance) {
            for (FType a : ((GenericTypeInstance) t).getTypeParams()) if (mentions(a, x)) return true;
        } else if (t instanceof FTypeTuple) {
            for (FType a : ((FTypeTuple) t).getTypes()) if (mentions(a, x)) return true;
        } else if (t instanceof FTypeArrow) {
            return mentions(((FTypeArrow) t).getDomain(), x) || mentions(((FTypeArrow) t).getRange(), x);
        }
        return false;
    }

    static private boolean argsMayBeEqual(List<FType> xs, List<FType> ys) {
        if (xs.size() != ys.size()) return true;
        for (int i = 0; i < xs.size(); i++) {
            if (!mayBeEqual(xs.get(i), ys.get(i))) return false;
        }
        return true;
    }

    /**
     * Whether the static arguments x and y may be one type at some instance
     * of the static parameters they mention: two type parameters unless
     * their bounds exclude; a type parameter and a type within the bounds of
     * the parameter that name no static parameter; instances of one generic
     * type whose arguments may be equal so.  Two types that mention no
     * static parameter only where they are equal, and two instances of
     * different generic types never.  Anything else, sizes among them, may.
     */
    static private boolean mayBeEqual(FType x, FType y) {
        if (x == y || x.equals(y)) return true;
        boolean sx = mentionsSymbolic(x);
        boolean sy = mentionsSymbolic(y);
        if (!sx && !sy) return false;
        if (x instanceof SymbolicType && y instanceof SymbolicType) return !x.excludesOther(y);
        if (x instanceof SymbolicType) return mayInstantiate((SymbolicType) x, y);
        if (y instanceof SymbolicType) return mayInstantiate((SymbolicType) y, x);
        if (x instanceof GenericTypeInstance && y instanceof GenericTypeInstance) {
            return sameGeneric(x, y) && argsMayBeEqual(((GenericTypeInstance) x).getTypeParams(),
                                                      ((GenericTypeInstance) y).getTypeParams());
        }
        if (x instanceof GenericTypeInstance && !y.isSymbolic() && !(y instanceof FTypeTuple)) return false;
        if (y instanceof GenericTypeInstance && !x.isSymbolic() && !(x instanceof FTypeTuple)) return false;
        return true;
    }

    /**
     * Whether the type parameter s may be instantiated at t: t mentions a
     * static parameter, or lies below each bound of s that names none.
     */
    static private boolean mayInstantiate(SymbolicType s, FType t) {
        if (mentionsSymbolic(t)) return true;
        for (FType b : s.getExtends()) {
            if (mentionsSymbolic(b)) continue;
            try {
                if (!t.subtypeOf(b)) return false;
            }
            catch (FortressException ex) {
                return true;
            }
        }
        return true;
    }

    /** Whether a and b are instances of one generic type. */
    static private boolean sameGeneric(FType a, FType b) {
        FTypeGeneric ga = ((GenericTypeInstance) a).getGeneric();
        FTypeGeneric gb = ((GenericTypeInstance) b).getGeneric();
        return ga == gb || ga.getOriginal() == gb.getOriginal();
    }

    /** Whether t is or holds a static parameter. */
    static private boolean mentionsSymbolic(FType t) {
        if (t.isSymbolic()) return true;
        if (t instanceof FTypeRest) return mentionsSymbolic(((FTypeRest) t).getType());
        if (t instanceof GenericTypeInstance) {
            for (FType a : ((GenericTypeInstance) t).getTypeParams()) if (mentionsSymbolic(a)) return true;
        } else if (t instanceof FTypeTuple) {
            for (FType a : ((FTypeTuple) t).getTypes()) if (mentionsSymbolic(a)) return true;
        } else if (t instanceof FTypeArrow) {
            return mentionsSymbolic(((FTypeArrow) t).getDomain()) || mentionsSymbolic(((FTypeArrow) t).getRange());
        }
        return false;
    }

    static boolean hasRest(List<FType> l) {
        return l.size() > 0 && l.get(l.size() - 1) instanceof FTypeRest;
    }

    /**
     * The overlap of an own generic and a plain declaration, neither inside
     * the other, is covered by declarations below both.  Each parameter of
     * the generic is read as the types whose intersection holds every value
     * it takes in any instance: a type parameter as its bounds that name no
     * static parameter, a type that mentions a static parameter as Any, and
     * any other type as itself.
     */
    static private boolean genericOverlapCovered(Overload gen, Overload plain, Collection<Overload> all) {
        GenericFunctionOrMethod g = (GenericFunctionOrMethod) gen.getFn();
        List<StaticParam> sps = g.getStaticParams();
        Set<String> names = new HashSet<String>();
        for (StaticParam sp : sps) names.add(NodeUtil.getName(sp));
        List<Type> types = new ArrayList<Type>();
        for (Param prm : g.getParams()) {
            if (NodeUtil.isVarargsParam(prm)) return false;
            Option<TypeOrPattern> ot = prm.getIdType();
            if (ot.isNone()) return false;
            types.add(NodeUtil.optTypeOrPatternToType(ot).unwrap());
        }
        List<FType> plainDomain = plain.getParams();
        int n = plainDomain.size();
        if (types.size() == 1 && n != 1 && types.get(0) instanceof TupleType) {
            TupleType tt = (TupleType) types.get(0);
            if (tt.getVarargs().isSome() || !tt.getKeywords().isEmpty()) return false;
            types = tt.getElements();
        }
        if (types.size() != n) return false;
        EvalType et = new EvalType(g.getWithin());
        List<List<FType>> genDomain = new ArrayList<List<FType>>(n);
        for (Type ty : types) {
            List<FType> holds = new ArrayList<FType>();
            StaticParam tp = null;
            if (ty instanceof VarType) {
                String v = NodeUtil.nameString(((VarType) ty).getName());
                for (StaticParam sp : sps) {
                    if (NodeUtil.isTypeParam(sp) && NodeUtil.getName(sp).equals(v)) tp = sp;
                }
            }
            if (tp != null) {
                for (BaseType b : tp.getExtendsClause()) {
                    if (staticParamsNamed(b, names).isEmpty()) holds.add(et.evalType(b));
                }
            } else if (staticParamsNamed(ty, names).isEmpty()) {
                holds.add(et.evalType(ty));
            }
            if (holds.isEmpty()) holds.add(FTypeTop.ONLY);
            genDomain.add(holds);
        }
        return overlapCoveredBy(gen, genDomain, plain, plainDomain, all);
    }

    /**
     * The names of names that ty mentions.
     */
    static private Set<String> staticParamsNamed(Type ty, final Set<String> names) {
        final Set<String> found = new HashSet<String>();
        ty.accept(new NodeDepthFirstVisitor_void() {
            @Override
            public void forVarTypeOnly(VarType that) {
                String n = NodeUtil.nameString(that.getName());
                if (names.contains(n)) found.add(n);
            }

            @Override
            public void forIntRefOnly(IntRef that) {
                String n = NodeUtil.nameString(that.getName());
                if (names.contains(n)) found.add(n);
            }

            @Override
            public void forBoolRefOnly(BoolRef that) {
                String n = NodeUtil.nameString(that.getName());
                if (names.contains(n)) found.add(n);
            }
        });
        return found;
    }

    /**
     * Two declarations without static parameters, neither below the other
     * in some parameter and not excluding, whose overlap is covered by
     * declarations below both, the overlap read through comprises clauses
     * (overlapPieces), at each number of positions from the first given to
     * the last: two functions, or two dotted methods, each read with its
     * receiver, by their own Meet Rule (methodOverlapCovered).  Not for
     * functional methods, whose Meet Rule is another.
     */
    static private boolean overlapCovered(Overload o1, Overload o2, Collection<Overload> all, int from, int to) {
        SingleFcn f1 = o1.getFn();
        SingleFcn f2 = o2.getFn();
        boolean methods = o1 instanceof Overload.MethodOverload && o2 instanceof Overload.MethodOverload;
        if (methods) {
            if (!plainDottedMethod(f1) || !plainDottedMethod(f2)) return false;
        } else {
            if (o1 instanceof Overload.MethodOverload || o2 instanceof Overload.MethodOverload) return false;
            if (f1 instanceof GenericFunctionOrMethod || f2 instanceof GenericFunctionOrMethod) return false;
            if (o1.getSelfParameterIndex() >= 0 || o2.getSelfParameterIndex() >= 0) return false;
        }
        for (int n = from; n <= to; n++) {
            List<FType> d1 = expandedTo(o1.getParams(), n);
            List<FType> d2 = expandedTo(o2.getParams(), n);
            if (d1 == null || d2 == null) return false;
            if (methods ? !methodOverlapCovered(o1, d1.subList(1, n), o2, d2.subList(1, n), all)
                        : !overlapCoveredBy(o1, eachAlone(d1), o2, d2, all)) return false;
        }
        return true;
    }

    /** Each type of d as the list of itself alone, as overlapCoveredBy reads a declaration without static parameters. */
    static private List<List<FType>> eachAlone(List<FType> d) {
        List<List<FType>> res = new ArrayList<List<FType>>(d.size());
        for (FType t : d) res.add(Collections.singletonList(t));
        return res;
    }

    /** The bound on the steps of one overlap search. */
    static final int OVERLAP_STEPS = 10000;

    /** The bound on the parts of one overlap, position by position. */
    static final int OVERLAP_PARTS = 4096;

    /**
     * The overlap of the domains d1 of o1 and d2 of o2 is covered by
     * declarations of all whose domains lie below both, without static
     * parameters or, where o1 has none, own generics whose declared domains
     * are read exactly (boundedDomain), a varargs declaration without static
     * parameters read at its expansion (expandedTo), but not beside an own
     * generic o1, since a call's choice reads a varargs declaration beside a
     * generic without it: the overlap, position by position, is
     * a union of parts, each part an intersection of types
     * (intersectionPieces), and every combination of parts across the
     * positions lies inside the domain of one such declaration, a part
     * inside an intersection where some type of the part is below each of
     * its types.  Each position of d1 is the types whose intersection it
     * holds, one type unless o1 is an own generic.  An empty overlap needs no
     * declaration: it is empty where it is at some position, whether or not
     * the search settles at the others.  The search does not settle at a
     * position whose types are instances of one generic type, one of them
     * over a static parameter, whose static arguments may be equal
     * (instancesMayCoincide), as Box[\T\] and Box[\ZZ32\] are.  A search
     * that does not settle refuses.
     */
    static private boolean overlapCoveredBy(Overload o1, List<List<FType>> d1, Overload o2, List<FType> d2,
                                            Collection<Overload> all) {
        int n = d1.size();
        int[] steps = {OVERLAP_STEPS};
        List<List<Set<FType>>> parts = new ArrayList<List<Set<FType>>>(n);
        boolean unsettled = false;
        for (int k = 0; k < n; k++) {
            List<FType> both = new ArrayList<FType>(d1.get(k));
            both.add(d2.get(k));
            boolean coincide = false;
            for (FType t : d1.get(k)) coincide |= instancesMayCoincide(t, d2.get(k));
            List<Set<FType>> pk = coincide ? null : intersectionPieces(both, new HashSet<List<FType>>(), steps);
            if (pk != null && pk.isEmpty()) return true;
            unsettled |= pk == null;
            parts.add(pk);
        }
        if (unsettled) return false;
        long combinations = 1;
        for (List<Set<FType>> pk : parts) {
            combinations *= pk.size();
            if (combinations > OVERLAP_PARTS) return false;
        }
        List<List<List<FType>>> covers = new ArrayList<List<List<FType>>>();
        for (Overload o : all) {
            if (o == o1 || o == o2 || o instanceof Overload.MethodOverload) continue;
            SingleFcn f = o.getFn();
            if (f instanceof GenericFunctionOrMethod) {
                if (o1.getFn() instanceof GenericFunctionOrMethod) continue;
                List<List<FType>> c = boundedDomain(f, n);
                if (c != null && boundedBelow(c, d2, d1)) covers.add(c);
                continue;
            }
            if (hasRest(o.getParams()) && o1.getFn() instanceof GenericFunctionOrMethod) continue;
            List<FType> d = expandedTo(o.getParams(), n);
            if (d == null) continue;
            FType dt = FTypeTuple.make(d);
            try {
                if (!dt.subtypeOf(FTypeTuple.make(d2))) continue;
                if (o1.getFn() instanceof GenericFunctionOrMethod) {
                    if (instanceHolding(o1.getFn(), d, true) == null) continue;
                } else {
                    List<FType> d1Types = new ArrayList<FType>(n);
                    for (List<FType> ts : d1) d1Types.add(ts.get(0));
                    if (!dt.subtypeOf(FTypeTuple.make(d1Types))) continue;
                }
            }
            catch (FortressException ex) {
                continue;
            }
            covers.add(eachAlone(d));
        }
        int[] index = new int[n];
        while (true) {
            boolean covered = false;
            for (List<List<FType>> c : covers) {
                boolean inside = true;
                for (int k = 0; inside && k < n; k++) {
                    for (FType u : c.get(k)) inside &= someBelow(parts.get(k).get(index[k]), u);
                }
                if (inside) {
                    covered = true;
                    break;
                }
            }
            if (!covered) return false;
            int k = 0;
            while (k < n && ++index[k] == parts.get(k).size()) {
                index[k] = 0;
                k++;
            }
            if (k == n) return true;
        }
    }

    /**
     * The declared domain of the own generic f, without a where clause, of n
     * parameters, read exactly, each position the types whose intersection
     * it is: a type that mentions no static parameter as itself, and a type
     * parameter of f's own as its bounds, which mention none, or Any.  Null
     * where it cannot be read so: a varargs parameter, a type that mentions
     * a static parameter otherwise, or a type parameter at two positions,
     * which ties them.
     */
    static private List<List<FType>> boundedDomain(SingleFcn f, int n) {
        if (!(f instanceof FGenericFunction) || !ownGeneric(f)) return null;
        FGenericFunction g = (FGenericFunction) f;
        if (whereOf(g).isSome()) return null;
        List<StaticParam> sps = g.getStaticParams();
        Set<String> names = new HashSet<String>();
        for (StaticParam sp : sps) names.add(NodeUtil.getName(sp));
        List<Type> types = new ArrayList<Type>();
        for (Param prm : g.getParams()) {
            if (NodeUtil.isVarargsParam(prm) || prm.getIdType().isNone()) return null;
            types.add(NodeUtil.optTypeOrPatternToType(prm.getIdType()).unwrap());
        }
        if (types.size() == 1 && n != 1 && types.get(0) instanceof TupleType) {
            TupleType tt = (TupleType) types.get(0);
            if (tt.getVarargs().isSome() || !tt.getKeywords().isEmpty()) return null;
            types = tt.getElements();
        }
        if (types.size() != n) return null;
        try {
            EvalType et = new EvalType(g.getWithin());
            Set<String> seen = new HashSet<String>();
            List<List<FType>> res = new ArrayList<List<FType>>(n);
            for (Type ty : types) {
                Set<String> named = staticParamsNamed(ty, names);
                for (String v : named) if (!seen.add(v)) return null;
                if (named.isEmpty()) {
                    res.add(Collections.singletonList(et.evalType(ty)));
                    continue;
                }
                if (!(ty instanceof VarType)) return null;
                StaticParam tp = null;
                for (StaticParam sp : sps) {
                    if (NodeUtil.isTypeParam(sp) && named.contains(NodeUtil.getName(sp))) tp = sp;
                }
                if (tp == null) return null;
                List<FType> bounds = new ArrayList<FType>();
                for (BaseType b : tp.getExtendsClause()) {
                    if (!staticParamsNamed(b, names).isEmpty()) return null;
                    bounds.add(et.evalType(b));
                }
                if (bounds.isEmpty()) bounds.add(FTypeTop.ONLY);
                res.add(bounds);
            }
            return res;
        }
        catch (FortressException ex) {
            return null;
        }
    }

    /**
     * The intersection at each position of c lies below the type there of
     * d2 and of each of d1's types there: some type of it is below each.
     */
    static private boolean boundedBelow(List<List<FType>> c, List<FType> d2, List<List<FType>> d1) {
        for (int k = 0; k < c.size(); k++) {
            List<FType> above = new ArrayList<FType>(d1.get(k));
            above.add(d2.get(k));
            for (FType a : above) {
                boolean below = false;
                for (FType u : c.get(k)) {
                    try {
                        below |= u.subtypeOf(a);
                    }
                    catch (FortressException ex) {
                        // not known to be below
                    }
                }
                if (!below) return false;
            }
        }
        return true;
    }

    static boolean someBelow(Set<FType> part, FType t) {
        for (FType p : part) {
            try {
                if (p.subtypeOf(t)) return true;
            }
            catch (FortressException ex) {
                // not known to be below
            }
        }
        return false;
    }

    /**
     * Parts whose union holds every value of every type of ts, each part a
     * set of types standing for their intersection: overlapPieces for two
     * types; for more, the types with none of the others below them, none
     * when two of them exclude, otherwise the parts of each type the first
     * comprises clause among them lists, with the others, and the types
     * themselves when none is closed.  Null when the search meets a cycle or
     * runs out of steps, or a type is symbolic.
     */
    static private List<Set<FType>> intersectionPieces(List<FType> ts, Set<List<FType>> path, int[] steps) {
        if (ts.size() == 2) return overlapPieces(ts.get(0), ts.get(1), path, steps);
        List<Set<FType>> res = new ArrayList<Set<FType>>();
        if (ts.size() == 1) {
            res.add(Collections.singleton(ts.get(0)));
            return res;
        }
        if (--steps[0] < 0) return null;
        for (FType t : ts) {
            if (t instanceof SymbolicType) return null;
        }
        try {
            List<FType> least = new ArrayList<FType>(ts.size());
            for (int i = 0; i < ts.size(); i++) {
                FType t = ts.get(i);
                boolean above = false;
                for (int j = 0; !above && j < ts.size(); j++) {
                    FType u = ts.get(j);
                    if (j != i && u.subtypeOf(t) && (j < i || !t.subtypeOf(u))) above = true;
                }
                if (!above) least.add(t);
            }
            if (least.size() < ts.size()) return intersectionPieces(least, path, steps);
            for (int i = 0; i < least.size(); i++) {
                for (int j = i + 1; j < least.size(); j++) {
                    if (least.get(i).excludesOther(least.get(j))) return res;
                }
            }
            int closed = -1;
            for (int i = 0; closed < 0 && i < least.size(); i++) {
                if (least.get(i).getComprises() != null) closed = i;
            }
            if (closed < 0) {
                res.add(new HashSet<FType>(least));
                return res;
            }
            if (!path.add(least)) return null;
            for (FType c : least.get(closed).getComprises()) {
                List<FType> next = new ArrayList<FType>(least);
                next.set(closed, c);
                List<Set<FType>> sub = intersectionPieces(next, path, steps);
                if (sub == null) return null;
                res.addAll(sub);
            }
            path.remove(least);
            return res;
        }
        catch (FortressException ex) {
            return null;
        }
    }

    /**
     * Parts whose union holds every value of both p and q, each part a set
     * of types standing for their intersection: p or q when one is a subtype
     * of the other; none when they exclude; otherwise the parts of each type
     * a comprises clause of p (else of q) lists, with the other; and p with q
     * when neither is closed.  p where p and q are one type, a static
     * parameter among them.  Null when the search meets a cycle or runs out
     * of steps, or a type is symbolic.
     */
    static private List<Set<FType>> overlapPieces(FType p, FType q, Set<List<FType>> path, int[] steps) {
        if (--steps[0] < 0) return null;
        List<Set<FType>> res = new ArrayList<Set<FType>>();
        if (p == q) {
            res.add(Collections.singleton(p));
            return res;
        }
        if (p instanceof SymbolicType || q instanceof SymbolicType) return null;
        try {
            if (p.subtypeOf(q)) {
                res.add(Collections.singleton(p));
                return res;
            }
            if (q.subtypeOf(p)) {
                res.add(Collections.singleton(q));
                return res;
            }
            if (p.excludesOther(q)) return res;
            Set<FType> pc = p.getComprises();
            Set<FType> qc = q.getComprises();
            if (pc == null && qc == null) {
                Set<FType> both = new HashSet<FType>();
                both.add(p);
                both.add(q);
                res.add(both);
                return res;
            }
            List<FType> key = Useful.<FType>list(p, q);
            if (!path.add(key)) return null;
            if (pc != null) {
                for (FType c : pc) {
                    List<Set<FType>> sub = overlapPieces(c, q, path, steps);
                    if (sub == null) return null;
                    res.addAll(sub);
                }
            } else {
                for (FType c : qc) {
                    List<Set<FType>> sub = overlapPieces(p, c, path, steps);
                    if (sub == null) return null;
                    res.addAll(sub);
                }
            }
            path.remove(key);
            return res;
        }
        catch (FortressException ex) {
            return null;
        }
    }

    /**
     * A functional method that a trait or object provides: declared in type,
     * its self parameter at self, params its parameter types, the self
     * parameter's type being type; params is null where they cannot be read
     * without an instance (static parameters of its own, a varargs or keyword
     * parameter, a type walk cannot evaluate or a symbolic one).
     */
    static private final class Provided {
        final FnDecl decl;
        final String name;
        final int self;
        final FTraitOrObject type;
        final List<FType> params;

        Provided(FnDecl decl, int self, FTraitOrObject type) {
            this.decl = decl;
            this.name = NodeUtil.nameString(NodeUtil.getName(decl));
            this.self = self;
            this.type = type;
            this.params = paramTypes(decl, self, type);
        }

        static private List<FType> paramTypes(FnDecl decl, int self, FTraitOrObject type) {
            if (!NodeUtil.getStaticParams(decl).isEmpty()) return null;
            List<Param> ps = NodeUtil.getParams(decl);
            List<FType> res = new ArrayList<FType>(ps.size());
            EvalType et = new EvalType(type.getWithin());
            for (int k = 0; k < ps.size(); k++) {
                if (k == self) {
                    res.add(type);
                    continue;
                }
                Param p = ps.get(k);
                if (NodeUtil.isVarargsParam(p) || p.getDefaultExpr().isSome() || p.getIdType().isNone()) return null;
                try {
                    FType t = et.evalType(NodeUtil.optTypeOrPatternToType(p.getIdType()).unwrap());
                    if (t.isSymbolic()) return null;
                    res.add(t);
                }
                catch (FortressException ex) {
                    return null;
                }
            }
            return res;
        }

        @Override
        public String toString() {
            if (params == null) return name + " of " + type;
            StringBuilder sb = new StringBuilder(name).append("(");
            for (int k = 0; k < params.size(); k++) {
                if (k > 0) sb.append(", ");
                sb.append(k == self ? "self" : String.valueOf(params.get(k)));
            }
            return sb.append(") of ").append(type).toString();
        }
    }

    /**
     * The Meet Rule for Functional Methods, checked for each trait or object
     * given to check: of every two functional methods of one name that it
     * provides, declared in two different types with their self parameters at
     * one position, whose parameter types are not one below the other and do
     * not exclude, it provides a declaration whose self type is below both
     * declaring types and whose other parameter types are their meet, or
     * declarations like it that together cover their overlap, the overlap
     * read through comprises clauses (overlapPieces).  A type provides the
     * functional methods it declares and those it inherits: those its
     * immediate supertypes provide, except one that a declaration of its own
     * with the modifier override overrides and one whose parameter types but
     * the self parameter's are those of a declaration of its own.  A pair whose
     * parameter types cannot be read, or whose overlap the search does not
     * settle, is not refused.  The names checked are those the compiled
     * checker checks (OverloadingChecker.isDeclaredName): identifiers, and
     * operators whose names NodeUtil.validOp admits.
     */
    public static final class FunctionalMethodMeets {
        private final Map<FType, Map<String, List<Provided>>> provided =
                new IdentityHashMap<FType, Map<String, List<Provided>>>();

        public void check(FTraitOrObject c, HasAt at) {
            for (List<Provided> l : providedBy(c, new HashSet<FType>()).values()) {
                for (int i = 0; i < l.size(); i++) {
                    for (int j = i + 1; j < l.size(); j++) {
                        Provided a = l.get(i);
                        Provided b = l.get(j);
                        if (a.type == b.type || a.self != b.self || a.params == null ||
                            b.params == null || a.params.size() != b.params.size()) continue;
                        if (!meetNeeded(a, b) || meetProvided(a, b, l)) continue;
                        error(at, errorMsg("Invalid overloading of ", a.name, " in ", c, ": ", c,
                                           " provides the functional methods ", a, " and ", b,
                                           ", whose parameter types are unrelated (neither subtype, excludes, nor equal) and no excluding pair is present, and provides no declaration on their meet or declarations that cover it"));
                    }
                }
            }
        }

        /** The functional methods of checked names that t provides, by name. */
        private Map<String, List<Provided>> providedBy(FType t, Set<FType> path) {
            Map<String, List<Provided>> res = provided.get(t);
            if (res != null) return res;
            res = new LinkedHashMap<String, List<Provided>>();
            if (!(t instanceof FTraitOrObject) || t.isSymbolic() || !path.add(t)) return res;
            FTraitOrObject d = (FTraitOrObject) t;
            List<Provided> own = new ArrayList<Provided>();
            List<Decl> members = d.getASTmembers();
            if (members != null) {
                for (Decl m : members) {
                    if (!(m instanceof FnDecl) || !checkedName(NodeUtil.getName((FnDecl) m))) continue;
                    int self = NodeUtil.selfParameterIndex((FnDecl) m);
                    if (self >= 0) own.add(new Provided((FnDecl) m, self, d));
                }
            }
            for (Provided p : own) add(res, p);
            for (FType s : d.getExtends()) {
                for (List<Provided> l : providedBy(s, path).values()) {
                    for (Provided p : l) {
                        if (inherited(p, own)) add(res, p);
                    }
                }
            }
            path.remove(t);
            provided.put(t, res);
            return res;
        }

        static private void add(Map<String, List<Provided>> res, Provided p) {
            List<Provided> l = res.get(p.name);
            if (l == null) {
                l = new ArrayList<Provided>();
                res.put(p.name, l);
            }
            for (Provided q : l) {
                if (q == p) return;
            }
            l.add(p);
        }

        /**
         * p is not overridden by a declaration of own with the modifier
         * override, and its parameter types but the self parameter's are not
         * those of a declaration of own.
         */
        static private boolean inherited(Provided p, List<Provided> own) {
            for (Provided o : own) {
                if (!o.name.equals(p.name) || o.self != p.self || o.params == null || p.params == null ||
                    o.params.size() != p.params.size()) continue;
                try {
                    boolean below = true;
                    boolean equal = true;
                    for (int k = 0; k < p.params.size(); k++) {
                        if (k == p.self) continue;
                        FType x = p.params.get(k);
                        FType y = o.params.get(k);
                        boolean xy = x.subtypeOf(y);
                        below &= xy;
                        equal &= xy && y.subtypeOf(x);
                    }
                    if (equal) return false;
                    if (below && NodeUtil.getMods(o.decl).isOverride()) return false;
                }
                catch (FortressException ex) {
                    // not known to be overridden
                }
            }
            return true;
        }
    }

    static private boolean checkedName(IdOrOpOrAnonymousName n) {
        if (n instanceof Id) return IdentifierUtil.validId(((Id) n).getText());
        if (n instanceof Op) return NodeUtil.validOp(((Op) n).getText());
        return false;
    }

    /** Neither parameter list is below the other and no pair of their parameter types excludes. */
    static private boolean meetNeeded(Provided a, Provided b) {
        try {
            boolean aBelow = true;
            boolean bBelow = true;
            for (int k = 0; k < a.params.size(); k++) {
                FType p = a.params.get(k);
                FType q = b.params.get(k);
                if (p.excludesOther(q)) return false;
                aBelow &= p.subtypeOf(q);
                bBelow &= q.subtypeOf(p);
            }
            return !aBelow && !bBelow;
        }
        catch (FortressException ex) {
            return false;
        }
    }

    /**
     * Declarations of provided, at a's self position, whose self type is below
     * both declaring types and whose other parameter types are below both of
     * a's and b's, cover the overlap of a's and b's other parameter types; true
     * where the search does not settle.
     */
    static private boolean meetProvided(Provided a, Provided b, List<Provided> provided) {
        int n = a.params.size();
        List<List<FType>> covers = new ArrayList<List<FType>>();
        for (Provided m : provided) {
            if (m.self != a.self || m.params == null || m.params.size() != n) continue;
            boolean below = true;
            try {
                for (int k = 0; below && k < n; k++) {
                    FType t = m.params.get(k);
                    below = t.subtypeOf(a.params.get(k)) && t.subtypeOf(b.params.get(k));
                }
            }
            catch (FortressException ex) {
                below = false;
            }
            if (below) covers.add(m.params);
        }
        if (covers.isEmpty()) return false;
        int[] steps = {OVERLAP_STEPS};
        List<Integer> positions = new ArrayList<Integer>();
        List<List<Set<FType>>> parts = new ArrayList<List<Set<FType>>>();
        long combinations = 1;
        for (int k = 0; k < n; k++) {
            if (k == a.self) continue;
            List<Set<FType>> pk = overlapPieces(a.params.get(k), b.params.get(k), new HashSet<List<FType>>(), steps);
            if (pk == null || pk.isEmpty()) return true;
            positions.add(k);
            parts.add(pk);
            combinations *= pk.size();
            if (combinations > OVERLAP_PARTS) return true;
        }
        int[] index = new int[parts.size()];
        while (true) {
            boolean covered = false;
            for (List<FType> c : covers) {
                boolean inside = true;
                for (int x = 0; inside && x < parts.size(); x++) {
                    inside = someBelow(parts.get(x).get(index[x]), c.get(positions.get(x)));
                }
                if (inside) {
                    covered = true;
                    break;
                }
            }
            if (!covered) return false;
            int x = 0;
            while (x < parts.size() && ++index[x] == parts.get(x).size()) {
                index[x] = 0;
                x++;
            }
            if (x == parts.size()) return true;
        }
    }

    /**
     * Needs an environment to construct its supertype,
     * but otherwise it is never examined.
     *
     * @param within
     */
    public OverloadedFunction(IdOrOpOrAnonymousName fnName, Environment within) {
        super(within);
        this.fnName = fnName;
    }

    public OverloadedFunction(IdOrOpOrAnonymousName fnName, Set<? extends Simple_fcn> ssf, Environment within) {
        this(fnName, within);
        for (Simple_fcn sf : ssf) {
            addOverload(sf);
        }
        finishInitializingSecondPart();
    }

    public void addOverload(SingleFcn fn) {
        //      if (finishedFirst && !fn.getFinished())
        //          throw new IllegalStateException("Any functions added after finishedFirst must have types assigned.");
        addOverload(new Overload(fn));
    }

    public void addOverload(SingleFcn fn, boolean guaranteedOK) {
        //      if (finishedFirst && !fn.getFinished())
        //          throw new IllegalStateException("Any functions added after finishedFirst must have types assigned.");
        addOverload(new Overload(fn, this, guaranteedOK));
    }

    public void addOverloads(OverloadedFunction cls) {
        if (cls == this) return; // Prevents a comodification exception if
        // we import FortressLibrary a second time.

        List<Overload> clso = cls.overloads;
        for (Overload cl : clso) {
            addOverload(cl);
        }
        clso = cls.pendingOverloads;
        try {
            for (Overload cl : clso) {

                addOverload(cl);
            }
        }
        catch (ConcurrentModificationException ex) {
            bug("Whoops, concurrent modification");
        }

    }

    /**
     * Add an overload to the list of overloads. Not Allowed after the
     * overloaded function has been (completely) finished.
     *
     * @param overload
     */
    public void addOverload(Overload overload) {

        if (!finishedSecond) {
            // Reset finishedFirst -- new overloads can appear as side-effect
            // of finishing first overloads.
            finishedFirst = false;
            pendingOverloads.add(overload);
            // InstantiationLock.lastOverload = this;
            // InstantiationLock.lastOverloadThrowable = Useful.backtrace(0, 1000);
        } else {
            // InstantiationLock.L.lock();
            if (debug) System.err.println("Lock " + fnName.stringName());
            finishedFirst = false;
            finishedSecond = false;
            pendingOverloads.add(overload);
            // InstantiationLock.lastOverload = this;
            // InstantiationLock.lastOverloadThrowable = Useful.backtrace(0, 1000);
        }

        if (debug) {
            try {
                DebugletPrintStream ps = DebugletPrintStream.make("OVERLOADS");
                overload.ps = ps;
                System.err.println("add " + ps + " " + overload);
                ps.backtrace().flush();
            } catch (IOException e) {}
        }

    }

    // TODO continue audit of functions in here.
    @Override
    public FValue applyInnerPossiblyGeneric(List<FValue> args) {
        // an overloaded call is chosen without its expected type, an array literal at its default
        EvaluatorBase.takeExpectedResult();
        args = Numerals.pastesAtDefault(args);

        SingleFcn best_f = cache.get(args);

        if (best_f == null) {

            // A numeral's coercion into a type of a program's own may take
            // one numeral and refuse another of the same key (its where
            // clause), so a choice that asked for one is not kept.
            boolean[] ownCoercion = new boolean[1];
            best_f = bestMatch(args, overloads, ownCoercion);

            if (best_f instanceof FunctionalMethod) {
                FunctionalMethod fm = (FunctionalMethod) best_f;
                if (debugMatch) System.err.print("\nRefining functional method " + best_f);
                best_f = fm.getApplicableClosure(args);
            }
            if (best_f instanceof GenericFunctionOrMethod) {
                return bug(errorMsg("overload res yielded generic ", best_f));
            }

            if (debugMatch) System.err.println("Choosing " + best_f + " for args " + args);
            if (!ownCoercion[0]) cache.syncPut(args, best_f);
        }

        return best_f.applyInnerPossiblyGeneric(args);
    }

    /**
     * Returns index of best match for args among the overloaded functions.
     *
     * @throws Error
     */
    public SingleFcn bestMatch(List<FValue> args, List<Overload> someOverloads) throws Error {
        return bestMatch(args, someOverloads, new boolean[1]);
    }

    /**
     * bestMatch; ownCoercion[0] is set where the choice asked whether a
     * numeral converts into a type, not one of the library's number types,
     * that declares a coercion from the numeral's type
     * (Numerals.ownCoercionFrom), an answer that the dispatch cache's key
     * does not hold.
     */
    private SingleFcn bestMatch(List<FValue> args, List<Overload> someOverloads, boolean[] ownCoercion) throws Error {
        if (!finishedSecond && InstantiationLock.L.isHeldByCurrentThread()) bug("Cannot call before 'setFinished()'");

        if (Numerals.anyNumeral(args)) return bestMatchForNumerals(args, someOverloads, ownCoercion);

        SingleFcn best = bestMatchInternal(args, someOverloads, true);
        if (best == null) {
            best = bestMatchWithCoercion(args, someOverloads, ownCoercion);
        }
        if (best == null) {
            // Replay the test for debugging
            // best = bestMatchInternal(args, someOverloads);
            error(errorMsg("Failed to find any matching overload, args = ",
                           Useful.listInParens(args),
                           ", overload = ",
                           this));
        }
        return best;
    }

    /**
     * The best match where some argument is a numeral, read as the checker
     * reads one (Functionals.typedApplicationOfChecked).  A numeral that
     * stands beside a value has the value's type (Numerals.besideValues), so
     * the choice is the one for a value of that type in its place.  The value
     * counts only where the declaration so chosen takes both at one type
     * (atOneType): the 10 of 10^n does not stand at the type of an n that
     * the power takes at AnyIntegral.  Where it does not count, and where no
     * declaration takes the numeral at its type, the next nearest value
     * decides.  Where none does, the numeral goes to the most specific
     * declaration that its own conversion reaches, or else stays at its
     * default, as with no value beside it (bestMatchAtDefaults); so it does
     * where that one type is wider than the value's, as Any, and such a
     * declaration is more specific than the one so chosen.
     */
    private SingleFcn bestMatchForNumerals(List<FValue> args, List<Overload> someOverloads, boolean[] ownCoercion) {
        List<List<Numerals.Beside>> left = Numerals.besideValues(args, ownCoercion);
        FType[] beside;
        SingleFcn atValues;
        while (true) {
            beside = new FType[args.size()];
            boolean any = false;
            boolean more = false;
            for (int i = 0; i < beside.length; i++) {
                if (left.get(i).isEmpty()) continue;
                beside[i] = left.get(i).get(0).type;
                any = true;
                more |= left.get(i).size() > 1;
            }
            atValues = any ? bestMatchPlaced(args, beside, someOverloads, ownCoercion) : null;
            if (atValues == null && !more) return bestMatchAtDefaults(args, someOverloads, ownCoercion);
            boolean settled = atValues != null;
            for (int i = 0; i < beside.length; i++) {
                List<Numerals.Beside> values = left.get(i);
                if (values.isEmpty()) continue;
                if (atValues == null ? values.size() == 1 : atOneType(atValues, i, values.get(0), args.size())) continue;
                values.remove(0);
                settled = false;
            }
            if (settled) break;
        }
        List<FType> chosen = atCall(atValues, args.size());
        if (chosen.size() == args.size()) {
            FType[] rest = beside.clone();
            boolean wider = false;
            for (int i = 0; i < rest.length; i++) {
                if (beside[i] == null || !beside[i].subtypeOf(chosen.get(i)) || chosen.get(i).subtypeOf(beside[i])) continue;
                rest[i] = null;
                wider = true;
            }
            if (wider) {
                SingleFcn own = bestMatchPlaced(args, rest, someOverloads, ownCoercion);
                if (own != null) {
                    FType o = FTypeTuple.make(atCall(own, args.size()));
                    FType c = FTypeTuple.make(chosen);
                    if (o.subtypeOf(c) && !c.subtypeOf(o)) return own;
                }
            }
        }
        return atValues;
    }

    /**
     * Whether f takes the numeral at position i of a call of n arguments and
     * the value v beside it at one type: at two parameters of one type, a
     * type parameter of f's own being the same type only as itself, or at
     * self and at a parameter whose type lies below the trait that declares
     * f, as at =(self, other: T) in Equality[\T\].  The arguments of a
     * varargs parameter whose type is wider than the value's are taken each
     * by itself: print(xs: Any...) relates no two of them.
     */
    private static boolean atOneType(SingleFcn f, int i, Numerals.Beside v, int n) {
        int j = v.at;
        SingleFcn target = Coercions.CoercedCall.targetOf(f);
        String pi = target instanceof NonPrimitive ? ((NonPrimitive) target).ownTypeParameterAt(i) : null;
        String pj = target instanceof NonPrimitive ? ((NonPrimitive) target).ownTypeParameterAt(j) : null;
        if (pi != null || pj != null) return pi != null && pi.equals(pj);
        List<FType> domain = atCall(target, n);
        if (domain.size() != n) return true;
        FType t = domain.get(i), u = domain.get(j);
        List<FType> declared = target.getNormalizedDomain();
        if (hasRest(declared) && Math.max(i, j) >= declared.size() - 1 && v.type.subtypeOf(t) && !t.subtypeOf(v.type)) return false;
        int self = target instanceof FunctionalMethod ? ((FunctionalMethod) target).getSelfParameterIndex() : -1;
        return t.subtypeOf(u) && (u.subtypeOf(t) || self == j) || u.subtypeOf(t) && self == i;
    }

    /**
     * The best match where the numeral args.get(i) stands at the type at[i],
     * and at its default where at[i] is null, as a call that converts args
     * and dispatches again; or null where there is none.  A numeral converts
     * once, from its exact value, into its parameter's type, and into at[i]
     * where that type is wider, as Any.
     */
    private SingleFcn bestMatchPlaced(List<FValue> args, FType[] at, List<Overload> someOverloads, boolean[] ownCoercion) {
        List<FValue> placed = new ArrayList<FValue>(args);
        boolean any = false;
        for (int i = 0; i < at.length; i++) {
            if (at[i] == null) continue;
            placed.set(i, Coercions.coerce(at[i], args.get(i)));
            any = true;
        }
        SingleFcn f;
        try {
            f = Numerals.anyNumeral(placed) ? bestMatchAtDefaults(placed, someOverloads, ownCoercion)
                                            : bestMatch(placed, someOverloads, ownCoercion);
        }
        catch (FortressException none) {
            return null;
        }
        if (!any) return f;
        SingleFcn target = Coercions.CoercedCall.targetOf(f);
        List<FValue> oargs = target.fixupArgCount(args);
        if (oargs == null) return null;
        List<FType> domain = target.getDomain();
        SingleFcn[] coercions = new SingleFcn[oargs.size()];
        FType[] into = new FType[oargs.size()];
        boolean converts = false;
        for (int j = 0; j < oargs.size(); j++) {
            FValue a = oargs.get(j);
            into[j] = Useful.clampedGet(domain, j).deRest();
            FType stands = Numerals.isNumeral(a) && oargs.size() == at.length ? at[j] : null;
            if (stands == null && argsMatchTypes(Collections.singletonList(a), Collections.singletonList(into[j]))) continue;
            if (stands != null && stands.subtypeOf(into[j])) into[j] = stands;
            coercions[j] = Coercions.coercionFor(into[j], a);
            if (coercions[j] == null) return null;
            converts = true;
        }
        return converts ? new Coercions.CoercedCall(target, coercions, into, this) : target;
    }

    /**
     * bestMatchForNumerals with no value beside a numeral that gives it its
     * type.  A declaration fits a numeral as it is where its parameter
     * admits the numeral's default, and the default ranks as no coercion: of
     * the declarations that fit as they are, the most specific.  A numeral
     * goes to the most specific declaration that takes it, by its own
     * conversion if need be: a declaration that only the numerals' own
     * coercions reach, and whose parameter types lie strictly below those of
     * the one that fits as it is, runs in its place (belowByNumerals).  Where
     * the two are not ordered so, the one that the default fits stays.
     * Where none fits as it is, the coercion attempt runs, each
     * numeral converting from its own type; and a tie among the declarations
     * that it finds reads each numeral at its
     * default (inference.tex, "A Numeral Whose Conversions Tie").
     */
    private SingleFcn bestMatchAtDefaults(List<FValue> args, List<Overload> someOverloads, boolean[] ownCoercion) {
        List<FValue> plain = Numerals.plain(args);
        SingleFcn[] decl = new SingleFcn[1];
        SingleFcn[] declAtDefault = new SingleFcn[1];
        SingleFcn best = bestMatchInternal(args, someOverloads, true, decl);
        if (best != null) {
            SingleFcn atDefault = bestMatchInternal(plain, someOverloads, true, declAtDefault);
            if (atDefault != null && atDefault != best) {
                List<FType> bd = best.getDomain();
                List<FType> dd = atDefault.getDomain();
                boolean below = bd.size() == dd.size() && FTypeTuple.make(bd).subtypeOf(FTypeTuple.make(dd)) &&
                                !FTypeTuple.make(dd).subtypeOf(FTypeTuple.make(bd));
                if (!below) {
                    best = atDefault;
                    decl = declAtDefault;
                }
            }
            SingleFcn converted = belowByNumerals(args, someOverloads, best, decl[0], ownCoercion);
            return converted != null ? converted : best;
        }
        try {
            best = bestMatchWithCoercion(args, someOverloads, ownCoercion);
        }
        catch (FortressException tie) {
            try {
                return bestMatch(plain, someOverloads, ownCoercion);
            }
            catch (FortressException ex) {
                throw tie;
            }
        }
        if (best == null) {
            error(errorMsg("Failed to find any matching overload, args = ",
                           Useful.listInParens(args),
                           ", overload = ",
                           this));
        }
        return best;
    }

    /** Whether t is the type of the numeral a's default. */
    private static boolean atDefaultType(FType t, FValue a) {
        return t == Numerals.plain(a).type();
    }

    /**
     * For args with a numeral that asIs takes as they are: the most specific
     * of the overloads that take args only by the numerals' own coercions,
     * every other argument as it is, and whose parameter types lie strictly
     * below those of asIs by subtyping, as a call that converts the numerals
     * and dispatches again; or null where there is none, or no one of them is
     * more specific than the others.  An overload of one tuple parameter that
     * takes the call's arguments as one tuple is read as its elements
     * (atCall), the tuple's numerals converting
     * element by element (conversions-coercions.tex, "Coercions for Tuple and
     * Arrow Types").  None is sought where asIs has each numeral at a
     * parameter of the numeral's default type.  Below a declaration asIsDecl
     * with static parameters of its own, of which asIs is the call's
     * instance, the declared domains are compared.
     */
    private SingleFcn belowByNumerals(List<FValue> args, List<Overload> someOverloads, SingleFcn asIs,
                                      SingleFcn asIsDecl, boolean[] ownCoercion) {
        List<FType> asIsDomain = asIs.getDomain();
        List<FValue> asIsArgs = asIs.fixupArgCount(args);
        if (asIsArgs == null) return null;
        boolean open = false;
        for (int j = 0; j < asIsArgs.size(); j++) {
            FValue a = asIsArgs.get(j);
            FType t = Useful.clampedGet(asIsDomain, j).deRest();
            // at a type parameter of the declaration's own the instance has the numeral's default
            boolean ownParameter = ownGeneric(asIsDecl) && Useful.clampedGet(asIsDecl.getDomain(), j).deRest() != t;
            if (Numerals.isNumeral(a) && (ownParameter || !atDefaultType(t, a))) open = true;
        }
        if (!open) return null;
        List<FType> asIsAtCall = atCall(asIs, args.size());
        FType asIsTuple = FTypeTuple.make(asIsAtCall);
        List<Coercions.CoercedCall> below = new ArrayList<Coercions.CoercedCall>();
        for (Overload o : someOverloads) {
            SingleFcn sfn = o.getFn();
            GenericFunctionOrMethod gsfn = genericOf(sfn);
            if (gsfn != null) {
                try {
                    sfn = EvaluatorBase.inferAndInstantiateGenericFunction(args, gsfn, inferenceEnv(sfn));
                }
                catch (FortressException pe) {
                    continue;
                }
            }
            List<FValue> oargs = sfn.fixupArgCount(args);
            if (oargs == null) continue;
            List<FType> domain = sfn.getDomain();
            List<FType> sfnAtCall = atCall(sfn, args.size());
            if (sfnAtCall.size() != asIsAtCall.size()) continue;
            SingleFcn[] coercions = new SingleFcn[oargs.size()];
            boolean applies = true;
            boolean converts = false;
            for (int j = 0; applies && j < oargs.size(); j++) {
                FType t = Useful.clampedGet(domain, j).deRest();
                FValue a = oargs.get(j);
                if (!argsMatchTypes(Collections.singletonList(a), Collections.singletonList(t))) {
                    boolean tuple = Numerals.hasNumeral(a) && numeralsAlone(t, a);
                    if (!Numerals.isNumeral(a) && !tuple) {
                        applies = false;
                    } else {
                        if (Numerals.ownCoercionFrom(t, a)) ownCoercion[0] = true;
                        // a numeral of the tuple may convert by a program's own coercion,
                        // whose where clause the dispatch cache's key does not hold
                        if (tuple) ownCoercion[0] = true;
                        coercions[j] = Coercions.coercionFor(t, a);
                        applies = coercions[j] != null;
                        converts = true;
                    }
                }
            }
            if (!applies || !converts) continue;
            FType sfnTuple = FTypeTuple.make(sfnAtCall);
            if (ownGeneric(asIsDecl)) {
                if (!memoDeclaredBelow(o.getFn(), sfn, asIsDecl, asIs) || memoDeclaredBelow(asIsDecl, asIs, o.getFn(), sfn)) continue;
            }
            else if (!sfnTuple.subtypeOf(asIsTuple) || asIsTuple.subtypeOf(sfnTuple)) continue;
            below.add(new Coercions.CoercedCall(sfn, coercions, this));
        }
        if (below.isEmpty()) return null;
        if (below.size() == 1) return below.get(0);
        int through = mostSpecificThroughOthers(below);
        return through >= 0 ? below.get(through) : null;
    }

    /**
     * The most specific overload applicable to args without coercion, or null.
     */
    public SingleFcn bestMatchWithoutCoercion(List<FValue> args) {
        return bestMatchInternal(args, overloads, false);
    }

    /**
     * For args that no overload takes without coercion: the most specific of
     * the overloads applicable with coercion, a generic one instantiated by
     * EvaluatorBase.inferAndInstantiateGenericFunction, as a call that
     * converts its arguments first and then dispatches the converted
     * arguments as an ordinary call; or null.  The coercions depend only on
     * the argument types, so the call may be kept in the per-argument-type
     * cache.  It is an error when no one of them is more specific than all
     * the others.  A generic overload whose instance takes args without a
     * coercion is that instance.
     */
    private SingleFcn bestMatchWithCoercion(List<FValue> args, List<Overload> someOverloads, boolean[] ownCoercion) {
        Coercions.CoercedCall best = null;
        int bestAt = -1;
        SingleFcn bestUnconverted = null;
        List<Coercions.CoercedCall> applicable = new ArrayList<Coercions.CoercedCall>();
        List<SingleFcn> unconverted = new ArrayList<SingleFcn>();
        List<SingleFcn> decls = new ArrayList<SingleFcn>();
        List<SingleFcn> insts = new ArrayList<SingleFcn>();
        for (Overload o : someOverloads) {
            SingleFcn sfn = o.getFn();
            GenericFunctionOrMethod gsfn = genericOf(sfn);
            if (gsfn != null) {
                try {
                    sfn = EvaluatorBase.inferAndInstantiateGenericFunction(args, gsfn, inferenceEnv(sfn));
                }
                catch (FortressException pe) {
                    continue;
                }
            }
            List<FValue> oargs = sfn.fixupArgCount(args);
            if (oargs == null) continue;
            List<FType> domain = sfn.getDomain();
            SingleFcn[] coercions = new SingleFcn[oargs.size()];
            boolean applies = true;
            boolean converts = false;
            for (int j = 0; applies && j < oargs.size(); j++) {
                FType t = Useful.clampedGet(domain, j).deRest();
                FValue a = oargs.get(j);
                if (!argsMatchTypes(Collections.singletonList(a), Collections.singletonList(t))) {
                    if (Numerals.isNumeral(a) && Numerals.ownCoercionFrom(t, a)) ownCoercion[0] = true;
                    // a tuple's numerals convert by their values, which its key does not hold
                    if (a instanceof FTuple && Numerals.hasNumeral(a)) ownCoercion[0] = true;
                    coercions[j] = Coercions.coercionFor(t, a);
                    applies = coercions[j] != null;
                    converts = true;
                }
            }
            if (!applies) continue;
            Coercions.CoercedCall c = new Coercions.CoercedCall(sfn, coercions, this);
            applicable.add(c);
            unconverted.add(converts ? null : sfn);
            decls.add(o.getFn());
            insts.add(sfn);
            int at = applicable.size() - 1;
            if (best == null || coercedMoreSpecific(at, bestAt, applicable, decls, insts, args.size())) {
                best = c;
                bestAt = at;
                bestUnconverted = converts ? null : sfn;
            }
        }
        for (int i = 0; i < applicable.size(); i++) {
            if (i != bestAt && !coercedMoreSpecific(bestAt, i, applicable, decls, insts, args.size())) {
                int through = mostSpecificThroughOthers(applicable, decls, insts, args.size());
                if (through >= 0) return unconverted.get(through) != null ? unconverted.get(through) : applicable.get(through);
                return error(errorMsg("Ambiguous coercion, args = ",
                                      Useful.listInParens(args),
                                      ", applicable with coercion = ",
                                      Useful.listInDelimiters("{", applicable, "}")));
            }
        }
        return bestUnconverted != null ? bestUnconverted : best;
    }

    /**
     * The index of the one declaration applicable with coercion that is more
     * specific than each of the others, directly or through others of them:
     * a declaration is more specific than a third when it is more specific
     * than a second that is more specific than the third.  So RR32's + is
     * more specific than AdditiveGroup's abstract + at RR64, which it does
     * not exclude as walk reads exclusion, through RR64's own +.  -1 where
     * there is none or more than one.  Two are compared by coercedMoreSpecific.
     */
    private int mostSpecificThroughOthers(List<Coercions.CoercedCall> applicable, List<SingleFcn> decls,
                                          List<SingleFcn> insts, int arguments) {
        int n = applicable.size();
        boolean[][] below = new boolean[n][n];
        for (int i = 0; i < n; i++)
            for (int j = 0; j < n; j++)
                below[i][j] = i != j && coercedMoreSpecific(i, j, applicable, decls, insts, arguments);
        return mostSpecificThroughOthers(below);
    }

    /**
     * As above, each two compared by their instances' domains alone, one
     * tuple parameter read as its elements, at as many positions as the
     * first has parameters (atCall).
     */
    private static int mostSpecificThroughOthers(List<Coercions.CoercedCall> applicable) {
        int n = applicable.size();
        boolean[][] below = new boolean[n][n];
        for (int i = 0; i < n; i++)
            for (int j = 0; j < n; j++) {
                int k = applicable.get(i).getNormalizedDomain().size();
                below[i][j] = i != j && Coercions.moreSpecific(atCall(applicable.get(i), k), atCall(applicable.get(j), k));
            }
        return mostSpecificThroughOthers(below);
    }

    /**
     * The index of the one of n declarations that is more specific than each
     * of the others, directly or through others of them, where below[i][j]
     * says that the i-th is more specific than the j-th; -1 where there is
     * none or more than one.
     */
    private static int mostSpecificThroughOthers(boolean[][] below) {
        int n = below.length;
        for (int k = 0; k < n; k++)
            for (int i = 0; i < n; i++)
                for (int j = 0; j < n; j++)
                    if (below[i][k] && below[k][j]) below[i][j] = true;
        int found = -1;
        for (int i = 0; i < n; i++) {
            boolean all = true;
            for (int j = 0; j < n; j++) if (j != i && !below[i][j]) all = false;
            if (!all) continue;
            if (found >= 0) return -1;
            found = i;
        }
        return found;
    }

    /**
     * Whether the declaration decls[i], applicable with coercion at its
     * instance insts[i], is more specific than decls[j]: where one of them is
     * an own generic and exactly one declared domain lies inside the other,
     * the inner one, as moreSpecificDeclaration compares declarations
     * applicable without coercion (conversions-coercions.tex, "Coercion
     * Resolution": the most specific declaration among those applicable with
     * coercion); otherwise by the domains of their instances at a call of n
     * arguments, as the call reads them (atCall), compared argument by
     * argument (Coercions.moreSpecific), two dotted methods without static
     * parameters of their own with their receivers first
     * (Overload.MethodOverload.withReceiver), their parameter types as one
     * tuple where they have different numbers of parameters.
     */
    private boolean coercedMoreSpecific(int i, int j, List<Coercions.CoercedCall> applicable,
                                        List<SingleFcn> decls, List<SingleFcn> insts, int n) {
        SingleFcn f = decls.get(i);
        SingleFcn g = decls.get(j);
        if (ownGeneric(f) || ownGeneric(g)) {
            boolean fg = memoDeclaredBelow(f, insts.get(i), g, insts.get(j));
            boolean gf = memoDeclaredBelow(g, insts.get(j), f, insts.get(i));
            if (fg != gf) return fg;
        }
        List<FType> c = atCall(insts.get(i), n);
        List<FType> d = atCall(insts.get(j), n);
        if (plainDottedMethod(f) && plainDottedMethod(g)) {
            if (c.size() != d.size()) {
                c = Collections.singletonList(FTypeTuple.make(c));
                d = Collections.singletonList(FTypeTuple.make(d));
            }
            c = Overload.MethodOverload.withReceiver((MethodClosure) f, c);
            d = Overload.MethodOverload.withReceiver((MethodClosure) g, d);
        }
        return Coercions.moreSpecific(c, d);
    }

    /**
     * The most specific overload applicable to args without coercion, a
     * generic one instantiated by EvaluatorBase.inferByUnification, or null.
     * Overloads are compared by moreSpecificDeclaration, on their declared
     * domains where one of them has static parameters of its own.
     * With reinstantiate, a generic overload chosen is instantiated again by
     * EvaluatorBase.inferAndInstantiateGenericFunction; when that instance
     * converts an argument, the result is a call that converts the arguments
     * and dispatches the converted ones again (convertedCall).
     */
    private SingleFcn bestMatchInternal(List<FValue> args, List<Overload> someOverloads, boolean reinstantiate) {
        return bestMatchInternal(args, someOverloads, reinstantiate, new SingleFcn[1]);
    }

    /** bestMatchInternal; decl[0] is the overload chosen, as it is declared. */
    private SingleFcn bestMatchInternal(List<FValue> args, List<Overload> someOverloads, boolean reinstantiate,
                                        SingleFcn[] decl) {
        SingleFcn best_sfn = null;
        SingleFcn best_decl = null;
        GenericFunctionOrMethod best_generic = null;

        if (debugMatch) {
            System.err.println("Seeking best match for " + args);
        }

        for (Overload o : someOverloads) {
            if (o.getParams() == null) {
                bug(errorMsg("Unfinished overloaded function ", this));
            }
            SingleFcn sfn = o.getFn();

            List<FValue> oargs = args;

            GenericFunctionOrMethod gsfn = genericOf(sfn);
            if (gsfn != null) {
                try {
                    sfn = EvaluatorBase.inferByUnification(oargs, gsfn, inferenceEnv(sfn));
                    if (debugMatch) System.err.println("Inferred from " + gsfn + " to " + sfn);
                }
                catch (FortressException pe) {
                    if (debugMatch) System.err.println("No match for " + gsfn);
                    continue; // No match, means no dice.
                }

            } else if (debugMatch) {
                System.err.println("Trying w/o instantiation: " + sfn);
            }

            oargs = sfn.fixupArgCount(args);

            if (oargs != null && argsMatchTypes(oargs, sfn.getDomain()) &&
                (best_sfn == null || preferredDeclaration(o.getFn(), sfn, best_decl, best_sfn, args.size()))) {
                best_sfn = sfn;
                best_decl = o.getFn();
                best_generic = genericOf(o.getFn());
            }

        }
        decl[0] = best_decl;
        if (reinstantiate && best_generic != null) {
            try {
                best_sfn = EvaluatorBase.inferAndInstantiateGenericFunction(args, best_generic, inferenceEnv(best_decl));
                best_sfn = convertedCall(best_sfn, args);
            }
            catch (FortressException pe) {
                // the instance chosen stands
            }
        }
        return best_sfn;
    }

    /**
     * The generic declaration whose instance a call of the overload f writing
     * no static argument infers: f itself, or the generic method of which f
     * is the symbolic instance that an object holds; null otherwise.
     */
    private static GenericFunctionOrMethod genericOf(SingleFcn f) {
        if (f instanceof GenericFunctionOrMethod) return (GenericFunctionOrMethod) f;
        if (DottedMethodApplication.isSymbolicInstance(f)) return ((MethodInstance) f).getGenerator();
        return null;
    }

    /** The environment in which genericOf(f) is inferred. */
    private static Environment inferenceEnv(SingleFcn f) {
        if (f instanceof GenericFunctionOrMethod) return ((GenericFunctionOrMethod) f).getWithin();
        return ((MethodInstance) f).getGenerator().evaluationEnv;
    }

    /**
     * Whether a call of n arguments should prefer the declaration f,
     * applicable at its instance inf, to g, applicable at ing.  When one of
     * them is the symbolic instance of a generic dotted method and exactly one
     * of their declared domains lies inside the other, the inner one;
     * otherwise as moreSpecificDeclaration decides.
     */
    private boolean preferredDeclaration(SingleFcn f, SingleFcn inf, SingleFcn g, SingleFcn ing, int n) {
        if (DottedMethodApplication.isSymbolicInstance(f) || DottedMethodApplication.isSymbolicInstance(g)) {
            boolean fg = methodDeclaredBelow(f, g);
            boolean gf = methodDeclaredBelow(g, f);
            if (fg != gf) return fg;
        }
        return moreSpecificDeclaration(f, inf, g, ing, n);
    }

    private final Map<List<SingleFcn>, Boolean> methodDeclaredBelowMemo =
            Collections.synchronizedMap(new HashMap<List<SingleFcn>, Boolean>());

    /**
     * The declared domain of the method f lies strictly inside that of the
     * method g (methodDeclaredBelow).
     */
    boolean declaredStrictlyBelow(SingleFcn f, SingleFcn g) {
        return methodDeclaredBelow(f, g) && !methodDeclaredBelow(g, f);
    }

    /**
     * The declared domain of the method f lies inside that of the method g:
     * when g is the symbolic instance of a generic dotted method, some
     * instance of its generic method holds f's declared domain, as walk's
     * inference finds it from values that carry only those types; otherwise
     * f's declared domain is a subtype of g's.  A symbolic instance's domain
     * is its declared domain, each static parameter standing for itself.
     */
    private boolean methodDeclaredBelow(SingleFcn f, SingleFcn g) {
        List<SingleFcn> key = Useful.<SingleFcn>list(f, g);
        Boolean b = methodDeclaredBelowMemo.get(key);
        if (b == null) {
            b = Boolean.FALSE;
            try {
                List<FType> df = f.getDomain();
                List<FType> dg = g.getDomain();
                if (DottedMethodApplication.isSymbolicInstance(g)) {
                    List<FValue> dummies = new ArrayList<FValue>(df.size());
                    for (FType t : df) dummies.add(new TypeOnly(t.deRest()));
                    dg = EvaluatorBase.inferByUnification(dummies, genericOf(g), inferenceEnv(g)).getDomain();
                }
                b = FTypeTuple.make(df).subtypeOf(FTypeTuple.make(dg));
            }
            catch (FortressException ex) {
                // no instance of g holds f's declared domain
            }
            catch (EmptyLatticeIntervalError ex) {
                // no instance of g holds f's declared domain
            }
            methodDeclaredBelowMemo.put(key, b);
        }
        return b;
    }

    /**
     * The instance inst itself when it takes args without a coercion, or when
     * this is an overloaded method; otherwise a call that converts args to
     * inst's domain and dispatches the converted arguments again, so that
     * they reach the most specific overload that fits them.  inst also stands
     * when some converted argument has no coercion that coercionFor finds.
     */
    private SingleFcn convertedCall(SingleFcn inst, List<FValue> args) {
        if (this instanceof OverloadedMethod) return inst;
        List<FValue> oargs = inst.fixupArgCount(args);
        if (oargs == null) return inst;
        List<FType> domain = inst.getDomain();
        SingleFcn[] coercions = new SingleFcn[oargs.size()];
        boolean converts = false;
        for (int j = 0; j < oargs.size(); j++) {
            FType t = Useful.clampedGet(domain, j).deRest();
            FValue a = oargs.get(j);
            if (!argsMatchTypes(Collections.singletonList(a), Collections.singletonList(t))) {
                coercions[j] = Coercions.coercionFor(t, a);
                if (coercions[j] == null) return inst;
                converts = true;
            }
        }
        return converts ? new Coercions.CoercedCall(inst, coercions, this) : inst;
    }

    /**
     * A declaration whose own static parameters a call's arguments
     * instantiate: a generic function or constructor, or a functional method
     * with static parameters of its own in a trait or object that has none.
     * A functional method of a generic trait or object is instantiated from
     * its self argument and compared on the instance a call makes; so is a
     * generic dotted method here, which preferredDeclaration compares on its
     * declared domain where exactly one of two declared domains lies inside
     * the other.
     */
    static boolean ownGeneric(SingleFcn f) {
        return f instanceof GenericFunctionOrConstructor && !(f instanceof GenericFunctionalMethod);
    }

    /**
     * The domain f is compared on: an own generic's declared parameter types,
     * each type parameter standing for itself with its bounds as its
     * supertypes; otherwise the domain of inst, the instance a call made.
     */
    private static List<FType> declaredDomain(SingleFcn f, SingleFcn inst, boolean normalized) {
        SingleFcn d = ownGeneric(f) || inst == null ? f : inst;
        return normalized ? d.getNormalizedDomain() : d.getDomain();
    }

    /**
     * A value that carries a type and nothing else, for finding an instance
     * of a generic declaration from declared types.
     */
    private static final class TypeOnly extends FValue {
        private final FType t;

        TypeOnly(FType t) {
            this.t = t;
        }

        public FType type() {
            return t;
        }

        public boolean seqv(FValue other) {
            return this == other;
        }

        public String getString() {
            return "<" + t + ">";
        }
    }

    /**
     * An instance of the own generic g whose domain holds the types ts, as
     * walk's inference finds it from values that carry only those types, and
     * at which g's own where clause holds (withinWhere); or null.
     */
    static SingleFcn instanceHolding(SingleFcn g, List<FType> ts, boolean normalized) {
        GenericFunctionOrMethod gg = (GenericFunctionOrMethod) g;
        List<FValue> dummies = new ArrayList<FValue>(ts.size());
        for (FType t : ts) dummies.add(new TypeOnly(t.deRest()));
        try {
            SingleFcn inst = EvaluatorBase.inferByUnification(dummies, gg, gg.getWithin());
            List<FType> d = normalized ? inst.getNormalizedDomain() : inst.getDomain();
            return FTypeTuple.make(ts).subtypeOf(FTypeTuple.make(d)) ? withinWhere(gg, inst) : null;
        }
        catch (FortressException ex) {
            return null;
        }
        catch (EmptyLatticeIntervalError ex) {
            return null;
        }
    }

    /**
     * inst, an instance of the generic function or method g, where each
     * constraint "T extends S" of g's own where clause holds at inst's static
     * arguments, a symbolic one read by its bounds, since the clause bounds
     * g's static parameters as a bound in its header does; else null.  A
     * clause that introduces variables of its own, or a bound that cannot be
     * evaluated, is not read.
     */
    static private SingleFcn withinWhere(GenericFunctionOrMethod g, SingleFcn inst) {
        if (!(g instanceof FGenericFunction || g instanceof GenericMethod) || !(inst instanceof FunctionClosure)) return inst;
        Option<WhereClause> where = g instanceof GenericMethod ? NodeUtil.getWhereClause(((GenericMethod) g).getDef())
                                    : NodeUtil.getWhereClause(((FGenericFunction) g).getFnDecl());
        if (where.isNone() || !where.unwrap().getBindings().isEmpty()) return inst;
        List<FType> args = ((FunctionClosure) inst).instArgs;
        List<StaticParam> params = g.getStaticParams();
        if (args == null || args.size() != params.size()) return inst;
        try {
            EvalType et = new EvalType(((FunctionClosure) inst).getEvalEnv());
            for (WhereConstraint w : where.unwrap().getConstraints()) {
                if (!(w instanceof WhereExtends)) continue;
                WhereExtends we = (WhereExtends) w;
                String n = NodeUtil.nameString(we.getName());
                for (int i = 0; i < params.size(); i++) {
                    if (!NodeUtil.isTypeParam(params.get(i)) || !NodeUtil.getName(params.get(i)).equals(n)) continue;
                    for (BaseType st : we.getSupers()) {
                        if (!args.get(i).subtypeOf(et.evalType(st))) return null;
                    }
                }
            }
        }
        catch (FortressException ex) {
            return inst;
        }
        return inst;
    }

    /**
     * The declared domain of f lies inside that of g: when g is an own
     * generic, some instance of g holds f's declared domain; otherwise f's
     * domain is a subtype of g's.  inf and ing are the instances a call made,
     * read for a declaration that is not an own generic.
     */
    static boolean declaredBelow(SingleFcn f, SingleFcn inf, SingleFcn g, SingleFcn ing, boolean normalized) {
        try {
            List<FType> df = declaredDomain(f, inf, normalized);
            if (ownGeneric(g)) return instanceHolding(g, df, normalized) != null;
            return FTypeTuple.make(df).subtypeOf(FTypeTuple.make(declaredDomain(g, ing, normalized)));
        }
        catch (FortressException ex) {
            return false;
        }
    }

    private final Map<List<SingleFcn>, Boolean> declaredBelowMemo =
            Collections.synchronizedMap(new HashMap<List<SingleFcn>, Boolean>());

    /**
     * Whether a call of n arguments should prefer the declaration f,
     * applicable at its instance inf, to g, applicable at ing.  When one of
     * them is an own generic and exactly one declared domain lies inside the
     * other, the inner one; otherwise the instance with the more specific
     * domain, as for two plain declarations, each domain read at the call
     * (atCall).  Without arguments, a field's getter to a setter of its name
     * whose parameter type holds () (Constructor.setterBesideGetter).
     */
    private boolean moreSpecificDeclaration(SingleFcn f, SingleFcn inf, SingleFcn g, SingleFcn ing, int n) {
        if (ownGeneric(f) || ownGeneric(g)) {
            boolean fg = memoDeclaredBelow(f, inf, g, ing);
            boolean gf = memoDeclaredBelow(g, ing, f, inf);
            if (fg != gf) return fg;
        }
        boolean receivers = plainDottedMethod(f) && plainDottedMethod(g);
        if (receivers && n == 0) {
            if (Constructor.setterBesideGetter((MethodClosure) g, (MethodClosure) f)) return true;
            if (Constructor.setterBesideGetter((MethodClosure) f, (MethodClosure) g)) return false;
        }
        return FTypeTuple.moreSpecificThan(atCall(f, inf, n, receivers), atCall(g, ing, n, receivers));
    }

    /**
     * The parameter types of the declaration f, applicable at its instance
     * inf, as a call of n arguments compares them with another declaration's,
     * as one tuple type: one tuple parameter as its elements, a varargs
     * parameter at its expansion to the call's arguments (overloading.tex,
     * "Applicability for Functionals with Varargs and Keyword Parameters");
     * with receiver, a dotted method's receiver first and its parameter type,
     * the tuple of those, second (Overload.MethodOverload.withReceiver), so
     * that a method of one parameter that takes the call's arguments as one
     * tuple compares with a method of as many parameters as there are
     * arguments (overloading.tex, "Applicability to Dotted Method Calls").
     */
    private static List<FType> atCall(SingleFcn f, SingleFcn inf, int n, boolean receiver) {
        List<FType> d = atCall(inf, n);
        if (!receiver) return d;
        return Overload.MethodOverload.withReceiver((MethodClosure) f, Collections.singletonList(FTypeTuple.make(d)));
    }

    /**
     * The parameter types of the declaration or instance inf at a call of n
     * arguments: one tuple parameter as its elements, a varargs parameter
     * repeated to the call's arguments.
     */
    private static List<FType> atCall(SingleFcn inf, int n) {
        List<FType> d = inf.getNormalizedDomain();
        return hasRest(d) ? expansion(d, n) : d;
    }

    /**
     * f is a dotted method without static parameters of its own, which a
     * call compares with another such method with their receivers read
     * (atCall), as the load check reads them (Overload.MethodOverload).
     */
    static boolean plainDottedMethod(SingleFcn f) {
        return Overload.MethodOverload.dotted(f) && !(f instanceof MethodInstance) && !(f instanceof GenericFunctionOrMethod);
    }

    private boolean memoDeclaredBelow(SingleFcn f, SingleFcn inf, SingleFcn g, SingleFcn ing) {
        if (!stableDomain(f) || !stableDomain(g)) return declaredBelow(f, inf, g, ing, false);
        List<SingleFcn> key = Useful.<SingleFcn>list(f, g);
        Boolean b = declaredBelowMemo.get(key);
        if (b == null) {
            b = declaredBelow(f, inf, g, ing, false);
            declaredBelowMemo.put(key, b);
        }
        return b;
    }

    /**
     * The domain the comparison reads for f does not depend on the instance
     * a call made.
     */
    private static boolean stableDomain(SingleFcn f) {
        return ownGeneric(f) || !(f instanceof GenericFunctionOrMethod) && !(f instanceof FunctionalMethod);
    }

    /**
     * @param args
     * @param args_len
     * @param i
     * @param o
     * @return
     */
    // private boolean argsMatchTypes(List<FValue> args, Overload o) {
    //     List<FType> l = o.getParams();
    //     return argsMatchTypes(args, l);
    // }

    public static boolean argsMatchTypes(List<FValue> args, List<FType> l) {
        for (int j = 0; j < args.size(); j++) {
            FValue a = args.get(j);
            FType t = Useful.clampedGet(l, j).deRest();
            try {
                if (!t.typeMatch(a) && !Numerals.fitsAsIs(t, a)) {
                    return false;
                }
            }
            catch (FortressException e) {
                return false;
            }
        }
        return true;
    }

    /**
     * The tuple v reaches the tuple type t by its numerals' own coercions
     * alone, as belowByNumerals takes a call's arguments: each element that t
     * does not take as it is is a numeral, or a tuple that reaches its element
     * type so; a value's coercion never changes the declaration that runs
     * (P-46).
     */
    private static boolean numeralsAlone(FType t, FValue v) {
        if (!(t instanceof FTypeTuple) || !(v instanceof FTuple)) return false;
        List<FType> types = ((FTypeTuple) t).getTypes();
        List<FValue> vals = ((FTuple) v).getVals();
        if (types.size() != vals.size()) return false;
        for (int j = 0; j < vals.size(); j++) {
            FValue e = vals.get(j);
            if (!Numerals.isNumeral(e) && !argsMatchTypes(Collections.singletonList(e), Collections.singletonList(types.get(j))) &&
                !numeralsAlone(types.get(j), e)) return false;
        }
        return true;
    }

    /**
     * @return Returns the overloads.
     */
    public List<Overload> getOverloads() {
        return overloads;
    }

    /**
     * The overloads, with those added and not yet checked: a trait's or an
     * object's generic methods of one name stay unchecked in its members, as
     * their parameter types name their own static parameters, and an object
     * takes each as its instance at symbolic static arguments (Constructor).
     */
    List<Overload> getOverloadsAndPending() {
        if (pendingOverloads.isEmpty()) return overloads;
        List<Overload> l = new ArrayList<Overload>(overloads);
        l.addAll(pendingOverloads);
        return l;
    }

    /**
     * To be used for those overloaded functions that are
     * "correct by construction" and do not require the
     * very exciting overload consistency test.
     */
    public void bless() {
        if (finishedSecond) return;
        finishedSecond = true;
        finishedFirst = true;
        if (debug) System.err.println("Unlock " + fnName.stringName());
    }

    /* This code gives overloaded functions the interface of a set of generic
     * functions.
     *
     */

    private class Factory implements Factory1P<List<FType>, Fcn, HasAt> {

        /**
         * The overloaded function at the static arguments args that a call
         * writes: the instance at args of each generic declaration whose
         * static parameters take them; of a generic trait's or object's
         * functional method with static parameters of its own, the instance
         * at args of those alone (ownArgsInstance), where no instance of the
         * same declaration at an instance of the trait takes args.  Of two
         * instances whose domains are equal at args, one whose declaration's
         * bounds args meet (boundsHold) stands alone beside one whose bounds
         * they do not, as a declaration with static parameters is applicable
         * only at an instance whose static arguments satisfy their bounds
         * (P-45), and otherwise the one whose declaration's declared domain
         * lies strictly inside the other's, as the most specific declaration
         * runs.  An instance whose domain no other shares stays, its bounds
         * unread, as a generic function's instance reads none.  One instance
         * is answered as itself, several as an overloaded function that
         * chooses among them by the call's arguments.
         */
        public Fcn make(List<FType> args, HasAt location) {
            List<SingleFcn> instances = new ArrayList<SingleFcn>();
            List<SingleFcn> declared = new ArrayList<SingleFcn>();
            List<Boolean> bounded = new ArrayList<Boolean>();
            List<GenericFunctionalMethod> ownOnly = new ArrayList<GenericFunctionalMethod>();

            for (Overload ol : getOverloads()) {
                SingleFcn sfcn = ol.getFn();
                if (!(sfcn instanceof GenericFunctionOrMethod)) continue;
                GenericFunctionOrMethod gf = (GenericFunctionOrMethod) sfcn;
                if (compatible(args, gf.getStaticParams())) {
                    instances.add(gf.typeApply(args, location));
                    declared.add(sfcn);
                    bounded.add(Boolean.valueOf(boundsHold(gf, args, location)));
                } else if (sfcn instanceof GenericFunctionalMethod) {
                    ownOnly.add((GenericFunctionalMethod) sfcn);
                }
            }
            for (GenericFunctionalMethod gfm : ownOnly) {
                boolean taken = false;
                for (SingleFcn d : declared) {
                    taken |= d instanceof FGenericFunction && ((FGenericFunction) d).getFnDecl() == gfm.getFnDecl();
                }
                if (taken) continue;
                SingleFcn tf = ownArgsInstance(gfm, args, location);
                if (tf == null) continue;
                instances.add(tf);
                declared.add(gfm);
                bounded.add(Boolean.TRUE);
            }

            List<SingleFcn> kept = new ArrayList<SingleFcn>();
            for (int i = 0; i < instances.size(); i++) {
                boolean outer = false;
                for (int j = 0; j < instances.size() && !outer; j++) {
                    if (j == i || !sameInstanceDomain(instances.get(i), instances.get(j))) continue;
                    boolean bi = bounded.get(i).booleanValue();
                    boolean bj = bounded.get(j).booleanValue();
                    outer = bj && !bi || bj == bi && declaredStrictlyInside(declared.get(j), declared.get(i));
                }
                if (!outer) kept.add(instances.get(i));
            }
            if (kept.size() == 1) return kept.get(0);
            if (kept.size() > 1) {
                OverloadedFunction of = new OverloadedFunction(getFnName(), getWithin());
                for (SingleFcn tf : kept) of.addOverload(tf);
                of.finishInitializing();
                return of;
            }
            return error(location, errorMsg("No matches for instantiation of overloaded function ",
                                            OverloadedFunction.this,
                                            " with ",
                                            Useful.listInParens(args)));
        }
    }

    /**
     * The static arguments args meet the bounds that the generic declaration
     * g declares for its type parameters, in its header and in its own where
     * clause, which bounds them as its header does (P-151), each bound read
     * with g's static parameters at args.  A bound that cannot be evaluated,
     * a symbolic argument and a where clause that introduces variables of its
     * own are taken as met.
     */
    static private boolean boundsHold(GenericFunctionOrMethod g, List<FType> args, HasAt site) {
        if (!(g instanceof FGenericFunction)) return true;
        FGenericFunction gf = (FGenericFunction) g;
        List<StaticParam> params = gf.getStaticParams();
        if (params.size() != args.size() || FType.anyAreSymbolic(args)) return true;
        try {
            Environment env = gf.getEnv().extendAt(site);
            EvalType.bindGenericParameters(params, args, env, site, gf.getFnDecl());
            env.bless();
            EvalType et = new EvalType(env);
            for (int i = 0; i < params.size(); i++) {
                StaticParam p = params.get(i);
                if (!NodeUtil.isTypeParam(p)) continue;
                for (Type b : p.getExtendsClause()) {
                    if (!args.get(i).subtypeOf(et.evalType(b))) return false;
                }
            }
            Option<WhereClause> where = gf.getWhere();
            if (where.isNone() || !where.unwrap().getBindings().isEmpty()) return true;
            for (WhereConstraint w : where.unwrap().getConstraints()) {
                if (!(w instanceof WhereExtends)) continue;
                WhereExtends we = (WhereExtends) w;
                String n = NodeUtil.nameString(we.getName());
                for (int i = 0; i < params.size(); i++) {
                    if (!NodeUtil.isTypeParam(params.get(i)) || !NodeUtil.getName(params.get(i)).equals(n)) continue;
                    for (BaseType st : we.getSupers()) {
                        if (!args.get(i).subtypeOf(et.evalType(st))) return false;
                    }
                }
            }
        }
        catch (FortressException ex) {
            return true;
        }
        return true;
    }

    /**
     * The instance of the functional method gfm of a generic trait or object,
     * which declares static parameters of its own, at a call that writes
     * args, the static arguments of the method's own static parameters
     * alone: the written arguments instantiate the method's own static
     * parameters (Specification/basic/overloading.tex, section
     * "Applicability to Named Functional Calls"), and the receiver fixes the
     * trait's, which stay symbolic here.  The instance invokes the
     * receiver's method at args (GenericFunctionalMethod.OwnClosure).  Null
     * where args do not fit the method's own static parameters.
     */
    static private SingleFcn ownArgsInstance(GenericFunctionalMethod gfm, List<FType> args, HasAt location) {
        List<StaticParam> own = NodeUtil.getStaticParams(gfm.getFnDecl());
        if (own.isEmpty() || !compatible(args, own)) return null;
        Simple_fcn sym = gfm.getSymbolic();
        if (!(sym instanceof FunctionClosure) || ((FunctionClosure) sym).instArgs == null) return null;
        List<FType> symArgs = ((FunctionClosure) sym).instArgs;
        int k = symArgs.size() - own.size();
        if (k < 0) return null;
        List<FType> traitArgs = new ArrayList<FType>(symArgs.subList(0, k));
        List<FType> instArgs = new ArrayList<FType>(traitArgs);
        instArgs.addAll(args);
        Environment clenv = gfm.getEnv().extendAt(location);
        EvalType.bindGenericParameters(gfm.getStaticParams(), instArgs, clenv, location, gfm.getFnDecl());
        FTraitOrObjectOrGeneric self = gfm.getSelfParameterTypeAsGeneric().make(traitArgs, gfm.getFnDecl());
        FunctionalMethod cl = new GenericFunctionalMethod.OwnClosure(clenv, gfm.getFnDecl(), instArgs, args,
                                                                     gfm.getSelfParameterIndex(), self);
        cl.finishInitializing();
        return cl;
    }

    /** The domains of the two instances are equal. */
    static private boolean sameInstanceDomain(SingleFcn f, SingleFcn g) {
        try {
            FType df = FTypeTuple.make(f.getDomain());
            FType dg = FTypeTuple.make(g.getDomain());
            return df.subtypeOf(dg) && dg.subtypeOf(df);
        }
        catch (FortressException ex) {
            return false;
        }
    }

    /**
     * The declared domain of f lies strictly inside that of g, each an own
     * generic, whose declared domain is read over its own instances, or a
     * declaration without static parameters (declaredInside).  Each domain
     * is one type, the tuple of the parameter types, so the two may have
     * different numbers of parameters: () lies inside Any.
     */
    static private boolean declaredStrictlyInside(SingleFcn f, SingleFcn g) {
        if (!(ownGeneric(f) || !(f instanceof GenericFunctionOrMethod))
            || !(ownGeneric(g) || !(g instanceof GenericFunctionOrMethod))) return false;
        List<FType> df = f.getNormalizedDomain();
        List<FType> dg = g.getNormalizedDomain();
        if (hasRest(df) || hasRest(dg)) return false;
        try {
            return declaredInside(df, g, dg) && !declaredInside(dg, f, df);
        }
        catch (FortressException ex) {
            return false;
        }
    }

    Memo1P<List<FType>, Fcn, HasAt> memo = new Memo1P<List<FType>, Fcn, HasAt>(new Factory());

    public Fcn make(List<FType> l, HasAt location) {
        return memo.make(l, location);
    }


    public static boolean compatible(List<FType> args, List<StaticParam> val) {
        if (args.size() != val.size()) return false;
        for (int i = 0; i < args.size(); i++) {
            // TODO need to make this check more comprehensive and detailed.
            FType a = args.get(i);
            StaticParam p = val.get(i);
            if (NodeUtil.isTypeParam(p)) {
                if (a instanceof FTypeNat) return false;
            } else if (NodeUtil.isIntParam(p)) {
                if (!(a instanceof FTypeNat)) return false;
            }
        }
        return true;
    }

    public Fcn typeApply(List<StaticArg> args, Environment e, HasAt location) {
        EvalType et = new EvalType(e);
        // TODO Can combine these two functions if we enhance the memo and factory
        // to pass two parameters instead of one.
        ArrayList<FType> argValues = et.forStaticArgList(args);

        return typeApply(argValues, location);
    }

    /**
     * Same as typeApply, but with the types evaluated already.
     *
     * @param args
     * @param e
     * @param within
     * @param argValues
     * @return
     * @throws ProgramError
     */
    Fcn typeApply(List<FType> argValues, HasAt location) throws ProgramError {
        // Need to filter for matching generics in the overloaded type.
        return make(argValues, location);
    }


    /** The type that type() last answered for the overloads' type it was built from. */
    private volatile FType[] typeWithGenerics;

    /**
     * The type of the overloaded function as a value: the types of all its
     * overloads, those with static parameters included, so that a place of
     * arrow type that one of them can be received at receives the function.
     * The value stays the whole overloaded function, and each application
     * chooses a declaration by its arguments, as a direct call does.
     */
    @Override
    public FType type() {
        FType plain = super.type();
        if (plain == null || !needsInference) return plain;
        FType[] known = typeWithGenerics;
        if (known == null || known[0] != plain) {
            List<FType> all = new ArrayList<FType>();
            for (Overload o : getOverloads()) {
                FType ty = o.getFn().type();
                if (ty != null) all.add(ty);
            }
            known = new FType[]{plain, FTypeOverloadedArrow.make(all)};
            typeWithGenerics = known;
        }
        return known[1];
    }

}
