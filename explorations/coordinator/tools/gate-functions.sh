# gate-functions.sh: the shell functions of the gate's summary.
#
#   gate_summary <log-dir> <out-file> [machine-label]
#                         writes summary.txt: one row per suite from the plain-formatter files under
#                         $FORTRESS_HOME/ProjectFortress/TEST-RESULTS/, then the BUILD and Total time
#                         lines of <log-dir>/{compileAll,testFast,testSystem,testSpecData}.txt, then
#                         "# machine " lines from machine.sh with the label (default "gate")
#   gate_compare <last-landed-summary> <this-summary>
#                         prints the red lines (RED, EMPTY, COUNT DOWN, SUITE GONE), exit 1 if any;
#                         the system-<i> rows are one suite split by sorted index, compared by their sum;
#                         the four compiled tracks' rows (fast-compiler, fast-othercompiler, fast-library,
#                         fast-onelibrary) are compared by their sum too, as "compiled-tracks", since a test
#                         moved between corpora moves its count between tracks (CLIMB-BATCH-42.md, "The merge");
#                         failures and empty suites still count per row, and where any of the four tracks'
#                         own counts changed, one line, COUNT SUMMED (not red) or COUNT DOWN, gives the sum
#                         and each track's count, before -> after; a line "# tests-after-gate<TAB>row<TAB>n<TAB>why" of the
#                         last landed summary, a test that a repair added or took away after its gate, counts to that row;
#                         a line "# count-declared<TAB>row<TAB>-n<TAB>why" of this summary, tests that a change takes away
#                         on purpose, lowers what that row has to reach: COUNT DECLARED (not red) where the count is down
#                         by no more than that, and COUNT DOWN where it is down by more
#   last_landed_summary   prints the path of the newest landed summary.txt
#   last_landed_checker_count
#   last_landed_distance  print the path of the newest landed checker-count.txt and distance.txt, the
#                         comparands of the gate's steps 8 and 9
#   checker_compare <last-landed-table> <this-table> [declared-totals] [declared-crash]
#                         the checker count's comparison, the gate's step 8: COUNT UP, DOWN or SAME, never red;
#                         exit 1 on a crash line that no rung declared (CRASH CHANGED), a stale shadow
#                         (SHADOW STALE) or a table with no total (NO TOTAL); then the two tables' diff
#
# Each last_landed_* function reads the files that a commit added (--diff-filter=A): a gate adds its tables
# once, at its landing, and a later edit of a landed table makes it no newer. 7fb5e256d, the row-citation
# rewrite, touched every landed table, and git log lists a commit's files in alphabetical order, so a
# search of every commit took climb-batch-10's distance.txt as the newest at climb batch 38's two gates
# (explorations/reviews/batch-38-review.md, finding 3).
#
# The gate's step 7, the interpreter's suite on the compiled path, is suite-compiled/run.sh beside this file
# (P-103). Until 2026-11-24 this file also held the ladder regression's comparison with its baseline,
# ladder_filter, ladder_compare and mg_phases, which P-103 removed (git log -- this file).
#
# Source it from the tree's root, with FORTRESS_HOME set to that root, in the same Bash call that uses
# the functions, since each call starts a new shell:
#
#     source explorations/coordinator/tools/gate-functions.sh
#
# It defines the functions and runs nothing. A batch's gate
# (explorations/coordinator/batch-roles/gate.md, steps 5 and 8) sources it, and so can any gate run
# by hand (the fortress-repo skill's gate.md), a judge or a repair that compares a stage's table, and
# checker-count/test_run.py, which tests checker_compare. Until 2026-10-10 the functions of step 5 were
# strings of the batch script, and the skill extracted them with node and awk
# (explorations/reviews/skills-agenda-audit.md, finding GA2); until climb batch 38, checker_compare and
# last_landed_checker_count were too, and climb batch 38's gate repair, told to source this file for
# checker_compare, transcribed it from the script (compile-ladder/climb-batch-38/REPAIR-gate.md, deviation 1).

gate_summary () {
    local L="$1" O="$2" R="$FORTRESS_HOME/ProjectFortress/TEST-RESULTS" f
    {
      printf '#suite\ttests\tfailures\terrors\tskipped\n'
      for f in "$R"/fast-*/TEST-*.txt "$R"/system-*/TEST-*.txt "$R"/TEST-*SpecDataJUTest.txt ; do
        [ -f "$f" ] || continue
        awk -v track="$(case "$(basename "$(dirname "$f")")" in TEST-RESULTS) echo specdata ;; *) basename "$(dirname "$f")" ;; esac)" -F'[ ,:]+' '
          /^Testsuite:/ { n = split($2, p, "."); s = p[n] }
          /^Tests run:/ { print track "/" s "\t" $3 "\t" $5 "\t" $7 "\t" $9 ; exit }' "$f"
      done | sort
      for f in compileAll testFast testSystem testSpecData ; do
        [ -f "$L/$f.txt" ] && grep -h '^BUILD \|^Total time:' "$L/$f.txt" | sed "s|^|# $f: |"
      done
      bash explorations/compile-ladder/rung-flat-tower/machine.sh "${3:-gate}" | sed 's|^|# machine |'
    } > "$O"
}

