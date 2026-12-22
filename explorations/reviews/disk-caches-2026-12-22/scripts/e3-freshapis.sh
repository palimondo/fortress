#!/bin/bash
# e3-freshapis.sh LIST DIR: the programs of e2-states.sh once more, over a folder without the apis' entries, so that
# the one JVM keeps the apis' trees that its own first compile analysed and reads none back. After e2-states.sh.
S=$(cd "$(dirname "$0")" && pwd) ; . "$S/lib.sh"
LIST=$1 ; cd "$2" ; fresh e2-freshapis "$X/c/warm" ; C=$X/c/e2-freshapis ; rm -f "$C"/analyzed_cache/*.tfi
CP=$(FORTRESS_HOME=$BASE FORTRESS_CACHES=$C "$BASE/bin/fortress_classpath" | tail -1)
FORTRESS_HOME=$BASE FORTRESS_CACHES=$C nice -n 19 java $(grep -v '^#' "$BASE/bin/fortress_jvm_flags") $FLAGS \
   -Dfile.encoding=UTF-8 -Dfortress.caches=$C -cp "$X/cls:$CP" BatchCompile "$LIST" > "$X/e2/freshapis.out" 2>&1
echo "$(grep -c '^RC 0 ' "$X/e2/freshapis.out") of $(grep -c '^RC ' "$X/e2/freshapis.out") compiled"
diff <(sed "s#e2-whole#CACHES#g" "$X/e2/whole.out") <(sed "s#e2-freshapis#CACHES#g" "$X/e2/freshapis.out") > "$X/e2/freshapis.diff" ; grep -c '^[<>]' "$X/e2/freshapis.diff" ; head -20 "$X/e2/freshapis.diff" | cut -c1-200
rm -f "$X"/e2/a/* "$X"/e2/b/*
sed -n 's/^RC 0 //p' "$X/e2/whole.out" | while read -r f ; do n=${f%.fss} ; cp "$X/c/e2-whole/bytecode_cache/$n.jar" "$X/e2/a/" ; cp "$C/bytecode_cache/$n.jar" "$X/e2/b/" ; done
python3 -I "$W/explorations/coordinator/tools/byte-oracle/jarcmp.py" "$X/e2/a" "$X/e2/b" > "$X/e2/freshapis.cmp" ; tail -1 "$X/e2/freshapis.cmp"
