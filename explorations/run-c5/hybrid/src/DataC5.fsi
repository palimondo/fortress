(* DataC5 -- the weights and the corpus of C5's hybrid variant (explorations/run-c5/hybrid). *)
api DataC5

(* the numbers of the files names under dir, in order, into one vector of size s *)
load[\nat s\](dir: String, names: String...): Vector[\RR64,s\]

(* the corpus: one padded token matrix (documents x blk+1) and a length per document *)
object Corpus[\nat blk\](tokm: Array[\ZZ32,(ZZ32,ZZ32)\], len: Array[\ZZ32,ZZ32\])
    opr |self|: ZZ32
    tokens[\nat nb\](b: Vector[\ZZ32,nb\], off: ZZ32): Vector[\ZZ32,nb blk\]
    positions[\nat nb\](b: Vector[\ZZ32,nb\]): Vector[\ZZ32,nb blk\]
    valid[\nat nb\](b: Vector[\ZZ32,nb\]): Vector[\RR64,nb blk\]
end
loadCorpus[\nat blk\](path: String, bos: ZZ32): Corpus[\blk\]
end
