(* An api that declares one type alias twice, which no api may do (declarations.tex, section "Reach and Scope of Declarations"). *)
api TypeAliasTwiceApi

type Twice = ZZ32
type Twice = String

end
