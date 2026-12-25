package com.sun.fortress.compiler;

import java.math.BigInteger;
import java.util.ArrayList;
import java.util.Collections;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.TreeMap;

import com.sun.fortress.compiler.codegen.TypeClasses;
import com.sun.fortress.nodes.*;
import com.sun.fortress.nodes_util.NodeUtil;
import com.sun.fortress.nodes_util.NumeralNumbers;
import com.sun.fortress.repository.ComponentFacts;
import com.sun.fortress.repository.ForeignJava;
import com.sun.fortress.runtimeSystem.Naming;

import edu.rice.cs.plt.tuple.Option;

/**
 * The facts of a component, read off the tree that its own class files are
 * made from. The first kind of fact is a declaration's body, for each function
 * and method whose body lies in this closed language of terms:
 *
 *   $k, $self                            a parameter, by its position; a dotted method's receiver
 *   (size k T)                           the k-th static parameter as a value, at the type T that the checker gave it
 *   (int N T) (point P Q T) (bool B)     a constant: an integer; the fraction P/Q; a boolean
 *   (java CLASS METHOD DESCRIPTOR t...)  a call of a static Java method
 *   (call COMPONENT NAME (s...) t...)    a call of a top-level function, by its component, with its static arguments
 *   (send T NAME K t...)                 a call of T's method, self at position K, or a dotted one's receiver first, at -1
 *
 * The rule is by form: it names no library, type or function, and says nothing
 * of who will read a body, since the component cannot know. A name of another
 * component stays a name.
 *
 *   fn NAME              the group of the top-level functions of that name
 *   method OWNER NAME    the group of the methods of that name that the trait or object OWNER declares
 *
 * and a group's fact is
 *
 *   (decl (STATIC-PARAMETER...) (PARAMETER...) RESULT (WHERE...) SELF BODY)
 *
 * where SELF is the position of self among the parameters, or -1.
 *
 * A group is published where one of its bodies is in the language, and then
 * whole: BODY is ? where a body is not in it, and - where there is none.
 *
 * What the classes of the component's types are follows from their declarations
 * alone, and each type has its groups, of one fact each:
 *
 *   class NAME           the headers of the classes made for the trait or object NAME (codegen/TypeClasses)
 *   fields NAME          what a value of the value object NAME holds; no other type has this group
 *
 * The fact of fields NAME is
 *
 *   (value (STATIC-PARAMETER...) (FIELD...))
 *
 * where a FIELD is (NAME TYPE), or (NAME TYPE var) where it is mutable, NAME
 * the name of the class's field, before it is mangled. The fields stand in the
 * order in which the object is built: those of its parameters, then those that
 * its body declares. For a built-in number, whose class extends the class that
 * holds the JVM value (NamingCzar.payloadFor), it is
 *
 *   (payload JVM-TYPE)
 *
 * A field's type names the type of another component, whose own group says what
 * its values hold.
 */
public final class FactsPublisher {

    private static final String OPAQUE = "?";

    private final String component;
    private final Map<String, List<String>> groups = new TreeMap<String, List<String>>();
    private int declarations = 0;
    private int bodies = 0;

    private FactsPublisher(String component) { this.component = component; }

    /** What the component of this tree publishes. */
    public static ComponentFacts facts(Component c) {
        FactsPublisher p = new FactsPublisher(c.getName().getText());
        p.declarations("fn", c.getDecls(), Collections.<StaticParam>emptyList());
        for (Decl d : c.getDecls()) {
            if (!(d instanceof TraitObjectDecl)) continue;
            TraitObjectDecl t = (TraitObjectDecl) d;
            String name = atom(NodeUtil.getName(t).getText());
            p.declarations("method " + name, NodeUtil.getDecls(t), t.getHeader().getStaticParams());
            p.groups.put("class " + name, Collections.singletonList(TypeClasses.published(t, c.getName())));
            if (t instanceof ObjectDecl && t.getHeader().getMods().isValue())
                p.groups.put("fields " + name, Collections.singletonList(p.held((ObjectDecl) t, c.getName())));
        }
        return ComponentFacts.of(p.component, p.groups);
    }

    /** What a value of the value object holds. */
    private String held(ObjectDecl d, APIName api) {
        String[] payload = NamingCzar.payloadFor(NodeUtil.getName(d).getText(), api);
        if (payload != null) return "(payload " + atom(payload[1]) + ")";
        List<String> names = new ArrayList<String>(), kinds = new ArrayList<String>(), fields = new ArrayList<String>();
        for (StaticParam p : d.getHeader().getStaticParams()) names.add(p.getName().getText());
        Scope s = new Scope(Collections.<String>emptyList(), names);
        for (StaticParam p : d.getHeader().getStaticParams()) kinds.add(s.kind(p));
        for (Param p : NodeUtil.getParams(d).unwrap(Collections.<Param>emptyList()))
            fields.add(s.field(p.getName(), p.getIdType(), NodeUtil.isMutable(p)));
        for (Decl b : d.getHeader().getDecls())
            if (b instanceof VarDecl)
                for (LValue l : ((VarDecl) b).getLhs()) fields.add(s.field(l.getName(), l.getIdType(), l.isMutable()));
        return "(value (" + String.join(" ", kinds) + ") (" + String.join(" ", fields) + "))";
    }

