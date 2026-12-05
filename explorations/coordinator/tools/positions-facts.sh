#!/usr/bin/env bash
# Print the FACTS.md entries that POSITIONS.md cites, in the order of their numbers: each whole, in the parts of facts-extract.sh, or with --titles only each opening, the coordinator's first read at a boot, before POSITIONS.md whole, so that the decisions are read with the claims that they rest on (the coordinator skill, "The boot").
#
#   positions-facts.sh            part 1, with the size of the whole output and the numbers not found
#   positions-facts.sh --part N   part N
#   positions-facts.sh --list     only the cited numbers, one a line
#   positions-facts.sh --titles   only each cited entry's number and bold opening, one a line
#
# The numbers are every F-<n> that POSITIONS.md holds today, so the set follows the record with no list to keep.
set -euo pipefail
root="$(cd "$(dirname "$0")/../../.." && pwd)"
positions="$root/explorations/coordinator/POSITIONS.md"
mapfile -t nums < <(grep -oE '(^|[^[:alnum:]_])F-[0-9]+' "$positions" | grep -oE 'F-[0-9]+' | sort -u -t- -k2,2n)
if [[ "${1:-}" == "--list" ]]; then
  printf '%s\n' "${nums[@]}"
  exit 0
fi
cd "$root"
if [[ "${1:-}" == "--titles" ]]; then
  printf '%s\n' "${nums[@]}" | python3 -c '
import re, sys
want = set(sys.stdin.read().split())
for line in open("explorations/coordinator/FACTS.md", encoding="utf-8"):
    m = re.match(r"- (F-[0-9]+) \*\*(.+?)\*\*", line)
    if m and m.group(1) in want:
        print(m.group(1), m.group(2)); want.discard(m.group(1))
for n in sorted(want, key=lambda x: int(x[2:])):
    print(n, "(not found)")
'
  exit 0
fi
exec explorations/coordinator/tools/facts-extract.sh "$@" "${nums[@]}"
