#!/bin/bash
# e2-states.sh LIST DIR: compiles the programs of LIST, files of DIR, in four states of the library's own entries,
# each state in one JVM, and compares each program's jar with the one of the whole state.
#   whole   as the library order leaves the caches
#   notree  without the library components' trees (analyzed_cache/*.tfs), its apis kept
#   nojar   without the library's jars (bytecode_cache/*.jar)
#   apis    without both: only the apis' entries, all that the components chapter lets a compile see
S=$(cd "$(dirname "$0")" && pwd) ; . "$S/lib.sh"
LIST=$1 ; DIR=$2 ; mkdir -p "$X/cls" "$X/e2"
CP=$(FORTRESS_HOME=$BASE FORTRESS_CACHES=$X/c/e2-whole "$BASE/bin/fortress_classpath" | tail -1)
javac -nowarn -cp "$CP" -d "$X/cls" "$S/BatchCompile.java"
cd "$DIR"
for st in whole notree nojar apis ; do
  fresh e2-$st "$X/c/warm" ; C=$X/c/e2-$st
  case $st in notree|apis) rm -f "$C"/analyzed_cache/*.tfs ;; esac
  case $st in nojar|apis) rm -f "$C"/bytecode_cache/*.jar ;; esac
  CP=$(FORTRESS_HOME=$BASE FORTRESS_CACHES=$C "$BASE/bin/fortress_classpath" | tail -1)
  FORTRESS_HOME=$BASE FORTRESS_CACHES=$C nice -n 19 java $(grep -v '^#' "$BASE/bin/fortress_jvm_flags") $FLAGS \
     -Dfile.encoding=UTF-8 -Dfortress.caches=$C -cp "$X/cls:$CP" BatchCompile "$LIST" > "$X/e2/$st.out" 2>&1
  echo "$st: $(grep -c '^RC 0 ' "$X/e2/$st.out") of $(grep -c '^RC ' "$X/e2/$st.out") compiled"
done
echo "== refusals and messages that differ from the whole state's"
for st in notree nojar apis ; do
  diff <(sed "s#e2-whole#CACHES#g" "$X/e2/whole.out") <(sed "s#e2-$st#CACHES#g" "$X/e2/$st.out") > "$X/e2/$st.diff" && echo "$st: none" || { echo "$st: $(grep -c '^[<>]' "$X/e2/$st.diff") lines" ; head -20 "$X/e2/$st.diff" ; }
done
echo "== jars that differ from the whole state's"
for st in notree nojar apis ; do
  mkdir -p "$X/e2/a" "$X/e2/b" ; rm -f "$X"/e2/a/* "$X"/e2/b/*
  sed -n 's/^RC 0 //p' "$X/e2/whole.out" | while read -r f ; do n=${f%.fss} ; cp "$X/c/e2-whole/bytecode_cache/$n.jar" "$X/e2/a/" 2>/dev/null ; cp "$X/c/e2-$st/bytecode_cache/$n.jar" "$X/e2/b/" 2>/dev/null ; done
  python3 -I "$W/explorations/coordinator/tools/byte-oracle/jarcmp.py" "$X/e2/a" "$X/e2/b" > "$X/e2/$st.cmp"
  echo "$st: $(tail -1 "$X/e2/$st.cmp") ; classes differing $(grep -c 'differs:' "$X/e2/$st.cmp")"
done
