(* MicroGptApl -- Karpathy's microGPT written in the APL sub-language of
   explorations/apl/mg (the focused base), over Run C4's array vocabulary
   and loaders.  The api is
   Run C4's own (explorations/run-c4/src/MicroGptFlat.fsi, decision D's sized
   form) with the component name and the sizes' names changed, so
   MicroGptAplQuick is MicroGptFlatQuick with its imports changed and its
   paths adjusted.  See DESIGN.md beside this file. *)
api MicroGptApl
import FlatData2.{...}

(* the layout's names: nine matrices, row-major, in this order inside the flat vector *)
matName(i: ZZ32): String

object Gpt[\nat Ne, nat blk, nat Nh, nat Hd, nat vs\]()
    (* the corpus, loaded once when a Gpt is made *)
    corpus: Corpus[\blk\]
    (* the step: nb documents' keys -> (loss, flat gradient in the layout of p) *)
    step[\nat nb, nat np\](P: Vector[\RR64,np\], b: Vector[\ZZ32,nb\]): (RR64, Vector[\RR64,np\])
    (* five steps of training on batches of bsz documents *)
    train[\nat bsz\](): ()
end

(* Adam over flat state: (p, m, v) -> (p', m', v'); t counts from 1 *)
adam[\nat np\](P: Vector[\RR64,np\], M: Vector[\RR64,np\], V: Vector[\RR64,np\], gr: Vector[\RR64,np\], t: ZZ32, lr: RR64):
    (Vector[\RR64,np\], Vector[\RR64,np\], Vector[\RR64,np\])
learningRate(s: ZZ32): RR64

end
