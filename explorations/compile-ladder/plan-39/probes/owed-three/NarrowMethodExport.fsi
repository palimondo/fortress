(* The api of NarrowMethodExport: a trait's method m, not abstract, that answers a trait A. *)
api NarrowMethodExport

trait A end
object B extends A end

trait T
    m(): A
end
object K extends T end

end
