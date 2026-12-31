package com.sun.fortress.runtimeSystem;

import junit.framework.TestCase;

/** A class that the loader cannot make is refused at each request with the first request's error, which names the class. */
public class ClassLoadFailureJUTest extends TestCase {

    /** A class for whose class file the loader's parent runs out of stack at the first request. */
    private static final String FULL = "com.sun.fortress.compiler.runtimeValues.ValueObjectMark";

    static {
        // The one loader takes the context's loader as its parent when it is made, so this parent is set before.
        final Thread thread = Thread.currentThread();
        final ClassLoader above = thread.getContextClassLoader();
        thread.setContextClassLoader(new ClassLoader(above) {
            private boolean full = true;
            public java.net.URL getResource(String name) {
                if (full && name.equals(Naming.dotToSep(FULL) + ".class")) {
                    full = false;
                    throw new StackOverflowError("at the first request");
                }
                return super.getResource(name);
            }
        });
        assertNotNull(InstantiatingClassloader.only());
        thread.setContextClassLoader(above);
    }

    /** What a request for the class throws, or null where it throws nothing. */
    private static Throwable thrown(String name) {
        try {
            InstantiatingClassloader.only().loadClass(name);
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

    /** A full stack says nothing of the class, so the next request makes it. */
    public void testAClassAfterAFullStack() {
        Throwable first = thrown(FULL);
        assertTrue("the first request throws " + first, first instanceof StackOverflowError);
        assertNull("what the second request throws", thrown(FULL));
        Class made = null;
        try {
            made = InstantiatingClassloader.only().loadClass(FULL);
        } catch (ClassNotFoundException e) {
            fail("the third request throws " + e);
        }
        assertNotNull("the class that the second request made", made);
        assertSame("its loader", InstantiatingClassloader.only(), made.getClassLoader());
    }
}
