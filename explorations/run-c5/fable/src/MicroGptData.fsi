(* MicroGptData -- the weights and the corpus of microGPT (explorations/run-c5/fable). *)
api MicroGptData
import ArrayAlgebra.{...}
import List.{...}

(* the numbers of the files names under dir, in order, as one vector of size s *)
load⟦nat s⟧(dir: String, names: String...): Vector⟦RR64,s⟧

(* documents of letters, n positions each, over V tokens; docs[b] is the batch
   of the documents b, a row per document and position: the tokens, the
   positions and the next tokens as selections, and which rows hold a token *)
object Corpus⟦nat n, nat V⟧(docs: List⟦String⟧)
    opr |self|: ZZ32
    opr [⟦nat B⟧ b: Vector⟦ZZ32,B⟧]: (Select⟦B n,V⟧, Select⟦B n,n⟧, Select⟦B n,V⟧, Vector⟦RR64,B n⟧)
end
corpus⟦nat n, nat V⟧(path: String): Corpus⟦n,V⟧
end
