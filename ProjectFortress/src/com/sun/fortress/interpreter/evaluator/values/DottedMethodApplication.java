/*******************************************************************************
    Copyright 2008,2010, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

 ******************************************************************************/

package com.sun.fortress.interpreter.evaluator.values;

import com.sun.fortress.exceptions.FortressException;
import static com.sun.fortress.exceptions.ProgramError.error;
import static com.sun.fortress.exceptions.ProgramError.errorMsg;
import com.sun.fortress.interpreter.evaluator.Environment;
import com.sun.fortress.interpreter.evaluator.EvalType;
import com.sun.fortress.interpreter.evaluator.EvaluatorBase;
import com.sun.fortress.interpreter.evaluator.types.FType;
import com.sun.fortress.interpreter.evaluator.types.FTypeTrait;
import com.sun.fortress.interpreter.evaluator.types.FTypeTuple;
import com.sun.fortress.nodes.IdOrOpOrAnonymousName;
import com.sun.fortress.nodes.StaticArg;
import com.sun.fortress.nodes.StaticParam;
import com.sun.fortress.nodes.Type;
import com.sun.fortress.nodes_util.NodeUtil;
import com.sun.fortress.useful.HasAt;

import java.util.ArrayList;
import java.util.List;

/**
 * A DottedMethodApplication is produced when a FieldRef occurs in
 * a loosely juxtaposed context.  It simply packages up self along with
 * with the method closure, permitting them to be applied to arguments
 * as if they were an ordinary function closure.
 */
public final class DottedMethodApplication extends Fcn {

    private final Method cl;
    private final FObject self;

    private DottedMethodApplication(FObject self, Method cl, Environment selfEnv) {
        super(selfEnv);
        this.cl = cl;
        this.self = self;
    }

    /**
     * This factory does the work necessary to deal with AsIf
     * receivers, and the DottedMethodApplication the results
     * packages up the required information that results (most
     * importantly the receiver, self, and the method closure cl).
     * It has been written in a fairly general way in order to permit
     * it to represent arbitrary method applications encountered
     * during Evaluation.
     */
    public static DottedMethodApplication make(FValue receiver, String prettyName, String mname) {
        // Step 1: determine self (modulo AsIf), make sure it's an object,
        //    and simultaneously determine the selfEnv for errors.
        // TODO Need to distinguish between public/private
        // methods/fields
        //  (actually this is properly the duty of static analysis).
        Environment selfEnv;
        FObject self;
        FValue cl;
        if (receiver instanceof FObject) {
            self = (FObject) receiver;
            selfEnv = self.getSelfEnv();
            cl = selfEnv.getLeafValueNull(mname); // leaf
        } else {
            // fobj instanceof FAsIf, nontrivial type().  Since
            // getMembers() on traits only returns the immediately
            // defined methods and fields, we need to walk the
            // transitive extends hierarchy in order to find the
            // method we're looking for.  Open question: Is this right
            // or sufficient?  What happens if multiple overloadings
            // of given method are obtained from different
            // supertraits---will we actually get an overloaded method
            // closure, or will the world simply break?

            FValue selfVal = receiver.getValue();
            if (!(selfVal instanceof FObject)) {
                return error(errorMsg("Non-object receiver ", receiver, " trying to invoke method ", prettyName));
            }
            self = (FObject) selfVal;
            FType rtype = receiver.type();
            if (rtype instanceof FTypeTrait) {
                cl = null;
                selfEnv = null;
                FTypeTrait tr = (FTypeTrait) rtype;
                // A trait does not have a method whose condition fails at its static
                // arguments: a type above it may have the name.  Where none does, the
                // call is refused by the first such method.
                FValue unmet = null;
                Environment unmetEnv = null;
                for (FType t : tr.getTransitiveExtends()) {
                    if (!(t instanceof FTypeTrait)) continue;
                    selfEnv = ((FTypeTrait) t).getMembers();
                    cl = selfEnv.getLeafValueNull(mname); // leaf
                    if (cl != null && isUnmet(cl)) {
                        if (unmet == null) {
                            unmet = cl;
                            unmetEnv = selfEnv;
                        }
                        cl = null;
                    }
                    if (cl != null) break;
                }
                if (cl == null && unmet != null) {
                    cl = unmet;
                    selfEnv = unmetEnv;
                }
                if (cl == null) {
                    // We're going to fail; set selfEnv to root of search.
                    selfEnv = tr.getMembers();
                } else if (cl instanceof OverloadedFunction && !(cl instanceof Method)) {
                    cl = asMethodOverloads((OverloadedFunction) cl, mname, selfEnv);
                }
            } else {
                selfEnv = self.getSelfEnv();
                cl = selfEnv.getLeafValueNull(mname); // leaf
            }
        }
        // Step 2: validate the closure we obtained.
        if (cl == null) {
            return error(errorMsg("Cannot find definition for method ", prettyName, " given receiver ", receiver));
        } else if (!(cl instanceof Method && cl instanceof Fcn)) {
            return error(errorMsg("Unexpected method value ",
                                  cl.toString(),
                                  " when invoking method ",
                                  prettyName,
                                  " given receiver ",
                                  receiver));
        }
        // Step 4: package it all up into a DottedMethodApplication.
        return new DottedMethodApplication(self, ((Method) cl), selfEnv);
    }

