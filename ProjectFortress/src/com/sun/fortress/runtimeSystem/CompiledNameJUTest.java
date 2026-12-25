package com.sun.fortress.runtimeSystem;

import java.util.Arrays;
import java.util.Collections;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

import com.sun.fortress.compiler.nativeInterface.SignatureParser;
import com.sun.fortress.runtimeSystem.CompiledName.Kind;
import com.sun.fortress.useful.TestCaseWrapper;

/** Each form of a compiled name reads as its kind and its parts, comes back as it was, in both spellings, and is stamped and refused as a whole. */
public class CompiledNameJUTest extends TestCaseWrapper {

    private static final String ZZ32 = "com/sun/fortress/compiler/runtimeValues/FZZ32";
    private static final String LIB = "fortress/FortressLibrary";

    /* Each form: its kind, its spelling, its spelling in a class file, its static arguments. */
    private static final Object[][] FORMS = {
        { Kind.CLASS, "java/lang/Object", "java/lang/Object" },
        { Kind.CLASS, ZZ32, ZZ32 },
        { Kind.CLASS, LIB + "$String", LIB + "$String" },
        { Kind.CLASS, LIB, LIB },
        { Kind.CLASS, LIB + "$String$RTTIc", LIB + "$String$RTTIc" },
        { Kind.CLASS, "List$fn@208:13-47", "List$\\=fn@208\\!13-47" },
        { Kind.WORD, "MicroGpt", "MicroGpt" },
        { Kind.WORD, "T", "T" },
        { Kind.WORD, "\u261d", "\u261d" },
        { Kind.WORD, "+", "+" },
        { Kind.WORD, "-", "-" },
        { Kind.VOID, "\u2603", "\u2603" },
        { Kind.SIZE, "17", "17" },
        { Kind.SIZE, "-3", "-3" },
        { Kind.OPEN_SIZE, "s0\u23861\u2386+", "s0\u23861\u2386+" },
        { Kind.INSTANCE, LIB + "$Maybe\u27e6T\u27e7", LIB + "$Maybe\u27e6T\u27e7", "T" },
        { Kind.INSTANCE, LIB + "$Array2\u27e6" + ZZ32 + ",0,s0\u23861\u2386+\u27e7",
          LIB + "$\\=Array2\u27e6com\\|sun\\|fortress\\|compiler\\|runtimeValues\\|FZZ32,0,s0\u23861\u2386+\u27e7",
          ZZ32, "0", "s0\u23861\u2386+" },
        { Kind.INSTANCE, LIB + "$Maybe\u27e6\u27e7", LIB + "$Maybe\u27e6\u27e7" },
        { Kind.INSTANCE, LIB + "$Maybe\u27e6T\u27e7$DefaultTraitMethods", LIB + "$Maybe\u27e6T\u27e7$DefaultTraitMethods", "T" },
        { Kind.INSTANCE, "C$Op\u276e+,\u2229\u276f$RTTIc", "C$Op\u276e+,\u2229\u276f$RTTIc", "+", "\u2229" },
        { Kind.INSTANCE, "C$fn@3:1-9\u27e6E,F\u27e7", "C$\\=fn@3\\!1-9\u27e6E,F\u27e7", "E", "F" },
        { Kind.TUPLE, "Tuple\u27e6T,Tuple\u27e6E,R\u27e7\u27e7", "Tuple\u27e6T,Tuple\u27e6E,R\u27e7\u27e7", "T", "Tuple\u27e6E,R\u27e7" },
        { Kind.ARROW, "Arrow\u27e6\u2603,C$X\u27e7", "\\=Arrow\u27e6\u2603,C\\%X\u27e7", "\u2603", "C$X" },
        { Kind.UNION, "Union\u27e6A,B\u27e7", "Union\u27e6A,B\u27e7", "A", "B" },
        { Kind.INTERSECTION, "Intersection\u27e6A,B\u27e7", "Intersection\u27e6A,B\u27e7", "A", "B" },
        { Kind.CONCRETE_TUPLE, "ConcreteTuple\u27e6T,T\u27e7", "ConcreteTuple\u27e6T,T\u27e7", "T", "T" },
        { Kind.ANY_TUPLE, "AnyTuple\u27e63\u27e7", "AnyTuple\u27e63\u27e7", "3" },
        { Kind.ANY_CONCRETE_TUPLE, "AnyConcreteTuple\u27e63\u27e7", "AnyConcreteTuple\u27e63\u27e7", "3" },
        { Kind.ABSTRACT_ARROW, "AbstractArrow\u27e6T,R\u27e7$RTTIc", "AbstractArrow\u27e6T,R\u27e7$RTTIc", "T", "R" },
        { Kind.WRAPPED_ARROW, "WrappedArrow\u27e6T,R\u27e7", "WrappedArrow\u27e6T,R\u27e7", "T", "R" },
        { Kind.TUPLE_DESCRIPTOR, "Tuple*2$RTTIc", "Tuple*2$RTTIc" },
        { Kind.ARROW_DESCRIPTOR, "Arrow*2$RTTIc", "Arrow*2$RTTIc" },
        { Kind.GENERIC_FUNCTION, "C\u2699$f\u27e6C$X,T\u27e7\u2709$\u271aArrow\u27e6T,C$X\u27e7",
          "C\u2699$\\=f\u27e6C\\%X,T\u27e7\u2709$\\=\u271aArrow\u27e6T,C\\%X\u27e7", "C$X", "T" },
        { Kind.GENERIC_FUNCTION, LIB + "\u2699$" + LIB + "$Sum\u261dm\u27e6\u261d,T\u27e7\u2709$\u271aArrow\u27e6\u261d,T\u27e7",
          LIB + "\u2699$" + LIB + "$Sum\u261dm\u27e6\u261d,T\u27e7\u2709$\u271aArrow\u27e6\u261d,T\u27e7", "\u261d", "T" },
        { Kind.GENERIC_FUNCTION, "C\u2699$||_||\u27e6k\u27e7\u2709$\u271aArrow\u27e6k,T\u27e7",
          "C\u2699$||_||\u27e6k\u27e7\u2709$\u271aArrow\u27e6k,T\u27e7", "k" },
        { Kind.CLOSURE, "C$f\u2709$Arrow\u27e6\u2603,T\u27e7", "C$f\u2709$Arrow\u27e6\u2603,T\u27e7", "\u2603", "T" },
    };

