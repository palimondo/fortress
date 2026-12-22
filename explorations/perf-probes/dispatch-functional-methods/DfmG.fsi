(* Generic declarations of an api, below its callers' own. *)
api DfmG
trait Top end
trait Mid extends Top end
object Mo extends Mid end
object To extends Top end
object Sz[\nat n\]() extends Top end
object Cell[\T extends Object\](v: T) extends Top end
trait Gm extends Top
  wf[\U extends Object\](self, u: U): String
end
object Gmo extends Gm end
trait Tr[\T extends Object\] extends Top
  wt(self, x: T): String
end
object Tro extends Tr[\Mo\] end
wa[\X extends Mid\](x: X): String
wb[\X extends Mid\](x: X, y: Top): String
wc[\nat n\](x: Sz[\n\]): String
wd[\X extends Object\](x: Cell[\X\]): String
we[\X extends Mid\](x: X): X
end
