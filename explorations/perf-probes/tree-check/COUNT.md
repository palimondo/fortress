<!-- The count of the tree check (REPORT.md beside this file, section 3), as table.py of explorations/coordinator/tools/tree-check/ writes it from the output of run.sh: by rule and kind of node, and by the code that wrote the node, for each library after the type check and after the desugaring. -->

# The count, by rule and kind of node

A cell holds how many nodes were asked and, after a stroke, how many of them break the rule. "Checked" is after the type check and "desugared" after the desugaring. The second table names the line of the compiler that made each node that breaks a rule. "A copy" is a node that a walk over the tree made from another. The rules are in section 2 of [`REPORT.md`](REPORT.md).

- prelude: 1231 programs, compiled 639, refused 527, died 65, trees after the check 718, after the desugaring 725
- one: 985 programs, compiled 866, refused 101, died 18, trees after the check 941, after the desugaring 947

| rule | kind | prelude, checked | prelude, desugared | one, checked | one, desugared |
|---|---|---|---|---|---|
| GONE | ArrayElement |  |  | 65 | 65 |
| GONE | ArrayElements |  |  | 28 | 28 |
| GONE | ArrowCoercionInvocation | 4 |  | 1 |  |
| GONE | AsExpr | 14 | 3 / **3** | 6 |  |
| GONE | AsIfExpr | 50 | 50 | 60 | 60 |
| GONE | Assignment | 370 | 368 | 418 | 430 |
| GONE | AtomicExpr | 8 | 8 | 2 | 2 |
| GONE | Block | 4646 | 4709 | 8907 | 8961 |
| GONE | BooleanLiteralExpr | 243 | 243 | 1429 | 1429 |
| GONE | CaseExpr | 12 |  | 6 |  |
| GONE | CharLiteralExpr | 154 | 154 | 661 | 661 |
| GONE | Do | 1117 | 1122 | 1868 | 1882 |
| GONE | DummyExpr | 10 |  | 18 |  |
| GONE | Exit | 40 | 40 | 26 | 26 |
| GONE | FieldRef | 1102 |  | 3936 |  |
| GONE | FloatLiteralExpr | 271 | 271 | 813 | 813 |
| GONE | FnExpr | 455 | 459 | 1453 | 1454 |
| GONE | FnRef | 19246 | 18885 | 28033 | 27087 |
| GONE | If | 318 | 336 | 703 | 713 |
| GONE | IntLiteralExpr | 5437 | 5427 | 9749 | 9749 |
| GONE | Label | 37 | 37 | 22 | 22 |
| GONE | LetFn | 18 | 18 | 63 | 63 |
| GONE | MethodInvocation | 867 | 1969 | 2732 | 6668 |
| GONE | ObjectExpr | 9 | 9 | 1 | 1 |
| GONE | OpExpr | 6051 | 6049 | 12893 | 12893 |
| GONE | OpRef | 6097 | 6069 | 12915 | 12903 |
| GONE | StringLiteralExpr | 8026 | 8026 | 12623 | 12623 |
| GONE | Throw | 60 | 63 | 98 | 98 |
| GONE | TraitCoercionInvocation | 5818 |  | 11217 |  |
| GONE | Try | 107 | 107 | 74 | 74 |
| GONE | TryAtomicExpr | 2 | 2 | 2 | 2 |
| GONE | TupleCoercionInvocation | 5 |  | 14 |  |
| GONE | TupleExpr | 7095 | 7116 | 10374 | 10398 |
| GONE | Typecase | 126 | 127 | 242 | 242 |
| GONE | UnionCoercionInvocation | 2 |  |  |  |
| GONE | VarRef | 14694 | 15187 | 26352 | 27107 |
| GONE | VoidLiteralExpr | 808 | 1883 | 1249 | 5170 |
| GONE | While | 17 | 17 | 55 | 55 |
| GONE | _RewriteFnApp | 13579 | 19060 | 17122 | 27404 |
| TYPED | ArrayElement |  |  | 65 | 65 |
| TYPED | ArrayElements |  |  | 28 | 28 |
| TYPED | ArrowCoercionInvocation | 4 |  | 1 |  |
| TYPED | AsExpr | 14 | 3 | 6 |  |
| TYPED | AsIfExpr | 50 | 50 | 60 | 60 |
| TYPED | Assignment | 370 | 368 | 418 | 430 |
| TYPED | AtomicExpr | 8 | 8 | 2 | 2 |
| TYPED | Block | 4646 / **2044** | 4709 / **2062** | 8907 / **4264** | 8961 / **4284** |
| TYPED | BooleanLiteralExpr | 243 | 243 | 1429 | 1429 |
| TYPED | CaseExpr | 12 |  | 6 |  |
| TYPED | CharLiteralExpr | 154 | 154 | 661 | 661 |
| TYPED | Do | 1117 | 1122 | 1868 | 1882 |
| TYPED | DummyExpr | 10 |  | 18 |  |
| TYPED | Exit | 40 | 40 | 26 | 26 |
| TYPED | FieldRef | 1102 |  | 3936 |  |
| TYPED | FloatLiteralExpr | 271 | 271 | 813 | 813 |
| TYPED | FnDecl.result | 4446 | 4896 | 6711 | 7398 |
| TYPED | FnExpr | 455 | 459 | 1453 | 1454 |
| TYPED | FnRef | 19246 | 18885 | 28033 | 27087 |
| TYPED | If | 318 | 336 | 703 | 713 |
| TYPED | IntLiteralExpr | 5437 | 5427 | 9749 | 9749 |
| TYPED | LValue | 2532 | 2537 | 5228 | 5264 |
| TYPED | Label | 37 | 37 | 22 | 22 |
| TYPED | LetFn | 18 | 18 | 63 | 63 |
| TYPED | LocalVarDecl | 2034 | 2051 | 4202 | 4222 |
| TYPED | MethodInvocation | 867 | 1969 | 2732 | 6668 |
| TYPED | ObjectExpr | 9 | 9 | 1 | 1 |
| TYPED | OpExpr | 6051 | 6049 | 12893 | 12893 |
| TYPED | OpRef | 6097 | 6069 | 12915 | 12903 |
| TYPED | Param | 4973 | 5005 | 8528 | 8556 |
| TYPED | StringLiteralExpr | 8026 | 8026 | 12623 | 12623 |
| TYPED | Throw | 60 | 63 | 98 | 98 |
| TYPED | TraitCoercionInvocation | 5818 |  | 11217 |  |
| TYPED | Try | 107 | 107 | 74 | 74 |
| TYPED | TryAtomicExpr | 2 | 2 | 2 | 2 |
| TYPED | TupleCoercionInvocation | 5 |  | 14 |  |
| TYPED | TupleExpr | 7095 / **40** | 7116 / **41** | 10374 / **89** | 10398 / **89** |
| TYPED | Typecase | 126 | 127 | 242 | 242 |
| TYPED | UnionCoercionInvocation | 2 |  |  |  |
| TYPED | VarRef | 14694 | 15187 / **408** | 26352 | 27107 / **660** |
| TYPED | VoidLiteralExpr | 808 | 1883 | 1249 | 5170 |
| TYPED | While | 17 | 17 | 55 | 55 |
| TYPED | _RewriteFnApp | 13579 | 19060 / **1** | 17122 | 27404 |
| SOLVED | ArrayElement |  |  | 65 | 65 |
| SOLVED | ArrayElements |  |  | 28 | 28 |
| SOLVED | ArrayElements.argument |  |  | 9 | 9 |
| SOLVED | ArrowCoercionInvocation | 8 |  | 2 |  |
| SOLVED | AsExpr | 28 | 6 | 12 |  |
| SOLVED | AsIfExpr | 100 | 100 | 120 | 120 |
| SOLVED | Assignment | 370 | 368 | 418 | 430 |
| SOLVED | AtomicExpr | 8 | 8 | 2 | 2 |
| SOLVED | Block | 2602 | 2647 | 4643 | 4677 |
| SOLVED | BooleanLiteralExpr | 243 | 243 | 1429 | 1429 |
| SOLVED | CaseExpr | 12 |  | 6 |  |
| SOLVED | CatchClause | 137 | 137 | 74 | 74 |
| SOLVED | CharLiteralExpr | 154 | 154 | 661 | 661 |
| SOLVED | Do | 1117 | 1122 | 1868 | 1882 |
| SOLVED | DummyExpr | 10 |  | 18 |  |
| SOLVED | Exit | 40 | 40 | 26 | 26 |
| SOLVED | FieldRef | 1102 |  | 3936 |  |
| SOLVED | FieldRef.choice | 1102 |  | 3936 |  |
| SOLVED | FloatLiteralExpr | 271 | 271 | 813 | 813 |
| SOLVED | FnDecl | 4461 | 4911 | 6714 | 7401 |
| SOLVED | FnExpr | 910 | 918 | 2906 | 2908 |
| SOLVED | FnRef | 19246 | 18885 | 28033 | 27087 |
| SOLVED | FnRef.argument | 18183 | 17091 | 41772 | 38828 |
| SOLVED | FnRef.candidate | 19286 | 18925 | 28082 | 27136 |
| SOLVED | FnRef.choice | 19246 | 18885 | 28033 | 27087 |
| SOLVED | FnRef.schema | 19246 | 18885 | 28033 | 27087 |
| SOLVED | If | 318 | 336 | 703 | 713 |
| SOLVED | IntConstraint | 42 | 42 | 32 | 32 |
| SOLVED | IntLiteralExpr | 5437 | 5427 | 9749 | 9749 |
| SOLVED | LValue | 2532 | 2537 | 5228 | 5264 |
| SOLVED | Label | 37 | 37 | 22 | 22 |
| SOLVED | LetFn | 18 | 18 | 63 | 63 |
| SOLVED | LocalVarDecl | 2034 | 2051 | 4202 | 4222 |
| SOLVED | MethodInvocation | 867 | 1969 | 2732 | 6668 |
| SOLVED | MethodInvocation.argument | 141 | 141 | 549 | 549 |
| SOLVED | MethodInvocation.choice | 867 | 1969 | 2732 | 6668 |
| SOLVED | MethodInvocation.schema | 867 | 867 | 2732 | 2732 |
| SOLVED | ObjectDecl | 875 | 875 | 1000 | 1000 |
| SOLVED | ObjectExpr | 18 | 18 | 2 | 2 |
| SOLVED | OpExpr | 6051 | 6049 | 12893 | 12893 |
| SOLVED | OpRef | 6097 | 6069 | 12915 | 12903 |
| SOLVED | OpRef.argument | 22 | 22 | 1461 | 1461 |
| SOLVED | OpRef.candidate | 6250 | 6081 | 13444 | 13165 |
| SOLVED | OpRef.choice | 6097 | 6069 | 12915 | 12903 |
| SOLVED | OpRef.schema | 6097 | 6069 | 12915 | 12903 |
| SOLVED | Param | 4973 | 5005 | 8528 | 8556 |
| SOLVED | Pattern | 1 | 1 |  |  |
| SOLVED | PlainPattern | 30 | 34 | 45 | 45 |
| SOLVED | StaticParam | 432 | 432 | 587 | 587 |
| SOLVED | StringLiteralExpr | 8026 | 8026 | 12623 | 12623 |
| SOLVED | Throw | 60 | 63 | 98 | 98 |
| SOLVED | TraitCoercionInvocation | 11636 |  | 22434 |  |
| SOLVED | TraitDecl | 973 | 973 | 1047 | 1047 |
| SOLVED | TraitTypeWhere | 1711 | 1711 | 2008 | 2008 |
| SOLVED | Try | 116 | 116 | 85 | 85 |
| SOLVED | TryAtomicExpr | 2 | 2 | 2 | 2 |
| SOLVED | TupleCoercionInvocation | 10 |  | 28 |  |
| SOLVED | TupleExpr | 7055 | 7075 | 10285 | 10309 |
| SOLVED | TypeAlias |  |  | 2 | 2 |
| SOLVED | TypePattern | 7 | 7 | 5 | 5 |
| SOLVED | Typecase | 126 | 127 | 242 | 242 |
| SOLVED | TypecaseClause | 172 | 171 | 604 | 604 |
| SOLVED | UnionCoercionInvocation | 8 |  |  |  |
| SOLVED | VarRef | 14694 | 14779 | 26352 | 26447 |
| SOLVED | VarRef.argument | 84 | 84 | 276 | 276 |
| SOLVED | VoidLiteralExpr | 808 | 1883 | 1249 | 5170 |
| SOLVED | WhereBinding |  |  | 2 | 2 |
| SOLVED | WhereCoerces | 2 | 2 |  |  |
| SOLVED | WhereExtends | 41 | 41 | 25 | 25 |
| SOLVED | While | 17 | 17 | 55 | 55 |
| SOLVED | _RewriteFnApp | 13579 | 19059 | 17122 | 27404 |
| BOUND | ArrayElement |  |  | 65 | 65 |
| BOUND | ArrayElements |  |  | 28 | 28 |
| BOUND | ArrayElements.argument |  |  | 9 | 9 |
| BOUND | ArrowCoercionInvocation | 8 |  | 2 |  |
| BOUND | AsExpr | 28 | 6 | 12 |  |
| BOUND | AsIfExpr | 100 | 100 | 120 | 120 |
| BOUND | Assignment | 370 | 368 | 418 | 430 |
| BOUND | AtomicExpr | 8 | 8 | 2 | 2 |
| BOUND | Block | 2602 | 2647 | 4643 | 4677 |
| BOUND | BooleanLiteralExpr | 243 | 243 | 1429 | 1429 |
| BOUND | CaseExpr | 12 |  | 6 |  |
| BOUND | CatchClause | 137 | 137 | 74 | 74 |
| BOUND | CharLiteralExpr | 154 | 154 | 661 | 661 |
| BOUND | Do | 1117 | 1122 | 1868 | 1882 |
| BOUND | DummyExpr | 10 |  | 18 |  |
| BOUND | Exit | 40 | 40 | 26 | 26 |
| BOUND | FieldRef | 1102 |  | 3936 |  |
| BOUND | FieldRef.choice | 1102 |  | 3936 |  |
| BOUND | FloatLiteralExpr | 271 | 271 | 813 | 813 |
| BOUND | FnDecl | 4461 | 4911 | 6714 | 7401 |
| BOUND | FnExpr | 910 | 918 | 2906 | 2908 |
| BOUND | FnRef | 19246 | 18885 | 28033 | 27087 |
| BOUND | FnRef.argument | 18183 | 17091 | 41772 | 38828 |
| BOUND | FnRef.candidate | 19286 | 18925 | 28082 | 27136 |
| BOUND | FnRef.choice | 19246 | 18885 | 28033 | 27087 |
| BOUND | FnRef.schema | 19246 | 18885 | 28033 | 27087 |
| BOUND | If | 318 | 336 | 703 | 713 |
| BOUND | IntConstraint | 42 | 42 | 32 | 32 |
| BOUND | IntLiteralExpr | 5437 | 5427 | 9749 | 9749 |
| BOUND | LValue | 2532 | 2537 | 5228 | 5264 |
| BOUND | Label | 37 | 37 | 22 | 22 |
| BOUND | LetFn | 18 | 18 | 63 | 63 |
| BOUND | LocalVarDecl | 2034 | 2051 | 4202 | 4222 |
| BOUND | MethodInvocation | 867 | 1969 | 2732 | 6668 |
| BOUND | MethodInvocation.argument | 141 | 141 | 549 | 549 |
| BOUND | MethodInvocation.choice | 867 | 1969 | 2732 | 6668 |
| BOUND | ObjectDecl | 875 | 875 | 1000 | 1000 |
| BOUND | ObjectExpr | 18 | 18 | 2 | 2 |
| BOUND | OpExpr | 6051 | 6049 | 12893 | 12893 |
| BOUND | OpRef | 6097 | 6069 | 12915 | 12903 |
| BOUND | OpRef.argument | 22 | 22 | 1461 | 1461 |
| BOUND | OpRef.candidate | 6250 | 6081 | 13444 | 13165 |
| BOUND | OpRef.choice | 6097 | 6069 | 12915 | 12903 |
| BOUND | OpRef.schema | 6097 | 6069 | 12915 | 12903 |
| BOUND | Param | 4973 | 5005 | 8528 | 8556 |
| BOUND | Pattern | 1 | 1 |  |  |
| BOUND | PlainPattern | 30 | 34 | 45 | 45 |
| BOUND | StaticParam | 432 | 432 | 587 | 587 |
| BOUND | StringLiteralExpr | 8026 | 8026 | 12623 | 12623 |
| BOUND | Throw | 60 | 63 | 98 | 98 |
| BOUND | TraitCoercionInvocation | 11636 |  | 22434 |  |
| BOUND | TraitDecl | 973 | 973 | 1047 | 1047 |
| BOUND | TraitTypeWhere | 1711 | 1711 | 2008 | 2008 |
| BOUND | Try | 116 | 116 | 85 | 85 |
| BOUND | TryAtomicExpr | 2 | 2 | 2 | 2 |
| BOUND | TupleCoercionInvocation | 10 |  | 28 |  |
| BOUND | TupleExpr | 7055 | 7075 | 10285 | 10309 |
| BOUND | TypeAlias |  |  | 2 | 2 |
| BOUND | TypePattern | 7 | 7 | 5 | 5 |
| BOUND | Typecase | 126 | 127 | 242 | 242 |
| BOUND | TypecaseClause | 172 | 171 | 604 | 604 |
| BOUND | UnionCoercionInvocation | 8 |  |  |  |
| BOUND | VarRef | 14694 | 14779 | 26352 | 26447 |
| BOUND | VarRef.argument | 84 | 84 | 276 | 276 |
| BOUND | VoidLiteralExpr | 808 | 1883 | 1249 | 5170 |
| BOUND | WhereBinding |  |  | 2 | 2 |
| BOUND | WhereCoerces | 2 | 2 |  |  |
| BOUND | WhereExtends | 41 | 41 | 25 | 25 |
| BOUND | While | 17 | 17 | 55 | 55 |
| BOUND | _RewriteFnApp | 13579 | 19059 | 17122 | 27404 |
| NORMAL | ArrayElement |  |  | 65 | 65 |
| NORMAL | ArrayElements |  |  | 28 | 28 |
| NORMAL | ArrayElements.argument |  |  | 3 | 3 |
| NORMAL | ArrowCoercionInvocation | 8 |  | 2 |  |
| NORMAL | AsExpr | 28 | 6 | 12 |  |
| NORMAL | AsIfExpr | 100 | 100 | 120 | 120 |
| NORMAL | Assignment | 370 | 368 | 418 | 430 |
| NORMAL | AtomicExpr | 8 | 8 | 2 | 2 |
| NORMAL | Block | 2602 / **2** | 2647 / **2** | 4643 | 4677 |
| NORMAL | BooleanLiteralExpr | 243 | 243 | 1429 | 1429 |
| NORMAL | CaseExpr | 12 |  | 6 |  |
| NORMAL | CatchClause | 137 | 137 | 74 | 74 |
| NORMAL | CharLiteralExpr | 154 | 154 | 661 | 661 |
| NORMAL | Do | 1117 | 1122 | 1868 | 1882 |
| NORMAL | DummyExpr | 10 |  | 18 |  |
| NORMAL | Exit | 40 | 40 | 26 | 26 |
| NORMAL | FieldRef | 1102 |  | 3936 |  |
| NORMAL | FieldRef.choice | 1102 |  | 3936 |  |
| NORMAL | FloatLiteralExpr | 271 | 271 | 813 | 813 |
| NORMAL | FnDecl | 4461 | 4911 | 6714 | 7401 |
| NORMAL | FnExpr | 910 | 918 | 2906 | 2908 |
| NORMAL | FnRef | 19246 | 18885 | 28033 | 27087 |
| NORMAL | FnRef.argument | 652 | 648 | 7834 | 7834 |
| NORMAL | If | 318 | 336 | 703 | 713 |
| NORMAL | IntLiteralExpr | 5437 | 5427 | 9749 | 9749 |
| NORMAL | LValue | 2532 | 2537 | 5228 | 5264 |
| NORMAL | Label | 37 | 37 | 22 | 22 |
| NORMAL | LetFn | 18 | 18 | 63 | 63 |
| NORMAL | LocalVarDecl | 2034 | 2051 | 4202 | 4222 |
| NORMAL | MethodInvocation | 867 | 1969 | 2732 | 6668 |
| NORMAL | MethodInvocation.argument | 131 | 131 | 351 | 351 |
| NORMAL | MethodInvocation.choice | 867 | 1969 | 2732 | 6668 |
| NORMAL | ObjectDecl | 875 | 875 | 1000 | 1000 |
| NORMAL | ObjectExpr | 18 | 18 | 2 | 2 |
| NORMAL | OpExpr | 6051 | 6049 | 12893 | 12893 |
| NORMAL | OpRef | 6097 | 6069 | 12915 | 12903 |
| NORMAL | OpRef.argument | 18 | 18 | 727 | 727 |
| NORMAL | Param | 4973 | 5005 | 8528 | 8556 |
| NORMAL | Pattern | 1 | 1 |  |  |
| NORMAL | PlainPattern | 30 | 34 | 45 | 45 |
| NORMAL | StaticParam | 432 | 432 | 587 | 587 |
| NORMAL | StringLiteralExpr | 8026 | 8026 | 12623 | 12623 |
| NORMAL | Throw | 60 | 63 | 98 | 98 |
| NORMAL | TraitCoercionInvocation | 11636 |  | 22434 |  |
| NORMAL | TraitDecl | 973 | 973 | 1047 | 1047 |
| NORMAL | TraitTypeWhere | 1711 | 1711 | 2008 | 2008 |
| NORMAL | Try | 116 | 116 | 85 | 85 |
| NORMAL | TryAtomicExpr | 2 | 2 | 2 | 2 |
| NORMAL | TupleCoercionInvocation | 10 |  | 28 |  |
| NORMAL | TupleExpr | 7055 / **1** | 7075 / **1** | 10285 | 10309 |
| NORMAL | TypeAlias |  |  | 2 | 2 |
| NORMAL | TypePattern | 7 | 7 | 5 | 5 |
| NORMAL | Typecase | 126 | 127 | 242 | 242 |
| NORMAL | TypecaseClause | 172 | 171 | 604 | 604 |
| NORMAL | UnionCoercionInvocation | 8 |  |  |  |
| NORMAL | VarRef | 14694 / **2** | 14779 / **2** | 26352 | 26447 |
| NORMAL | VarRef.argument | 77 | 77 | 226 | 226 |
| NORMAL | VoidLiteralExpr | 808 | 1883 | 1249 | 5170 |
| NORMAL | WhereBinding |  |  | 2 | 2 |
| NORMAL | WhereCoerces | 2 | 2 |  |  |
| NORMAL | WhereExtends | 41 | 41 | 25 | 25 |
| NORMAL | While | 17 | 17 | 55 | 55 |
| NORMAL | _RewriteFnApp | 13579 | 19059 | 17122 | 27404 |
| INSTANCE | ArrayElement |  |  | 65 | 65 |
| INSTANCE | ArrayElements |  |  | 28 | 28 |
| INSTANCE | ArrowCoercionInvocation | 4 |  | 1 |  |
| INSTANCE | AsExpr | 14 | 3 | 6 |  |
| INSTANCE | AsIfExpr | 50 | 50 | 60 | 60 |
| INSTANCE | Assignment | 370 | 368 | 418 | 430 |
| INSTANCE | AtomicExpr | 8 | 8 | 2 | 2 |
| INSTANCE | Block | 2602 | 2647 | 4643 | 4677 |
| INSTANCE | BooleanLiteralExpr | 243 | 243 | 1429 | 1429 |
| INSTANCE | CaseExpr | 12 |  | 6 |  |
| INSTANCE | CharLiteralExpr | 154 | 154 | 661 | 661 |
| INSTANCE | Do | 1117 | 1122 | 1868 | 1882 |
| INSTANCE | DummyExpr | 10 |  | 18 |  |
| INSTANCE | Exit | 40 | 40 | 26 | 26 |
| INSTANCE | FieldRef | 1102 |  | 3936 |  |
| INSTANCE | FieldRef.choice | 1102 |  | 3936 |  |
| INSTANCE | FloatLiteralExpr | 271 | 271 | 813 | 813 |
| INSTANCE | FnExpr | 455 | 459 | 1453 | 1454 |
| INSTANCE | FnRef | 19246 / **1** | 18885 / **1** | 28033 / **3** | 27087 / **3** |
| INSTANCE | If | 318 | 336 | 703 | 713 |
| INSTANCE | IntLiteralExpr | 5437 | 5427 | 9749 | 9749 |
| INSTANCE | Label | 37 | 37 | 22 | 22 |
| INSTANCE | LetFn | 18 | 18 | 63 | 63 |
| INSTANCE | LocalVarDecl | 2034 | 2051 | 4202 | 4222 |
| INSTANCE | MethodInvocation | 867 | 1969 | 2732 | 6668 |
| INSTANCE | MethodInvocation.choice | 867 | 1969 | 2732 | 6668 |
| INSTANCE | ObjectExpr | 9 | 9 | 1 | 1 |
| INSTANCE | OpExpr | 6051 | 6049 | 12893 | 12893 |
| INSTANCE | OpRef | 6097 / **14** | 6069 / **1** | 12915 / **12** | 12903 |
| INSTANCE | StringLiteralExpr | 8026 | 8026 | 12623 | 12623 |
| INSTANCE | Throw | 60 | 63 | 98 | 98 |
| INSTANCE | TraitCoercionInvocation | 5818 |  | 11217 |  |
| INSTANCE | Try | 107 | 107 | 74 | 74 |
| INSTANCE | TryAtomicExpr | 2 | 2 | 2 | 2 |
| INSTANCE | TupleCoercionInvocation | 5 |  | 14 |  |
| INSTANCE | TupleExpr | 7055 | 7075 | 10285 | 10309 |
| INSTANCE | Typecase | 126 | 127 | 242 | 242 |
| INSTANCE | UnionCoercionInvocation | 2 |  |  |  |
| INSTANCE | VarRef | 14694 | 14779 | 26352 | 26447 |
| INSTANCE | VoidLiteralExpr | 808 | 1883 | 1249 | 5170 |
| INSTANCE | While | 17 | 17 | 55 | 55 |
| INSTANCE | _RewriteFnApp | 13579 | 19059 | 17122 | 27404 |
| ARGUED | FnRef | 5707 | 22 | 10629 | 73 |
| CLOSED | ArrayElements.argument |  |  | 3 | 3 |
| CLOSED | FnRef.argument | 652 / **3** | 648 / **3** | 7834 / **5** | 7834 / **5** |
| CLOSED | MethodInvocation.argument | 131 | 131 | 351 | 351 |
| CLOSED | OpRef.argument | 18 | 18 | 727 | 727 |
| CLOSED | VarRef.argument | 77 | 77 | 226 | 226 |
| CHOSEN | FieldRef | 1102 |  | 3936 |  |
| CHOSEN | FnRef | 19246 | 18885 | 28033 | 27087 |
| CHOSEN | FnRef.declaration | 19246 / **5818** | 18885 / **5459** | 28033 / **11217** | 27087 / **10271** |
| CHOSEN | FnRef.schema | 6441 | 6080 | 17991 | 17045 |
| CHOSEN | MethodInvocation | 867 | 1969 | 2732 | 6668 |
| CHOSEN | MethodInvocation.schema | 133 | 133 | 410 | 410 |
| CHOSEN | OpRef | 6097 | 6069 | 12915 | 12903 |
| CHOSEN | OpRef.declaration | 6097 | 6069 | 12915 | 12903 |
| CHOSEN | OpRef.schema | 22 | 22 | 788 | 788 |
| FITS | AsExpr | 14 | 3 | 6 |  |
| FITS | AsExpr.value | 14 | 3 | 6 |  |
| FITS | AsIfExpr | 50 | 50 | 60 | 60 |
| FITS | AsIfExpr.value | 50 | 50 | 60 | 60 |
| FITS | Assignment | 370 | 368 | 418 | 430 |
| FITS | Assignment.value | 370 | 368 | 418 | 430 |
| FITS | AtomicExpr | 8 | 8 | 2 | 2 |
| FITS | Block | 2399 / **2** | 2438 / **2** | 4528 | 4562 / **3** |
| FITS | BooleanLiteralExpr | 243 | 243 | 1429 | 1429 |
| FITS | CaseExpr.arm | 29 |  | 16 |  |
| FITS | Do | 1094 | 1099 | 1848 | 1862 |
| FITS | Do.arm | 52 | 52 | 48 | 48 |
| FITS | Exit.value | 40 | 40 | 26 | 26 |
| FITS | FieldRef | 1075 |  | 3921 |  |
| FITS | FieldRef.argument | 1075 |  | 3921 |  |
| FITS | FieldRef.function | 1075 |  | 3921 |  |
| FITS | FieldRef.setter | 54 |  | 30 |  |
| FITS | FnDecl.body | 4103 | 4128 | 6266 | 6293 |
| FITS | FnExpr | 455 | 459 | 1453 | 1454 |
| FITS | FnExpr.body | 455 | 459 | 1453 | 1454 |
| FITS | FnExpr.parameters | 455 | 459 | 1453 | 1454 |
| FITS | If | 67 | 67 | 105 | 105 |
| FITS | If.arm | 769 | 805 | 1440 | 1460 |
| FITS | If.test | 518 | 535 | 842 | 852 |
| FITS | Label.arm | 37 | 37 | 22 | 22 |
| FITS | LetFn | 2 | 2 |  |  |
| FITS | LocalVarDecl | 6 | 5 | 1 | 1 |
| FITS | LocalVarDecl.value | 1969 | 1986 | 4113 | 4133 |
| FITS | MethodInvocation | 867 | 1969 | 2732 | 6668 |
| FITS | MethodInvocation.argument | 867 | 1969 | 2732 | 6668 |
| FITS | MethodInvocation.function | 867 | 1969 | 2732 | 6668 |
| FITS | OpExpr | 6051 | 6049 | 12893 | 12893 |
| FITS | OpExpr.argument | 6051 | 6049 | 12892 | 12892 |
| FITS | OpExpr.function | 6051 | 6049 | 12893 | 12893 |
| FITS | Try.arm | 244 | 244 | 148 | 148 |
| FITS | TryAtomicExpr | 2 | 2 | 2 | 2 |
| FITS | TupleExpr | 7055 | 7075 | 10285 | 10309 |
| FITS | Typecase.arm | 316 | 318 | 870 | 870 |
| FITS | VarDecl.value | 289 | 289 | 350 | 350 |
| FITS | VarRef.binding | 13296 | 13378 | 23202 | 23297 |
| FITS | VoidLiteralExpr | 808 | 1883 | 1249 | 5170 |
| FITS | While | 17 | 17 | 55 | 55 |
| FITS | While.test | 17 | 17 | 55 | 55 |
| FITS | _RewriteFnApp | 13579 | 19059 | 17122 | 27404 |
| FITS | _RewriteFnApp.argument | 13571 | 19051 | 17101 | 27383 |
| FITS | _RewriteFnApp.function | 13579 | 19060 / **1** | 17122 | 27404 |
| FITS | _RewriteFnApp.operator | 13579 | 19060 / **20** | 17122 | 27404 / **10** |

