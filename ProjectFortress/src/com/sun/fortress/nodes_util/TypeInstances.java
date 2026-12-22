package com.sun.fortress.nodes_util;

import com.sun.fortress.nodes.*;

import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

/**
 * Each place where a compilation unit names a type with static arguments as it makes an
 * instance of it: an entry of the extends clause of a trait, an object or an object
 * expression, and a reference to a function or a variable with its static arguments, as a
 * generic object's constructor is referred to, also where walk has rewritten the reference
 * (_RewriteFnRef).  Each comes with the name as written, the
 * static arguments, the place, and the static parameters of the declarations around it, in
 * the order of a walk over the unit.  Which of them name a type, and what an instance passes
 * for an opr parameter, are each reader's: the compiled checker's (OverloadingChecker's
 * oprInstances) and walk's load check (BuildEnvironments.checkOprParameterMethodsUninstantiated)
 * read the instances of a unit from here alone.
 */
public final class TypeInstances {

    private TypeInstances() {
    }

    /** One place where a unit names a type with static arguments, as it makes an instance. */
    public static final class Made {
        public final Id name;
        public final List<StaticArg> args;
        public final Span at;
        public final List<StaticParam> scope;

        Made(Id name, List<StaticArg> args, Span at, List<StaticParam> scope) {
            this.name = name;
            this.args = args;
            this.at = at;
            this.scope = scope;
        }
    }

    /** The instances that the compilation unit, or other node, unit makes. */
    public static List<Made> of(Node unit) {
        Finder f = new Finder();
        unit.accept(f);
        return Collections.unmodifiableList(f.found);
    }

    private static final class Finder extends NodeDepthFirstVisitor_void {
        final List<Made> found = new ArrayList<Made>();
        List<StaticParam> scope = Collections.<StaticParam>emptyList();

        private void add(IdOrOp name, List<StaticArg> args, Span at) {
            if (name instanceof Id && !args.isEmpty()) found.add(new Made((Id) name, args, at, scope));
        }

        private void entries(List<TraitTypeWhere> clause) {
            for (TraitTypeWhere tw : clause) {
                BaseType t = tw.getBaseType();
                if (t instanceof TraitType) {
                    TraitType tt = (TraitType) t;
                    add(tt.getName(), tt.getArgs(), NodeUtil.getSpan(tt));
                }
            }
        }

        private List<StaticParam> enter(List<StaticParam> sparams) {
            List<StaticParam> outer = scope;
            if (!sparams.isEmpty()) {
                List<StaticParam> inner = new ArrayList<StaticParam>(outer);
                inner.addAll(sparams);
                scope = inner;
            }
            return outer;
        }

        @Override
        public void forTraitDecl(TraitDecl that) {
            List<StaticParam> outer = enter(NodeUtil.getStaticParams(that));
            entries(NodeUtil.getExtendsClause(that));
            super.forTraitDecl(that);
            scope = outer;
        }

        @Override
        public void forObjectDecl(ObjectDecl that) {
            List<StaticParam> outer = enter(NodeUtil.getStaticParams(that));
            entries(NodeUtil.getExtendsClause(that));
            super.forObjectDecl(that);
            scope = outer;
        }

        @Override
        public void forFnDecl(FnDecl that) {
            List<StaticParam> outer = enter(NodeUtil.getStaticParams(that));
            super.forFnDecl(that);
            scope = outer;
        }

        @Override
        public void forObjectExpr(ObjectExpr that) {
            entries(NodeUtil.getExtendsClause(that));
            super.forObjectExpr(that);
        }

        @Override
        public void for_RewriteObjectExpr(_RewriteObjectExpr that) {
            entries(NodeUtil.getExtendsClause(that));
            super.for_RewriteObjectExpr(that);
        }

        @Override
        public void forFnRef(FnRef that) {
            add(that.getOriginalName(), that.getStaticArgs(), NodeUtil.getSpan(that));
            super.forFnRef(that);
        }

        @Override
        public void for_RewriteFnRef(_RewriteFnRef that) {
            if (that.getFnExpr() instanceof VarRef) {
                add(((VarRef) that.getFnExpr()).getVarId(), that.getStaticArgs(), NodeUtil.getSpan(that));
            }
            super.for_RewriteFnRef(that);
        }

        @Override
        public void forVarRef(VarRef that) {
            add(that.getVarId(), that.getStaticArgs(), NodeUtil.getSpan(that));
            super.forVarRef(that);
        }
    }
}
