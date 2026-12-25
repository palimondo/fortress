api InheritedOverloadedGenericImportedLib

trait T[\E extends String\]
  g[\X extends Any\](x: X, y: Any): String
  g[\X extends Any\](x: X, y: E): String
end

end
