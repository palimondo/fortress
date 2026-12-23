#!/bin/bash
# stages-fit.sh: do the tools of the gate's two counting stages still fit the tree's sources? In seconds, with no build and
# no run. Run it from the tree's root after an edit of the compiler's Java, before the commit.
#
# The checker count runs an instrumented copy of StaticChecker.java, ../checker-count/shadow-src/, ahead of the build, and
# knows the source that the copy was made from by a checksum, STOCK_SHA in ../checker-count/run.sh. The distance makes its
# copies at each run by text edits that must each match, ../distance/shadow-patch.py and add-patch.py. A source that
# changed under either makes the count red (SHADOW STALE) or leaves the distance without a table. Climb batch 38 paid a
# second repair and a second gate for one such edit.
#
# Prints a line for each stage: FITS, or STALE with what to refresh. The copy gets the source's change with its own marked
# lines (@@PROBE) put back, and the checksum the source's; a distance edit gets the new text of its line. Exit 1 if one is stale.
set -u
HERE=$(cd "$(dirname "$0")" && pwd)
ROOT=${1:-$(cd "$HERE/../../../.." && pwd)}
SRC=ProjectFortress/src/com/sun/fortress
T=$(mktemp -d) ; trap 'rm -rf "$T"' EXIT
bad=0
want=$(sed -n 's/^STOCK_SHA=\([0-9a-f]*\).*/\1/p' "$HERE/../checker-count/run.sh")
if [ "$(sha256sum < "$ROOT/$SRC/compiler/StaticChecker.java" | cut -d' ' -f1)" = "$want" ] ; then echo "checker count: FITS"
else echo "checker count: STALE, $SRC/compiler/StaticChecker.java has changed since the copy: refresh shadow-src/ and STOCK_SHA in tools/checker-count/" ; bad=1 ; fi
if ( cd "$ROOT" && python3 -B "$HERE/../distance/shadow-patch.py" $SRC "$T/s" && python3 -B "$HERE/../distance/add-patch.py" "$T/s" \
     && grep -q 'useCompilerLibraries' $SRC/Shell.java ) > "$T/out" 2>&1 ; then echo "distance: FITS"
else echo "distance: STALE, $(grep AssertionError "$T/out" | tail -1 | cut -c1-300): refresh that edit in tools/distance/" ; bad=1 ; fi
exit $bad
