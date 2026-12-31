api UnexportedGenericInDispatchLib

trait Fruit end
object Apple extends Fruit end
object Lemon extends Fruit end
trait Wide end
trait Narrow extends Wide end

ask(x: Wide, y: Object): String

end
