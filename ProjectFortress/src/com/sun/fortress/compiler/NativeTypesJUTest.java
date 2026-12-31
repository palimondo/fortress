/*******************************************************************************
    Copyright 2009, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

 ******************************************************************************/
package com.sun.fortress.compiler;

import java.util.Arrays;
import java.util.List;

import com.sun.fortress.nodes.APIName;
import com.sun.fortress.nodes.Id;
import com.sun.fortress.nodes.NativeHelper;
import com.sun.fortress.nodes.StaticArg;
import com.sun.fortress.nodes.TraitType;
import com.sun.fortress.nodes.Type;
import com.sun.fortress.nodes_util.NodeFactory;
import com.sun.fortress.nodes_util.Span;
import com.sun.fortress.useful.TestCaseWrapper;

/** The table that sets a Java type against a Fortress type, and the rule that picks a helper by it. */
public class NativeTypesJUTest extends TestCaseWrapper {

    private static final Span S = NodeFactory.makeSpan("test");
    private static final String STORE = "Lcom/sun/fortress/compiler/runtimeValues/FortressArrayStore;";

    private boolean compilerWorld;

    protected void setUp() {
        compilerWorld = WellKnownNames.areCompilerLibraries();
        WellKnownNames.useFortressLibraries();
    }

    protected void tearDown() {
        if (compilerWorld) WellKnownNames.useCompilerLibraries();
        else WellKnownNames.useFortressLibraries();
    }

    private static Type type(String api, String name, StaticArg... args) {
        return NodeFactory.makeTraitType(S, false, NodeFactory.makeId(S, api(api), name), Arrays.asList(args));
    }

    private static APIName api(String name) { return NodeFactory.makeAPIName(S, name); }

    private static String imported(String desc, String method, boolean result) {
        NativeTypes.Row r = NativeTypes.importRow(desc, method, result);
        if (r == null) return null;
        Id name = ((TraitType) r.fortress).getName();
        return name.getApiName().unwrap().getText() + "." + name.getText();
    }

    public void testAnImportReadsOneRowOfAJavaType() {
        assertEquals("FortressLibrary.ZZ32", imported("I", "intLT", false));
        assertEquals("FortressLibrary.ZZ64", imported("J", "longAdd", true));
        assertEquals("FortressLibrary.RR64", imported("D", "doubleAdd", true));
        assertEquals("FortressLibrary.String", imported("Ljava/lang/String;", "typeName", true));
        assertEquals("FortressLibrary.ZZ", imported("Ljava/math/BigInteger;", "bigAdd", true));
        assertEquals("FortressBuiltin.Boolean", imported("Z", "intLT", true));
        assertEquals("FortressBuiltin.RR32", imported("F", "floatAdd", true));
        assertEquals("FortressLibrary.JavaArrayStore", imported(STORE, "get", false));
        assertNull("a class that no row names", imported("Ljava/util/List;", "f", false));
        WellKnownNames.useCompilerLibraries();
        assertEquals("CompilerBuiltin.ZZ32", imported("I", "intLT", false));
        assertEquals("CompilerBuiltin.JavaString", imported("Ljava/lang/String;", "typeName", true));
        assertEquals("CompilerBuiltin.ZZ32Vector", imported("[I", "getSize", false));
        assertEquals("Lcom/sun/fortress/compiler/runtimeValues/FZZ32;", NativeTypes.importRow("I", "", false).inWrapper());
        assertEquals("Lcom/sun/fortress/compiler/runtimeValues/FJavaString;",
                     NativeTypes.importRow("Ljava/lang/String;", "", false).inWrapper());
    }

    /** A transfer method's name gives its one parameter, or its result, the type that it carries. */
    public void testAnImportReadsATransferAtItsType() {
        assertEquals("FortressBuiltin.Char", imported("I", "charCodePointWithSpecialCompilerHackForCharacterArgumentType", false));
        assertEquals("FortressLibrary.ZZ32", imported("I", "charCodePointWithSpecialCompilerHackForCharacterArgumentType", true));
        assertEquals("FortressBuiltin.NN32", imported("I", "makeNN32FromZZ32WithSpecialCompilerHackForNN32ResultType", true));
        assertEquals("FortressLibrary.NN64", imported("J", "makeNN64FromZZ64WithSpecialCompilerHackForNN64ResultType", true));
        assertEquals("FortressBuiltin.NN16", imported("I", "makeNN16FromZZ32WithSpecialCompilerHackForNN16ResultType", true));
    }

