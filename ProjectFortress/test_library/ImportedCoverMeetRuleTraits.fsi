(* The closed traits of a unit's two overloads whose meet an imported declaration covers. *)
api ImportedCoverMeetRuleTraits
trait S comprises { U, V } end
trait T comprises { V, W } end
trait U extends S excludes W end
trait M extends { S, T } comprises { V } end
trait V extends M end
trait W extends T end
object Uo extends U end
object Vo extends V end
end
