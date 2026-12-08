(* AdamC4 -- C4's Adam and learning rate under names of their own, for C5's
   quick check, which imports C5's adam and learningRate: an import alias binds
   nothing (ledger R-1181). *)
api AdamC4
adam4(p: Array[\RR64,ZZ32\], m: Array[\RR64,ZZ32\], v: Array[\RR64,ZZ32\], g: Array[\RR64,ZZ32\], t: ZZ32, lr: RR64):
    (Array[\RR64,ZZ32\], Array[\RR64,ZZ32\], Array[\RR64,ZZ32\])
learningRate4(s: ZZ32): RR64
end
