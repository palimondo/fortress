api UnexportedOverrideLib

trait Base
    m(x: Object): String
end

trait T extends Base
end

through(b: Base): String

end
