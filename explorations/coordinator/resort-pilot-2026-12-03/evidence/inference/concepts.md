<!-- The re-sort pilot, chunk "inference", 2026-12-04: the concepts that the chunk's entries use without defining, with the entries that use them and where each should be defined for every worker. -->

# Concepts of the chunk "inference"

- **walk; the compiled path**: the interpreter, which runs a program from its syntax tree with no static types, and the compiled type checker with the code generator. Used by every entry. Define in: the `fortress-repo` core.
- **static argument; static parameter**: the type or value written in `[\ \]` after a generic's name, and the parameter that takes it. Used by F-59, F-73, F-78, F-137, F-141, F-228, F-285, F-364, F-365, F-367. Define in: the `fortress-repo` core.
- **expected type**: the type that a call's context asks of its result, which the compiled checker uses to infer the call's static arguments. Used by F-73, F-78, F-87, F-221, F-364. Define in: the area part on the checker. F-87 lists the contexts.
- **lone type parameter**: a type parameter that is the whole declared type of some argument and that no other argument fixes through a type such as `List[\T\]`. Used by F-137, F-141, F-173. Defined in F-137 and restated in F-141; define once in the area part on inference, both paths.
- **F-bound; an F-bounded parameter**: a type parameter whose bound mentions the parameter itself, as `T extends StandardMin[\T\]`. Used by F-114, F-141, F-228, F-271. Defined in F-141; define in the area part on inference, since the library's `SUM`, `PROD`, `BIG MIN` and `BIG MAX` all have one.
- **plain-bounded big operator**: a big operator whose bound does not mention its own static parameter, such as `BIG AND`. Used by F-59, F-144, F-221, F-285. Define in: the area part on the library's reductions.
- **clause form**: a reduction or a comprehension written with generator clauses in brackets, as `SUM[j <- 0#n] e`. Used by F-59, F-228, F-285, F-364. Define in: the area part on the library's reductions.
- **witness `typecase`**: a `typecase` over a `() -> T` function with one clause for each number type, by which `SUM` and `PROD` find their identity. Defined in F-59 alone; no wider definition needed.
- **the distance; the distance stage; a site of the distance**: the gate stage that counts the compiled checker's errors over the fourteen components of the interpreter's library, and one such error's place. Used by F-59, F-85, F-242, F-285. F-53 owns the value; define the term in the `fortress-repo` core.
- **coercion attempt; the attempts**: the compiled checker's four tries of a call, by subtyping or by coercion, each with or without the expected type. Used by F-73, F-78. Defined in F-78; define in the area part on the checker.
- **the open type, `OPEN`**: the type that walk gives an F-bounded parameter that nothing fixes, below every type. Used by F-141, F-228. Defined in F-141.
- **skeptic**: the agent that checks a rung's work after its worker. Used by F-141, F-221. Define in: the short orientation.
- **rung; decision record (D3, D4, D5)**: one worker's task and its record of the choices that it made at a default. Used by F-78, F-141. Define in: the short orientation.
- **the one library**: the library that both paths will share after the switch-over. Used by F-285, F-342, F-408. Define in: the `fortress-repo` core.
- **fusion; a fused branch; a fusion pair**: the library's one-pass run of a nested reduction through `Generator2`'s `generate2`, and the `ReductionPair` that `distribute` answers for it. Used by F-85, F-242. Define in: the library area part (`references/library.md`).
- **coordinator**: the session that briefs the workers and keeps the record, below the curator. Used by F-228. Define in: the `fortress-repo` core, beside "curator".
- **row lift**: the model's `rows(f, x)`, which applies `f` to each row of `x`. Used by F-365, F-367, each of which now says it in its own words. Define with the model program in the core, if more entries need it.
- **ilk**: walk's name for a value's run-time type. Used by F-344. Define in: the area part on walk.
