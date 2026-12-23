#!/bin/bash
# extract-logs.sh > logs.txt: the lines that decide, out of the gates' logs in tmp/gate-batch-*/ of the main tree,
# which git does not hold and which are deleted sooner or later. Run from the tree's root, 2026-12-23.
G=tmp/gate-batch
h () { printf '\n== %s\n' "$*" ; }
h "What ant compileAll does at each ant target, with nothing changed ($G-42d/compileAll.txt)"
grep -n 'delete\|echo\] \(Sources\|Scala\|Caches\)\|^Total' $G-42d/compileAll.txt
h "The files that each shard of testSystem counted at its own start: the second number must agree in all four"
for b in 41 42 42b 42c 42d ; do echo "$b: $(grep -h -o 'Shard [0-9]/4: .*' $G-$b/testSystem.txt | sort | tr '\n' ';')" ; done
h "testFast's tracks and testSystem's shards at climb batch 42d, seconds of each JVM's suite (ProjectFortress/TEST-RESULTS)"
for t in compiler othercompiler library onelibrary ; do echo "fast-$t $(grep -h -m1 '^Tests run' ProjectFortress/TEST-RESULTS/fast-$t/TEST-*.txt)" ; done
for i in 0 1 2 3 ; do echo "system-$i $(grep -h -m1 '^Tests run' ProjectFortress/TEST-RESULTS/system-$i/TEST-*.txt)" ; done
h "testSpecData writes walk's entries into the tree's own caches: entries of default_repository/caches/interpreter_cache by the minute of their date; the gate ran testSpecData from 17:45:27 to 17:47:08, the gather its programs before 17:08"
ls -l --time-style='+%m-%d_%H:%M' default_repository/caches/interpreter_cache | awk 'NF >= 7 { n[$6]++ } END { for (t in n) print t, n[t] }' | sort | awk '{ if ($1 < "12-22_17:08") a += $2 ; else if ($1 < "12-22_18:00") print ; else z += $2 } END { print "before 17:08 on 12-22:", a ; print "after 18:00 on 12-22:", z }'
h "Step 7, the two lanes: start, end, programs (driver.txt, results.tsv)"
for d in $G-42c/gate1-before-repair/suite-compiled $G-42c/suite-compiled $G-42d/suite-compiled ; do for l in prelude one ; do
    echo "$d/$l: $(grep -h '^=== ladder' $d/$l/driver.txt | tr '\n' ' ')$(awk -F'\t' '{ n++ ; c += $6 ; r += $7 } END { print n " programs, compile " c " s, run " r " s" }' $d/$l/results.tsv)" ; done ; done
h "Step 7, the slowest compiles against the limit of 120 s (results.tsv, seconds)"
for d in $G-42c/gate1-before-repair/suite-compiled $G-42c/suite-compiled $G-42d/suite-compiled ; do echo "$d: $(sort -t$'\t' -k6,6nr $d/one/results.tsv | head -5 | awk -F'\t' '{ printf "%s %s, ", $2, $6 }')" ; done
h "Step 7, the build of the one library in its own lane (42d, one/library.txt)"
grep -h 'OK (time\|^Time\|^OK' $G-42d/suite-compiled/one/library.txt
h "What step 7's lane leaves in its caches after its last program, against the pristine copy (diff -rq)"
for b in 42c 42d ; do for l in one prelude ; do echo "$b $l:" ; diff -rq $G-$b/suite-compiled/$l/root/ladder-caches $G-$b/suite-compiled/$l/root/pristine | sed "s|$G-$b/suite-compiled/$l/root/||g; s|^|    |" ; done ; done
h "The count stage keeps the caches it filled: the library's checked trees stay in its scratch folder (42d)"
ls $G-42d/checker-count/caches/analyzed_cache | tr '\n' ' ' ; echo
h "Files under the onelibrary track's folder that the gate copies for the compiled microGPT check: jars, and trees"
echo "$(ls $G-42d/onelib-jars/bytecode_cache | wc -l) jars, $(ls $G-42d/onelib-jars/analyzed_cache | wc -l) trees, where the library alone has 14 jars"
