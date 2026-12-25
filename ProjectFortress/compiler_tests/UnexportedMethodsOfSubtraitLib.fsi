api UnexportedMethodsOfSubtraitLib

trait Wide end
trait Narrow extends Wide end
trait All extends { Wide, Narrow } end

choose(x: Wide, y: Object): String
result(x: Wide): Object
pair(x: Wide): String

end
