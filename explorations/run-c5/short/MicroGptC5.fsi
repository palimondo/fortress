(* MicroGptC5 -- microGPT in Fortress's own idioms (explorations/run-c5):
   the sizes are static parameters, supplied once by the call that makes Gpt. *)
api MicroGptC5
import DataC5.{...}

object Gpt[\nat nEmbd, nat blockSize, nat nHead, nat headDim, nat vocabSize\]()
    (* the weights, one vector in the layout of the nine matrices *)
    params(): Vector[\RR64,2 vocabSize nEmbd + blockSize nEmbd + 12 nEmbd nEmbd\]
    (* the step: nb documents -> (loss, gradient in the layout of p) *)
    step[\nat nb, nat np\](p: Vector[\RR64,np\], b: Vector[\ZZ32,nb\]): (RR64, Vector[\RR64,np\])
end
(* Adam over flat state: (p, m, v) -> (p', m', v'); t counts from 1 *)
adam[\nat np\](p: Vector[\RR64,np\], m: Vector[\RR64,np\], v: Vector[\RR64,np\], g: Vector[\RR64,np\], t: ZZ32, lr: RR64):
    (Vector[\RR64,np\], Vector[\RR64,np\], Vector[\RR64,np\])
learningRate(s: ZZ32): RR64
end