    private void declarations(String kind, List<Decl> decls, List<StaticParam> outer) {
        Map<String, List<String>> all = new HashMap<String, List<String>>();
        java.util.Set<String> published = new java.util.HashSet<String>();
        for (Decl d : decls) {
            if (!(d instanceof FnDecl)) continue;
            FnDecl f = (FnDecl) d;
            declarations++;
            String key = kind + " " + atom(simpleName(NodeUtil.getName(f)));
            Scope s = new Scope(f, outer);
            String body = f.getBody().isNone() ? "-" : s.term(f.getBody().unwrap());
            if (body == null) body = OPAQUE;
            else if (!body.equals("-")) {
                bodies++;
                published.add(key);
            }
            List<String> l = all.get(key);
            if (l == null) all.put(key, l = new ArrayList<String>());
            l.add(s.declaration(body));
        }
        for (String key : published) groups.put(key, all.get(key));
    }

    /** A name without its api: an identifier's text, an operator with its fixity. */
    public static String simpleName(IdOrOpOrAnonymousName n) {
        if (n instanceof Id) return ((Id) n).getText();
        return NodeUtil.nameString(n);
    }

    /** A name as an atom of a term, in quotes where it holds what the terms are written with. */
    public static String atom(String s) {
        boolean plain = !s.isEmpty();
        for (int i = 0; i < s.length(); i++) if (" ()\"\\\n".indexOf(s.charAt(i)) >= 0) plain = false;
        return plain ? s : '"' + s.replace("\\", "\\\\").replace("\"", "\\\"").replace("\n", "\\n") + '"';
    }

    /** The term of an expression over these parameters, for a reader that holds an expression; null outside the language. */
    public static String term(String component, List<String> params, List<String> staticParams, Expr e) {
        return new FactsPublisher(component).new Scope(params, staticParams).term(e);
    }

    /** The names that one declaration binds. */
    private final class Scope {
        private final FnDecl f;
        private final List<String> params = new ArrayList<String>();
        private final List<String> sizes = new ArrayList<String>();
        private final List<String> outerSizes = new ArrayList<String>();
        private final boolean dotted;

        Scope(FnDecl f, List<StaticParam> outer) {
            this.f = f;
            for (Param p : f.getHeader().getParams()) params.add(p.getName().getText());
            for (StaticParam p : f.getHeader().getStaticParams()) sizes.add(p.getName().getText());
            for (StaticParam p : outer) outerSizes.add(p.getName().getText());
            dotted = NodeUtil.selfParameterIndex(f.getHeader().getParams()) == Naming.NO_SELF;
        }

        Scope(List<String> params, List<String> sizes) {
            this.f = null;
            this.params.addAll(params);
            this.sizes.addAll(sizes);
            dotted = false;
        }

        String declaration(String body) {
            FnHeader h = f.getHeader();
            StringBuilder b = new StringBuilder("(decl (");
            String sep = "";
            for (StaticParam p : h.getStaticParams()) {
                b.append(sep).append(kind(p));
                sep = " ";
            }
            b.append(") (");
            sep = "";
            for (Param p : h.getParams()) {
                b.append(sep);
                if (p.getVarargsType().isSome()) b.append("(rest ").append(type(p.getVarargsType().unwrap())).append(')');
                else if (p.getIdType().isSome() && p.getIdType().unwrap() instanceof Type) b.append(type((Type) p.getIdType().unwrap()));
                else b.append(p.getName().getText().equals("self") ? "self" : OPAQUE);
                sep = " ";
            }
            b.append(") ").append(h.getReturnType().isSome() ? type(h.getReturnType().unwrap()) : OPAQUE).append(" (");
            sep = "";
            if (h.getWhereClause().isSome())
                for (WhereConstraint w : h.getWhereClause().unwrap().getConstraints()) {
                    b.append(sep).append(constraint(w));
                    sep = " ";
                }
            return b.append(") ").append(NodeUtil.selfParameterIndex(h.getParams())).append(' ').append(body).append(')').toString();
        }

