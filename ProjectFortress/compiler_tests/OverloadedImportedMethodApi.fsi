api OverloadedImportedMethodApi

trait Wide[\T\]
end

trait Narrow[\T\] extends Wide[\T\]
end

object W[\T\]() extends Wide[\T\]
end

object N[\T\]() extends Narrow[\T\]
end

trait Base
    generic[\T\](x: Wide[\T\]): String
    written[\T extends Any\](x: T, y: Object): String
    plain(x: Object): String
end

trait GenericBase[\X extends Any\]
    generic[\T extends Any\](x: T, y: X, z: Object): String
    plain(x: X, y: Object): String
end

end
