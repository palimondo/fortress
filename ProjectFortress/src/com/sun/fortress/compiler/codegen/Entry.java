/*******************************************************************************
    Use is subject to license terms.

    This distribution may include materials developed by third parties.
 ******************************************************************************/

package com.sun.fortress.compiler.codegen;

import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

import org.objectweb.asm.MethodVisitor;
import org.objectweb.asm.Opcodes;

import com.sun.fortress.compiler.NamingCzar;
import com.sun.fortress.compiler.typechecker.StaticTypeReplacer;
import com.sun.fortress.nodes.APIName;
import com.sun.fortress.nodes.Id;
import com.sun.fortress.nodes.Node;
import com.sun.fortress.nodes.NodeUpdateVisitor;
import com.sun.fortress.nodes.StaticArg;
import com.sun.fortress.nodes.StaticParam;
import com.sun.fortress.nodes.TraitType;
import com.sun.fortress.nodes.TupleType;
import com.sun.fortress.nodes.Type;
import com.sun.fortress.nodes_util.NodeFactory;
import com.sun.fortress.nodes_util.NodeUtil;
import com.sun.fortress.runtimeSystem.CompiledName;
import com.sun.fortress.runtimeSystem.Flatten;
import com.sun.fortress.runtimeSystem.Naming;
import com.sun.fortress.runtimeSystem.Slots;

/**
 * The JVM method in which a declaration's code stands, at an instance of its static parameters:
 * its class, its name, its signature, the kind of JVM call that reaches it, and the form in
 * which each parameter and the result travel.  The code generator asks {@link #of} wherever it
 * writes a declaration's method and wherever an arm of a dispatch method calls one, so the
 * method is written and called as one and the same.
 */
public final class Entry {

    /** Which of the JVM methods of a declaration: one declaration's code can be reached in more than one. */
    public enum Place {
        /**
         * What a call f(x) reaches: a static method of the component's class; where the
         * declaration has static parameters, or is a functional method or a constructor of a
         * type that has some, the static method of the class made from its template at them.
         * A functional method's passes the call on to the method of its type.
         */
        FUNCTION,
        /**
         * What a dotted call x.m(y) reaches in the declaring type: the type's own method; for a
         * method with static parameters its finder, which answers the closure of the method's
         * body at them.  self is the receiver, and no parameter.
         */
        METHOD,
        /**
         * The method that holds the declaration's body in its type: in a trait a static method
         * of its springboard, which takes self first; in an object the object's own method, which
         * stands apart from the method that a call reaches; for a method with static parameters
         * the static method of the class made from its template, which takes self first.
         */
        BODY,
        /** The constructor of an object's class, which the object's function calls. */
        INIT
    }

    /** The kind of JVM call that reaches the method. */
    public enum Call {
        STATIC(Opcodes.INVOKESTATIC),
        CLASS(Opcodes.INVOKEVIRTUAL),
        INTERFACE(Opcodes.INVOKEINTERFACE),
        CONSTRUCTOR(Opcodes.INVOKESPECIAL);

        public final int opcode;

        Call(int opcode) {
            this.opcode = opcode;
        }
    }

    /** The form in which a value travels. */
    public enum Form {
        /** One reference to the value's object. */
        BOX
    }

    /** A JVM parameter, or the result. */
    public static final class Passed {
        /** The place of self where no parameter of the declaration is self. */
        public static final int SELF = -1;
        /** The place of the result. */
        public static final int RESULT = -2;

        /**
         * The place, from 0, among the declaration's parameters of the one that this value is,
         * or is an element of: a declaration's one parameter of a tuple type travels as the
         * tuple's elements, one JVM parameter each (Flatten).
         */
        public final int parameter;
        public final String desc;
        public final Form form;

        Passed(int parameter, String desc, Form form) {
            this.parameter = parameter;
            this.desc = desc;
            this.form = form;
        }
    }

    /**
     * The template from which a class is made for each instance.  Its class has the name
     *
     *   PKG.component GEAR $function[\t1;t2;n3;o4\]ENVELOPE$Arrow[\d1;d2;r\]
     *
     * where t1, t2, n3, o4 are the static parameters, GEAR and ENVELOPE are Unicode's, and
     * Arrow[\d1;d2;r\] is the schema: the declaration's own arrow type over them, which tells
     * the templates of one function's overloads apart.  A static argument takes its static
     * parameter's place in the name (Naming.genericFunctionPkgClass).  The schema has the
     * types under their declared names, which a reference knows too: making a type's names
     * canonical belongs in the static analysis.
     */
    private static final class Template {
        final String pkg, function, schema;
        final List<StaticParam> statics;
        /* Where the declaration stands, which the name leaves out, as it does the static parameters' bounds. */
        final String place;

