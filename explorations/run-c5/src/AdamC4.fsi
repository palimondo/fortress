(* AdamC4 -- C4's step, Adam and learning rate under names of their own, for
   C5's checks, which import C5's Gpt, adam and learningRate: an import alias
   binds nothing (ledger R-1181). *)
api AdamC4
(* C4's step at C4's sizes, Gpt[\16, 16, 4, 4, 27\] *)
step4[\nat nb, nat np\](p: Vector[\RR64,np\], b: Vector[\ZZ32,nb\]): (RR64, Vector[\RR64,np\])
adam4[\nat np\](p: Vector[\RR64,np\], m: Vector[\RR64,np\], v: Vector[\RR64,np\], g: Vector[\RR64,np\], t: ZZ32, lr: RR64):
    (Vector[\RR64,np\], Vector[\RR64,np\], Vector[\RR64,np\])
learningRate4(s: ZZ32): RR64
end
