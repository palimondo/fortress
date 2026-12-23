/*******************************************************************************
    Copyright 2009, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

 ******************************************************************************/
package com.sun.fortress.compiler;

import com.sun.fortress.nodes.APIName;
import com.sun.fortress.useful.MagicNumbers;

/**
 * A unit known by its name and one thing more, so that two units of one name do not mix.  In the store that is the hash of
 * the unit's fingerprint.
 */
public final class TaggedApiName {
    final String tag;
    final APIName name;
    public TaggedApiName(String tag, APIName name) {
        this.name = name;
        this.tag = tag;
    }
    public APIName getName() {
        return name;
    }
    public int hashCode() {
        return tag.hashCode() + MagicNumbers.a * name.hashCode();
    }
    public boolean equals(Object o) {
        if (o instanceof TaggedApiName) {
            TaggedApiName p = (TaggedApiName) o;
            return name.equals(p.name) && tag.equals(p.tag);
        }
        return false;
    }
    public String toString() {
        return NamingCzar.deCaseName(this);
    }

}
