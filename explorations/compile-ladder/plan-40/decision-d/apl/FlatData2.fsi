(* FlatData2 -- FlatData (explorations/run-c4/src/FlatData.fsi, decision D's
   sized form) under its own name: the body, the Corpus object and every
   loader are unchanged.
   The loaders and the corpus for MicroGptFlat (Run C4). *)
api FlatData2

parseFloat(s: String): RR64
numbersOf(line: String): Array[\RR64,ZZ32\]
readLines(path: String): Array[\String,ZZ32\]
readVector(path: String, n: ZZ32): Array[\RR64,ZZ32\]
loadParams[\nat s\](dir: String, name: ZZ32 -> String, count: ZZ32): Vector[\RR64,s\]

(* the corpus: one padded integer matrix (documents x blk+1) and a length per document *)
object Corpus[\nat blk\](tokm: Array[\ZZ32,(ZZ32,ZZ32)\], len: Array[\ZZ32,ZZ32\])
    size(): ZZ32
    length(d: ZZ32): ZZ32
    token(d: ZZ32, j: ZZ32): ZZ32
    tokens[\nat nb\](b: Vector[\ZZ32,nb\], off: ZZ32): Vector[\ZZ32,nb blk\]
    positions[\nat nb\](b: Vector[\ZZ32,nb\]): Vector[\ZZ32,nb blk\]
    valid[\nat nb\](b: Vector[\ZZ32,nb\]): Vector[\RR64,nb blk\]
end
loadCorpus[\nat blk\](path: String, bos: ZZ32): Corpus[\blk\]
end
