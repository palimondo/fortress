#!/bin/bash
# libs.sh <tree> <floor> <variant>...: compile the named variants of the one library on one floor's tree
# with run.sh lib, in the order given; the patches and switches of each variant are below.
#   S     the store (perf-probes/unboxed-store/store.patch), W1
#   B1    the store and the leaf's arithmetic in the store's natives, repaired for F1's leaf (arith-f1.patch)
#   ST    S and the product written at RR64 (text-<floor>.patch), compiled by the floor's generator
#   STG   ST compiled with G (unbox[-f0].patch, fortress.probe.unbox.g)
#   STGM  ST compiled with G and M (mutable locals that nothing captures in slots)
#   STGZ  ST compiled with G and Z
#   STGMZ ST compiled with G, M and Z
#   Z     the floor's library compiled with Z alone (FortressLibrary recompiled)
set -u
T=$1 FL=$2; shift 2
ABS=$(cd "$(dirname "$0")" && pwd)
R=$ABS/run.sh; STORE=explorations/perf-probes/unboxed-store/store.patch
UB=$ABS/unbox.patch; [ "$FL" = f0 ] && UB=$ABS/unbox-f0.patch
TEXT=$ABS/text-$FL.patch
P="-Dfortress.probe.unbox.trace=true"
for V in "$@"; do
  echo "$(date -u +%H:%M:%S) lib $V on $FL, load $(cut -d' ' -f1 /proc/loadavg)"
  case $V in
    S)     UBPROPS= $R $T lib S $STORE ;;
    B1)    UBPROPS= $R $T lib B1 $ABS/arith-f1.patch ;;
    ST)    UBPROPS= $R $T lib ST $STORE,$TEXT ;;
    STG)   UBPROPS="$P -Dfortress.probe.unbox.g=true" $R $T lib STG $STORE,$TEXT,$UB ;;
    STGM)  UBPROPS="$P -Dfortress.probe.unbox.g=true -Dfortress.probe.unbox.m=true" $R $T lib STGM $STORE,$TEXT,$UB ;;
    STGZ)  UBPROPS="$P -Dfortress.probe.unbox.g=true -Dfortress.probe.unbox.z=true" $R $T lib STGZ $STORE,$TEXT,$UB ;;
    STGMZ) UBPROPS="$P -Dfortress.probe.unbox.g=true -Dfortress.probe.unbox.m=true -Dfortress.probe.unbox.z=true" $R $T lib STGMZ $STORE,$TEXT,$UB ;;
    Z)     UBPROPS="$P -Dfortress.probe.unbox.z=true" $R $T lib Z $UB Library/FortressLibrary ;;
    *) echo "no variant $V"; exit 2 ;;
  esac
  echo "$(date -u +%H:%M:%S) lib $V rc=$?"
done
