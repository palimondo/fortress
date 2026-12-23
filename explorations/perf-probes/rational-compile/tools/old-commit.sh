#!/bin/bash
# old-commit.sh <commit> <worktree> <scratch> <program.fss> ...: a build of an old commit in a worktree of its own,
# then one compile of each program with the nodes counted ("nodes" of build-shadow.sh).
set -eu
HERE=$(cd "$(dirname "$0")" && pwd) ; C=$1 T=$2 W=$3 ; shift 3 ; K=$(basename "$T")
[ -d "$T" ] || git -C "$HERE" worktree add --detach "$T" "$C" > /dev/null 2>&1
( source "$HERE/setup.sh" "$T" ; unset FORTRESS_LIBRARY ; mkdir -p "$T/tmp" ; export TMPDIR=$T/tmp ; cd "$T" ; one_jvm ant compileAll ) > "$W/$K-build.txt" 2>&1 || { tail -20 "$W/$K-build.txt" ; exit 1 ; }
"$HERE/build-shadow.sh" "$T" "$W/count-$K" nodes
"$HERE/fill-caches.sh" "$T" "$W/pristine/$K" "$W/fill-$K"
"$HERE/count.sh" "$T" "$W/pristine/$K" "$W/count-$K" "$W/counts/$K" "$@"
