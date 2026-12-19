package com.sun.fortress.interpreter.glue.prim;

import com.sun.fortress.interpreter.evaluator.Environment;
import com.sun.fortress.interpreter.evaluator.types.FTypeObject;
import com.sun.fortress.interpreter.evaluator.values.FZZ16;
import com.sun.fortress.interpreter.evaluator.values.FNativeObject;
import com.sun.fortress.interpreter.evaluator.values.FValue;
import com.sun.fortress.interpreter.evaluator.values.NativeConstructor;
import com.sun.fortress.nodes.ObjectConstructor;

import java.util.List;

/** The value object ZZ16 of FortressBuiltin, whose operations are helpers of nativeHelpers. */
public class ZZ16 extends NativeConstructor {

    public ZZ16(Environment env, FTypeObject selfType, ObjectConstructor def) {
        super(env, selfType, def);
    }

    protected FNativeObject makeNativeObject(List<FValue> args, NativeConstructor con) {
        FZZ16.setConstructor(this);
        return FZZ16.ZERO;
    }

    @Override
    protected void unregister() {
        FZZ16.resetConstructor();
    }
}
