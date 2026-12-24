package com.sun.fortress.runtimeSystem;

import junit.framework.TestCase;

/** A class that the loader cannot make is refused at each request with the first request's error, which names the class. */
public class ClassLoadFailureJUTest extends TestCase {

    /** What a request for the class throws, or null where it throws nothing. */
    private static Throwable thrown(String name) {
        try {
            InstantiatingClassloader.ONLY.loadClass(name);
            return null;
        } catch (Throwable t) {
            return t;
        }
    }

    public void testAClassWithoutAClassFile() {
        Throwable first = thrown("nowhere.Missing");
        assertTrue("the first request throws " + first, first instanceof ClassNotFoundException && first.getMessage().contains("nowhere.Missing"));
        assertTrue("its cause: " + first.getCause(), first.getCause().getMessage().contains("nowhere/Missing.class"));
        assertSame("what the second request throws", first, thrown("nowhere.Missing"));
    }

    public void testAnInstanceWithoutATemplate() {
        String name = Naming.mangleFortressIdentifier("Nowhere$Missing" + Naming.LEFT_OXFORD + "Nowhere$T" + Naming.RIGHT_OXFORD);
        Throwable first = thrown(name);
        assertTrue("the first request throws " + first, first instanceof Error && first.getMessage().contains("Nowhere$Missing"));
        assertSame("what the second request throws", first, thrown(name));
    }
}
