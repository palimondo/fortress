#!/bin/bash
# run-distance.sh <tree> <shadow-classes-dir or -> <out-file> <scratch>
# The distance stage (explorations/coordinator/tools/distance/run.sh) of <tree>, its checker over the
# fourteen library components, with <shadow-classes-dir> ahead of the build on the class path.
set -u
export FORTRESS_HOME=$1 FORTRESS_THREADS=1 JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 PATH=/usr/lib/jvm/java-25-openjdk-amd64/bin:$PATH
unset JAVA_TOOL_OPTIONS
mkdir -p "$4"
if [ "$2" = - ] ; then cp "$1/explorations/coordinator/tools/distance/run.sh" "$4/run-distance-copy.sh"
else sed "s#-cp \"\$SCRATCH/shadow-classes:#-cp \"\$SCRATCH/shadow-classes:$2:#" "$1/explorations/coordinator/tools/distance/run.sh" > "$4/run-distance-copy.sh"
     grep -q "shadow-classes:$2:" "$4/run-distance-copy.sh" || { echo "run-distance: the stage's class path moved" >&2 ; exit 1 ; } ; fi
cd "$1" && bash "$4/run-distance-copy.sh" "$3" "$4" compile
