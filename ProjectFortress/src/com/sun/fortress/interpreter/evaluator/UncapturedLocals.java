package com.sun.fortress.interpreter.evaluator;

import com.sun.fortress.nodes.*;
import com.sun.fortress.nodes_util.NodeUtil;
import com.sun.fortress.useful.HasAt;

import java.util.ArrayDeque;
import java.util.Collections;
import java.util.Deque;
import java.util.HashSet;
import java.util.Set;
import java.util.concurrent.ConcurrentHashMap;

/**
 * Marks the mutable locals of a local declaration that one thread alone reaches: no closure, local
 * function, object expression or spawned thread names them, no arm of a do-also block names them,
 * and every atomic block that names them stands where nothing runs beside it, outside every other
 * atomic block of their scope.  Such a local's cell (ReferenceCell.Local) takes no transaction
 * bookkeeping at the transaction in which it is declared.  Each declaration is read once, when walk
 * first binds it, and its answer kept.
 */
public final class UncapturedLocals {

    private UncapturedLocals() {}

    private static final ConcurrentHashMap<LocalVarDecl, Set<String>> marked =
        new ConcurrentHashMap<LocalVarDecl, Set<String>>();

    /** Whether the declaration at which an environment was made binds name as an uncaptured mutable local. */
    public static boolean isUncaptured(HasAt within, String name) {
        if (!(within instanceof LocalVarDecl)) return false;
        LocalVarDecl d = (LocalVarDecl) within;
        Set<String> names = marked.get(d);
        if (names == null) {
            names = scan(d);
            marked.putIfAbsent(d, names);
        }
        return names.contains(name);
    }

    private static Set<String> scan(LocalVarDecl d) {
        Set<String> candidates = new HashSet<String>();
        for (LValue lv : d.getLhs()) {
            if (lv.isMutable()) candidates.add(NodeUtil.nameString(lv.getName()));
        }
        if (candidates.isEmpty()) return Collections.<String>emptySet();
        Scanner s = new Scanner(candidates);
        d.getBody().accept(s);
        if (s.all) return Collections.<String>emptySet();
        candidates.removeAll(s.captured);
        return Collections.unmodifiableSet(candidates);
    }

    /** Where a node stands in the scope of the locals. */
    private static final class Frame {
        final boolean closure;      // inside a closure, a local function, an object expression or a spawn
        final boolean task;         // inside a do-also block of several arms
        final boolean inAtomic;     // inside an atomic block
        final boolean atomicBeside; // inside an atomic block that may run beside another part of the scope
        final boolean seqChildren;  // the node's parts run one after another, and so did every enclosing node's

        Frame(boolean closure, boolean task, boolean inAtomic, boolean atomicBeside, boolean seqChildren) {
            this.closure = closure;
            this.task = task;
            this.inAtomic = inAtomic;
            this.atomicBeside = atomicBeside;
            this.seqChildren = seqChildren;
        }
    }

    private static final class Scanner extends NodeDepthFirstVisitor_void {
        private final Set<String> candidates;
        final Set<String> captured = new HashSet<String>();
        boolean all = false;
        private final Deque<Frame> frames = new ArrayDeque<Frame>();

        Scanner(Set<String> candidates) {
            this.candidates = candidates;
            frames.push(new Frame(false, false, false, false, true));
        }

        private static boolean isAtomic(Node n) {
            return n instanceof AtomicExpr || n instanceof TryAtomicExpr ||
                   (n instanceof Block && ((Block) n).isAtomicBlock());
        }

        /** A node whose parts walk evaluates one after another, never as tasks beside each other. */
        private static boolean isSequential(Node n) {
            if (n instanceof Do) return ((Do) n).getFronts().size() == 1;
            return n instanceof Block || n instanceof LocalVarDecl || n instanceof LetFn ||
                   n instanceof If || n instanceof IfClause || n instanceof GeneratorClause ||
                   n instanceof While || n instanceof Try || n instanceof Catch ||
                   n instanceof CatchClause || n instanceof Label || n instanceof Exit ||
                   n instanceof Throw || n instanceof Assignment || n instanceof AsExpr ||
                   n instanceof AsIfExpr || n instanceof FieldRef || n instanceof Typecase ||
                   n instanceof TypecaseClause || n instanceof AtomicExpr || n instanceof TryAtomicExpr;
        }

        @Override
        public void defaultDoFirst(Node n) {
            Frame p = frames.peek();
            boolean atomic = isAtomic(n);
            boolean closure = p.closure || n instanceof FnExpr || n instanceof FnDecl ||
                              n instanceof AbstractObjectExpr || n instanceof Spawn;
            boolean task = p.task || (n instanceof Do && ((Do) n).getFronts().size() > 1);
            boolean atomicBeside = p.atomicBeside || (atomic && !p.inAtomic && !p.seqChildren);
            Frame f = new Frame(closure, task, p.inAtomic || atomic, atomicBeside,
                                p.seqChildren && isSequential(n));
            // an object expression's body stands at the top level, and its methods close over the scope
            if (n instanceof _RewriteObjectExprRef) all = true;
            if (n instanceof VarRef && (closure || task || atomicBeside)) {
                String name = ((VarRef) n).getVarId().getText();
                if (candidates.contains(name)) captured.add(name);
            }
            frames.push(f);
        }

        @Override
        public void defaultCase(Node n) {
            frames.pop();
        }
    }
}