    public void testEachFormReadsAndComesBack() {
        for (Object[] f : FORMS) {
            String spelled = (String) f[1], inClassFile = (String) f[2];
            CompiledName n = CompiledName.read(spelled);
            assertEquals("the kind of " + spelled, f[0], n.kind());
            assertEquals("the static arguments of " + spelled, Arrays.asList(f).subList(3, f.length), n.argumentTexts());
            assertEquals("read and spelled again", spelled, n.text());
            assertEquals("in a class file", inClassFile, Naming.mangleFortressIdentifier(spelled));
            assertEquals("from the JVM's name", spelled, CompiledName.ofClass(inClassFile.replace('/', '.')).text());
            assertEquals("a descriptor's class: " + spelled, spelled.endsWith("$RTTIc"), n.isDescriptorClass());
        }
    }

    public void testTheTemplateOfAName() {
        assertEquals("C$X\u27e6\u27e7$DefaultTraitMethods", CompiledName.read("C$X\u27e6T,Tuple\u27e6E,F\u27e7\u27e7$DefaultTraitMethods").template().text());
        assertEquals("C\u2699$f\u27e6\u27e7\u2709$\u271aArrow\u27e6T,R\u27e7", CompiledName.read("C\u2699$f\u27e6C$X\u27e7\u2709$\u271aArrow\u27e6T,R\u27e7").template().text());
        assertEquals("a template at static arguments", "C\u2699$T\u261dm\u27e6C$X,3\u27e7\u2709$\u271aArrow\u27e6\u261d,R\u27e7",
                     CompiledName.read("C\u2699$T\u261dm\u27e6\u27e7\u2709$\u271aArrow\u27e6\u261d,R\u27e7").withArguments(CompiledName.read("\u27e6C$X,3\u27e7").arguments()).text());
    }

