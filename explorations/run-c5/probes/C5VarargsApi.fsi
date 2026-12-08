(* C5's checker gap: an exported function with a varargs parameter whose component declaration leaves
   out the return type that the api gives (C5VarargsApi.fss). *)
api C5VarargsApi
count(xs: ZZ32...): ZZ32
end
