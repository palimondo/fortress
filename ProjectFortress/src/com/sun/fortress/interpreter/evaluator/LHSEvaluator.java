/*******************************************************************************
    Copyright 2008,2010, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

 ******************************************************************************/

package com.sun.fortress.interpreter.evaluator;

import com.sun.fortress.compiler.WellKnownNames;
import com.sun.fortress.exceptions.FortressException;
import com.sun.fortress.exceptions.UnificationError;
import static com.sun.fortress.exceptions.InterpreterBug.bug;
import static com.sun.fortress.exceptions.ProgramError.error;
import static com.sun.fortress.exceptions.ProgramError.errorMsg;
import com.sun.fortress.interpreter.Driver;
import com.sun.fortress.interpreter.evaluator.types.BottomType;
import com.sun.fortress.interpreter.evaluator.types.*;
import com.sun.fortress.interpreter.evaluator.values.*;
import com.sun.fortress.interpreter.glue.Glue;
import com.sun.fortress.interpreter.glue.IndexedArrayWrapper;
import com.sun.fortress.nodes.*;
import com.sun.fortress.nodes_util.NodeUtil;
import com.sun.fortress.useful.HasAt;
import com.sun.fortress.useful.NI;
import com.sun.fortress.useful.Voidoid;
import edu.rice.cs.plt.tuple.Option;

import java.util.ArrayList;
import java.util.Collections;
import java.util.Iterator;
import java.util.List;

public class LHSEvaluator extends NodeAbstractVisitor<Voidoid> {
    /* (non-Javadoc)
     * @see com.sun.fortress.interpreter.nodes.NodeVisitor#forSubscriptExpr(com.sun.fortress.interpreter.nodes.SubscriptExpr)
     */
    @Override
    public Voidoid forSubscriptExpr(SubscriptExpr x) {
        Expr obj = x.getObj();
        FValue arr = obj.accept(evaluator);
        List<FValue> indices = evaluator.evalExprListParallel(x.getSubs());
        Option<Op> op = x.getOp();
        // Should evaluate obj._[_]:=(subs, value)
        String opString = "_[_]:=";
        if (op.isSome()) {
            opString = NodeUtil.nameString(op.unwrap()) + ":=";
        }
        List<FValue> args = new ArrayList<FValue>(1 + indices.size());
        args.add(value);
        if (indices.size() > 1 && takesOneIndex(arr, opString, 1 + indices.size())) args.add(FTuple.make(indices));
        else args.addAll(indices);
        evaluator.invokeMethod(arr, opString, args, x);
        return null;
    }

    /**
     * Whether the subscripted assignment operator opString of arr takes its
     * indices as one tuple: no declaration of it takes n arguments, the value
     * and each index apart, and one takes two, the value and one index.  So
     * m[i, j] := v passes (i, j) as the one index, as the subscript m[i, j]
     * passes it to a subscript that takes one index (a tuple of indices is an
     * index).
     */
    private static boolean takesOneIndex(FValue arr, String opString, int n) {
        Method m;
        try {
            m = DottedMethodApplication.make(arr, opString, opString).getMethod();
        }
        catch (FortressException ex) {
            return false;
        }
        List<SingleFcn> fns = new ArrayList<SingleFcn>();
        if (m instanceof OverloadedFunction) {
            for (Overload o : ((OverloadedFunction) m).getOverloads()) fns.add(o.getFn());
        } else if (m instanceof SingleFcn) {
            fns.add((SingleFcn) m);
        }
        boolean one = false;
        for (SingleFcn f : fns) {
            List<FType> d = f.getDomain();
            if (d.size() == n || !d.isEmpty() && d.get(d.size() - 1) instanceof FTypeRest) return false;
            if (d.size() == 2) one = true;
        }
        return one;
    }

    public Voidoid forFieldRefCommon(FieldRef x, Name what) {
        Expr from = x.getObj();
        // TODO need to generalize to dotted names.
        FValue val = from.accept(evaluator);
        if (val instanceof FObject) {
            FObject obj = (FObject) val;
            if (what instanceof Id) {
                obj.getSelfEnv().assignValue(x, ((Id) what).getText(), value);
            } else {
                bug("'what' not instanceof IDName, instead is " + what);
            }
            return null;
        } else {
            return NI.nyi("FieldRef expression, not object.field");
        }
    }

    @Override
    public Voidoid forFieldRef(FieldRef x) {
        return forFieldRefCommon(x, x.getField());
    }

    LHSEvaluator(Evaluator evaluator, FValue value) {
        this.evaluator = evaluator;
        this.value = value;
    }

    Evaluator evaluator;
    FValue value;

