#!/bin/bash
# mkpatches.sh <tree> <dev>: writes loader-layout.patch and loader-ops.patch beside this file from the probe's
# working copies in <dev> (a folder holding the tree's paths): the hook in InstantiatingClassloader.java and
# RR64Specialiser.java (the layout, L) in the first; RR64Ops.java and the specialiser's calls of it (the
# operations, N) in the second, which applies on top of the first.  <dev>/ops/ holds the specialiser as N
# changes it; <dev>/ProjectFortress/... holds it as L alone has it.  loader-ops-ew.patch, on top of both, adds the
# element-wise operations to RR64Ops (<dev>/ew/ holds that RR64Ops).
T=$1; D=$2; HERE=$(cd "$(dirname "$0")" && pwd); RS=ProjectFortress/src/com/sun/fortress/runtimeSystem
{ diff -u --label "a/$RS/InstantiatingClassloader.java" --label "b/$RS/InstantiatingClassloader.java" \
      "$T/$RS/InstantiatingClassloader.java" "$D/$RS/InstantiatingClassloader.java"
  diff -u --label /dev/null --label "b/$RS/RR64Specialiser.java" /dev/null "$D/$RS/RR64Specialiser.java"
} > "$HERE/loader-layout.patch"
if [ -e "$D/ops/$RS/RR64Specialiser.java" ]; then
{ diff -u --label "a/$RS/RR64Specialiser.java" --label "b/$RS/RR64Specialiser.java" \
      "$D/$RS/RR64Specialiser.java" "$D/ops/$RS/RR64Specialiser.java"
  diff -u --label /dev/null --label "b/$RS/RR64Ops.java" /dev/null "$D/ops/$RS/RR64Ops.java"
} > "$HERE/loader-ops.patch"
fi
wc -l "$HERE"/loader-*.patch
if [ -e "$D/ew/$RS/RR64Ops.java" ]; then
  diff -u --label "a/$RS/RR64Ops.java" --label "b/$RS/RR64Ops.java" "$D/ops/$RS/RR64Ops.java" "$D/ew/$RS/RR64Ops.java" > "$HERE/loader-ops-ew.patch"
  wc -l "$HERE/loader-ops-ew.patch"
fi
