(* Two declarations of choose, at S and at T, whose meet the imported declaration of choose at V covers. *)
api ImportedCoverExportedChoose
import ImportedCoverMeetRuleTraits.{...}
import ImportedCoverMeetRuleChoose.{ choose }
choose(s: S): String
choose(t: T): String
end