| rule | kind | written by | prelude, checked | prelude, desugared | one, checked | one, desugared | first example |
|---|---|---|---|---|---|---|---|
| GONE | AsExpr | Misc.checkExprMisc:761 |  | 3 |  |  | `ProjectFortress/compiler_tests/Compiled9.t.fss:24:16-26: AsExpr at ProjectFortress/compiler_tests/Compiled9.t.fss:24.16` |
| TYPED | Block | Decls.checkLetBody:72 | 2044 | 2045 | 4264 | 4236 | `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:439:9-36: Block at ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:439.9` |
| TYPED | Block | Misc.checkExprMisc:486 |  | 12 |  | 34 | `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:555:10-24: Block at ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:555.10` |
| TYPED | Block | TempVarDecl.makeLocalVarDecl:41 |  | 5 |  | 14 | `ProjectFortress/compiler_tests/BlockEndsInTupleOfNumeralCompiled.fss:14:30-17:4: Block at ProjectFortress/compiler_tests/BlockEndsInTupleOfNumeralComp...` |
| TYPED | TupleExpr | Decls.checkExprDecls:398 | 40 | 38 | 89 | 89 | `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:555:10-24: TupleExpr at ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:555.10` |
| TYPED | TupleExpr | Misc.checkExprMisc:557 |  | 2 |  |  | `ProjectFortress/compiler_tests/Compiled6.ap.fss:28:5-15: TupleExpr at ProjectFortress/compiler_tests/Compiled6.ap.fss:28.5` |
| TYPED | TupleExpr | STypesUtil.mergeArgs:139 |  | 1 |  |  | `Desugarer generated.:0:0: TupleExpr at Desugarer generated.:0.0` |
| TYPED | VarRef | DesugaringVisitor.makeGetter:216 |  | 407 |  | 660 | `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:1320:51: $r` |
| TYPED | VarRef | Misc.checkExprMisc:721 |  | 1 |  |  | `Desugarer generated.:0:0: CaseExprDesugarer#0` |
| TYPED | _RewriteFnApp | CaseExprDesugarer.forCaseClauses:65 |  | 1 |  |  | `ProjectFortress/compiler_tests/Compiled9.ai.fss:15:7-Desugarer generated.:0:0: _RewriteFnApp at ProjectFortress/compiler_tests/Compiled9.ai.fss:15.7` |
| NORMAL | Block | Misc.checkExprMisc:486 | 2 | 2 |  |  | `ProjectFortress/compiler_tests/TypecaseClauseNameAboveSelector.fss:87:21: AND(Shape,AND(Marked,T)) is AND(Marked,T)` |
| NORMAL | TupleExpr | Misc.checkExprMisc:557 | 1 | 1 |  |  | `ProjectFortress/compiler_tests/XXXThrowInTupleCompiled.fss:9:16-29: (BottomType, ZZ32) is BottomType` |
| NORMAL | VarRef | Misc.checkExprMisc:721 | 2 | 2 |  |  | `ProjectFortress/compiler_tests/TypecaseClauseNameAboveSelector.fss:87:21: AND(Shape,AND(Marked,T)) is AND(Marked,T)` |
| INSTANCE | FnRef | Functionals.checkFunctional:2248 | 1 | 1 | 3 | 3 | `ProjectFortress/compiler_tests/XXXFunctionalMethodValueGenericTraitCompiled.fss:7:29: (Tr[\T\], T)->ZZ32` |
| INSTANCE | OpRef | Functionals.checkFunctional:2248 | 14 |  | 12 |  | `ProjectFortress/compiler_tests/Compiled9.ah.fss:17:11-18:27: AND((CompilerAlgebra.Equality[\T\], T)->Boolean,(String, String)->Boolean,(ZZ, ZZ)->Boole...` |
| INSTANCE | OpRef | STypesUtil.rewriteApplicand:1648 |  | 1 |  |  | `ProjectFortress/compiler_tests/Compiled9.ai.fss:15:7-20:4: AND((CompilerAlgebra.Equality[\T\], T)->Boolean,(String, String)->Boolean,(ZZ, ZZ)->Boolean...` |
| CLOSED | FnRef.argument | STypesUtil.rewriteApplicand:1648 | 3 | 3 | 5 | 5 | `ProjectFortress/compiler_tests/OpenTypeChecker.fss:14:17-19: E#3` |
| CHOSEN | FnRef.declaration | STypesUtil.rewriteApplicand:1648 | 2805 | 2682 | 4234 | 3942 | `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:406:60: CompilerBuiltin.coerce✎ZZ32` |
| CHOSEN | FnRef.declaration | a copy | 3013 | 2777 | 6983 | 6329 | `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:425:66: CompilerBuiltin.coerce✎ZZ32` |
| FITS | Block | Functionals.joinInto:1600 | 2 | 2 |  |  | `ProjectFortress/compiler_tests/TypecaseSelectorNumeralBesideValue.fss:8:39: OR(String,ZZ32) is not String` |
| FITS | Block | Misc.checkExprMisc:486 |  |  |  | 3 | `Library/FortressLibrary.fss:814:46-63: AnyIntegral is not ZZ32` |
| FITS | _RewriteFnApp.function | CaseExprDesugarer.forCaseClauses:65 |  | 1 |  |  | `ProjectFortress/compiler_tests/Compiled9.ai.fss:15:7-Desugarer generated.:0:0: AND((CompilerAlgebra.Equality[\T\], T)->Boolean,(String, String)->Boole...` |
| FITS | _RewriteFnApp.operator | CaseExprDesugarer.forCaseClauses:65 |  | 1 |  |  | `ProjectFortress/compiler_tests/Compiled9.ai.fss:15:7-Desugarer generated.:0:0: =` |
| FITS | _RewriteFnApp.operator | Functionals.checkFunctional:2326 |  | 19 |  | 10 | `ProjectFortress/compiler_tests/Compiled9.ah.fss:17:18-Desugarer generated.:0:0: IN` |

Broken and refused: none
Listed as open and not found broken: none
