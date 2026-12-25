package com.sun.fortress.nodes;

import java.lang.String;
import java.math.BigInteger;
import java.io.Writer;
import java.util.Collections;
import java.util.List;
import java.util.Map;
import java.util.ArrayList;
import java.util.LinkedList;
import com.sun.fortress.nodes_util.*;
import com.sun.fortress.parser_util.*;
import com.sun.fortress.parser_util.precedence_opexpr.*;
import com.sun.fortress.useful.*;
import edu.rice.cs.plt.tuple.Option;

/**
 * Class NativeOperation, a component of the ASTGen-generated composite hierarchy.
 * Note: null is not allowed as a value for any field.
 * @version  Generated automatically by ASTGen from Fortress.ast
 */
@SuppressWarnings("unused")
public class NativeOperation extends Primary {
    private final String _text;
    private final List<Expr> _args;
    private final Option<NativeHelper> _helper;

    /**
     * Constructs a NativeOperation.
     * @throws java.lang.IllegalArgumentException  If any parameter to the constructor is null.
     */
    public NativeOperation(ExprInfo in_info, String in_text, List<Expr> in_args, Option<NativeHelper> in_helper) {
        super(in_info);
        if (in_text == null) {
            throw new java.lang.IllegalArgumentException("Parameter 'text' to the NativeOperation constructor was null");
        }
        _text = in_text.intern();
        if (in_args == null) {
            throw new java.lang.IllegalArgumentException("Parameter 'args' to the NativeOperation constructor was null");
        }
        _args = in_args;
        if (in_helper == null) {
            throw new java.lang.IllegalArgumentException("Parameter 'helper' to the NativeOperation constructor was null");
        }
        _helper = in_helper;
    }

    /**
     * A constructor with some fields provided by default values.
     */
    public NativeOperation(ExprInfo in_info, String in_text, List<Expr> in_args) {
        this(in_info, in_text, in_args, Option.<NativeHelper>none());
    }

    final public String getText() { return _text; }
    final public List<Expr> getArgs() { return _args; }
    final public Option<NativeHelper> getHelper() { return _helper; }

    public <RetType> RetType accept(ExprVisitor<RetType> visitor) {
        return visitor.forNativeOperation(this);
    }

    public <RetType> RetType accept(AbstractNodeVisitor<RetType> visitor) {
        return visitor.forNativeOperation(this);
    }

    public <RetType> RetType accept(NodeVisitor<RetType> visitor) {
        return visitor.forNativeOperation(this);
    }

    public void accept(ExprVisitor_void visitor) {
        visitor.forNativeOperation(this);
    }

    public void accept(AbstractNodeVisitor_void visitor) {
        visitor.forNativeOperation(this);
    }

    public void accept(NodeVisitor_void visitor) {
        visitor.forNativeOperation(this);
    }

    /**
     * Implementation of equals that is based on the values of the fields of the
     * object. Thus, two objects created with identical parameters will be equal.
     */
    public boolean equals(Object obj) {
        if (obj == null) return false;
        if ((obj.getClass() != this.getClass()) || (obj.hashCode() != this.hashCode())) {
            return false;
        }
        else {
            NativeOperation casted = (NativeOperation) obj;
            ExprInfo temp_info = getInfo();
            ExprInfo casted_info = casted.getInfo();
            if (!(temp_info == casted_info || temp_info.equals(casted_info))) return false;
            String temp_text = getText();
            String casted_text = casted.getText();
            if (!(temp_text == casted_text)) return false;
            List<Expr> temp_args = getArgs();
            List<Expr> casted_args = casted.getArgs();
            if (!(temp_args == casted_args || temp_args.equals(casted_args))) return false;
            Option<NativeHelper> temp_helper = getHelper();
            Option<NativeHelper> casted_helper = casted.getHelper();
            if (!(temp_helper == casted_helper || temp_helper.equals(casted_helper))) return false;
            return true;
        }
    }


    /**
     * Implementation of hashCode that is consistent with equals.  The value of
     * the hashCode is formed by XORing the hashcode of the class object with
     * the hashcodes of all the fields of the object.
     */
    public int generateHashCode() {
        int code = getClass().getName().hashCode();
        ExprInfo temp_info = getInfo();
        code ^= temp_info.hashCode();
        String temp_text = getText();
        code ^= temp_text.hashCode();
        List<Expr> temp_args = getArgs();
        code ^= temp_args.hashCode();
        Option<NativeHelper> temp_helper = getHelper();
        code ^= NodeHash.of(temp_helper);
        return code;
    }

    /**
     * Empty constructor, for reflective access.  Clients are 
     * responsible for manually instantiating each field.
     */
    protected NativeOperation() {
        _text = null;
        _args = null;
        _helper = null;
    }

    /**
     * Single Span constructor, for template gap access.  Clients are 
     * responsible for never accessing other fields than the gapId and 
     * templateParams.
     */
    protected NativeOperation(ExprInfo info) {
        super(info);
        _text = null;
        _args = null;
        _helper = null;
    }

    public void walk(TreeWalker w) {
        if (w.visitNode(this, "NativeOperation", 4)) {
            ExprInfo temp_info = getInfo();
            if (w.visitNodeField("info", temp_info)) {
                temp_info.walk(w);
                w.endNodeField("info", temp_info);
            }
            String temp_text = getText();
            if (w.visitNodeField("text", temp_text)) {
                w.visitString(temp_text);
                w.endNodeField("text", temp_text);
            }
            List<Expr> temp_args = getArgs();
            if (w.visitNodeField("args", temp_args)) {
                if (w.visitIterated(temp_args)) {
                    int i_temp_args = 0;
                    for (Expr elt_temp_args : temp_args) {
                        if (w.visitIteratedElement(i_temp_args, elt_temp_args)) {
                            if (elt_temp_args == null) w.visitNull();
                            else {
                                elt_temp_args.walk(w);
                            }
                        }
                        i_temp_args++;
                    }
                    w.endIterated(temp_args, i_temp_args);
                }
                w.endNodeField("args", temp_args);
            }
            Option<NativeHelper> temp_helper = getHelper();
            if (w.visitNodeField("helper", temp_helper)) {
                if (temp_helper.isNone()) {
                    w.visitEmptyOption(temp_helper);
                }
                else if (w.visitNonEmptyOption(temp_helper)) {
                    NativeHelper elt_temp_helper = temp_helper.unwrap();
                    if (elt_temp_helper == null) w.visitNull();
                    else {
                        elt_temp_helper.walk(w);
                    }
                    w.endNonEmptyOption(temp_helper);
                }
                w.endNodeField("helper", temp_helper);
            }
            w.endNode(this, "NativeOperation", 4);
        }
    }

}
