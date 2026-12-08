#!/bin/bash
# check.sh <tree> <form folder> [<name>]: the compiled checker over one form against the one library, by F-58's
# count command (explorations/compile-ladder/plan-31/probes/model-closure/run.sh check), as C5's check.sh runs it:
# the library first, then the library candidate (lib/), the form's data and its model, each with its component
# only; then the distinct error sites, one per file, line and column (plan-39's sites.py).
# Run after the fortress-repo skill's setup lines, in a seeded worktree <tree>. Scratch and output go to
# <tree>/tmp/c5fcheck/<name>: run.txt (the driver's output) and sites.txt.
# The count reads a component that a field without a type stops as clean (ledger R-837): check such a form
# with `FORTRESS_LIBRARY=one bin/fortress typecheck` too, and plant an error to see that a body is read.
T=$(cd "$1" && pwd) || exit 2; HERE=$(cd "$(dirname "$0")" && pwd); F=$(cd "$2" && pwd) || exit 2; N=${3:-$(basename "$F")}
D=$T/tmp/c5fcheck/$N; rm -rf "$D"; mkdir -p "$D/w/src"; cp "$HERE"/lib/*.fs[si] "$F"/*.fs[si] "$D/w/src/"
export FORTRESS_HOME=$T; unset FORTRESS_LIBRARY
"$T/explorations/compile-ladder/plan-31/probes/model-closure/run.sh" check "$D/out" "$D/w/src" "$T/Library/FortressLibrary.fss" \
    "$D/w/src/ArrayAlgebra.fss" "$D/w/src/MicroGptData.fss" "$D/w/src/MicroGpt.fss"
python3 "$T/explorations/compile-ladder/plan-39/probes/static-hyperparameters/sites.py" "$D/out/run.txt" > "$D/sites.txt"
cat "$D/sites.txt"
