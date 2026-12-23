#!/bin/bash
# T=TREE X=SCRATCH [ONLY="edit touch"] everyday.sh : the everyday cases of the caches folder, by fortress commands of their
# own.  Beside each command: what it wrote into the folder, counted from the files.
. "$(dirname "$0")/lib.sh"
echo "TREE $(basename "$T"), stamp $(cut -c1-12 "$T/ProjectFortress/build/implementation.stamp")"
t edit "an edit of a program, of a comment in an api, of a component's body" && { D e1 ; C e1 ; cp "$P"/order/* . ; q link UseShapes.fss ; f compile UseShapes.fss
  sed -i 's/double(21)/double(50)/' UseShapes.fss ; say "UseShapes.fss edited" ; f compile UseShapes.fss ; f run UseShapes
  sed -i 's/An api of a program/The api of a program/' Shapes.fsi ; say "a comment of Shapes.fsi edited" ; f compile UseShapes.fss
  sed -i 's/n + n/n + n + 1/' Shapes.fss ; say "a body of Shapes.fss edited" ; f compile UseShapes.fss ; f run UseShapes ; f compile Shapes.fss ; f run UseShapes ; }
t touch "touch of a program and of a library api" && { D e2 ; lib le2 ; C e2 ; p Step "one" ; q compile Step.fss ; sleep 1 ; touch Step.fss ; say "touch Step.fss" ; f compile Step.fss
  touch "$L/LibraryBuiltin/CompilerBuiltin.fsi" ; say "touch CompilerBuiltin.fsi" ; f compile Step.fss ; unset FORTRESS_SOURCE_PATH ; }
t same "an edit of the same length whose date is put back" && { D e3 ; C e3 ; p Step "one" ; q compile Step.fss ; cp -p Step.fss was ; p Step "two" ; touch -r was Step.fss ; f compile Step.fss ; f run Step ; }
t during "an edit while the compile runs" && { D e4 ; C e4 ; for s in 1.2 2.0 2.8 3.6 ; do p Step "before" ; rm -f "$FORTRESS_CACHES"/analyzed_cache/Step* ; ( sleep $s ; p Step "after" ) & o=$("$T/bin/fortress" compile Step.fss 2>&1) ; r=$? ; wait
  "$T/bin/fortress" compile Step.fss > /dev/null 2>&1 ; echo "   edited after $s s: the compile exits $r $(echo "$o" | short | tail -1) ; the next compile, then run: $("$T/bin/fortress" run Step 2>&1 | short)" ; done ; }
t branch "a branch switched and back: the library and a program differ on it" && { D e5 ; mkdir repo ; cd repo ; git init -q . ; git config user.name x ; git config user.email x@x
  cp -a "$T/Library" Library ; cp -a "$T/ProjectFortress/LibraryBuiltin" LibraryBuiltin ; export FORTRESS_SOURCE_PATH=";.;$PWD/LibraryBuiltin;$PWD/Library" ; E e5
  printf 'component Say\nexport Executable\nrun(): () = do\n  ignore(3)\n  println("the program of main")\nend\nend\n' > Say.fss ; git add -A . > /dev/null 2>&1 ; git commit -qm main ; git branch -m trunk
  git checkout -qb work ; sed -i 's/^ignore(_: Any): () = ()/ignore(_: Any): () = println("the library of work")/' Library/CompilerLibrary.fss ; sed -i 's/program of main/program of work/' Say.fss ; git commit -qam work ; git checkout -q trunk
  say "on main" ; f link Say.fss ; f run Say ; git checkout -q work ; say "git checkout work" ; f link Say.fss ; f run Say
  git checkout -q trunk ; say "git checkout main" ; f compile Say.fss ; f run Say ; f link Say.fss ; f run Say ; git checkout -q work ; say "git checkout work" ; f link Say.fss ; f run Say ; unset FORTRESS_SOURCE_PATH ; }
t twins "two programs of one name, run in each folder" && { D e6 ; C e6 ; mkdir a b ; p Twin "a's program" a/Twin.fss ; p Twin "b's program" b/Twin.fss
  cd a ; f compile Twin.fss ; cd ../b ; f compile Twin.fss ; cd ../a ; say "in folder a" ; f run Twin ; f compile Twin.fss ; f run Twin ; cd ../b ; say "in folder b" ; f compile Twin.fss ; f run Twin
  say "and six folders of one name, each compiled twice" ; cd .. ; for i in 1 2 3 4 5 6 1 2 3 4 5 6 ; do mkdir -p f$i ; [ -f f$i/Many.fss ] || p Many "program $i" f$i/Many.fss ; cd f$i ; f compile Many.fss | tail -1 ; cd .. ; done ; }
t under "a component changed under a program that was compiled, and under one that was linked" && { for how in compile link ; do D e7 ; C e7 ; cp "$P"/order/* . ; q link UseShapes.fss ; [ $how = compile ] && { sed -i 's/(21)/(22)/' UseShapes.fss ; q compile UseShapes.fss ; }
  say "UseShapes was made by: fortress $how" ; f run UseShapes ; sed -i 's/n + n/n + n + 1000/' Shapes.fss ; say "a body of Shapes is changed" ; f compile Shapes.fss ; f run UseShapes
  sed -i 's/double(/twice(/' Shapes.fsi Shapes.fss ; say "double is twice now, in the api too" ; f compile Shapes.fss ; f run UseShapes ; f link UseShapes.fss ; f run UseShapes ; done ; }
t library "a changed library component under a compiled and a linked program" && { D e8 ; lib le8 ; C e8
  for n in Compiled Linked ; do printf 'component %s\nexport Executable\nrun(): () = do\n  ignore(3)\n  println("%s ran")\nend\nend\n' $n $n > $n.fss ; done ; q link Linked.fss ; q compile Compiled.fss
  sed -i 's/^ignore(_: Any): () = ()/ignore(_: Any): () = println("the new library")/' "$L/Library/CompilerLibrary.fss" ; say "the body of the library's ignore is changed" ; f compile "$L/Library/CompilerLibrary.fss"
  f run Compiled ; f run Linked ; f compile Linked.fss ; f run Linked ; unset FORTRESS_SOURCE_PATH ; }
t killed "the library's component killed in the middle of its code, then an older program run" && { D e9 ; lib le9 ; C e9 ; p Step "whole" ; q link Step.fss ; p Other "other" ; q compile Other.fss ; J=$FORTRESS_CACHES/bytecode_cache/fortress.CompilerLibrary.jar
  sed -i 's/^ignore(_: Any): () = ()/ignore(_: Any): () = println("the new library")/' "$L/Library/CompilerLibrary.fss" ; was=$(stat -L -c %s "$J")
  setsid "$T/bin/fortress" compile "$L/Library/CompilerLibrary.fss" > /dev/null 2>&1 & k=$!
  while kill -0 $k 2> /dev/null ; do [ "$(stat -L -c %s "$J" 2> /dev/null || echo 0)" != "$was" ] && break ; ls "$FORTRESS_CACHES"/*/*CompilerLibrary*.part 2> /dev/null | grep -q 'jar\|code' && break ; done
  sleep 0.2 ; kill -9 -- -$k 2> /dev/null ; wait $k 2> /dev/null ; say "killed while CompilerLibrary's jar is made: its name now leads to $(stat -L -c '%s bytes' "$J" 2> /dev/null || echo nothing)"
  f run Other ; f run Step ; f compile Other.fss ; f run Other ; f link Other.fss ; f run Other ; unset FORTRESS_SOURCE_PATH ; }
