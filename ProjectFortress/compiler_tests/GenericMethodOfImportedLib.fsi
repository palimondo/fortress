api GenericMethodOfImportedLib

trait Wide[\T\]
end

trait Narrow[\T\] extends Wide[\T\]
end

object W[\T\]() extends Wide[\T\]
end

object N[\T\]() extends Narrow[\T\]
end

trait Base
    m[\T\](x: Wide[\T\]): String
end

end
