#!/usr/bin/env bash
# Print FACTS.md for a boot of the coordinator, and for a batch's planner, in the two halves between which POSITIONS.md is read whole: first the entries on which a decision rests, whole, so that the decisions are read with their grounds in view; then every other entry by its bold opening (the coordinator skill, "The boot"). Also the cited entries in the order of their numbers, or their numbers or openings alone.
#
#   positions-facts.sh            part 1, with the size of the whole output and the numbers not found
#   positions-facts.sh --part N   part N
#   positions-facts.sh --list     only the cited numbers, one a line
#   positions-facts.sh --titles   only each cited entry's number and bold opening, one a line
#   positions-facts.sh --grounds [--part N]
#                                 the first half: each entry that POSITIONS.md cites, whole, section by section
#   positions-facts.sh --openings [--part N]
#                                 the second half, after POSITIONS.md: every other entry by its bold opening, section by section
#
# Both halves come in parts of at most 28000 bytes, which the Bash tool shows whole; each part says how many there are.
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
if [[ "${1:-}" == "--boot" ]]; then
  echo "positions-facts: a boot reads in three steps: --grounds with all its parts, then POSITIONS.md whole, then --openings with all its parts" >&2
  exit 2
fi
if [[ "${1:-}" == "--grounds" || "${1:-}" == "--openings" ]]; then
  half="$1"; part=1; [[ "${2:-}" == "--part" ]] && part="${3:?part number}"
  printf '%s\n' "${nums[@]}" | python3 -c '
import re, sys
want = set(sys.stdin.read().split()); half, part = sys.argv[1], int(sys.argv[2])
grounds = half == "--grounds"
out, count, head = [], 0, None
for line in open("explorations/coordinator/FACTS.md", encoding="utf-8"):
    line = line.rstrip("\n")
    if line.startswith("## "):
        head = line; continue
    m = re.match(r"- (F-[0-9]+) (\*\*.+?\*\*)", line)
    if not m or (m.group(1) in want) != grounds: continue
    if head:  # a section without an entry in this half is left out
        out += ["", head]; head = None
    out.append(line if grounds else "- %s %s" % (m.group(1), m.group(2))); count += 1
parts, cur, size = [], [], 0
for l in out:
    b = len(l.encode()) + 1
    if cur and size + b > 28000: parts.append(cur); cur, size = [], 0
    cur.append(l); size += b
parts.append(cur)
n = len(parts)
if not 1 <= part <= n: sys.exit("no part %d of %d" % (part, n))
what = "entries whole, those that POSITIONS cites" if grounds else "entries by their opening, those that POSITIONS does not cite"
then = "then read POSITIONS.md whole, then --openings" if grounds else "that is all of FACTS"
print("positions-facts %s: part %d of %d; %d %s" % (half, part, n, count, what))
print("\n".join(parts[part-1]))
print("positions-facts %s: end of part %d of %d; %s" % (half, part, n, then if part == n else "run it with %s --part %d for the next" % (half, part+1)))
' "$half" "$part"
  exit 0
fi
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
