#!/bin/bash
# Tests cut_check.py and words_check.py as hooks, on the live talk of this machine and with a made-up "claude" that answers at once, so it
# costs nothing. One line for each case; exit 1 if one fails.
here=$(cd "$(dirname "$0")" && pwd); dir=$(mktemp -d); trap 'rm -rf "$dir"' EXIT; bad=0
unset FORTRESS_HEADLESS CLAUDE_PID; export CUT_CHECK=$dir/out PATH=$dir:$PATH ANSWER=$dir/answer
printf '#!/bin/bash\ncat > "%s/asked"\njq -Rs "{result: ., total_cost_usd: 0.1}" "%s/answer"\n' "$dir" "$dir" > "$dir/claude"; chmod +x "$dir/claude"
s=${SESSION:-$(basename "$(ls -S ~/.claude/projects/-home-user-fortress/*.jsonl | head -1)" .jsonl)}
ok() { [[ $2 == "$3" ]] && echo "ok    $1" || { echo "FAIL  $1: '$2', not '$3'"; bad=1; }; }
cut() { jq -nc --arg s "$s" --argjson m "$2" '{session_id: $s} + $m' | "$here/cut_check.py" "$1" 2> "$dir/err"; rc=$?; }

echo '[{"id":"0-0","who":"coordinator","words":"w","lost":"A made-up thing.","kind":"promise","sure":3}]' > "$ANSWER"
ok "a subagent's compaction starts nothing" "$(cut start '{"hook_event_name":"PreCompact","agent_id":"a"}'; ls "$dir/out" 2>/dev/null | wc -l)" 0
ok "the end of a session that is no /clear starts nothing" "$(cut start '{"hook_event_name":"SessionEnd","reason":"other"}'; ls "$dir/out" 2>/dev/null | wc -l)" 0
cut start '{"hook_event_name":"PreCompact","trigger":"manual"}' > "$dir/said"; ok "a compaction is never held up" "$rc $(wc -c < "$dir/said")$(wc -c < "$dir/err")" "0 00"
ok "a list that isn't ready is named by its place" "$(cut show '{"hook_event_name":"SessionStart"}' | jq -r .hookSpecificOutput.additionalContext | grep -c "within a minute in $dir/out/")" 1
for _ in $(seq 60); do ls "$dir"/out/*.json >/dev/null 2>&1 && break; sleep 1; done
ok "the list comes into the new context" "$(cut show '{"hook_event_name":"SessionStart"}' | jq -r .hookSpecificOutput.additionalContext | grep -c 'A made-up thing')" 1
ok "a subagent doesn't get it" "$(cut show '{"hook_event_name":"SessionStart","agent_id":"a"}' | wc -c)" 0
ok "the reader got the talk, the files and both lists" "$(grep -c -E '^# (The talk|What was written|The held list|The boot note)' "$dir/asked")" 4
echo '[]' > "$ANSWER"; rm -rf "$dir/out"; cut start '{"hook_event_name":"PreCompact"}'; for _ in $(seq 60); do ls "$dir"/out/*.json >/dev/null 2>&1 && break; sleep 1; done
ok "nothing lost, nothing said" "$(cut show '{"hook_event_name":"SessionStart"}' | wc -c)" 0
for i in '' 'no JSON' '{}' '[]'; do for w in start show; do printf '%s' "$i" | "$here/cut_check.py" $w > "$dir/said" 2>&1; ok "$w, input '$i'" "$? $(wc -c < "$dir/said")" "0 0"; done; done

words() { jq -nc --arg s "$s" --arg t "$1" '{session_id: $s, hook_event_name: "Stop", last_assistant_message: $t}' | "$here/words_check.py" "${@:2}" > /dev/null 2> "$dir/err"; echo $?; }
echo '[{"chance":80,"his":"h","text":"t","finding":"f"}]' > "$ANSWER"
ok "a short text is not read" "$(words Done.) $(wc -c < "$dir/err")" "0 0"
for i in '' 'no JSON' '{}'; do printf '%s' "$i" | "$here/words_check.py" > "$dir/said" 2>&1; ok "words, input '$i'" "$? $(wc -c < "$dir/said")" "0 0"; done
exit $bad