        Template(String pkg, String function, String schema, List<StaticParam> statics, String place) {
            this.pkg = pkg;
            this.function = function;
            this.schema = schema;
            this.statics = statics;
            this.place = place;
        }

        String at(String decoration) {
            return Naming.genericFunctionPkgClass(pkg, function, decoration, schema);
        }
    }

    /** The class's internal name. */
    public final String owner;
    public final String name;
    public final Call call;
    /** The JVM parameters in order; none for a finder, whose closure takes the call's arguments. */
    public final List<Passed> parameters;
    /** The result; null for a finder and for a constructor. */
    public final Passed result;
    private final String signature;
    private final Template template;
    private final String decoration;
    /* The class's name for a function's arrow type at the instance; null for a type's own methods. */
    private final String arrow;

    private Entry(String owner, String name, Call call, List<Passed> parameters, Passed result,
                  String signature, Template template, String decoration, String arrow) {
        this.owner = owner;
        this.name = name;
        this.call = call;
        this.parameters = parameters;
        this.result = result;
        this.signature = signature;
        this.template = template;
        this.decoration = decoration;
        this.arrow = arrow;
    }

    private Entry(String owner, String name, Call call, List<Passed> parameters, Passed result, String arrow) {
        this(owner, name, call, parameters, result,
             Naming.makeMethodDesc(descriptors(parameters), result == null ? Naming.descVoid : result.desc), null, null, arrow);
    }

    /** The signature of a finder: the hash and the text of the static arguments, for a closure. */
    public static final String FINDER_SIGNATURE = "(JLjava/lang/String;)Ljava/lang/Object;";

    /**
     * The entry of the declaration d at the place, at the static arguments at.  They stand in
     * the order of d.statics(place); null stands for the static parameters themselves, the
     * instance at which the declaration's own code is written.  A plain type name in at is one
     * of d's api or component, as in d's own types (writtenIn).
     */
    public static Entry of(FnNameInfo d, Place place, List<StaticArg> at) {
        List<StaticParam> statics = d.statics(place);
        StaticTypeReplacer inst = at == null || statics.isEmpty() ? null : new StaticTypeReplacer(statics, at);
        boolean generic = !d.static_params.isEmpty();
        switch (place) {
        case FUNCTION: {
            List<Passed> parameters = parameters(d, inst, false);
            Passed result = result(d, inst);
            String text = NamingCzar.idOrOpToString(d.getName());
            String pkg = NamingCzar.apiAndMethodToMethodOwner(d.ifNone, text);
            text = NamingCzar.apiAndMethodToMethod(d.ifNone, text);
            return statics.isEmpty()
                ? new Entry(pkg, text, Call.STATIC, parameters, result, arrow(d, inst))
                : ofTemplate(new Template(pkg, text, schema(d), statics, d.place()), decoration(statics, at, d), parameters, result,
                             arrow(d, inst));
        }
        case METHOD: {
            Call call = d.typeIsObject ? Call.CLASS : Call.INTERFACE;
            return generic
                ? new Entry(typeClass(d, inst), NamingCzar.genericMethodName(d, d.self, d.ifNone), call,
                            Collections.<Passed>emptyList(), null, FINDER_SIGNATURE, null, null, null)
                : new Entry(typeClass(d, inst), dotted(d), call, parameters(d, inst, true), result(d, inst), null);
        }
        case BODY: {
            if (generic) return ofClosureBody(d, statics, at, inst);
            if (d.typeIsObject) return of(d, Place.METHOD, at).pawned();
            List<Passed> parameters = parameters(d, inst, true);
            parameters.add(0, new Passed(d.self, NamingCzar.jvmTypeDesc(type(d, inst), d.ifNone, Flatten.Role.ELEMENT), Form.BOX));
            return new Entry(typeClass(d, inst) + NamingCzar.springBoard, dotted(d), Call.STATIC, parameters, result(d, inst), null);
        }
        case INIT:
            return new Entry(typeClass(d, inst), "<init>", Call.CONSTRUCTOR, parameters(d, inst, false), null, null);
        }
        throw new AssertionError(place);
    }

    /**
     * The static arguments args, written in the component c, for a declaration of any api: each
     * plain type name, which is one of c's own types, with c's name before it.
     */
    public static List<StaticArg> writtenIn(final APIName c, List<StaticArg> args) {
        return new NodeUpdateVisitor() {
            @Override
            public Node forTraitType(TraitType that) {
                TraitType t = (TraitType) super.forTraitType(that);
                Id id = t.getName();
                return id.getApiName().isSome() ? t
                    : new TraitType(t.getInfo(), NodeFactory.makeId(NodeUtil.getSpan(id), c, id.getText()),
                                    t.getArgs(), t.getTraitStaticParams());
            }
        }.recurOnListOfStaticArg(args);
    }

