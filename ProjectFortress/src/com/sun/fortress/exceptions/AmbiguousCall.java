/*******************************************************************************
    Copyright 2008,2010, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

 ******************************************************************************/

package com.sun.fortress.exceptions;

import java.util.List;

import com.sun.fortress.nodes_util.Span;
import com.sun.fortress.useful.HasAt;

/**
 * A call that several declarations take, of which no rule orders one before every other.
 */
public class AmbiguousCall extends TypeError {

    private static final long serialVersionUID = 6190543381627071533L;

    private final List<Span> declarations;

    public AmbiguousCall(String description, HasAt call, List<Span> declarations) {
        super(description, call);
        this.declarations = declarations;
    }

    /** The places of the declarations. */
    public List<Span> declarations() {
        return declarations;
    }
}
