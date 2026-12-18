package com.sun.fortress.runtimeSystem;

import junit.framework.TestCase;

import com.sun.fortress.compiler.runtimeValues.RTTI;
import com.sun.fortress.useful.MagicNumbers;

/** A table of generic instances that keeps under one key an instance made for a generic method's static arguments' text and one made for a dispatch method's generic arm's serial numbers gives each reader the instance made for its own. */
public class GenericInstanceTableJUTest extends TestCase {

    public void testBothKindsUnderOneKey() {
        RTTI x = new RTTI(Object.class) {};
        RTTI y = new RTTI(String.class) {};
        long key = x.getSN() * MagicNumbers.a(0) + y.getSN() * MagicNumbers.a(1);
        String text = "\u27e6Holder,X\u27e7";
        BAlongTree t = new BAlongTree();
        t.put(key, new BAlongTree.Instance(text, "made for the text",
                new BAlongTree.Instance(new long[] { x.getSN(), y.getSN() }, "made for the serial numbers", null)));
        assertEquals("the generic arm's reader", "made for the serial numbers",
                RTHelpers.loadClosureClass(t, "Stem\u27e6\u27e7", new RTTI[] { x, y }));
        assertEquals("the generic method's reader", "made for the text",
                RTHelpers.cachedGenericMethodClosure(t, key, text));
    }
}