    /** Each transfer that a row names is a method of its helper class. */
    public void testTheTransfersAreThere() throws Exception {
        for (int world = 0; world < 2; world++) {
            for (NativeTypes.Row r : NativeTypes.rows())
                for (NativeHelper h : new NativeHelper[] { r.toImported(), r.fromImported() })
                    if (h != null) Class.forName(h.getJavaClass()).getMethod(h.getMethod(), r.java);
            WellKnownNames.useCompilerLibraries();
        }
    }

    /** The helper that the rule picks for a declaration of these types, as method and descriptor, or the refusal. */
    private static String pick(String helper, final Type result, final Type... parameters) {
        final APIName unit = api("Unit");
        NativeTypes.Choice c = NativeTypes.choose(NativeTypes.HELPERS + helper, new NativeTypes.Declaration() {
            public List<String> arguments() { return Arrays.asList("a", "b", "c").subList(0, parameters.length); }
            public boolean carries(NativeTypes.Row r) { return true; }
            public boolean takes(int i, NativeTypes.Row r) { return r.names(parameters[i], unit); }
            public boolean gives(NativeTypes.Row r) { return r.names(result, unit); }
            public String types() { return Arrays.asList(parameters) + "->" + result; }
            public String self() { return "self"; }
        });
        return c.refusal != null ? c.refusal : c.method.getName() + org.objectweb.asm.Type.getMethodDescriptor(c.method);
    }

    public void testTheArrayStoresAreReadByNameAtAnyStaticArguments() {
        Type zz32 = type("FortressLibrary", "ZZ32"), any = Types.ANY;
        Type e = NodeFactory.makeVarType(S, "E");
        Type plain = type("FortressLibrary", "JavaArrayStore");
        Type generic = type("FortressLibrary", "JavaArrayStore", NodeFactory.makeTypeArg(e));
        for (Type store : Arrays.asList(plain, generic)) {
            assertEquals("get(" + STORE + "I)Ljava/lang/Object;", pick("arrayOps.get", any, store, zz32));
            assertEquals("make(I)" + STORE, pick("arrayOps.make", store, zz32));
            assertEquals("an element of any type at Object", "init(" + STORE + "ILjava/lang/Object;)Z",
                         pick("arrayOps.init", type("FortressBuiltin", "Boolean"), store, zz32, e));
        }
        String refused = pick("arrayOps.get", any, type("FortressLibrary", "JavaRR64ArrayStore"), zz32);
        assertTrue(refused, refused.contains("has no overload that fits the declaration's types"));
    }

    public void testAParameterOfTypeStringIsNotCarried() {
        Type string = type("FortressLibrary", "String"), flat = type("FlatString", "FlatString"), zz32 = type("FortressLibrary", "ZZ32");
        assertEquals("nativeStrlen(Ljava/lang/String;)I", pick("simpleConcatenate.nativeStrlen", zz32, flat));
        String refused = pick("simpleConcatenate.nativeStrlen", zz32, string);
        assertTrue(refused, refused.contains("no Java type carries the declared type of parameter a."));
        assertEquals("intToString(I)Ljava/lang/String;", pick("simpleIntArith.intToString", string, zz32));
    }

    public void testATypeOfTheSameJavaTypeIsAnother() {
        Type zz32 = type("FortressLibrary", "ZZ32"), nn32 = type("FortressBuiltin", "NN32"), zz64 = type("FortressLibrary", "ZZ64");
        assertEquals("intNeg(I)I", pick("simpleIntArith.intNeg", nn32, nn32));
        String refused = pick("simpleLongArith.longNeg", zz64, zz32);
        assertTrue(refused, refused.contains("has no overload that fits"));
        refused = pick("simpleIntArith.intNeg", zz32, type("Unit", "ZZ32"));
        assertTrue("a program's own type of a row's name: " + refused, refused.contains("no Java type carries"));
    }
}
