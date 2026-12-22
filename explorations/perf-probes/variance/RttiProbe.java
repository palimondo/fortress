import com.sun.fortress.compiler.runtimeValues.RTTI;
import com.sun.fortress.runtimeSystem.InstantiatingClassloader;
import com.sun.fortress.runtimeSystem.Naming;
import java.io.InputStream;
import java.lang.reflect.Field;
import java.lang.reflect.Method;

/** Asks the run-time descriptors of the compiled CovRead what they answer about C at two arguments. */
public class RttiProbe {
    static final ClassLoader L = InstantiatingClassloader.ONLY;
    static final String Z = "com/sun/fortress/compiler/runtimeValues/FZZ32", N = "fortress/CompilerBuiltin$Number",
        D = "CovRead$Dog", A = "CovRead$Animal";

    static Class<?> load(String name) throws Exception {
        return L.loadClass(Naming.mangleFortressIdentifier(name).replace('/', '.'));
    }
    static RTTI instance(String stem, RTTI... args) throws Exception {
        Class<?>[] ps = new Class<?>[args.length];
        java.util.Arrays.fill(ps, RTTI.class);
        return (RTTI) L.loadClass(stem + "$RTTIc").getMethod("factory", ps).invoke(null, (Object[]) args);
    }
    static RTTI only(String name) throws Exception {
        return (RTTI) L.loadClass(name.replace('/', '.') + "$RTTIc").getField("ONLY").get(null);
    }
    /** The structural test that a covariant parameter asks: the stem matches, and the argument lies below. */
    static boolean covariantSupertypeOf(RTTI wide, RTTI value) throws Exception {
        Class<?> stem = L.loadClass("CovRead$C$RTTIi");
        if (!stem.isInstance(value)) return false;
        Method arg = stem.getMethods()[0];
        for (Method m : stem.getMethods()) if (m.getName().contains("C__1")) arg = m;
        return ((RTTI) arg.invoke(wide)).runtimeSupertypeOf((RTTI) arg.invoke(value));
    }
    static void ask(String what, RTTI wideArg, RTTI arg) throws Exception {
        RTTI wide = instance("CovRead$C", wideArg), value = instance("CovRead$CImpl", arg);
        System.out.println(what + ": the arguments nest " + wideArg.runtimeSupertypeOf(arg)
            + "; today's test on C of them " + wide.runtimeSupertypeOf(value)
            + "; the structural test " + covariantSupertypeOf(wide, value));
    }
    public static void main(String[] a) throws Exception {
        RTTI dog = only(D), animal = only(A), number = only(N), z = (RTTI) load("fortress/CompilerBuiltin$ZZ32").getField("RTTI").get(null);
        ask("CImpl of Dog under C of Animal", animal, dog);
        ask("CImpl of Animal under C of Dog", dog, animal);
        ask("CImpl of ZZ32 under C of Number", number, z);
        try (InputStream in = ClassLoader.getSystemResourceAsStream(Naming.mangleFortressIdentifier("CovRead$C⟦⟧") + ".xlation")) {
            Naming.XlationData x = Naming.XlationData.fromBytes(in.readAllBytes());
            Field f = Naming.XlationData.class.getDeclaredField("data");
            f.setAccessible(true);
            System.out.println("the translation data of C[\\covariant S\\], kind, name and number: " + f.get(x));
        }
    }
}