    /** The entry of a function expression or a local function: the method of its closure's class className. */
    public static Entry ofClosure(FnNameInfo d, String className) {
        return new Entry(className, Naming.APPLY_METHOD, Call.CLASS, parameters(d, null, false), result(d, null), null);
    }

    /* The body of a method with static parameters: the function of self, at the type's own
       class, and the method's other parameters, each one argument of its closure. */
    private static Entry ofClosureBody(FnNameInfo d, List<StaticParam> statics, List<StaticArg> at, StaticTypeReplacer inst) {
        FnNameInfo closure = d.convertGenericMethodToClosureDecl();
        List<Passed> parameters = new ArrayList<Passed>();
        for (Passed p : parameters(closure, inst, false)) {
            int place = p.parameter - 1;
            parameters.add(p.parameter == 0
                ? new Passed(d.self, Naming.internalToDesc(typeClass(d, inst)), Form.BOX)
                : new Passed(d.self != Naming.NO_SELF && place >= d.self ? place + 1 : place, p.desc, p.form));
        }
        return ofTemplate(new Template(NamingCzar.javaPackageClassForApi(d.type.getName().getApiName().unwrap(d.ifNone)),
                                       d.type.getName().getText() + Naming.UP_INDEX + d.getName().getText(),
                                       schema(closure), statics, d.place()),
                          decoration(statics, at, d), parameters, result(d, inst), null);
    }

    private static Entry ofTemplate(Template template, String decoration, List<Passed> parameters, Passed result, String arrow) {
        return new Entry(template.at(decoration), Naming.APPLIED_METHOD, Call.STATIC, parameters, result,
                         Naming.makeMethodDesc(descriptors(parameters), result.desc), template, decoration, arrow);
    }

    private static String dotted(FnNameInfo d) {
        return Naming.fmDottedName(NamingCzar.idOrOpToString(d.getName()), d.self);
    }

    private static String schema(FnNameInfo d) {
        return arrow(d, null);
    }

    private static String arrow(FnNameInfo d, StaticTypeReplacer inst) {
        Type t = d.functionArrowType();
        return NamingCzar.jvmTypeDesc(inst == null ? t : inst.replaceIn(t), d.ifNone, Flatten.Role.CLASS);
    }

    private static String decoration(List<StaticParam> statics, List<StaticArg> at, FnNameInfo d) {
        return at == null ? NamingCzar.genericDecoration(statics, null, d.ifNone)
                          : NamingCzar.instantiatedGenericDecoration(at, d.ifNone);
    }

    private static Type type(FnNameInfo d, StaticTypeReplacer inst) {
        return inst == null ? d.type : inst.replaceIn(d.type);
    }

    private static String typeClass(FnNameInfo d, StaticTypeReplacer inst) {
        return NamingCzar.jvmTypeDesc(type(d, inst), d.ifNone, Flatten.Role.INTERFACE);
    }

    private static Passed result(FnNameInfo d, StaticTypeReplacer inst) {
        Type t = d.returnType();
        return new Passed(Passed.RESULT,
                          NamingCzar.jvmTypeDesc(inst == null ? t : inst.replaceIn(t), d.ifNone, Flatten.Role.RESULT), Form.BOX);
    }

    /*
     * The JVM parameters of d's parameters, in order, self's too, or without it.  The declaration
     * settles their number for every instance: one parameter whose declared type is no tuple type
     * travels as one value, also where the instance makes that type a tuple type.
     */
    private static List<Passed> parameters(FnNameInfo d, StaticTypeReplacer inst, boolean withoutSelf) {
        Type t = d.paramType();
        List<String> descs = inst == null || NodeUtil.isVoidType(t) ? NamingCzar.jvmParameters(t, d.ifNone)
            : t instanceof TupleType ? NamingCzar.jvmParameters(inst.replaceIn(t), d.ifNone)
            : Collections.singletonList(NamingCzar.jvmTypeDesc(inst.replaceIn(t), d.ifNone, Flatten.Role.ELEMENT));
        List<Passed> result = new ArrayList<Passed>();
        for (int i = 0; i < descs.size(); i++)
            if (!(withoutSelf && i == d.self))
                result.add(new Passed(d.parameterCount == 1 ? 0 : i, descs.get(i), Form.BOX));
        return result;
    }

    private static String descriptors(List<Passed> parameters) {
        StringBuilder b = new StringBuilder();
        for (Passed p : parameters) b.append(p.desc);
        return b.toString();
    }

