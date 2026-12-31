package com.sun.fortress.compiler.codegen;

import static org.objectweb.asm.Opcodes.*;

import java.util.Arrays;
import java.util.List;

import com.sun.fortress.compiler.FactsPublisher;
import com.sun.fortress.compiler.GlobalEnvironment;
import com.sun.fortress.compiler.NamingCzar;
import com.sun.fortress.compiler.runtimeValues.ValueObjectMark;
import com.sun.fortress.nodes.APIName;
import com.sun.fortress.nodes.TraitDecl;
import com.sun.fortress.nodes.TraitObjectDecl;
import com.sun.fortress.nodes_util.NodeFactory;
import com.sun.fortress.nodes_util.NodeUtil;
import com.sun.fortress.runtimeSystem.CompiledName;
import com.sun.fortress.runtimeSystem.InstantiatingClassloader;
import com.sun.fortress.runtimeSystem.ManglingClassWriter;
import com.sun.fortress.runtimeSystem.Naming;
import com.sun.fortress.useful.F;

/**
 * The headers of the classes that the code generator makes for a trait or an object: the class of the type, and for a trait
 * the class beside it, $DefaultTraitMethods, whose bodies the classes below inherit.  They follow from the declaration alone.
 * The code generator writes the classes by them, the component publishes them (FactsPublisher), and the code of another
 * component is made with what it published.
 *
 * What is published is one term:
 *
 *   (KIND SUPERCLASS (INTERFACE...) (STATIC-PARAMETER...))
 *
 * where KIND is trait, object or value, SUPERCLASS that of the class with a trait's bodies or of the object's class, and a
 * static parameter its kind and its name (Naming.XlationData).  The names are the JVM's.  A class of the component itself
 * stands without the component, as $Shape, since another component can take its place (linker/Linker).
 */
public final class TypeClasses {

    private final String kind;
    private final String className;
    final String superName;
    final String[] parents;

    /** The classes of a declaration of the component; className is what the type's class calls itself, static parameters and all. */
    TypeClasses(TraitObjectDecl d, String className, APIName component, String erased) {
        boolean trait = d instanceof TraitDecl, top = className.equals(NamingCzar.fortressAny);
        String[] payload = trait ? null : NamingCzar.payloadFor(NodeUtil.getName(d).getText(), component);
        this.kind = trait ? "trait" : d.getHeader().getMods().isValue() ? "value" : "object";
        this.className = className;
        this.parents = top ? new String[0] : NamingCzar.extendsClauseToInterfaces(d.getHeader().getExtendsClause(), component, erased);
        this.superName = payload != null ? payload[0] : top ? NamingCzar.FValueType
                       : parents.length > 0 ? parents[0] + NamingCzar.springBoard : NamingCzar.internalObject;
    }

    private TypeClasses(String kind, String className, String superName, String[] parents) {
        this.kind = kind;
        this.className = className;
        this.superName = superName;
        this.parents = parents;
    }

    /** The class of the type. */
    ManglingClassWriter.Header ofType() {
        if (kind.equals("trait"))
            return new ManglingClassWriter.Header(ACC_PUBLIC | ACC_ABSTRACT | ACC_INTERFACE, NamingCzar.internalObject, parents);
        String[] interfaces = parents;
        if (kind.equals("value")) {
            interfaces = Arrays.copyOf(parents, parents.length + 1);
            interfaces[parents.length] = org.objectweb.asm.Type.getInternalName(ValueObjectMark.class);
        }
        return new ManglingClassWriter.Header(ACC_PUBLIC + ACC_SUPER + ACC_FINAL, superName, interfaces);
    }

    /**
     * The class of a trait with methods that its component's api does not declare.  Their code lies in an interface of their
     * own, with the header of ofType, which the trait's class extends first.  It is not published: no other component names it,
     * and it is below nothing that the trait's class is not below.
     */
    ManglingClassWriter.Header ofTypeWithUnexported() {
        String[] interfaces = new String[parents.length + 1];
        interfaces[0] = className + NamingCzar.unexportedMethods;
        System.arraycopy(parents, 0, interfaces, 1, parents.length);
        return new ManglingClassWriter.Header(ofType().access, NamingCzar.internalObject, interfaces);
    }