        String kind(StaticParam p) {
            StaticParamKind k = p.getKind();
            String s = k instanceof KindNat ? "nat" : k instanceof KindInt ? "int" : k instanceof KindBool ? "bool"
                     : k instanceof KindOp ? "opr" : k instanceof KindType ? "type" : OPAQUE;
            if (p.getExtendsClause().isEmpty()) return s;
            StringBuilder b = new StringBuilder("(").append(s);
            for (BaseType t : p.getExtendsClause()) b.append(' ').append(type(t));
            return b.append(')').toString();
        }

        String field(Id name, Option<TypeOrPattern> type, boolean mutable) {
            String t = type.isSome() && type.unwrap() instanceof Type ? type((Type) type.unwrap()) : OPAQUE;
            return "(" + atom(name.getText()) + " " + t + (mutable ? " var)" : ")");
        }

        private String constraint(WhereConstraint w) {
            if (!(w instanceof IntConstraint)) return OPAQUE;
            IntConstraint c = (IntConstraint) w;
            return "(" + atom(c.getOp().getText()) + " " + size(c.getLeft()) + " " + size(c.getRight()) + ")";
        }

        String type(Type t) {
            if (t instanceof TraitSelfType) t = ((TraitSelfType) t).getNamed();
            if (t instanceof TraitType) {
                TraitType x = (TraitType) t;
                String n = atom(qualified(x.getName()));
                if (x.getArgs().isEmpty()) return n;
                StringBuilder b = new StringBuilder("(").append(n);
                for (StaticArg a : x.getArgs()) b.append(' ').append(staticArg(a));
                return b.append(')').toString();
            }
            if (t instanceof VarType) return staticParam(((VarType) t).getName());
            if (t instanceof TupleType && ((TupleType) t).getVarargs().isNone() && ((TupleType) t).getKeywords().isEmpty()) {
                StringBuilder b = new StringBuilder("(tuple");
                for (Type e : ((TupleType) t).getElements()) b.append(' ').append(type(e));
                return b.append(')').toString();
            }
            if (t instanceof ArrowType)
                return "(arrow " + type(((ArrowType) t).getDomain()) + " " + type(((ArrowType) t).getRange()) + ")";
            if (t instanceof AnyType) return "Any";
            return OPAQUE;
        }

        /** A static parameter: #k, the declaration's own, or ##k, its trait's or object's. */
        private String staticParam(IdOrOp n) {
            int k = sizes.indexOf(n.getText());
            if (k >= 0) return "#" + k;
            k = outerSizes.indexOf(n.getText());
            return k >= 0 ? "##" + k : OPAQUE;
        }

        String staticArg(StaticArg a) {
            if (a instanceof TypeArg) return type(((TypeArg) a).getTypeArg());
            if (a instanceof IntArg) return size(((IntArg) a).getIntVal());
            return OPAQUE;
        }

        private String size(IntExpr e) {
            if (e instanceof IntBase) return ((IntBase) e).getIntVal().getIntVal().toString();
            if (e instanceof IntRef) return staticParam(((IntRef) e).getName());
            if (e instanceof IntBinaryOp) {
                IntBinaryOp x = (IntBinaryOp) e;
                return "(" + atom(x.getOp().getText()) + " " + size(x.getLeft()) + " " + size(x.getRight()) + ")";
            }
            return OPAQUE;
        }

        private String typeOf(Expr e) {
            Option<Type> t = e.getInfo().getExprType();
            return t.isSome() ? type(t.unwrap()) : OPAQUE;
        }

        /** The expression's term, or null where it lies outside the language. */
        String term(Expr e) {
            if (e instanceof VarRef) {
                Id id = ((VarRef) e).getVarId();
                if (id.getApiName().isSome() || !((VarRef) e).getStaticArgs().isEmpty()) return null;
                int k = params.lastIndexOf(id.getText());
                if (k >= 0) return "$" + k;
                k = sizes.indexOf(id.getText());
                if (k >= 0) return "(size " + k + " " + typeOf(e) + ")";
                return dotted && id.getText().equals("self") ? "$self" : null;
            }
            if (e instanceof IntLiteralExpr) return "(int " + ((IntLiteralExpr) e).getIntVal() + " " + typeOf(e) + ")";
            if (e instanceof FloatLiteralExpr) {
                FloatLiteralExpr x = (FloatLiteralExpr) e;
                BigInteger den = BigInteger.valueOf(x.getDenomBase()).pow(x.getDenomPower());
                BigInteger num = x.getIntPart().multiply(den).add(x.getNumerator());
                boolean negated = NumeralNumbers.kindOf(x.getText()) == NumeralNumbers.Kind.NEGATED;
                return "(point " + (negated ? "-" : "") + num + " " + den + " " + typeOf(e) + ")";
            }
            if (e instanceof BooleanLiteralExpr) return "(bool " + (((BooleanLiteralExpr) e).getBooleanVal() != 0) + ")";
            if (e instanceof _RewriteFnApp) {
                _RewriteFnApp x = (_RewriteFnApp) e;
                if (!(x.getFunction() instanceof FunctionalRef)) return null;
                String args = arguments(x.getArgument());
                return args == null ? null : call((FunctionalRef) x.getFunction(), args, count(x.getArgument()));
            }
            if (e instanceof OpExpr) {
                OpExpr x = (OpExpr) e;
                String args = terms(x.getArgs());
                return args == null ? null : call(x.getOp(), args, x.getArgs().size());
            }
            if (e instanceof NativeOperation) return operation((NativeOperation) e);
            if (e instanceof MethodInvocation) {
                MethodInvocation x = (MethodInvocation) e;
                if (!x.getStaticArgs().isEmpty()) return null;
                Option<Type> t = x.getObj().getInfo().getExprType();
                String self = term(x.getObj());
                String args = arguments(x.getArg());
                if (self == null || args == null || t.isNone()) return null;
                String owner = owner(t.unwrap());
                return owner == null ? null : "(send " + owner + " " + atom(simpleName(x.getMethod())) + " -1 " + self + args + ")";
            }
            return null;
        }

