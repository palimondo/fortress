(* FlatDataS -- the static-hyperparameter probe's copy of C4's FlatData.fsi: the
   loaders and the corpus, with a loader into a vector of a static size and the
   corpus's keys at a static size. *)
api FlatDataS
import FlatArraysS.{...}

parseFloat(s: String): RR64
numbersOf(line: String): Array[\RR64,ZZ32\]
readLines(path: String): Array[\String,ZZ32\]
readVector(path: String, n: ZZ32): Array[\RR64,ZZ32\]
loadParams(dir: String, name: ZZ32 -> String, count: ZZ32, total: ZZ32): Array[\RR64,ZZ32\]
(* the same files into a vector of the static size s, which must be the files' count of numbers *)
loadParamsN[\nat s\](dir: String, name: ZZ32 -> String, count: ZZ32): Vector[\RR64,s\]

(* the corpus: one padded integer matrix (documents x block+1) and a length per document;
   the documents' count is known only when the file is read; a batch's keys come at the static size nr *)
object Corpus(tokm: Array[\ZZ32,(ZZ32,ZZ32)\], len: Array[\ZZ32,ZZ32\], blk: ZZ32)
    size(): ZZ32
    length(d: ZZ32): ZZ32
    token(d: ZZ32, j: ZZ32): ZZ32
    tokens[\nat nr\](b: Array[\ZZ32,ZZ32\], off: ZZ32): Vector[\ZZ32,nr\]
    positions[\nat nr\](b: Array[\ZZ32,ZZ32\]): Vector[\ZZ32,nr\]
    valid[\nat nr\](b: Array[\ZZ32,ZZ32\]): Vector[\RR64,nr\]
end
loadCorpus(path: String, blk: ZZ32, bos: ZZ32): Corpus
end
