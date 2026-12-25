#!/bin/bash
# seed-worktree.sh <base-worktree> <new-worktree> <branch> [<start-point>]
#
# Makes a worktree that is ready to compile and run Fortress without building anything, by copying the
# build and the caches of a baseline worktree that has been built once.
#
#   <base-worktree>  a clean worktree of this repository at some commit B, on which `ant compileAll` and the
#                    library-order recompile (explorations/repo-internals.md, "Compile order matters") have
#                    run, and nothing since.
#   <new-worktree>   where the new worktree goes; made by `git worktree add`, reused if it already exists.
#   <branch>         the branch it checks out: an existing local branch, else origin's, else a new branch
#                    cut from <start-point>, which defaults to B; `-` makes a detached worktree at
#                    <start-point> instead. Old-against-new runs need no copy of the base: tools/old-fortress.sh
#                    runs the base build itself with a private caches folder.
#
# What it does, in order: adds the worktree; copies ProjectFortress/build, ProjectFortress/.dependencies
# and default_repository/caches from the base, and ProjectFortress/build-one and default_repository/caches-one
# where the base has them, since the implementation's stamp covers build-one, and a build that finds it
# missing rebuilds the Scala and makes every entry of both caches anew (FACTS.md, F-404); and makes the new worktree the base's
# replica in its file dates too. The caches need no change: an entry is named by the content of what it was made
# from, and a tree names a file of its checkout by its place in it (repository/Fingerprint.java,
# nodes_util/Unprinter.java). The copies keep the base's dates (cp -a), every
# tracked file whose content is the base's takes the base file's date, and every tracked file that differs
# from B, committed or not, is stamped later than everything copied. Dates decide two things. Ant regenerates the AST
# nodes, the parsers and Operators.java when an input is newer than the generated file (build.xml:371-384,
# :450-467, :1335-1400); the checkout's own dates make it regenerate them, and javac then recompiles 1,077
# files. And javac recompiles a source newer than its class (build-cache-exploration.md, section 6). So a
# worktree whose ProjectFortress/src
# differs from B is seeded with a warning: the copied build is B's, so the worker runs ant compileAll, which
# recompiles the differing sources, and the library-order recompile, since no entry of another build is used,
# before its first compiled run. The base's own dates must be a build's: a base built in place by
# ant, or seeded by this script.
#
# A worktree that already has ProjectFortress/build is left alone (a relaunch keeps the worker's own build);
# SEED_FORCE=1 replaces its build and caches with the base's.
#
# Prints one line per step with its time, and the seeded worktree's path last. Exits non-zero, having
# removed nothing, if the base is not built or not clean. Never touches the base or the main tree.
# Run it from anywhere; it needs bash, git, python3, realpath and bc.
set -euo pipefail

BASE_ARG=${1:?usage: seed-worktree.sh <base-worktree> <new-worktree> <branch> [<start-point>]}
NEW_ARG=${2:?new worktree path}
BRANCH=${3:?branch}
BASE=$(realpath "$BASE_ARG")
step () { local now; now=$(date +%s.%N); printf '%-34s %5.1f s\n' "$1" "$(echo "$now - $T" | bc)"; T=$now; }
T=$(date +%s.%N); T_START=$T

# The base must be built and clean, or its caches do not describe its commit.
for f in ProjectFortress/build/com/sun/fortress/Shell.class \
         default_repository/caches/bytecode_cache/fortress.CompilerBuiltin.jar \
         default_repository/caches/bytecode_cache/fortress.CompilerLibrary.jar \
         default_repository/caches/bytecode_cache/CompilerSystem.jar ; do
    [ -e "$BASE/$f" ] || { echo "seed-worktree: $BASE is not built: $f is missing" >&2 ; exit 2 ; }
done
# A build empties no cache, so that a jar there can be what the compiler made before the last build (repository/Fingerprint.java).
for j in fortress.CompilerBuiltin fortress.CompilerLibrary CompilerSystem ; do
    f=$(realpath "$BASE/default_repository/caches/bytecode_cache/$j.jar").fingerprint
    [ ! -e "$f" ] || grep -qxF "compiler $(cat "$BASE/ProjectFortress/build/implementation.stamp")" "$f" \
      || { echo "seed-worktree: $BASE is not built: $j.jar is another build's; run library-build.sh there" >&2 ; exit 2 ; }
done
if [ -n "$(git -C "$BASE" status --porcelain -- ProjectFortress Library default_repository)" ]; then
    echo "seed-worktree: $BASE has changes under ProjectFortress, Library or default_repository:" >&2
    git -C "$BASE" status --short -- ProjectFortress Library default_repository | head -5 >&2
    exit 2
fi
B=$(git -C "$BASE" rev-parse HEAD)
START=${4:-$B}

# The worktree: the same command the batch workflow's shared prefix uses, with the base commit as default.
if [ "$BRANCH" = - ]; then
    [ -d "$NEW_ARG" ] || git -C "$BASE" worktree add -q --detach "$NEW_ARG" "$START"
else
    git -C "$BASE" fetch -q origin "$BRANCH" 2>/dev/null || true
fi
if [ ! -d "$NEW_ARG" ]; then
    git -C "$BASE" worktree add -q "$NEW_ARG" "$BRANCH" 2>/dev/null \
      || git -C "$BASE" worktree add -q -b "$BRANCH" "$NEW_ARG" "$START"
