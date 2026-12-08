(* MicroGptStatic -- the static-hyperparameter probe's copy of C4's api,
   explorations/run-c4/src/MicroGptFlat.fsi: the layout, the corpus, the step
   and Adam are members of the object Gpt, whose static parameters are the
   sizes; gpt is its one instance. *)
api MicroGptStatic
import FlatArraysS.{...}
import FlatDataS.{...}

(* the layout's names: nine matrices, row-major, in this order inside the flat vector *)
matName(i: ZZ32): String

object Gpt[\nat nEmbd, nat blockSize, nat nHead, nat headDim, nat vocabSize\]()
    (* the corpus, loaded once when gpt is made *)
    corpus: Corpus
    (* the layout *)
    matShape(i: ZZ32): (ZZ32, ZZ32)
    matCount(i: ZZ32): ZZ32
    matOffset(i: ZZ32): ZZ32
    nParams(): ZZ32
    params(): Vector[\RR64,2 vocabSize nEmbd + blockSize nEmbd + 12 nEmbd nEmbd\]
    (* the step: nb documents' keys -> (loss, flat gradient in the layout of p) *)
    step[\nat nb, nat np\](p: Vector[\RR64,np\], b: Vector[\ZZ32,nb\]): (RR64, Vector[\RR64,np\])
    (* Adam over flat state: (p, m, v) -> (p', m', v'); t counts from 1 *)
    adam[\nat np\](p: Vector[\RR64,np\], m: Vector[\RR64,np\], v: Vector[\RR64,np\], g: Vector[\RR64,np\], t: ZZ32, lr: RR64):
        (Vector[\RR64,np\], Vector[\RR64,np\], Vector[\RR64,np\])
    train[\nat bsz\](): ()
end
gpt: Gpt[\16, 16, 4, 4, 27\]
learningRate(s: ZZ32): RR64

end
