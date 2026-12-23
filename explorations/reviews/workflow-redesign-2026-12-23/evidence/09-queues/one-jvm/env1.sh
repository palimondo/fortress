# the settings of step 7's one-library lane, with the frozen build in place of the main tree's
Q=/tmp/claude-0/s/942566632896/scratchpad/queues ; J=$Q/onejvm ; R=/home/user/fortress
export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 PATH="/usr/lib/jvm/java-25-openjdk-amd64/bin:$PATH" FORTRESS_HOME=$R FORTRESS_LIBRARY=one FORTRESS_THREADS=1
export FORTRESS_AUTOHOME=$R
unset JAVA_TOOL_OPTIONS
SRC_CP=$(FORTRESS_CACHES=@CACHES@ CLASSPATH= $R/bin/fortress_classpath | sed -e "s|$R/ProjectFortress/build-one|$J/build-one|" -e "s|$R/ProjectFortress/build:|$J/build:|")
JVM_FIXED="$(grep -v '^#' $R/bin/fortress_jvm_flags) -Xmx2g -Xss64m"
# fjava <caches> <tmp> ... : a JVM of bin/fortress on these caches; rjava ...: one of bin/run
fjava () { local c=$1 t=$2 ; shift 2 ; FORTRESS_CACHES=$c java $JVM_FIXED -Dfortress.caches=$c -Djava.io.tmpdir=$t -Dfile.encoding=UTF-8 ${EXTRA:-} -cp "$J/classes:${SRC_CP//@CACHES@/$c}" "$@" ; }
rjava () { local c=$1 t=$2 ; shift 2 ; FORTRESS_CACHES=$c java $JVM_FIXED -Dfortress.caches=$c -Djava.io.tmpdir=$t -Dfile.encoding=UTF-8 -cp "$c/bytecode_cache:$c/bytecode_cache/*:$c/nativewrapper_cache:${SRC_CP//@CACHES@/$c}" com.sun.fortress.runtimeSystem.MainWrapper "$@" ; }
