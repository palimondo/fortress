#!/bin/bash
# Rebuild the refreshed sorting map from its inputs: run from the repository root, with a scratch folder.
#   bash explorations/coordinator/sorting-map-2026-12-02/evidence/scripts/run.sh tmp/overnight/04-map-refresh
# Inputs: the map of 2026-11-24 and its twelve claims files; FACTS and the ledger at the base (git show);
# evidence/step1-annotations.txt, step1-kinds.txt, step2-judgements.tsv, step3-defects-on-other-subjects.tsv, step4-parts.tsv.
# Outputs: map.json; the claims files and steps2-3-judgements.md in evidence/; WORK/generated.md, sections 3 to 6
# of MAP.md, which the refresh joined by hand with its other sections.
set -e
WORK=${1:?scratch folder}
S=explorations/coordinator/sorting-map-2026-12-02/evidence/scripts
E=explorations/coordinator/sorting-map-2026-12-02/evidence
mkdir -p "$WORK"
python3 $S/parse_claims.py "$WORK/old-claims.json"
python3 $S/ann.py "$WORK/ann1.json" "$WORK/old-claims.json" $E/step1-kinds.txt $E/step1-annotations.txt
python3 $S/build.py "$WORK" > "$WORK/build.log"
python3 $S/render.py "$WORK"
python3 $S/remains.py "$WORK"
