#!/bin/bash
# The one-shot model regression test (DESIGN.md beside this file):
#   run.sh preflight | run [N] | blind
# D names the run folder; the prompt is prompt.txt beside this script.
# The identifiers below run one version of each model (committing.md's exception):
#   Claude Fable 5.2, Claude Fable 5.1, Claude Fable 5 (its identifier is confirmed
#   by the preflight's tiny call), Claude Opus 5.5.
set -euo pipefail
export D=${D:?the run folder}
export SUBJECTS="claude-fable-5-2 claude-fable-5-1 claude-fable-5 claude-opus-5-5"
export PROMPT="$(cd "$(dirname "$0")" && pwd)/prompt.txt"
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
mkdir -p "$D/out"
case $1 in
preflight)   # one tiny call a model: identifier, isolation, overhead
  printf 'Reply with the single word ok.\n' > "$D/ok.txt"
  for m in $SUBJECTS; do call "$m" low "$D/ok.txt" "$D/out/pre.$m.jsonl" stream-json || echo "FAILED $m"; done ;;
run)         # run.sh run N: N runs a model (default 1), in a random order, two at a time
  for r in $(seq 1 "${2:-1}"); do for m in $SUBJECTS; do echo "$m $r"; done; done | shuf |
    while read -r m r; do [ -s "$D/out/K.$m.$r.json" ] || echo "$m $r"; done |
    xargs -P 2 -L 1 bash -c 'call "$0" high "$PROMPT" "$D/out/K.$0.$1.json" || echo "FAILED $0 $1"' ;;
blind)       # each checked answer to blind/<letter>.md; the key to key.txt, kept from the curator
  python3 - "$D" <<'PY'
import glob, json, os, random, string, sys
D, S = sys.argv[1], os.environ["SUBJECTS"].split()
good = []
for f in sorted(glob.glob(f"{D}/out/K.*.json")):
    _, m, r, _ = os.path.basename(f).split(".")
    j = json.load(open(f))
    served = {k.split("[")[0] for k in j.get("modelUsage", {})}
    if j.get("is_error") or not j.get("result", "").strip() or m not in served or (served & set(S)) - {m}:
        os.rename(f, f + ".bad"); print("set aside, run again:", f); continue
    good.append((m, r, j["result"].strip(), j["usage"]["output_tokens"]))
random.SystemRandom().shuffle(good)
os.makedirs(f"{D}/blind", exist_ok=True)
with open(f"{D}/key.txt", "w") as key:
    for letter, (m, r, text, toks) in zip(string.ascii_uppercase, good):
        open(f"{D}/blind/{letter}.md", "w").write(f"# Plan {letter}\n\n{text}\n")
        key.write(f"{letter}\t{m}\t{r}\t{toks}\n")
print(len(good), "answers in blind/; key.txt holds the key: do not show it before the curator has read them")
PY
  ;;
esac
