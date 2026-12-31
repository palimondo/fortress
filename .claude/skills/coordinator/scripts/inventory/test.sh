#!/bin/bash
# Tests inventory.py as hooks, on the live talk of this machine and with a made-up "claude" that answers at once, so it costs nothing and
# keeps its lists in a folder of its own. One line for each case; exit 1 if one fails. SESSION names another transcript than the newest.
here=$(cd "$(dirname "$0")" && pwd); dir=$(mktemp -d); trap 'rm -rf "$dir"' EXIT; bad=0
unset FORTRESS_HEADLESS CLAUDE_PID; export INVENTORY=$dir/out PATH=$dir:$PATH
printf '#!/bin/bash\ncat > "%s/asked"\njq -Rs "{result: ., total_cost_usd: 0.1}" "%s/answer"\n' "$dir" "$dir" > "$dir/claude"; chmod +x "$dir/claude"
live=${SESSION:-$(ls -t ~/.claude/projects/-home-user-fortress/*.jsonl | xargs grep -l '"kind":"human"' | head -1)}
ok() { [[ $2 == "$3" ]] && echo "ok    $1" || { echo "FAIL  $1: '$2', not '$3'"; bad=1; }; }
hook() { jq -nc --arg t "$live" --argjson m "$2" '{transcript_path: $t} + $m' | "$here/inventory.py" "$1" 2> "$dir/err"; }
lists() { ls "$dir"/out/*.json 2>/dev/null | wc -l; }
ready() { for _ in $(seq 120); do (( $(lists) >= $1 )) && return; sleep .5; done; }
again() { touch -d '1 hour ago' "$dir/out/last"; }
# his messages in a made-up transcript: hours ago
his() { for h in "$@"; do date -u -d "@$(awk "BEGIN{printf \"%d\", $(date +%s) - $h * 3600}")" +'{"type":"user","origin":{"kind":"human"},"timestamp":"%Y-%m-%dT%H:%M:%S.000Z"}'; done > "$dir/talk"; }
arrive() { jq -nc --arg t "$dir/talk" --arg p "$1" '{transcript_path: $t, hook_event_name: "UserPromptSubmit", prompt: $p}' | "$here/inventory.py" arrival > "$dir/said" 2> "$dir/err"; echo $?; }

echo '[{"id":"0-0","who":"coordinator","words":"w","what":"A made-up promise is open.","kind":"promise","home":"none","search":["zzz","yyy"]},
 {"id":"0-1","who":"worker","words":"w","what":"A made-up fault is open.","kind":"trouble","home":"R-1831","search":[]},
 {"id":"0-2","who":"worker","words":"w","what":"A fault with an invented row.","kind":"trouble","home":"R-99999","search":[]}]' > "$dir/answer"
ok "a subagent's compaction starts nothing" "$(hook start '{"hook_event_name":"PreCompact","agent_id":"a"}'; lists)" 0
ok "the end of a session that is no /clear starts nothing" "$(hook start '{"hook_event_name":"SessionEnd","reason":"other"}'; lists)" 0
hook start '{"hook_event_name":"PreCompact","trigger":"manual"}' > "$dir/said"; ok "a compaction is never held up" "$? $(wc -c < "$dir/said")$(wc -c < "$dir/err")" "0 00"
ok "a list that isn't ready is named by its place" "$(hook show '{"hook_event_name":"SessionStart"}' | jq -r .hookSpecificOutput.additionalContext | grep -c "$dir/out/")" 1
ready 1
said=$(hook show '{"hook_event_name":"SessionStart"}' | jq -r .hookSpecificOutput.additionalContext)
ok "the list comes into the new context" "$(grep -c 'A made-up' <<<"$said")" 2
ok "an invented row is no home" "$(grep -c 'It named R-99999, and that is not there' <<<"$said")" 1
ok "a subagent doesn't get it" "$(hook show '{"hook_event_name":"SessionStart","agent_id":"a"}' | wc -c)" 0
ok "the reader got all its parts" "$(grep -E '^# (Found without a home at|The talk, with|What came into the files|The batch.s log|The held list, whole|The boot note, whole)' "$dir/asked" | sort -u | wc -l)" 6
ok "no place in the reader's text stayed empty" "$(grep -c '^{{' "$dir/asked")" 0

his 0 9; ok "a second start within ten minutes takes none" "$(arrive 'Good morning?') $(lists)" "0 1"
again; his 0 .5 9; ok "no break, no inventory" "$(arrive 'And now?') $(lists)" "0 1"
his 0 9; ok "a report is not his message" "$(arrive '<task-notification>x') $(lists)" "0 1"
sleep 1; ok "his first message after a night wakes the session with the list" "$(arrive 'Good morning?') $(lists) $(grep -c 'A made-up' "$dir/err")" "2 2 2"
ok "what had no home goes to the next reader" "$(sed -n '/^# Found without/,/^# The talk/p' "$dir/asked" | grep -c '^- ')" 2
again; sleep 1; echo '[]' > "$dir/answer"; ok "nothing open, nothing said" "$(arrive 'Good morning?') $(wc -c < "$dir/err")" "0 0"
again; sleep 1; echo 'no list' > "$dir/answer"; ok "a reader that fails is silent" "$(arrive 'Good morning?') $(wc -c < "$dir/err")" "0 0"
for i in '' 'no JSON' '{}' '[]'; do for w in start show arrival; do printf '%s' "$i" | "$here/inventory.py" $w > "$dir/said" 2>&1; ok "$w, input '$i'" "$? $(wc -c < "$dir/said")" "0 0"; done; done
exit $bad
