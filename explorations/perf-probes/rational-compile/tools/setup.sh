# setup.sh, to be sourced: setup.sh <tree>. The settings of a compile against the one library, as step 7's
# driver gives them (explorations/compile-ladder/repair-r1-atomic-static/run-subset.sh): a 2 GB heap, one thread.
TREE=$1
export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 PATH=/usr/lib/jvm/java-25-openjdk-amd64/bin:$PATH
export FORTRESS_HOME=$TREE FORTRESS_THREADS=1 FORTRESS_LIBRARY=one
unset JAVA_TOOL_OPTIONS _JAVA_OPTIONS || true
# At most RATIO_SLOTS JVMs of this folder's scripts at a time, 2 by default, on a machine that others use:
# one_jvm runs its command once a slot is free.
one_jvm () {
    local d=${RATIO_LOCKS:-$HERE/../../../../tmp} s fd r
    while : ; do
        for s in $(seq "${RATIO_SLOTS:-2}") ; do
            exec {fd}> "$d/jvm-slot-$s"
            if flock -n "$fd" ; then "$@" ; r=$? ; exec {fd}>&- ; return $r ; fi
            exec {fd}>&-
        done
        sleep 1
    done
}