fi
NEW=$(realpath "$NEW_ARG")
[ "$NEW" != "$BASE" ] || { echo "seed-worktree: the new worktree is the base" >&2 ; exit 2 ; }
if [ -d "$NEW/ProjectFortress/build" ] && [ -z "${SEED_FORCE:-}" ]; then
    echo "seed-worktree: $NEW already has a build; left as it is (SEED_FORCE=1 replaces it)"
    echo "$NEW" ; exit 0
fi
mkdir -p "$NEW/tmp"
step "worktree $(git -C "$NEW" rev-parse --short HEAD)"

# The build: plain copies; nothing in it holds the base's path but scalac-compileAll.args, which
# ant compileAll writes afresh. A symlink would send every cache lookup to the base
# (explorations/coordinator/batched-climb-review.md, finding 2), so copy.
rm -rf "$NEW/ProjectFortress/build" "$NEW/ProjectFortress/build-one" "$NEW/ProjectFortress/.dependencies"
cp -a "$BASE/ProjectFortress/build" "$NEW/ProjectFortress/build"
[ -d "$BASE/ProjectFortress/build-one" ] && cp -a "$BASE/ProjectFortress/build-one" "$NEW/ProjectFortress/build-one"
[ -d "$BASE/ProjectFortress/.dependencies" ] && cp -a "$BASE/ProjectFortress/.dependencies" "$NEW/ProjectFortress/.dependencies"
rm -f "$NEW/ProjectFortress/build/scalac-compileAll.args"
step "copy ProjectFortress/build"

# The caches: everything but logs/, whose subdirectories spell the base's path. global.map, the linker's
# state, comes with them: it is untracked and ignored, and the linker writes an empty one wherever it is
# missing (ProjectFortress/src/com/sun/fortress/linker/RepoState.java:366-385).
C="$NEW/default_repository/caches" C1="$NEW/default_repository/caches-one"
rm -rf "$C" "$C1" ; mkdir -p "$C"
[ -d "$BASE/default_repository/caches-one" ] && mkdir -p "$C1"
for d in "$BASE"/default_repository/caches/* "$BASE"/default_repository/caches-one/* ; do
    [ -e "$d" ] || continue
    [ "$(basename "$d")" = logs ] && continue
    cp -a "$d" "$NEW/default_repository/$(basename "$(dirname "$d")")/"
done
step "copy default_repository/caches"

# Dates: the base's for every tracked file whose content is the base's, as the copies above kept the base's
# for the build, so every date comparison comes out as it does in the base. Every tracked file that differs from B, committed or not, and every file
# the base itself has changed, is stamped two seconds after all of it.
python3 - "$BASE" "$NEW" "$B" <<'PY'
import os, sys, subprocess, time
base, new, b = sys.argv[1], sys.argv[2], sys.argv[3]
def names(cwd, *args):
    out = subprocess.run(['git', '-C', cwd] + list(args), capture_output=True, check=True).stdout
    return [p for p in out.decode('utf-8', 'surrogateescape').split('\0') if p]
later = set(names(new, 'diff', '--name-only', '-z', '--no-renames', b))   # the new worktree against B
later |= set(names(base, 'diff', '--name-only', '-z', '--no-renames', 'HEAD'))   # the base's own changes
stamp = time.time() + 2
same = stamped = 0
for p in names(new, 'ls-files', '-z'):
    np = os.path.join(new, p)
    if not os.path.lexists(np): continue
    bp = os.path.join(base, p)
    if p in later or not os.path.lexists(bp):
        os.utime(np, (stamp, stamp), follow_symlinks=False); stamped += 1
    else:
        st = os.lstat(bp)
        os.utime(np, ns=(st.st_atime_ns, st.st_mtime_ns), follow_symlinks=False); same += 1
print('tracked files: %d dated as the base\'s, %d stamped later' % (same, stamped))
PY
git -C "$NEW" update-index -q --refresh || true     # record the new dates, so the first git status is quick
CHANGED_LIB=$(git -C "$NEW" diff --name-only --diff-filter=d "$B" -- Library ProjectFortress/LibraryBuiltin | grep '\.fs[si]$' || true)
if [ -n "$CHANGED_LIB" ]; then
    echo "library sources that differ from the base's, so the caches hold no code of theirs (compile them, or link your program):"
    echo "$CHANGED_LIB" | sed 's/^/    /'
fi
CHANGED_SRC=$(git -C "$NEW" diff --name-only "$B" -- ProjectFortress/src ProjectFortress/astgen build.xml | sed -n 1,5p)
if [ -n "$CHANGED_SRC" ]; then
    echo "WARNING: the branch changes the compiler's sources since the base; the copied build is the base's."
    echo "         Run ant compileAll (it recompiles the changed sources, stamped newer than the build),"
    echo "         then the library-order recompile before any run:"
    echo "$CHANGED_SRC" | sed 's/^/    /'
fi
step "date tracked files"
[ -z "$(git -C "$NEW" status --porcelain -- default_repository)" ] \
  || { echo "seed-worktree: default_repository differs from the index in $NEW:" ; git -C "$NEW" status --short -- default_repository | head -5 ; }
printf 'seeded from %s (%s) in %.0f s\n%s\n' "$BASE" "$(git -C "$BASE" rev-parse --short HEAD)" \
  "$(echo "$(date +%s.%N) - $T_START" | bc)" "$NEW"
