(* A trait below one of another api, whose functional method its importers can leave out of their scope. *)
api OverrideOfImportedTraitBelow
import OverrideOfImportedTraitApi.{ Pen }

trait Brush extends Pen
    tip(self): String
end

end
