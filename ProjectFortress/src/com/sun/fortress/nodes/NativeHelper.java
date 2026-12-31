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
 * Class NativeHelper, a component of the ASTGen-generated composite hierarchy.
 * Note: null is not allowed as a value for any field.
 * @version  Generated automatically by ASTGen from Fortress.ast
 */
@SuppressWarnings("unused")
public class NativeHelper extends AbstractNode {
    private final String _javaClass;
    private final String _method;
    private final String _descriptor;
    private final List<Type> _domain;
    private final Type _range;

    /**
     * Constructs a NativeHelper.
     * @throws java.lang.IllegalArgumentException  If any parameter to the constructor is null.
     */
    public NativeHelper(ASTNodeInfo in_info, String in_javaClass, String in_method, String in_descriptor, List<Type> in_domain, Type in_range) {
        super(in_info);
        if (in_javaClass == null) {
            throw new java.lang.IllegalArgumentException("Parameter 'javaClass' to the NativeHelper constructor was null");
        }
        _javaClass = in_javaClass.intern();
        if (in_method == null) {
            throw new java.lang.IllegalArgumentException("Parameter 'method' to the NativeHelper constructor was null");
        }
        _method = in_method.intern();
        if (in_descriptor == null) {
            throw new java.lang.IllegalArgumentException("Parameter 'descriptor' to the NativeHelper constructor was null");
        }
        _descriptor = in_descriptor.intern();
        if (in_domain == null) {
            throw new java.lang.IllegalArgumentException("Parameter 'domain' to the NativeHelper constructor was null");
        }
        _domain = in_domain;
        if (in_range == null) {
            throw new java.lang.IllegalArgumentException("Parameter 'range' to the NativeHelper constructor was null");
        }
        _range = in_range;
    }

    final public String getJavaClass() { return _javaClass; }
    final public String getMethod() { return _method; }
    final public String getDescriptor() { return _descriptor; }
    final public List<Type> getDomain() { return _domain; }
    final public Type getRange() { return _range; }

    public <RetType> RetType accept(AbstractNodeVisitor<RetType> visitor) {
        return visitor.forNativeHelper(this);
    }

    public <RetType> RetType accept(NodeVisitor<RetType> visitor) {
        return visitor.forNativeHelper(this);
    }

    public void accept(AbstractNodeVisitor_void visitor) {
        visitor.forNativeHelper(this);
    }

    public void accept(NodeVisitor_void visitor) {
        visitor.forNativeHelper(this);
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
            NativeHelper casted = (NativeHelper) obj;
            ASTNodeInfo temp_info = getInfo();
            ASTNodeInfo casted_info = casted.getInfo();
            if (!(temp_info == casted_info || temp_info.equals(casted_info))) return false;
            String temp_javaClass = getJavaClass();
            String casted_javaClass = casted.getJavaClass();
            if (!(temp_javaClass == casted_javaClass)) return false;
            String temp_method = getMethod();
            String casted_method = casted.getMethod();
            if (!(temp_method == casted_method)) return false;
            String temp_descriptor = getDescriptor();
            String casted_descriptor = casted.getDescriptor();
            if (!(temp_descriptor == casted_descriptor)) return false;
            List<Type> temp_domain = getDomain();
            List<Type> casted_domain = casted.getDomain();
            if (!(temp_domain == casted_domain || temp_domain.equals(casted_domain))) return false;
            Type temp_range = getRange();
            Type casted_range = casted.getRange();
            if (!(temp_range == casted_range || temp_range.equals(casted_range))) return false;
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
        ASTNodeInfo temp_info = getInfo();
        code ^= temp_info.hashCode();
        String temp_javaClass = getJavaClass();
        code ^= temp_javaClass.hashCode();
        String temp_method = getMethod();
        code ^= temp_method.hashCode();
        String temp_descriptor = getDescriptor();
        code ^= temp_descriptor.hashCode();
        List<Type> temp_domain = getDomain();
        code ^= temp_domain.hashCode();
        Type temp_range = getRange();
        code ^= temp_range.hashCode();
        return code;
    }

    /**
     * Empty constructor, for reflective access.  Clients are 
     * responsible for manually instantiating each field.
     */
    protected NativeHelper() {
        _javaClass = null;
        _method = null;
        _descriptor = null;
        _domain = null;
        _range = null;
    }

    /**
     * Single Span constructor, for template gap access.  Clients are 
     * responsible for never accessing other fields than the gapId and 
     * templateParams.
     */
    protected NativeHelper(ASTNodeInfo info) {
        super(info);
        _javaClass = null;
        _method = null;
        _descriptor = null;
        _domain = null;
        _range = null;
    }

    public void walk(TreeWalker w) {
        if (w.visitNode(this, "NativeHelper", 6)) {
            ASTNodeInfo temp_info = getInfo();
            if (w.visitNodeField("info", temp_info)) {
                temp_info.walk(w);
                w.endNodeField("info", temp_info);
            }
            String temp_javaClass = getJavaClass();
            if (w.visitNodeField("javaClass", temp_javaClass)) {
                w.visitString(temp_javaClass);
                w.endNodeField("javaClass", temp_javaClass);
            }
            String temp_method = getMethod();
            if (w.visitNodeField("method", temp_method)) {
                w.visitString(temp_method);
                w.endNodeField("method", temp_method);
            }
            String temp_descriptor = getDescriptor();
            if (w.visitNodeField("descriptor", temp_descriptor)) {
                w.visitString(temp_descriptor);
                w.endNodeField("descriptor", temp_descriptor);
            }
            List<Type> temp_domain = getDomain();
            if (w.visitNodeField("domain", temp_domain)) {
                if (w.visitIterated(temp_domain)) {
                    int i_temp_domain = 0;
                    for (Type elt_temp_domain : temp_domain) {
                        if (w.visitIteratedElement(i_temp_domain, elt_temp_domain)) {
                            if (elt_temp_domain == null) w.visitNull();
                            else {
                                elt_temp_domain.walk(w);
                            }
                        }
                        i_temp_domain++;
                    }
                    w.endIterated(temp_domain, i_temp_domain);
                }
                w.endNodeField("domain", temp_domain);
            }
            Type temp_range = getRange();
            if (w.visitNodeField("range", temp_range)) {
                temp_range.walk(w);
                w.endNodeField("range", temp_range);
            }
            w.endNode(this, "NativeHelper", 6);
        }
    }

}