    /**
     * The declared type of the variable that the left-hand side lhs of an
     * assignment names, as forVarRef reads it, or of the field of an object
     * that LHSToLValue has evaluated, as forFieldRefCommon assigns it; null
     * where lhs is neither or has no declared type.
     */
    static FType assignedType(Evaluator evaluator, Lhs lhs) {
        if (lhs instanceof FieldRef) {
            FieldRef f = (FieldRef) lhs;
            if (!(f.getObj() instanceof _WrappedFValue) || !(f.getField() instanceof Id)) return null;
            FValue o = ((_WrappedFValue) f.getObj()).getFValue();
            return o instanceof FObject ? ((FObject) o).getSelfEnv().getVarTypeNull(((Id) f.getField()).getText()) : null;
        }
        if (!(lhs instanceof VarRef)) return null;
        VarRef x = (VarRef) lhs;
        try {
            Environment e = evaluator.e.getHomeEnvironment(x.getVarId());
            e = BaseEnv.toContainingObjectEnv(e, x.getLexicalDepth());
            return e.getVarTypeNull(x.getVarId().getText());
        }
        catch (FortressException ex) {
            return null;
        }
    }

    public Voidoid forVarRef(VarRef x) {
        String s = x.getVarId().getText();

        Environment e = evaluator.e.getHomeEnvironment(x.getVarId());
        e = BaseEnv.toContainingObjectEnv(e, x.getLexicalDepth());

        FType ft = e.getVarTypeNull(s);
        FValue v = value;
        if (ft != null) {
            // Check that variable can receive type
            if (!ft.typeMatch(value)) {
                v = Coercions.coerce(ft, value);
                if (v == null) {
                    String m = errorMsg("Type mismatch assigning ",
                                        value,
                                        " (type ",
                                        value.type(),
                                        ") to ",
                                        s,
                                        " (type ",
                                        ft,
                                        ")");
                    return error(x, e, m);
                }
            }
        }
        e.assignValue(x, s, Numerals.plain(v));
        return null;
    }

    /**
     * The library array that an array literal is at its declared type: the
     * paste's elements copied into a new array of the paste's extents and of
     * the declared type's element type.  Null where the declared type is not
     * the library's array trait of the paste's rank.
     */
    public static FValue libraryArray(IUOTuple paste, FType declared, HasAt at) {
        int rank = paste.resultRank();
        String aname = WellKnownNames.arrayTrait(rank);
        if (!Glue.extendsGenericTrait(declared, aname)) return null;
        FType elementType = Glue.typeFromGeneric(declared, aname, WellKnownNames.arrayElementTypeName);
        return libraryArrayAt(paste, elementType, at);
    }

    /**
     * The sizes of the paste's axes, in the order of the array type's static
     * arguments: its rows first, then its columns, then its planes.
     */
    public static int[] literalSizes(IUOTuple paste) {
        int[] sizes = (int[]) paste.resultExtents().clone();
        // Transpose first two indices because of row/column peculiarity
        if (sizes.length > 1) {
            int t = sizes[0];
            sizes[0] = sizes[1];
            sizes[1] = t;
        }
        return sizes;
    }

    /**
     * The library array of the paste's rank and extents, of the element
     * type elementType, with the paste's elements copied in.
     */
    public static FValue libraryArrayAt(IUOTuple paste, FType elementType, HasAt at) {
        int rank = paste.resultRank();

        // Find and invoke the generic factory arrayK[\ T, size1, ..., sizeK \] ()
        String genericName = WellKnownNames.arrayMaker(rank);
        int[] natParams = literalSizes(paste);
        Environment wknInstantiationEnv = Driver.getFortressLibrary();

        Simple_fcn f = Glue.instantiateGenericConstructor(wknInstantiationEnv,
                                                          genericName,
                                                          elementType,
                                                          natParams);
        // Now invoke f.
        FValue theArray = f.functionInvocation(Collections.<FValue>emptyList(), at);
        // Do the copy.
        paste.copyTo(new IndexedArrayWrapper(theArray));
        return theArray;
    }

    /**
     * The value of a top-level variable declared with a type and bound to an
     * array literal: the library array of that type, or the paste itself
     * where the declared type gives none.  No call encloses a top-level
     * binding, so an element that the array refuses is reported here.
     */
    public static FValue topLevelArray(IUOTuple paste, FType declared, HasAt at) {
        try {
            FValue theArray = libraryArray(paste, declared, at);
            return theArray == null ? paste : theArray;
        }
        catch (UnificationError ue) {
            return error(at, errorMsg("Unification error: ", ue.getMessage()), ue);
        }
    }

