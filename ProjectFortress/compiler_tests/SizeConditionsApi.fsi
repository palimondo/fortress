(* The api of SizeConditionsCompiled: an object whose size condition an importing program's constructor calls leave open. *)
api SizeConditionsApi

object Tile[\nat k\](n: ZZ32) end
object Frame[\nat k\](t: Tile[\k\]) where { k < 4 } end

end