    public void testSpellWritesWhatReadReads() {
        List<String> args = Arrays.asList("T", "Tuple\u27e6E,F\u27e7", "3", "\u2603");
        assertEquals("C$X\u27e6T,Tuple\u27e6E,F\u27e7,3,\u2603\u27e7", CompiledName.spell("C$X", args));
        assertEquals(args, CompiledName.read(CompiledName.spell("C$X", args)).argumentTexts());
        assertEquals("C$X\u27e6\u27e7", CompiledName.spell("C$X", Collections.<String>emptyList()));
        assertEquals("C$X\u276e+,-\u276f", CompiledName.spellAtOperators("C$X", Arrays.asList("+", "-")));
    }

    public void testAStampedNameKeepsItsSchema() {
        Map<String, String> at = new HashMap<String, String>();
        at.put("T", "C$X");
        at.put("n", "4");
        at.put("V", "\u2603");
        InstantiationMap map = new InstantiationMap(at);
        assertEquals("C\u2699$f\u27e6C$X\u27e7\u2709$\u271aArrow\u27e6T,T\u27e7", map.getTypeName("C\u2699$f\u27e6T\u27e7\u2709$\u271aArrow\u27e6T,T\u27e7"));
        assertEquals("C$f\u2709$Arrow\u27e6C$X,C$X\u27e7", map.getTypeName("C$f\u2709$Arrow\u27e6T,T\u27e7"));
        assertEquals("a size is computed", "C$V\u27e65\u27e7", map.getTypeName("C$V\u27e6n\u23861\u2386+\u27e7"));
        assertEquals("a name that holds a parameter's name is not one", "T1", map.getTypeName("T1"));
        assertEquals("() is its class in a descriptor and a snowman among static arguments",
                     "(Lcom/sun/fortress/compiler/runtimeValues/FVoid;LArrow\u27e6\u2603,C$X\u27e7;)LC$X;", map.getMethodDesc("(LV;LArrow\u27e6V,T\u27e7;)LT;"));
        assertEquals("a finder's name", "m\u261d\u2716Arrow\u27e6T,R\u27e7", map.getMethodName("m\u261d\u2716Arrow\u27e6T,R\u27e7"));
    }

    /* An overloaded set names its members, parted by commas, each with the place of its declaration. */
    public void testACommaOutsideTheBracketsBelongsToTheName() {
        String set = "C\u2699$pick{pick_C.fss:3:1-20,pick_D.fsi:7:1-9}\u27e6T\u27e7\u2709$\u271aArrow\u27e6T,T\u27e7";
        CompiledName n = CompiledName.read(set);
        assertEquals(Collections.singletonList("T"), n.argumentTexts());
        assertEquals("C\u2699$pick{pick_C.fss:3:1-20,pick_D.fsi:7:1-9}", n.stem());
        assertEquals(set, n.text());
        assertEquals(set, CompiledName.ofClass(Naming.mangleFortressIdentifier(set).replace('/', '.')).text());
    }

    public void testADescriptorIsReadWithinTheBrackets() {
        String desc = "(LC$X\u27e6T,R\u27e7;ILTuple\u27e6T,T\u27e7;)LArrow\u27e6T,R\u27e7;";
        assertEquals(Arrays.asList("LC$X\u27e6T,R\u27e7;", "I", "LTuple\u27e6T,T\u27e7;", "LArrow\u27e6T,R\u27e7;"), Naming.descriptorTypes(desc));
        assertEquals(3, Flatten.parameterCount(desc));
        assertEquals("(LC$X\u27e6T,R\u27e7;LTuple\u27e6T,T\u27e7;)LArrow\u27e6T,R\u27e7;", new SignatureParser(desc).removeNthParameter(1));
        assertEquals("one tuple is its elements", "(LT;LR;)V", Flatten.spreadParameter("(LTuple\u27e6T,R\u27e7;)V"));
        assertEquals("one tuple of two is not", "(LTuple\u27e6T,R\u27e7;LT;)V", Flatten.spreadParameter("(LTuple\u27e6T,R\u27e7;LT;)V"));
    }

    public void testABrokenNameIsRefusedByName() {
        for (String broken : new String[] { "C$X\u27e6T", "C$X\u27e6T,\u27e6R\u27e7", "C$XT\u27e7", "C$X\u27e6T\u276f" }) {
            try {
                CompiledName.read(broken);
            } catch (Error e) {
                assertTrue("the refusal names " + broken + ": " + e.getMessage(), e.getMessage().contains(broken));
                continue;
            }
            fail(broken + " was read");
        }
    }
}