    /** The class with a trait's bodies. */
    ManglingClassWriter.Header ofBodies() {
        return new ManglingClassWriter.Header(ACC_PUBLIC | ACC_ABSTRACT, superName, new String[] { className });
    }

    /** What the component publishes of the declaration's classes. */
    public static String published(TraitObjectDecl d, APIName component) {
        Naming.XlationData parameters = new Naming.XlationData(d instanceof TraitDecl ? Naming.TRAIT_GENERIC_TAG : Naming.OBJECT_GENERIC_TAG);
        String own = NamingCzar.javaPackageClassForApi(component);
        String className = CodeGen.stemFromId(NodeUtil.getName(d), own) +
                           NamingCzar.genericDecoration(d.getHeader().getStaticParams(), parameters, component);
        TypeClasses c = new TypeClasses(d, className, component, "");
        StringBuilder b = new StringBuilder("(").append(c.kind).append(' ').append(withoutOwn(c.superName, own)).append(" (");
        String sep = "";
        for (String p : c.parents) {
            b.append(sep).append(withoutOwn(p, own));
            sep = " ";
        }
        b.append(") (");
        sep = "";
        List<String> kinds = parameters.staticParameterKinds(), names = parameters.staticParameterNames();
        for (int i = 0; i < kinds.size(); i++) {
            b.append(sep).append('(').append(kinds.get(i)).append(' ').append(FactsPublisher.atom(names.get(i))).append(')');
            sep = " ";
        }
        return b.append("))").toString();
    }

    private static String withoutOwn(String name, final String own) {
        return FactsPublisher.atom(CompiledName.read(name).withStems(new F<String, String>() {
            public String apply(String stem) { return stem.startsWith(own + "$") ? stem.substring(own.length()) : stem; }
        }).text());
    }

    private static String withOwn(Object name, final String own) {
        return CompiledName.read((String) name).withStems(new F<String, String>() {
            public String apply(String stem) { return stem.startsWith("$") ? own + stem : stem; }
        }).text();
    }

    /** The classes of the type of that name, which has no static parameters, by what the component published. */
    @SuppressWarnings("unchecked")
    private static TypeClasses read(String term, String own, String type) {
        List<Object> t = (List<Object>) NumeralCoercionFold.parse(term);
        List<Object> parents = (List<Object>) t.get(2);
        String[] interfaces = new String[parents.size()];
        for (int i = 0; i < interfaces.length; i++) interfaces[i] = withOwn(parents.get(i), own);
        return new TypeClasses((String) t.get(0), own + "$" + type, withOwn(t.get(1), own), interfaces);
    }

    /** For the code of the reader: the headers of the classes of the other components whose apis the environment holds, from the facts that they publish. */
    public static ManglingClassWriter.Others published(APIName reader, final NumeralCoercionFold.Facts facts, final GlobalEnvironment env) {
        final String itself = NamingCzar.javaPackageClassForApi(reader, ".");
        return new ManglingClassWriter.Others() {
            private String api(String component) {
                return component.startsWith(NamingCzar.fortressPackage + ".") ? component.substring(NamingCzar.fortressPackage.length() + 1) : component;
            }

            @Override
            public boolean hold(String file) {
                String component = InstantiatingClassloader.topLevelName(file);
                return component != null &&
                       (component.equals(itself) || env.definesApi(NodeFactory.makeAPIName(NodeFactory.repoSpan, api(component))));
            }

            @Override
            public ManglingClassWriter.Header header(String file) {
                String component = InstantiatingClassloader.topLevelName(file);
                if (component.equals(itself) || !file.startsWith("$", component.length())) return null;
                String own = component.replace('.', '/'), type = Naming.demangleFortressIdentifier(file).substring(own.length() + 1);
                boolean bodies = type.endsWith(NamingCzar.springBoard);
                if (bodies) type = type.substring(0, type.length() - NamingCzar.springBoard.length());
                // Another class than a type's: a closure's, a type descriptor's, one that the class loader stamps from a template.
                if (type.indexOf('$') >= 0 || CompiledName.read(type).hasBrackets()) return null;
                List<String> f = facts.get(api(component), "class " + FactsPublisher.atom(type));
                if (f.isEmpty()) return null;
                TypeClasses c = read(f.get(0), own, type);
                return bodies ? c.ofBodies() : c.ofType();
            }
        };
    }
}
