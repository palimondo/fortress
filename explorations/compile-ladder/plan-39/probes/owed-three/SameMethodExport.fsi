(* The control's api: the same declarations as NarrowMethodExport's. *)
api SameMethodExport

trait A end
object B extends A end

trait T
    m(): A
end
object K extends T end

end
