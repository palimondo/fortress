(* MicroGptFlat -- Karpathy's microGPT in native Fortress arrays, the data laid
   out after Hsu's "Designing Your Data": one flat parameter vector whose nine
   matrices are views, one integer corpus matrix, one pure step, Adam as
   whole-vector expressions.  The sizes are the static parameters of Gpt.
   See explorations/run-c4/design.md. *)
api MicroGptFlat
import FlatData.{...}

(* the layout's names: nine matrices, row-major, in this order inside the flat vector *)
matName(i: ZZ32): String

object Gpt[\nat nEmbd, nat blockSize, nat nHead, nat headDim, nat vocabSize\]()
    (* the corpus, loaded once when a Gpt is made *)
    corpus: Corpus[\blockSize\]
    (* the step: nb documents' keys -> (loss, flat gradient in the layout of p) *)
    step[\nat nb, nat np\](p: Vector[\RR64,np\], b: Vector[\ZZ32,nb\]): (RR64, Vector[\RR64,np\])
    (* five steps of training on batches of bsz documents *)
    train[\nat bsz\](): ()
end

(* Adam over flat state: (p, m, v) -> (p', m', v'); t counts from 1 *)
adam[\nat np\](p: Vector[\RR64,np\], m: Vector[\RR64,np\], v: Vector[\RR64,np\], g: Vector[\RR64,np\], t: ZZ32, lr: RR64):
    (Vector[\RR64,np\], Vector[\RR64,np\], Vector[\RR64,np\])
learningRate(s: ZZ32): RR64

end
