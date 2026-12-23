#!/bin/bash
# work.sh: the work of a command on a program of four lines, by BASE and by HEAD: the units that it analyses, and the
# files of the caches folder that it reads and writes, by strace (disk-caches-2026-12-22/scripts/tally.py).
. "$(dirname "$0")/lib.sh"
D=$X/w ; rm -rf "$D" ; mkdir -p "$D" ; cd "$D"
printf 'component Step\nexport Executable\nrun(): () = println("one")\nend\n' > Step.fss
t () { local n=$1 s=$2 ; shift 2 ; local tree=$BASE ; [ $s = head ] && tree=$HEAD
  TRACE="strace -f -qq -e trace=openat,creat,unlink,rename -o $X/$n.st" f "$tree" "w-$s" "$@" > "$X/$n.out" 2>&1
  echo "== $s, $n: fortress $* -> exit $?"
  python3 -I "$SCRIPTS/tally.py" "$X/$n.st" "$X/c/w-$s" ; }
for s in base head ; do rm -rf "$X/c/w-$s" ; mkdir -p "$X/c/w-$s"
  t cold $s compile Step.fss ; t warm $s compile Step.fss ; t typecheck $s typecheck Step.fss
  touch Step.fss ; t touched $s compile Step.fss
  t walk-cold $s walk Step.fss ; t walk-warm $s walk Step.fss ; done
