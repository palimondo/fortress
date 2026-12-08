(* C5's checker case: a component that exports an api, with a helper outside the api that writes no
   return type and whose body is a list comprehension over a file's lines (C5LinesApi.fss). *)
api C5LinesApi
count(path: String): ZZ32
end
