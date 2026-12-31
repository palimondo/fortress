api WhereVariableCallLib
trait Sized[\nat n\] end
sizeOf[\U\](u: U): ZZ32 where [\nat n\]{U extends {Sized[\n\]}}
trait Reads
  read[\U\](u: U): ZZ32 where [\nat n\]{U extends {Sized[\n\]}}
end
object Reader extends Reads end
end
