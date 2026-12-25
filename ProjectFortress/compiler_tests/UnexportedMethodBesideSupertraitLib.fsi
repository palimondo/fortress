api UnexportedMethodBesideSupertraitLib

trait Top end
trait Middle extends Top end
trait Side extends Top end

ask(x: Top, y: Object): String
mark(x: Top): String
inside(): Top

end
