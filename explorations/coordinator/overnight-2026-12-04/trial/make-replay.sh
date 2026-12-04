#!/usr/bin/env bash
# make-replay.sh: writes replay-landing.js beside this script, the trial's copy of the branch's
# explorations/coordinator/tools/record-landing/record-landing.js for a replay (its README, "Running it": at) with the
# branch's briefs. The copy differs in five lines, checked below: the tools' folders T and RC name the branch's
# worktree, not /home/user/fortress; the worktree and its branch are /home/user/fortress-trial-L02/landing-N-replay on
# trial-L02/landing-N-replay, so that no name of a real landing or replay is taken; meta's name is
# record-landing-trial-replay; and a run without at is refused, so that the copy never reaches the Land stage, which
# works in the main tree. Run it again after the branch's script changes.
set -euo pipefail
here=$(cd "$(dirname "$(readlink -f "$0")")" && pwd)
drafts=$(cd "$here/../../../.." && pwd)
src="$drafts/explorations/coordinator/tools/record-landing/record-landing.js"
out="$here/replay-landing.js"
sed -e "s#^const T = '/home/user/fortress/explorations/#const T = '$drafts/explorations/#" \
    -e "s#^const RC = '/home/user/fortress/explorations/#const RC = '$drafts/explorations/#" \
    -e "s#^const WT = '/home/user/fortress-landing-' + TAG#const WT = '/home/user/fortress-trial-L02/landing-' + TAG#" \
    -e "s#^const BRANCH = 'record/landing-' + TAG#const BRANCH = 'trial-L02/landing-' + TAG#" \
    -e "s#^  name: 'record-landing',#  name: 'record-landing-trial-replay',#" \
    -e "s#^const LATE = args.late === true\$#if (!args.at) throw new Error('the trial copy runs only as a replay: args.at')\\nconst LATE = args.late === true#" \
    "$src" > "$out"
n=$(diff "$src" "$out" | grep -c '^>' || true)
[ "$n" = 6 ] || { echo "make-replay.sh: expected 6 changed lines, found $n; the script's constants moved" >&2; diff "$src" "$out" >&2 || true; exit 1; }
echo "wrote $out:"
diff "$src" "$out" | grep '^>' || true
