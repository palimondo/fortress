import java.lang.classfile.ClassFile;
import java.lang.classfile.CodeBuilder;
import java.lang.constant.*;
import java.util.*;
import java.util.function.Consumer;
import static java.lang.classfile.ClassFile.*;
import static java.lang.constant.ConstantDescs.*;

/** Hand-made classes for two questions that the compiler cannot make yet: where the stem's entry is written,
 *  and which JVM instructions look at an interface type.  Dog is String here, and Animal is CharSequence. */
public class JvmShapes extends ClassLoader {
    static final JvmShapes L = new JvmShapes();
    static ClassDesc c(String n) { return ClassDesc.of(n); }
    static final ClassDesc STEM = c("Stem"), CDOG = c("CDog"), CANIMAL = c("CAnimal"),
        DOG = CD_String, ANIMAL = c("java.lang.CharSequence");
    static final MethodTypeDesc ENTRY = MethodTypeDesc.of(CD_Object);

    static void item(CodeBuilder b) { b.ldc("dog").areturn(); }
    /** An interface; the default body of the stem's entry calls the instance's own item. */
    static void face(ClassDesc me, ClassDesc item, ClassDesc... supers) {
        byte[] k = ClassFile.of().build(me, cb -> { cb.withFlags(ACC_PUBLIC | ACC_INTERFACE | ACC_ABSTRACT).withInterfaceSymbols(supers);
            if (item == null) cb.withMethod("itemV", ENTRY, ACC_PUBLIC | ACC_ABSTRACT, m -> {});
            else { cb.withMethod("item", MethodTypeDesc.of(item), ACC_PUBLIC | ACC_ABSTRACT, m -> {});
                cb.withMethodBody("itemV", ENTRY, ACC_PUBLIC, b -> b.aload(0).invokeinterface(me, "item", MethodTypeDesc.of(item)).areturn()); } });
        L.defineClass(me.displayName(), k, 0, k.length);
    }
    static Object make(String name, boolean ownEntry, ClassDesc... faces) throws Exception {
        byte[] k = ClassFile.of().build(c(name), cb -> { cb.withFlags(ACC_PUBLIC | ACC_FINAL).withInterfaceSymbols(faces);
            cb.withMethodBody("<init>", MTD_void, ACC_PUBLIC, b -> b.aload(0).invokespecial(CD_Object, "<init>", MTD_void).return_());
            for (ClassDesc t : List.of(DOG, ANIMAL)) cb.withMethodBody("item", MethodTypeDesc.of(t), ACC_PUBLIC, JvmShapes::item);
            if (ownEntry) cb.withMethodBody("itemV", ENTRY, ACC_PUBLIC, JvmShapes::item); });
        return L.defineClass(name, k, 0, k.length).getConstructor().newInstance();
    }
    static int n = 0;
    /** A static method (CAnimal) -> Object around one instruction, called with the value unconverted. */
    static String at(Object value, Consumer<CodeBuilder> use) {
        ClassDesc me = c("Use" + n++);
        MethodTypeDesc typed = MethodTypeDesc.of(CD_Object, CANIMAL);
        byte[] k = ClassFile.of().build(me, cb -> { cb.withField("kept", CANIMAL, ACC_PUBLIC | ACC_STATIC);
            cb.withMethodBody("use", typed, ACC_PUBLIC | ACC_STATIC, b -> { b.aload(0); use.accept(b); b.areturn(); });
            // the argument is loaded as an Object: the verifier takes any reference at an interface type
            cb.withMethodBody("run", MethodTypeDesc.of(CD_Object, CD_Object), ACC_PUBLIC | ACC_STATIC,
                b -> b.aload(0).dup().putstatic(me, "kept", CANIMAL).invokestatic(me, "use", typed).areturn()); });
        try { return "" + L.defineClass(me.displayName(), k, 0, k.length).getMethod("run", Object.class).invoke(null, value); }
        catch (java.lang.reflect.InvocationTargetException e) { return e.getCause().toString(); }
        catch (ReflectiveOperationException e) { return e.toString(); }
    }
    public static void main(String[] a) throws Exception {
        face(STEM, null); face(CANIMAL, ANIMAL, STEM); face(CDOG, DOG, STEM);
        Object dog = make("ImplDog", false, CDOG);
        Object both = make("ImplBoth", false, CDOG, CANIMAL), own = make("ImplBothOwn", true, CDOG, CANIMAL);
        Consumer<CodeBuilder> nothing = b -> {}, item = b -> b.invokeinterface(CANIMAL, "item", MethodTypeDesc.of(ANIMAL)),
            entry = b -> b.invokeinterface(STEM, "itemV", ENTRY), cast = b -> b.checkcast(CANIMAL),
            test = b -> b.instanceOf(CANIMAL).invokestatic(CD_Integer, "valueOf", MethodTypeDesc.of(CD_Integer, CD_int));
        System.out.println("an ImplDog where a CAnimal is declared:");
        System.out.println("  passed, stored in a field, returned: " + at(dog, nothing).startsWith("ImplDog"));
        System.out.println("  instanceof CAnimal: " + at(dog, test));
        System.out.println("  checkcast CAnimal: " + at(dog, cast).split(" \\(")[0]);
        System.out.println("  CAnimal.item(): " + at(dog, item));
        System.out.println("  Stem.itemV(): " + at(dog, entry));
        System.out.println("an object of both instances, the entry a default method of each: " + at(both, entry));
        System.out.println("an object of both instances, the entry in its own class: " + at(own, entry));
    }
}
