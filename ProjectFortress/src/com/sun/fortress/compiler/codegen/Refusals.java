/*******************************************************************************
   Copyright 2008,2011, Oracle and/or its affiliates.
   All rights reserved.


   Use is subject to license terms.

   This distribution may include materials developed by third parties.

 ******************************************************************************/

package com.sun.fortress.compiler.codegen;

import java.util.ArrayList;
import java.util.Collections;
import java.util.HashSet;
import java.util.LinkedHashSet;
import java.util.Set;
import java.util.TreeMap;

import com.sun.fortress.compiler.index.Functional;
import com.sun.fortress.exceptions.CompilerError;
import com.sun.fortress.exceptions.MultipleStaticError;
import com.sun.fortress.exceptions.StaticError;
import com.sun.fortress.nodes.IdOrOp;
import com.sun.fortress.nodes.Node;
import com.sun.fortress.nodes.NodeDepthFirstVisitor_void;
import com.sun.fortress.nodes._RewriteFnOverloadDecl;
import com.sun.fortress.useful.HasAt;
import com.sun.fortress.useful.Useful;

/**
 * The declarations of a component that the code generator refuses, or on which it dies: each is noted, so that the
 * generator goes on with the next one, and all are thrown together at the end.
 */
final class Refusals {

    /* What was thrown, by its text with its place, in the order of the places. */
    private final TreeMap<StaticError, Throwable> thrown = new TreeMap<StaticError, Throwable>(StaticError.comparator);

    /* The names of the overload sets that were refused before the code of any declaration was made: the code that names
     * one of them has nothing to refer to. */
    private final Set<String> unprepared = new HashSet<String>();

    /** What a trait or an object throws whose members' refusals are noted. */
    static final class Noted extends RuntimeException {
        private static final long serialVersionUID = 7418093622508171432L;
    }

    /** Note what the declaration threw, once for each text and place; not where it names a set that was refused. */
    void add(Node declaration, Throwable t) {
        if (t instanceof Noted) return;
        if (unprepared.isEmpty() || Collections.disjoint(unprepared, namesIn(declaration))) note(declaration, t);
    }

    /** Note what an overload set threw, at the first of its declarations. */
    void add(Set<? extends Functional> declarations, Throwable t) {
        StaticError first = null;
        for (Functional f : declarations) {
            StaticError at = StaticError.make("", f.getSpan());
            if (first == null || at.compareTo(first) < 0) first = at;
        }
        note(first, t);
    }

    boolean isEmpty() {
        return thrown.isEmpty();
    }

    /** The set was refused before the code of any declaration was made. */
    void unprepared(_RewriteFnOverloadDecl set) {
        unprepared.add(set.getName().getText());
    }

    boolean isUnprepared(_RewriteFnOverloadDecl set) {
        return unprepared.contains(set.getName().getText());
    }

    private void note(HasAt place, Throwable t) {
        if (!Useful.canGoOnAfter(t)) throw (Error) t;
        if (t instanceof MultipleStaticError) for (StaticError e : (MultipleStaticError) t) thrown.putIfAbsent(e, t);
        else thrown.putIfAbsent(StaticError.make(text(place, t)), t);
    }

    private static Set<String> namesIn(Node tree) {
        final Set<String> names = new HashSet<String>();
        tree.accept(new NodeDepthFirstVisitor_void() {
            @Override
            public void forIdOrOpDoFirst(IdOrOp that) {
                names.add(that.getText());
            }
        });
        return names;
    }

    /* An error that names no place gets that of its declaration. */
    private static String text(HasAt declaration, Throwable t) {
        if (t instanceof CompilerError && ((CompilerError) t).getLoc() != null) return t.getMessage().trim();
        if (t instanceof StaticError && ((StaticError) t).at().length() > 0) return t.toString();
        return declaration.at() + ":\n    " + (t instanceof CompilerError ? t.getMessage() : t.toString());
    }

    /** Throw what was noted: a single one as it came, several as one error that lists them. */
    void report() {
        if (thrown.isEmpty()) return;
        Set<Throwable> each = new LinkedHashSet<Throwable>(thrown.values());
        if (each.size() == 1) {
            Throwable only = each.iterator().next();
            if (only instanceof Error) throw (Error) only;
            throw (RuntimeException) only;
        }
        CompilerError all = new CompilerError(new ArrayList<StaticError>(thrown.keySet()));
        // Where the generator died, its trace says at what.
        for (Throwable t : each) if (!(t instanceof CompilerError)) all.addSuppressed(t);
        throw all;
    }
}