    /** The method's JVM signature. */
    public String signature() {
        return signature;
    }

    /** Where the method's code finds its parameters, the receiver first where the method has one. */
    public Slots slots() {
        return call == Call.STATIC ? Slots.ofStatic(signature) : Slots.ofInstance(signature);
    }

    /**
     * The signature of apply in the closure class that is made from the template: the method's
     * own, but that a generic method's closure takes self at the type that the call gives it,
     * the first static parameter.
     */
    public String closureSignature() {
        StaticParam first = template.statics.get(0);
        return first.getName().getText().equals(Naming.UP_INDEX)
            ? Naming.replaceNthSigParameter(signature, 0, Naming.internalToDesc(Naming.UP_INDEX)) : signature;
    }

    /**
     * The name under which a scope's dispatch methods and classes take the entry's place
     * (NamingCzar.OverloadNames): a method's name at its signature, or its template's.
     */
    public String nameAtInstance() {
        return template != null ? templateClass()
            : signature.equals(FINDER_SIGNATURE) ? name : NamingCzar.OverloadNames.method(name, signature);
    }

    /**
     * The declaration's own method, where taken holds the names of its scope's dispatch methods
     * and classes: apart from the one that takes this entry's name, if one does.
     */
    public Entry own(NamingCzar.OverloadNames taken) {
        String called = nameAtInstance();
        return !taken.takes(called) ? this : template == null ? pawned()
            : named(template.pkg, NamingCzar.ownName(template.function, true) + taken.apart(called, template.place));
    }

    /** Tells names of this generic declaration's template, for those of the scope that have its name (own). */
    public void declareIn(NamingCzar.OverloadNames names) {
        names.declare(nameAtInstance(), template.place);
    }

    /** The same entry under the name that a declaration's own method has beside a dispatch method (NamingCzar.ownName). */
    public Entry pawned() {
        if (template == null)
            return new Entry(owner, NamingCzar.ownName(name, true), call, parameters, result, signature, null, null, arrow);
        return named(template.pkg, NamingCzar.ownName(template.function, true));
    }

    /** What a call that writes the static arguments of this generic function reaches (Naming.WRITTEN_TAG). */
    public Entry written() {
        return named(template.pkg, template.function + Naming.WRITTEN_TAG);
    }

    /** The dispatch method that takes this entry's place under the name function in the class pkg. */
    public Entry named(String pkg, String function) {
        if (template == null)
            return new Entry(pkg, function, call, parameters, result, signature, null, null, arrow);
        Template t = new Template(pkg, function, template.schema, template.statics, template.place);
        return new Entry(t.at(decoration), name, call, parameters, result, signature, t, decoration, arrow);
    }

    /** The same method, called on a receiver of the class receiverClass, a class or an interface as call says. */
    public Entry on(String receiverClass, Call call) {
        return new Entry(receiverClass, name, call, parameters, result, signature, template, decoration, arrow);
    }

    /** Whether the method stands in a class that is made from a template for each instance. */
    public boolean isTemplate() {
        return template != null;
    }

    /** The name of the template's class file, which leaves the static parameters out. */
    public String templateClass() {
        return templateClass(CompiledName.TEMPLATE_ARGUMENTS);
    }

    /** The name of the template's class at the decoration that names an instance's static arguments. */
    public String templateClass(String decoration) {
        return template.at(decoration);
    }

    /** The template's static parameters, as the class loader reads them. */
    public Naming.XlationData templateData() {
        Naming.XlationData data = CodeGen.xlationData(Naming.FUNCTION_GENERIC_TAG);
        NamingCzar.genericDecoration(template.statics, data, null);
        return data;
    }

    /**
     * Pushes a function's closure, the object that is the function as a value: a template's
     * class is the closure's class too; for another function the class loader makes the class
     * that has this name, whose apply calls the method (InstantiatingClassloader.instantiateClosure).
     */
    public void pushClosure(MethodVisitor mv) {
        mv.visitFieldInsn(Opcodes.GETSTATIC, template != null ? owner : owner + "$" + name + Naming.ENVELOPE + "$" + arrow,
                          Naming.CLOSURE_FIELD_NAME, Naming.internalToDesc(arrow));
    }

    /** Whether the closure is a function at the arrow type of the class arrow. */
    public boolean isClosureOf(String arrow) {
        return arrow.equals(this.arrow);
    }

    /** Writes the call, with the arguments on the stack. */
    public void call(MethodVisitor mv) {
        mv.visitMethodInsn(call.opcode, owner, name, signature);
    }

    @Override
    public String toString() {
        return call + " " + owner + "." + name + signature;
    }
}
