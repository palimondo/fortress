#!/bin/bash
# f58.sh <label> [c4] [apl] [c5]: F-58's command (plan-31/probes/model-closure/run.sh check) over microGPT's three
# programs, as the planner's probe of climb batch 40 ran it (plan-40/probes/recheck/notes.md, section 1), each
# counted by sites.py. Run from the tree's root after the setup lines.
set -u
T=$PWD; L=$1; shift; WHICH="${*:-c4 apl c5}"
O=$T/tmp/rung-model-vocabularies-checker/f58-$L; mkdir -p "$O"
RUN=$T/explorations/compile-ladder/plan-31/probes/model-closure/run.sh
SITES=$T/explorations/compile-ladder/plan-39/probes/static-hyperparameters/sites.py
LIB=$T/Library/FortressLibrary.fss
for w in $WHICH; do
  case $w in
    c4) D=$T/explorations/run-c4/src; TG="FlatArrays.fss FlatData.fss MicroGptFlat.fss MicroGptFlatQuick.fss" ;;
    apl) D=$T/explorations/apl/mg; TG="FlatArrays2.fss FlatData2.fss AplMg.fss AplMgSyntax.fss MicroGptApl.fss MicroGptAplQuick.fss" ;;
    c5) R=$T/tmp/rung-model-vocabularies-checker/c5; D=$R/w/src; rm -rf "$D"; mkdir -p "$D"
        ln -sfn "$T/explorations/apl" "$R/apl"; ln -sfn "$T/explorations/run-c" "$R/run-c"
        cp "$T"/explorations/run-c4/src/{FlatArrays,FlatData,MicroGptFlat}.fs[si] "$T"/explorations/run-c5/src/AdamC4.fs[si] "$D/"
        cp "$T"/explorations/run-c5/fable/lib/*.fs[si] "$T"/explorations/run-c5/fable/src/*.fs[si] "$T"/explorations/run-c5/fable/check/*.fss "$D/"
        TG="ArrayAlgebra.fss MicroGptData.fss MicroGpt.fss MicroGptQuick.fss" ;;
  esac
  rm -rf "$O/$w"; echo "== $w $(date -u +%T)"
  bash "$RUN" check "$O/$w" "$D" "$LIB" $TG
  python3 "$SITES" "$O/$w/run.txt" > "$O/sites-$w.txt"
  grep -c 'DECL-CRASH' "$O/$w/run.txt" | sed 's/^/crashes /'
  sed -n '1,/^$/p' "$O/sites-$w.txt"
done
