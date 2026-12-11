api ExpOrdB
import ExpOrdA.{...}

trait R2 extends R[\ZZ32\]
  abstract getter k(): ZZ32
  opr =(self, other: R2): Boolean
end
object First(k: ZZ32) extends { R2, Q[\ZZ32\] } end
object Second(k: ZZ32) extends { Q[\ZZ32\], R2 } end

end
