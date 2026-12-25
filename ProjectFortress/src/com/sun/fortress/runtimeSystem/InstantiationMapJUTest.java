/*******************************************************************************
    Copyright 2009,2010, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

******************************************************************************/
package com.sun.fortress.runtimeSystem;

import java.util.HashMap;

import junit.framework.TestCase;

public class InstantiationMapJUTest extends TestCase {

    InstantiationMap map = newInstantiationMap(); 
    static InstantiationMap newInstantiationMap() {
        HashMap<String, String> map = new HashMap<String, String>();
        map.put("A", "ant");
        map.put("B", "bat");
        map.put("C", "cat");
        map.put("D", "dog");
        map.put("E", "emu");
        map.put("F", "fox");
        return new InstantiationMap(map);
    }
    
    public void testMaybeVarInOxfords() {
        assertEquals("X\u27e6ant\u27e7", map.getTypeName("X\u27e6A\u27e7"));
        assertEquals("X\u27e6BB\u27e7", map.getTypeName("X\u27e6BB\u27e7"));
        assertEquals("X\u27e6cat,dog\u27e7", map.getTypeName("X\u27e6C,D\u27e7"));
    }

    public void testMaybeVarInLSemi() {
        assertEquals("(Lant;LX\u27e6bat,D/D\u27e7;)LCC;", map.getMethodDesc("(LA;LX\u27e6B,D/D\u27e7;)LCC;"));
    }

    public void testMaybeBareVar() {
        assertEquals("ant", map.getTypeName("A"));
        assertEquals("CC", map.getTypeName("CC"));
        assertEquals("()Lbat;", map.getMethodDesc("()LB;"));
    }

    public void testStaticOwner() {
        assertEquals("A", map.getStaticOwner("A"));
        assertEquals("X$Y\u27e6ant\u27e7", map.getStaticOwner("X$Y\u27e6A\u27e7"));
    }

}
