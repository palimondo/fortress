#!/bin/bash
# phases.sh: what the facts file of the prelude's CompilerBuiltin would hold if it were made after each of four phases
# (after the unchecked phases, the check, the desugaring, and all phases), and that the file that a compile publishes is
# the same from a filled folder and from an empty one.
. "$(dirname "$0")/lib.sh" ; library "$PROTO" lib
CP=$(FORTRESS_HOME=$PROTO "$PROTO/bin/fortress_classpath" | tail -1) ; mkdir -p "$X/cls" ; javac -nowarn -cp "$CP" -d "$X/cls" "$HERE/Facts.java"
LIB=$PROTO/ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss
for ph in grammar typecheck desugar compile ; do
  rm -rf "$X/c/ph-$ph" ; cp -a "$X/c/lib" "$X/c/ph-$ph" ; rm -f "$X/c/ph-$ph"/analyzed_cache/CompilerBuiltin-*.{tfs,facts}
  f "$PROTO" ph-$ph $ph "$LIB"
  echo "$ph: $(java -Xss64m -cp "$X/cls:$CP" Facts "$X/c/ph-$ph"/analyzed_cache/CompilerBuiltin-*.tfs "$X/$ph.facts")"
done
rm -rf "$X/c/ph-cold" ; mkdir -p "$X/c/ph-cold" ; f "$PROTO" ph-cold compile "$LIB"
cmp "$X/compile.facts" "$X"/c/ph-compile/analyzed_cache/CompilerBuiltin-*.facts && echo "the published file is the one that the last phase's tree gives"
cmp "$X"/c/ph-cold/analyzed_cache/CompilerBuiltin-*.facts "$X"/c/ph-compile/analyzed_cache/CompilerBuiltin-*.facts && echo "an empty folder and a filled one give one file"