        private List<Expr> argumentList(Expr arg) {
            if (arg instanceof VoidLiteralExpr) return Collections.emptyList();
            if (!(arg instanceof TupleExpr)) return Collections.singletonList(arg);
            TupleExpr t = (TupleExpr) arg;
            return t.getVarargs().isSome() || !t.getKeywords().isEmpty() ? null : t.getExprs();
        }

        private int count(Expr arg) { return argumentList(arg).size(); }

        private String arguments(Expr arg) {
            List<Expr> es = argumentList(arg);
            return es == null ? null : terms(es);
        }

        private String terms(List<Expr> es) {
            StringBuilder b = new StringBuilder();
            for (Expr e : es) {
                String s = term(e);
                if (s == null) return null;
                b.append(' ').append(s);
            }
            return b.toString();
        }

        /** The type whose methods a call names: a trait's or an object's, not a type variable's. */
        private String owner(Type t) {
            if (t instanceof TraitSelfType) t = ((TraitSelfType) t).getNamed();
            return t instanceof TraitType ? type(t) : null;
        }

        private String call(FunctionalRef ref, String args, int count) {
            List<IdOrOp> names = ref.getNames();
            NativeHelper java = names.size() == 1 ? ForeignJava.only.method(names.get(0)) : null;
            if (java != null) return java(java, args);
            Option<Type> t = ref.getInfo().getExprType();
            if (t.isNone() || !(t.unwrap() instanceof ArrowType)) return null;
            ArrowType arrow = (ArrowType) t.unwrap();
            String name = atom(simpleName(ref.getOriginalName()));
            if (arrow.getMethodInfo().isSome()) {
                MethodInfo mi = arrow.getMethodInfo().unwrap();
                String owner = owner(mi.getSelfType());
                if (!ref.getStaticArgs().isEmpty() || owner == null) return null;
                return "(send " + owner + " " + name + " " + mi.getSelfPosition() + args + ")";
            }
            Option<APIName> api = names.size() == 1 ? names.get(0).getApiName() : ref.getOriginalName().getApiName();
            StringBuilder b = new StringBuilder("(call ").append(atom(api.isSome() ? api.unwrap().getText() : component));
            b.append(' ').append(name).append(" (");
            String sep = "";
            for (StaticArg a : ref.getStaticArgs()) {
                b.append(sep).append(staticArg(a));
                sep = " ";
            }
            return b.append(")").append(args).append(")").toString();
        }

        /** A call of a Java method, one that an import java names or the helper of a native operation. */
        private String java(NativeHelper h, String args) {
            return "(java " + h.getJavaClass() + " " + h.getMethod() + " " + atom(h.getDescriptor()) + args + ")";
        }

        /** The helper's call, with the transfers through which its arguments and its result pass. */
        private String operation(NativeOperation x) {
            if (x.getHelper().isNone()) return null;
            NativeHelper h = x.getHelper().unwrap();
            StringBuilder args = new StringBuilder();
            for (int i = 0; i < x.getArgs().size(); i++) {
                String arg = term(x.getArgs().get(i));
                if (arg == null) return null;
                NativeHelper transfer = NativeTypes.argumentTransfer(h, i);
                args.append(' ').append(transfer == null ? arg : java(transfer, " " + arg));
            }
            NativeHelper transfer = NativeTypes.resultTransfer(h);
            String call = java(h, args.toString());
            return transfer == null ? call : java(transfer, " " + call);
        }
    }

    private String qualified(Id n) {
        return (n.getApiName().isSome() ? n.getApiName().unwrap().getText() : component) + "." + n.getText();
    }
}
