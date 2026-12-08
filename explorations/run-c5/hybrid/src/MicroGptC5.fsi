(* MicroGptC5 -- C5's hybrid variant (explorations/run-c5/hybrid): microGPT
   with one weight store, its nine matrices named views of it; the sizes are
   static parameters, supplied once by the call that makes Gpt. *)
api MicroGptC5
import DataC5.{...}

object Gpt[\nat nEmbd, nat blockSize, nat nHead, nat headDim, nat vocabSize\]()
    (* the step: nb documents -> (loss, gradient in the layout of the store) *)
    step[\nat nb\](b: Vector[\ZZ32,nb\]): (RR64, Vector[\RR64,2 vocabSize nEmbd + blockSize nEmbd + 12 nEmbd nEmbd\])
end
learningRate(s: ZZ32): RR64
end
