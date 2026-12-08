(* MicroGptC5 -- C5's split variant (explorations/run-c5/split): microGPT
   with each weight its own matrix; the sizes are static parameters, supplied
   once by the call that makes Gpt. *)
api MicroGptC5
import DataC5.{...}
import List.{...}

(* a weight's gradient, ready to update the weight by Adam *)
trait Update
    abstract adam(t: ZZ32, lr: RR64): ()
end
object Gpt[\nat nEmbd, nat blockSize, nat nHead, nat headDim, nat vocabSize\]()
    (* the step: nb documents -> (loss, each weight's gradient) *)
    step[\nat nb\](b: Vector[\ZZ32,nb\]): (RR64, List[\Update\])
end
learningRate(s: ZZ32): RR64
end
