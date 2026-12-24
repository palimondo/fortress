(* An api's object too has no covariant or contravariant static parameter (types-vals-vars.tex, subsection "Object Trait Types"). *)
api ObjectParameterVarianceApi

trait Animal end
object Dog extends Animal end

trait Source[\covariant T\] end

value object Tag[\covariant S extends Any\](x: RR64) end

end
