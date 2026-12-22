(* A functional method, self second, below DfmG's generic trait's functional method. *)
api DfmGMeth
import DfmG.{...}
trait Q extends Mid
  wt(x: Tr[\Mid\], self): String
end
object Qo extends Q end
object TrMid extends Tr[\Mid\] end
end