    /** The condition of the method that a trait's members hold as cl, or of each of its overloads, fails at the trait. */
    private static boolean isUnmet(FValue cl) {
        if (cl instanceof OverloadedFunction) {
            ((OverloadedFunction) cl).finishInitializing();
            return ((OverloadedFunction) cl).getOverloads().isEmpty();
        }
        return cl instanceof SingleFcn && FunctionClosure.isUnmet((SingleFcn) cl);
    }

    /**
     * A trait's members hold an overloaded method name as an
     * OverloadedFunction.  Under a type assumption the trait's overloads
     * are the candidates, so they are gathered into an OverloadedMethod,
     * which chooses among them by the arguments, assumed ones at their
     * assumed types.  If an overload is not a method closure, of is
     * returned as it is.
     */
    private static FValue asMethodOverloads(OverloadedFunction of, String mname, Environment selfEnv) {
        of.finishInitializing();
        OverloadedMethod om = new OverloadedMethod(mname, selfEnv);
        for (Overload o : of.getOverloads()) {
            SingleFcn fn = o.getFn();
            if (!(fn instanceof MethodClosure)) return of;
            om.addOverload(fn);
        }
        om.bless();
        return om;
    }

    /**
     * Perform a full method invocation.
     */
    public static FValue invokeMethod(FValue receiver, String prettyName, String mname, List<FValue> args) {
        DottedMethodApplication app = DottedMethodApplication.make(receiver, prettyName, mname);
        return app.applyToArgs(args);
    }

    public DottedMethodApplication typeApply(List<StaticArg> sargs, Environment envForInference, HasAt site) {
        Method _cl = getMethod();
        FObject self = getSelf();
        Environment selfEnv = getWithin();

        if (_cl instanceof OverloadedMethod) {
            Method m = genericOverloadsAt((OverloadedMethod) _cl, sargs, envForInference, site);
            return new DottedMethodApplication(self, m, selfEnv);
        } else if (_cl instanceof MethodInstance) {
            // What gets retrieved is the symbolic instantiation of
            // the generic method.
            // This is ever-so-slightly wrong -- we need to not
            // create an "instance"
            // if the parameters are non-symbolic.
            GenericMethod gm = ((MethodInstance) _cl).getGenerator();
            List<FType> argValues = new EvalType(envForInference).forStaticArgList(sargs);
            if (argValues.size() == NodeUtil.getStaticParams(gm.getDef()).size() && !boundsHold(gm, argValues, site)) {
                return error(site, envForInference, errorMsg("No matches for instantiation of method ",
                                                             gm, " with ", sargs, ": a bound is not met"));
            }
            MethodClosure actual = gm.typeApply(sargs, envForInference, site);
            return new DottedMethodApplication(self, actual, selfEnv);
        } else {
            return error(site, selfEnv, errorMsg("Unexpected Selection result in Juxt of FnRef of Selection, ", _cl));
        }
    }

    /**
     * The overloaded method om at the static arguments sargs that a call
     * writes: the instance at sargs of each generic method among its
     * overloads whose static parameters take them, as an overloaded method
     * that chooses among them by the call's arguments, among them by their
     * number; the one instance where only one overload takes them.  An
     * overload is a generic method's instance, or under a type assumption
     * the trait's generic method itself (asMethodOverloads).  An overload
     * that is neither is left out, since it takes no static argument, as a
     * call of a top-level overloaded name that writes static arguments
     * leaves out its plain declarations (OverloadedFunction's Factory).  A
     * generic method whose bounds the static arguments do not meet is left
     * out (boundsHold); of two instances whose domains are equal at sargs,
     * the one whose declaration's declared domain lies strictly inside the
     * other's stands alone, as the most specific declaration runs (P-45).
     */
    private static Method genericOverloadsAt(OverloadedMethod om, List<StaticArg> sargs,
                                             Environment envForInference, HasAt site) {
        List<FType> argValues = null;
        List<MethodClosure> instances = new ArrayList<MethodClosure>();
        List<SingleFcn> declared = new ArrayList<SingleFcn>();
        for (Overload o : om.getOverloads()) {
            SingleFcn fn = o.getFn();
            GenericMethod gm = fn instanceof MethodInstance ? ((MethodInstance) fn).getGenerator() :
                               fn instanceof GenericMethod ? (GenericMethod) fn : null;
            if (gm == null) continue;
            if (argValues == null) argValues = new EvalType(envForInference).forStaticArgList(sargs);
            if (!OverloadedFunction.compatible(argValues, NodeUtil.getStaticParams(gm.getDef()))) continue;
            if (!boundsHold(gm, argValues, site)) continue;
            instances.add((MethodClosure) gm.typeApply(argValues, site));
            declared.add(fn);
        }
        if (instances.isEmpty()) {
            return error(site, envForInference, errorMsg("No matches for instantiation of overloaded method ",
                                                         om.getFnName(), " with ", sargs));
        }
        List<MethodClosure> kept = new ArrayList<MethodClosure>();
        for (int i = 0; i < instances.size(); i++) {
            boolean outer = false;
            for (int j = 0; j < instances.size() && !outer; j++) {
                outer = j != i && sameDomain(instances.get(i), instances.get(j))
                        && om.declaredStrictlyBelow(declared.get(j), declared.get(i));
            }
            if (!outer) kept.add(instances.get(i));
        }
        if (kept.size() == 1) return kept.get(0);
        OverloadedMethod at = new OverloadedMethod(om.asMethodName(), om.getWithin());
        for (MethodClosure m : kept) at.addOverload(m);
        at.bless();
        return at;
    }

