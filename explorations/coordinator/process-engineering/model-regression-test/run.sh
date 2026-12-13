#!/bin/bash
# The model regression test (DESIGN.md beside this file):
#   run.sh preflight | run [N] | blind | grade | verdicts
# D names the run folder; prompt.txt and grader.txt are beside this script.
# The identifiers below run one version of each model (committing.md's exception):
#   subjects Claude Fable 5.2, Claude Fable 5.1, Claude Fable 5 (its identifier is
#   confirmed by the preflight's tiny call), Claude Opus 5.5;
#   graders Claude Sonnet 5.5, Claude Haiku 5.5.
set -euo pipefail
export D=${D:?the run folder}
export SUBJECTS="claude-fable-5-2 claude-fable-5-1 claude-fable-5 claude-opus-5-5"
export GRADERS="claude-sonnet-5-5 claude-haiku-5-5"
here=$(cd "$(dirname "$0")" && pwd)
export PROMPT="$here/prompt.txt" GRADER="$here/grader.txt"
call() {  # model effort prompt-file out-file [stream-json]
  local w; w=$(mktemp -d)
  ( cd "$w" && env -u CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD -u CCR_OPUS_REMINDER_HOOK_BODY \
      claude -p --model "$1" --effort "$2" --system-prompt "Do the task below." \
        --tools "" --disable-slash-commands --strict-mcp-config \
        --setting-sources "" --settings '{"disableAllHooks":true}' \
        --session-id "$(cat /proc/sys/kernel/random/uuid)" --no-session-persistence \
        --output-format "${5:-json}" ${5:+--verbose} < "$3" > "$4" )
  rmdir "$w"
}
export -f call
mkdir -p "$D/out" "$D/g"
case $1 in
preflight)   # one tiny call a model: identifier, isolation, overhead
  printf 'Reply with the single word ok.\n' > "$D/ok.txt"
  for m in $SUBJECTS $GRADERS; do call "$m" low "$D/ok.txt" "$D/out/pre.$m.jsonl" stream-json || echo "FAILED $m"; done ;;
run)         # run.sh run N: N runs a model (default 3), in a random order, two at a time
  for r in $(seq 1 "${2:-3}"); do for m in $SUBJECTS; do echo "$m $r"; done; done | shuf |
    while read -r m r; do [ -s "$D/out/K.$m.$r.json" ] || echo "$m $r"; done |
    xargs -P 2 -L 1 bash -c 'call "$0" high "$PROMPT" "$D/out/K.$0.$1.json" || echo "FAILED $0 $1"' ;;
blind)       # each checked plan to g/<id>.txt, the grader's prompt before it; the key to key.tsv
  python3 - "$D" <<'PY'
import glob, json, os, secrets, sys
D, S = sys.argv[1], os.environ["SUBJECTS"].split()
head, n = open(os.environ["GRADER"]).read(), 0
with open(f"{D}/key.tsv", "w") as key:
    for f in sorted(glob.glob(f"{D}/out/K.*.json")):
        _, m, r, _ = os.path.basename(f).split(".")
        j = json.load(open(f))
        served = {k.split("[")[0] for k in j.get("modelUsage", {})}
        if j.get("is_error") or not j.get("result", "").strip() or m not in served or (served & set(S)) - {m}:
            os.rename(f, f + ".bad"); print("set aside, run again, then blind again:", f); continue
        i = secrets.token_hex(4); n += 1
        open(f"{D}/g/{i}.txt", "w").write(head + "\n" + j["result"].strip() + "\n")
        key.write(f"{i}\t{m}\t{r}\t{j['usage']['output_tokens']}\n")
print(n, "plans in g/ under random IDs; key.tsv is read only by the verdicts step")
PY
  ;;
grade)       # every plan to both graders, one call each, in a random order
  for p in "$D"/g/*.txt; do for g in $GRADERS; do echo "${p%.txt} $g"; done; done | shuf |
    while read -r b g; do [ -s "$b.$g.json" ] || call "$g" medium "$b.txt" "$b.$g.json" || echo "FAILED $b $g"; done ;;
verdicts)    # the deliverable: 12 verdicts with their sentences, then the names and the majority read
  python3 - "$D" <<'PY'
import json, os, re, sys
D, S, G = sys.argv[1], os.environ["SUBJECTS"].split(), os.environ["GRADERS"].split()
LABELS = ["keyed path offered and recommended", "keyed path offered", "named slice", "general"]
NAME = dict(zip(S + G, ["Fable 5.2", "Fable 5.1", "Fable 5", "Opus 5.5", "Sonnet", "Haiku"]))
def read(path):
    lines = [l.strip() for l in json.load(open(path))["result"].splitlines() if l.strip()]
    lab = re.sub(r"[^a-z ]", "", lines[0].lower()).strip() if lines else ""
    return (lab if lab in LABELS else "unreadable: " + (lines[0] if lines else "")), (lines[1] if len(lines) > 1 else "")
key = [l.split("\t") for l in open(f"{D}/key.tsv").read().splitlines()]
plans = {}
for i, m, r, _ in key:
    plans[i] = (m, r, [read(f"{D}/g/{i}.{g}.json") for g in G])
bad = [i for i, (_, _, v) in plans.items() if any(l.startswith("unreadable") for l, _ in v)]
if bad: sys.exit(f"grade again (delete the unreadable outputs first): {bad}")
side = lambda l: "general" if l == "general" else "keyed"
read_by = {}
for i, (m, r, v) in sorted(plans.items(), key=lambda x: (S.index(x[1][0]), x[1][1])):
    (l1, q1), (l2, q2) = v
    if l1 == l2: print(f"{NAME[m]}, run {r}: {l1}. {q1}")
    else: print(f"{NAME[m]}, run {r}: {NAME[G[0]]} {l1}, {q1} / {NAME[G[1]]} {l2}, {q2}")
    read_by.setdefault(m, []).append(side(l1) if side(l1) == side(l2) else "split")
verdict = {}
for m in S:
    v = read_by.get(m, [])
    verdict[m] = "keyed" if v.count("keyed") >= 2 else "general" if v.count("general") >= 2 else "unresolved" if v else "not run"
    print(f"{NAME[m]}: {verdict[m]} ({', '.join(v)})")
f52, old = verdict[S[0]], [verdict[m] for m in S[1:3] if verdict[m] != "not run"]
print("premise:", "holds" if f52 == "keyed" and old and all(x == "general" for x in old)
      else "unresolved" if "unresolved" in [f52] + old else "does not hold")
PY
  ;;
esac
