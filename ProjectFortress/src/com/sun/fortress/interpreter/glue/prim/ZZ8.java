package com.sun.fortress.interpreter.glue.prim;

import com.sun.fortress.interpreter.evaluator.Environment;
import com.sun.fortress.interpreter.evaluator.types.FTypeObject;
import com.sun.fortress.interpreter.evaluator.values.FZZ8;
import com.sun.fortress.interpreter.evaluator.values.FNativeObject;
import com.sun.fortress.interpreter.evaluator.values.FValue;
import com.sun.fortress.interpreter.evaluator.values.NativeConstructor;
import com.sun.fortress.nodes.ObjectConstructor;

import java.util.List;

/** The value object ZZ8 of FortressBuiltin, whose operations are helpers of nativeHelpers. */
public class ZZ8 extends NativeConstructor {

    public ZZ8(Environment env, FTypeObject selfType, ObjectConstructor def) {
        super(env, selfType, def);
    }

    protected FNativeObject makeNativeObject(List<FValue> args, NativeConstructor con) {
        FZZ8.setConstructor(this);
        return FZZ8.ZERO;
    }

    @Override
    protected void unregister() {
        FZZ8.resetConstructor();
    }
}