    public Voidoid forLValue(LValue x) {
        Id name = x.getName();
        Option<TypeOrPattern> type = x.getIdType();
        String s = NodeUtil.nameString(name);
        boolean mutable = x.isMutable();

        // Here we have an LHS context
        if (value instanceof IUOTuple) {
            IUOTuple iuo_tuple = (IUOTuple) value;
            FType bestGuess = FTypeTop.ONLY;
            FType outerType = null;
            // Perhaps the LHS has a type?
            if (type.isSome()) {
                Type t = NodeUtil.optTypeOrPatternToType(type).unwrap();
                outerType = EvalType.getFType(t, evaluator.e);

                //                if (outerType instanceof FAggregateType) {
                //                    bestGuess = ((FAggregateType) outerType).getElementType();
                //                } else {
                //                    bestGuess = error(x, com.sun.fortress.interpreter.evaluator.e, "Assigning matrix/vector/array to non-aggregate type " + outerType);
                //                }
            } else {
                // no declared type: the array of the narrowest type that holds the elements (Numerals.plain)
                FValue built;
                try {
                    built = Numerals.plain(iuo_tuple);
                }
                catch (FortressException ex) {
                    throw ex.setContext(x, evaluator.e);
                }
                if (built instanceof IUOTuple) {
                    outerType = error(x, evaluator.e, "Can't infer element type for array construction");
                }
                if (mutable) evaluator.e.putVariable(s, built);
                else evaluator.e.putValue(s, built);
                return null;
            }

            /*
             * Next step is to copy the pieces of the paste into a newly
             * constructed array/matrix/vector.
             */
            try {
                FValue theArray = libraryArray(iuo_tuple, outerType, x);
                if (theArray != null) {
                    if (!outerType.typeMatch(theArray))
                        error(x, evaluator.e, errorMsg("Type mismatch binding ",
                                                       theArray,
                                                       " (type ",
                                                       theArray.type(),
                                                       ") to ",
                                                       s,
                                                       " (type ",
                                                       outerType,
                                                       ")"));
                    if (mutable) evaluator.e.putVariable(s, theArray, outerType);
                    else evaluator.e.putValue(s, theArray);

                } else {
                    // bug("Thought this was not executed anymore");
                    // yes, it is, for matrix/vector/array pasting
                    if (outerType == null) {
                        Indexed it = new Indexed(iuo_tuple, bestGuess);

                        iuo_tuple.copyTo(it);

                        evaluator.e.putValue(s, new FArray(it, evaluator.e, x));

                    } else if (outerType instanceof FTypeArray) {
                        Indexed it = new Indexed(iuo_tuple, bestGuess);
                        iuo_tuple.copyTo(it);
                        evaluator.e.putValue(s, new FArray(it, (FTypeArray) outerType));

                    } else if (outerType instanceof FTypeMatrix) {
                        Indexed it = new Indexed(iuo_tuple, bestGuess);
                        iuo_tuple.copyTo(it);
                        evaluator.e.putValue(s, new FMatrix(it, (FTypeMatrix) outerType));

                    } else if (outerType instanceof FTypeVector) {
                        Indexed it = new Indexed(iuo_tuple, bestGuess);
                        iuo_tuple.copyTo(it);
                        evaluator.e.putValue(s, new FVector(it, (FTypeVector) outerType));
                    }
                }


            }
            catch (FortressException ex) {
                throw ex.setContext(x, evaluator.e);
            }

        } else {
            // TODO need to check the type first.
            FType outerType = null;
            // Perhaps the LHS has a type?
            try {
                if (type.isSome()) {
                    Type t = NodeUtil.optTypeOrPatternToType(type).unwrap();
                    outerType = EvalType.getFType(t, evaluator.e);
                    if (outerType.typeMatch(value) || outerType == BottomType.OPEN) evaluator.e.putVariable(s, Numerals.plain(value), outerType);
                    else {
                        FValue v = Coercions.coerce(outerType, value);
                        if (v != null) evaluator.e.putVariable(s, Numerals.plain(v), outerType);
                        else error(x, evaluator.e, errorMsg("RHS expression type ",
                                                       value.type(),
                                                       " is not assignable to LHS type ",
                                                       outerType));
                    }
                } else {
                    value = Numerals.atDefault(value);
                    if (mutable) putOrAssignVariable(x, s);
                    else evaluator.e.putValue(s, value);
                }
            }
            catch (FortressException ex) {
                throw ex.setContext(x, evaluator.e);
            }
        }

        return null;
    }

    /**
     * @param s
     */
    protected void putOrAssignVariable(HasAt x, String s) {
        evaluator.e.putVariable(s, value);
    }

    /* (non-Javadoc)
     * @see com.sun.fortress.interpreter.nodes.NodeVisitor#forTupleExpr(com.sun.fortress.interpreter.nodes.TupleExpr)
     */
    @Override
    public Voidoid forTupleExpr(TupleExpr x) {
        if (!(value instanceof FTuple)) {
            error(x, evaluator.e, errorMsg("RHS yields non-tuple ", value));
        }
        FTuple t = (FTuple) value;
        Iterator<FValue> rhsIterator = t.getVals().iterator();
        for (Expr lhs : x.getExprs()) {
            // TODO: arity matching and exotic tuple types.
            lhs.accept(new LHSEvaluator(evaluator, rhsIterator.next()));
        }

        return null;
    }
}