gate_compare () {
    awk -F'\t' '
      function key(s) { sub("^system-[0-9]+/", "system/", s)
                        if (s ~ /^fast-(compiler|othercompiler|library|onelibrary)\//) s = "compiled-tracks"
                        return s }
      function tracks(  i, n, p, t, out) { out = "" ; n = split("compiler othercompiler library onelibrary", p, " ")
          for (i = 1; i <= n; i++) for (t in trk) if (index(t, "fast-" p[i] "/") == 1)
              out = out (out == "" ? "" : ", ") t " " ((t in tb) ? tb[t] : "absent") " -> " ((t in tc) ? tc[t] : "absent")
          return out }
      FNR == NR && $1 == "# tests-after-gate" { k = key($2) ; base[k] += $3 ; if (k == "compiled-tracks") { tb[$2] += $3 ; trk[$2] = 1 } ; next }
      FNR == NR { if ($0 !~ /^#/ && NF == 5) { k = key($1) ; base[k] += $2 ; if (k == "compiled-tracks") { tb[$1] += $2 ; trk[$1] = 1 } } ; next }
      $1 == "# count-declared" { k = key($2) ; decl[k] += $3 ; why[k] = why[k] (why[k] == "" ? "" : "; ") $4 ; next }
      $0 !~ /^#/ && NF == 5 {
          k = key($1) ; seen[k] = 1 ; cur[k] += $2
          if (k == "compiled-tracks") { tc[$1] += $2 ; trk[$1] = 1 }
          if ($3 + 0 > 0 || $4 + 0 > 0)              { print "RED\t" $1 "\t" $3 " failures, " $4 " errors" ; bad++ }
          if ($2 + 0 == 0)                           { print "EMPTY\t" $1 ; bad++ }
      }
      END { for (k in decl) if (decl[k] < 0 && (k in cur) && (k in base) && cur[k] < base[k] && cur[k] >= base[k] + decl[k]) {
                print "COUNT DECLARED\t" k "\t" base[k] " -> " cur[k] "\tdeclared " decl[k] ", " why[k] ; base[k] = cur[k] }
            for (k in cur) if ((k in base) && cur[k] < base[k]) {
                print "COUNT DOWN\t" k "\t" base[k] " -> " cur[k] (k == "compiled-tracks" ? "\t" tracks() : "") ; bad++ }
            moved = 0 ; for (t in trk) if (!((t in tb) && (t in tc) && tb[t] == tc[t])) moved = 1
            if (moved && ("compiled-tracks" in cur) && ("compiled-tracks" in base) && cur["compiled-tracks"] >= base["compiled-tracks"])
                print "COUNT SUMMED\tcompiled-tracks\t" base["compiled-tracks"] " -> " cur["compiled-tracks"] "\t" tracks()
            for (s in base) if (!(s in seen)) { print "SUITE GONE\t" s "\t" base[s] " -> absent" ; bad++ }
            if (bad) exit 1 }' "$1" "$2"
}

last_landed_summary () {
    git -C "$FORTRESS_HOME" log --diff-filter=A --name-only --pretty=format: -- \
        'explorations/compile-ladder/gate-baseline/summary.txt' \
        'explorations/compile-ladder/climb-batch-*/gate/summary.txt' | grep -m1 'summary.txt$'
}

last_landed_checker_count () {
    git -C "$FORTRESS_HOME" log --diff-filter=A --name-only --pretty=format: -- \
        'explorations/compile-ladder/gate-baseline/checker-count.txt' \
        'explorations/compile-ladder/climb-batch-*/gate/checker-count.txt' | grep -m1 'checker-count.txt$'
}

last_landed_distance () {
    git -C "$FORTRESS_HOME" log --diff-filter=A --name-only --pretty=format: -- \
        'explorations/compile-ladder/gate-baseline/distance.txt' \
        'explorations/compile-ladder/climb-batch-*/gate/distance.txt' | grep -m1 'distance.txt$'
}

checker_compare () {              # checker_compare <last-landed-table> <this-table> [declared-totals] [declared-crash]; exit 1 if red; the total is never red
    local was now wasc nowc bad=0 decl="${3:-none}"
    was=$(awk -F'\t' '$1 == "#total" { print $2 }' "$1")
    now=$(awk -F'\t' '$1 == "#total" { print $2 }' "$2")
    wasc=$(awk -F'\t' '$1 == "#crash" { print $2 }' "$1")
    nowc=$(awk -F'\t' '$1 == "#crash" { print $2 }' "$2")
    [ -n "$now" ] || { echo "NO TOTAL   the table has no #total row" ; return 1 ; }
    if [ "$now" -gt "$was" ] ; then echo "COUNT UP   $was -> $now, declared $decl"
    elif [ "$now" -lt "$was" ] ; then echo "COUNT DOWN   $was -> $now, declared $decl"
    else echo "COUNT SAME   $now, declared $decl" ; fi
    if [ "$nowc" != "$wasc" ] ; then
        if [ -n "${4:-}" ] && [ "$nowc" = "$4" ] ; then echo "CRASH DECLARED   $wasc -> $nowc"
        else echo "CRASH CHANGED   $wasc -> $nowc" ; bad=1 ; fi
    fi
    case "$(awk -F'\t' '$1 == "#shadow" { print $2 }' "$2")" in
      STALE*) echo "SHADOW STALE   the instrumented StaticChecker copy no longer matches the tracked one" ; bad=1 ;;
    esac
    diff "$1" "$2" | sed 's/^/    /'
    [ "$bad" = 0 ]
}