t refused "a compile that is refused, and then a run" && { D e10 ; C e10 ; p Step "the old program" ; q compile Step.fss ; printf 'component Step\nexport Executable\nrun(): () = println(nothing)\nend\n' > Step.fss ; say "refused by the checker" ; f compile Step.fss ; f run Step
  p Step "the old program" ; q compile Step.fss ; printf 'component Step\nexport Executable\nrun(): () = typecase (1, 2) of\n  (x, k: ZZ32) => println("a pair")\n  else => println("none")\nend\nend\n' > Step.fss ; say "refused by the code generator" ; f compile Step.fss ; f run Step ; }
t private "a private folder: a copy of a copy, and a jar deleted by hand" && { D e11 ; C e11 ; cp "$P"/order/* . ; q link UseShapes.fss ; cp -r "$X/c/e11" "$X/c/e11b" ; rm -rf "$X/c/e11" ; export FORTRESS_CACHES=$X/c/e11b ; say "the folder copied by cp -r, the first one deleted" ; f run UseShapes ; f link UseShapes.fss
  rm "$FORTRESS_CACHES/bytecode_cache/Shapes.jar" ; say "rm bytecode_cache/Shapes.jar" ; f compile Shapes.fss ; f run UseShapes ; rm -rf "$X/c/e11b" ; }
exit 0
