/*******************************************************************************
    Copyright 2008,2009, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

 ******************************************************************************/

package com.sun.fortress.exceptions;

import java.util.Collections;
import java.util.List;

import com.sun.fortress.useful.HasAt;

public class CompilerError extends RuntimeException {

    /**
     * Make Eclipse happy
     */
    private static final long serialVersionUID = 5598379625320784306L;

    private HasAt loc;

    /* The errors that this one lists, or null where it stands for itself. */
    private List<StaticError> errors;

    public CompilerError(String message) {
        super(message);
    }

    public CompilerError(String message, Exception e) {
        super(message, e);
    }

    public CompilerError(Exception e) {
        super(e);
    }

    public CompilerError(HasAt loc, String message) {
        super("\n" + loc.at() + ":\n    " + message);
        this.loc = loc;
    }

    /** Several errors as one, which lists them. */
    public CompilerError(List<StaticError> errors) {
        super(textOf(errors));
        this.errors = errors;
    }

    private static String textOf(List<StaticError> errors) {
        StringBuilder text = new StringBuilder();
        for (StaticError e : errors) text.append("\n").append(e);
        return text.toString();
    }

    /** The errors that this one lists, or itself. */
    public List<StaticError> errors() {
        return errors != null ? errors : Collections.singletonList(StaticError.make(String.valueOf(getMessage()).trim()));
    }

    public HasAt getLoc() {
        return loc;
    }
}
