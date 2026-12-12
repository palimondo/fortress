package com.sun.fortress.compiler.asmbytecodeoptimizer;

import java.io.*;
import java.lang.reflect.Method;
import java.nio.file.*;
import java.util.*;
import java.util.jar.*;
import org.objectweb.asm.*;

/** PROBE (unboxing-sliceH): the team's bytecode optimizer, its steps called on one class's bytes. */
public class TeamOptHarness {
    public static void main(String[] a) throws Exception {
        byte[] b = Files.readAllBytes(Paths.get(a[0]));
        ByteCodeVisitor bcv = new ByteCodeVisitor();
        new ClassReader(b).accept(bcv, 0);
        Map<String, Integer> before = new TreeMap<>();
        for (Object o : bcv.methodVisitors.entrySet()) {
            Map.Entry e = (Map.Entry) o; before.put((String) e.getKey(), ((ByteCodeMethodVisitor) e.getValue()).insns.size());
        }
        String[] steps = { "AddString", "CalculateLabels", "Inlining" };
        for (String s : steps) {
            try { Class.forName("com.sun.fortress.compiler.asmbytecodeoptimizer." + s).getMethod("optimize", ByteCodeVisitor.class).invoke(null, bcv); System.out.println("step " + s + ": ran"); }
            catch (Throwable t) { System.out.println("step " + s + ": " + (t.getCause() != null ? t.getCause() : t)); }
        }
        try { AbstractInterpretation.optimize(a[1], bcv); System.out.println("step AbstractInterpretation: ran"); }
        catch (Throwable t) { System.out.println("step AbstractInterpretation: " + t); t.printStackTrace(System.out); }
        try { DefUseChains.optimize(bcv); System.out.println("step DefUseChains: ran"); }
        catch (Throwable t) { System.out.println("step DefUseChains: " + t); }
        Method rm = DefUseChains.class.getDeclaredMethod("removeUnusedBoxedValues", ByteCodeMethodVisitor.class);
        rm.setAccessible(true);
        for (Object o : bcv.methodVisitors.entrySet()) {
            Map.Entry e = (Map.Entry) o; ByteCodeMethodVisitor m = (ByteCodeMethodVisitor) e.getValue();
            int vals = m.getValues().size(), boxed = 0, unneeded = 0;
            for (AbstractInterpretationValue v : m.getValues()) if (v != null && v.isBoxed()) { boxed++; if (v.notNeeded()) unneeded++; }
            String r;
            try { r = "removeUnusedBoxedValues " + rm.invoke(null, m); } catch (Throwable t) { r = "removeUnusedBoxedValues: " + (t.getCause() != null ? t.getCause() : t); }
            System.out.println("method " + e.getKey() + ": insns " + before.get(e.getKey()) + " -> " + m.insns.size() + "; values " + vals + ", boxed " + boxed + ", boxed not needed " + unneeded + "; " + r + ", insns now " + m.insns.size());
        }
        try {
            ByteArrayOutputStream bo = new ByteArrayOutputStream();
            JarOutputStream jos = new JarOutputStream(bo);
            bcv.toAsm(jos); jos.close();
            System.out.println("toAsm: wrote " + bo.size() + " bytes");
        } catch (Throwable t) { System.out.println("toAsm: " + t); }
    }
}
