#!/usr/bin/env bash
# Print the FACTS.md entries that POSITIONS.md cites, in the order of their numbers: each whole, in the parts of facts-extract.sh, or with --titles only each opening, and with --boot the coordinator's first read at a boot, before POSITIONS.md whole, so that the decisions are read with the claims that they rest on (the coordinator skill, "The boot").
#
#   positions-facts.sh            part 1, with the size of the whole output and the numbers not found
#   positions-facts.sh --part N   part N
#   positions-facts.sh --list     only the cited numbers, one a line
#   positions-facts.sh --titles   only each cited entry's number and bold opening, one a line
#   positions-facts.sh --boot [--part N]
#                                 the boot's read, in two halves: first each entry of FACTS.md that POSITIONS.md cites, whole; then
#                                 every other entry by its bold opening. Each half goes section by section. It comes in parts of at most
#                                 28000 bytes, which the Bash tool shows whole; part 1 (or N) with the number of parts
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
  part=1; [[ "${2:-}" == "--part" ]] && part="${3:?part number}"
  printf '%s\n' "${nums[@]}" | python3 -c '
import re, sys
want = set(sys.stdin.read().split()); part = int(sys.argv[1])
whole, opened = [], []
for line in open("explorations/coordinator/FACTS.md", encoding="utf-8"):
    line = line.rstrip("\n")
    if line.startswith("## "):
        for half in (whole, opened): half.append(line)
        continue
    m = re.match(r"- (F-[0-9]+) (\*\*.+?\*\*)", line)
    if not m: continue
    if m.group(1) in want: whole.append(line)
    else: opened.append("- %s %s" % (m.group(1), m.group(2)))
def half(title, lines):
    # a section without an entry in this half is left out
    kept = [l for i, l in enumerate(lines) if not l.startswith("## ") or (i + 1 < len(lines) and not lines[i + 1].startswith("## "))]
    out = ["", "# " + title]
    for l in kept:
        if l.startswith("## "): out.append("")
        out.append(l)
    return out, sum(not l.startswith("## ") for l in kept)
first, nwhole = half("The facts that the decisions cite, whole", whole)
second, nopened = half("The other facts, by their openings", opened)
out = first + second
parts, cur, size = [], [], 0
for l in out:
    b = len(l.encode()) + 1
    if cur and size + b > 28000: parts.append(cur); cur, size = [], 0
    cur.append(l); size += b
parts.append(cur)
n = len(parts)
if not 1 <= part <= n: sys.exit("no part %d of %d" % (part, n))
print("positions-facts --boot: part %d of %d; %d entries whole (cited by POSITIONS), %d by their opening" % (part, n, nwhole, nopened))
print("\n".join(parts[part-1]))
print("positions-facts --boot: end of part %d of %d%s" % (part, n, "" if part == n else "; run it with --boot --part %d for the next" % (part+1)))
' "$part"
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