    /** The two instances' domains are equal. */
    private static boolean sameDomain(SingleFcn f, SingleFcn g) {
        FType df = FTypeTuple.make(f.getDomain());
        FType dg = FTypeTuple.make(g.getDomain());
        return df.subtypeOf(dg) && dg.subtypeOf(df);
    }

    /**
     * The type arguments args meet the bounds that the generic method gm
     * declares for its type parameters, each bound read with gm's static
     * parameters at args, as gm's instance at args reads its types.  A bound
     * that cannot be evaluated is taken as met.
     */
    static boolean boundsHold(GenericMethod gm, List<FType> args, HasAt site) {
        List<StaticParam> params = NodeUtil.getStaticParams(gm.getDef());
        if (params.size() != args.size()) return true;
        try {
            Environment env = gm.evaluationEnv.extendAt(site);
            EvalType.bindGenericParameters(params, args, env, site, gm.getDef());
            env.bless();
            EvalType et = new EvalType(env);
            for (int i = 0; i < params.size(); i++) {
                StaticParam p = params.get(i);
                if (!NodeUtil.isTypeParam(p)) continue;
                for (Type b : p.getExtendsClause()) {
                    if (!args.get(i).subtypeOf(et.evalType(b))) return false;
                }
            }
        }
        catch (FortressException ex) {
            return true;
        }
        return true;
    }

    public Method getMethod() {
        return cl;
    }

    public FObject getSelf() {
        return self;
    }

    public FType type() {
        return ((Fcn) cl).type();
    }

    public void setFtype(FType type) {
        error(errorMsg("Cannot set type of ", this, ";\n  tried to set to ", type));
    }

    public void setFtypeUnconditionally(FType ftype) {
        // Do nothing.
    }

    @Override
    protected List<FValue> conditionallyUnwrapTupledArgs(List<FValue> args) {
        return ((Fcn) cl).conditionallyUnwrapTupledArgs(args);
    }

    public FValue applyInnerPossiblyGeneric(List<FValue> args) {
        return instanceFor(cl, args).applyMethod(self, args);
    }

    /**
     * The method that a call of m writing no static argument applies to
     * args: m itself, or, where m is the symbolic instance of a generic
     * method that an object holds, the instance whose static arguments the
     * types of args infer.
     */
    static Method instanceFor(Method m, List<FValue> args) {
        if (!isSymbolicInstance(m)) return m;
        GenericMethod gm = ((MethodInstance) m).getGenerator();
        FType expected = EvaluatorBase.takeExpectedResult();
        if (expected != null) {
            Simple_fcn atExpected = EvaluatorBase.inferAtExpected(args, gm, gm.evaluationEnv, expected);
            if (atExpected != null) return (Method) atExpected;
        }
        return (Method) EvaluatorBase.inferAndInstantiateGenericFunction(args, gm, gm.evaluationEnv);
    }

    /** Whether m is a generic method's instance at symbolic static arguments. */
    static boolean isSymbolicInstance(Object m) {
        if (!(m instanceof MethodInstance) || !(m instanceof FunctionClosure)) return false;
        List<FType> instArgs = ((FunctionClosure) m).instArgs;
        return instArgs != null && FType.anyAreSymbolic(instArgs);
    }

    public IdOrOpOrAnonymousName getFnName() {
        return ((Fcn) cl).getFnName();
    }

    /**
     * Returns the name if this "function" is regarded as a method.
     * For functions, just returns the name.
     */
    public String asMethodName() {
        return ((Fcn) cl).asMethodName();
    }

    public String toString() {
        return ("partial method application " + self + "." + ((Fcn) cl));
    }

    public boolean seqv(FValue other) {
        return false;
    }
}
