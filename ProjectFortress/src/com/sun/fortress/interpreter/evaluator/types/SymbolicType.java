/*******************************************************************************
 Copyright 2008,2009, Oracle and/or its affiliates.
 All rights reserved.


 Use is subject to license terms.

 This distribution may include materials developed by third parties.

 ******************************************************************************/

package com.sun.fortress.interpreter.evaluator.types;

import static com.sun.fortress.exceptions.InterpreterBug.bug;
import static com.sun.fortress.exceptions.ProgramError.errorMsg;
import com.sun.fortress.interpreter.evaluator.Environment;
import com.sun.fortress.interpreter.evaluator.values.FValue;
import static com.sun.fortress.interpreter.evaluator.values.OverloadedFunction.exclDump;
import static com.sun.fortress.interpreter.evaluator.values.OverloadedFunction.exclDumpln;
import com.sun.fortress.nodes.AbstractNode;
import com.sun.fortress.nodes.Decl;

import java.util.ArrayList;
import java.util.List;

abstract public class SymbolicType extends FTypeTrait {

    /* (non-Javadoc)
     * @see com.sun.fortress.interpreter.evaluator.types.FType#typeMatch(com.sun.fortress.interpreter.evaluator.values.FValue)
     */
    @Override
    public boolean typeMatch(FValue val) {
        bug(errorMsg("Symbolic type ", this, " is being matched to value ", val));
        return false;
    }

    public SymbolicType(String name, Environment interior, List<Decl> members, AbstractNode decl) {
        super(name, interior, interior.getAt(), members, decl);
        membersInitialized = true;
    }

    public String toString() {
        return getName() + "@" + getAt().at();
    }

    /*
     * The bound goes into a list of this type's own: an unbounded static
     * parameter's extends list is Any's (setExtendsAndExcludes), which every
     * other unbounded one shares.
     */
    public void addExtend(FType t) {
        if (transitiveExtends != null) bug("Extending type added after transitive extends probed.");
        List<FType> e = extends_ == null ? new ArrayList<FType>() : new ArrayList<FType>(extends_);
        e.add(t);
        extends_ = e;
    }

    public void addExtends(List<FType> t) {
        if (transitiveExtends != null) bug("Extending type added after transitive extends probed.");
        List<FType> e = new ArrayList<FType>(extends_);
        e.addAll(t);
        extends_ = e;
    }

    protected boolean excludesOtherInner(FType other) {
        if (other instanceof SymbolicType) {
            for (FType t1 : getExtends()) {
                for (FType t2 : other.getExtends()) {
                    exclDump("Checking exclusion of upper bounds; ");
                    // an F-bound beside the other's bound that cannot be extended, read at it
                    Boolean atLeaf = boundAtLeaf(t1, t2);
                    if (atLeaf == null) atLeaf = ((SymbolicType) other).boundAtLeaf(t2, t1);
                    if (atLeaf != null) {
                        if (!atLeaf.booleanValue()) continue;
                        exclDumpln("upper bound ", t1, " at ", t2, " excludes.");
                        addExclude(other);
                        return true;
                    }
                    if (t1.excludesOther(t2)) {
                        exclDumpln("upper bounds ", t1, " and ", t2, " exclude.");
                        addExclude(other);
                        return true;
                    }
                }
            }
        } else {
            for (FType t1 : getExtends()) {
                exclDump("Checking exclusion of upper bound; ");
                Boolean atLeaf = boundAtLeaf(t1, other);
                if (atLeaf != null) {
                    if (!atLeaf.booleanValue()) continue;
                    exclDumpln("upper bound ", t1, " at ", other, " excludes.");
                    addExclude(other);
                    return true;
                }
                if (t1.excludesOther(other)) {
                    exclDumpln("upper bound ", t1, " excludes.");
                    addExclude(other);
                    return true;
                }
            }
        }
        exclDumpln("No upper bound exclusion.");
        return false;
    }

    /**
     * Where the bound b of this static parameter is an instance of a generic
     * type at static arguments among which this parameter stands, as
     * MultiplicativeRing[\T\] bounds T, and leaf is a type that cannot be
     * extended: whether leaf is outside the bound at every instance in which
     * leaf or one of its supertypes takes this parameter's place, since a
     * value of leaf is a value of this parameter only there.  It is inside
     * where such a type s, leaf among them, has a supertype that is an
     * instance of b's generic type whose static arguments are b's, s at each
     * place of this parameter, as RR64 extends MultiplicativeRing[\RR64\], or
     * as an object Dog extends a trait Animal that extends Cmp[\Animal\].
     * Null where b mentions this parameter at no static argument of its own,
     * or leaf can be extended: the bound is then read as it stands.
     */
    private Boolean boundAtLeaf(FType b, FType leaf) {
        if (!(b instanceof GenericTypeInstance) || !leaf.cannotBeExtended()) return null;
        GenericTypeInstance gb = (GenericTypeInstance) b;
        List<FType> args = gb.getTypeParams();
        if (!args.contains(this)) return null;
        for (FType s : leaf.getTransitiveExtends()) {
            for (FType t : s.getTransitiveExtends()) {
                if (!(t instanceof GenericTypeInstance)) continue;
                GenericTypeInstance gt = (GenericTypeInstance) t;
                if (gt.getGeneric().getOriginal() != gb.getGeneric().getOriginal()) continue;
                List<FType> targs = gt.getTypeParams();
                if (targs.size() != args.size()) continue;
                boolean same = true;
                for (int i = 0; same && i < args.size(); i++) {
                    FType a = args.get(i) == this ? s : args.get(i);
                    same = a.equals(targs.get(i));
                }
                if (same) return Boolean.FALSE;
            }
        }
        return Boolean.TRUE;
    }
}
