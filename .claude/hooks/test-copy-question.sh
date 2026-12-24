#!/bin/bash
# Tests copy-question.sh on made-up hook inputs, in a home folder of its own. Prints one line for each case and
# exits 1 if one fails.

hook=$(cd "$(dirname "$0")" && pwd)/copy-question.sh
export HOME=$(mktemp -d); mkdir "$HOME/.claude"; trap 'rm -rf "$HOME"' EXIT
unset FORTRESS_HEADLESS CLAUDE_PID
bad=0
# try WANTED(pass|stop) WHAT EVENT PROMPT [more input fields as JSON]
try() {
  jq -nc --arg e "$3" --arg p "$4" --argjson m "${5:-{\}}" '{session_id: "s", hook_event_name: $e, prompt_id: $p} + $m' | "$hook" > "$HOME/said" 2>&1
  case $?:$(jq -r .hookSpecificOutput.permissionDecision "$HOME/said" 2>/dev/null) in 0:) got=pass ;; 0:deny) got=stop ;; *) got=error ;; esac
  [[ $got == "$1" ]] && echo "ok    $2" || { echo "FAIL  $2: $got"; bad=1; }
}
says() { grep -q "$1" "$HOME/said" || { echo "FAIL  it says: $1"; bad=1; }; }
bash() { jq -nc --arg c "$1" '{tool_name: "Bash", tool_input: {command: $c}}'; }
read_() { jq -nc --arg f "$1" --argjson m "${2:-{\}}" '{tool_name: "Read", tool_input: ({file_path: $f} + $m)}'; }
# done_ PROMPT CALL CHARACTERS [CALL CHARACTERS ...]: a message ends, with the results of its calls
done_() {
  local p=$1 all='[]'; shift
  while (($#)); do all=$(jq -c --argjson c "$1" --argjson n "$2" '. + [$c + {tool_response: ("x" * $n)}]' <<<"$all"); shift 2; done
  try pass "  the message ends" PostToolBatch "$p" "$(jq -nc --argjson t "$all" '{tool_calls: $t}')"
}
small=$(bash 'ls /tmp') talk=$(bash 'python3 .claude/skills/coordinator/scripts/workbench.py 2026-12-24T06:43 2026-12-24T09:15')

try pass "a turn's first call" PreToolUse p1 "$small"; done_ p1 "$small" 3000
try pass "the second call, after 1K tokens" PreToolUse p1 "$small"; done_ p1 "$small" 2999
try pass "the third, just under 2K" PreToolUse p1 "$small"; done_ p1 "$small" 1
try stop "the fourth, after 2K" PreToolUse p1 "$talk"
says 'You are a copy. Finish the ask and inform the main coordinator.'; says 'already read about 2K tokens'
try stop "a push in the stopped message" PreToolUse p1 "$(bash 'git push --atomic origin main')"; done_ p1 "$talk" 300
try pass "the call made again" PreToolUse p1 "$talk"; done_ p1 "$talk" 30000
try pass "a later call of the turn" PreToolUse p1 "$small"; done_ p1 "$small" 30000
try pass "the next turn's first call" PreToolUse p2 "$talk"; done_ p2 "$talk" 30000 "$small" 10
try pass "a copy's call" PreToolUse p2 '{"agent_id":"a1","agent_type":"fork"}'
try stop "the next turn's second call, after 10K tokens" PreToolUse p2 "$small"
sed -i -E 's/[0-9]+$/1/' "$HOME/.claude/copy-question.s"
try pass "a call long after the question, with no end of the message seen" PreToolUse p2 "$small"

record=("$(read_ /home/user/fortress/explorations/coordinator/POSITIONS.md)" "$(read_ /home/user/fortress-workbench/explorations/reviews/x.md)"
  "$(read_ /home/user/fortress/.claude/skills/coordinator/SKILL.md)" "$(bash "cd /home/user/fortress && sed -n '1,900p' explorations/fortress-gap-ledger.md")"
  "$(bash "explorations/coordinator/tools/facts-extract.sh 'F-87'")" "$(bash 'git show wip/x:explorations/coordinator/BOOT.md')")
try pass "a turn that reads the record" PreToolUse r1 "${record[0]}"; done_ r1 "${record[0]}" 100000
for c in "${record[@]}"; do try pass "the record again: $(jq -r '.tool_input | .file_path // .command' <<<"$c" | tail -c 50)" PreToolUse r1 "$c"; done_ r1 "$c" 30000; done
try pass "what is not the record, after all this" PreToolUse r1 "$small"; done_ r1 "$small" 6000
try pass "the record, past the 2K" PreToolUse r1 "${record[0]}"
try pass "the spend script, past the 2K" PreToolUse r1 "$(bash 'python3 explorations/coordinator/tools/turn-spend.py --short')"
try pass "a sum of the workbench" PreToolUse r1 "$(bash 'python3 .claude/skills/coordinator/scripts/workbench.py --sum 2026-12-22 --by tool')"
try pass "a commit" PreToolUse r1 "$(bash 'git commit -q -m x -- a.txt')"
try pass "a push" PreToolUse r1 "$(bash 'git push --atomic origin main')"
try pass "a file written from the shell" PreToolUse r1 "$(bash "$(printf "cat > a.txt <<'EOT'\ntext\nEOT")")"
try pass "a file written" PreToolUse r1 '{"tool_name":"Write","tool_input":{"file_path":"/tmp/a","content":"text"}}'
try pass "a long command" PreToolUse r1 "$(bash "echo $(printf 'x%.0s' {1..1100})")"
try stop "a conversation of the workbench, past the 2K" PreToolUse r1 "$talk"

for c in "$(bash 'grep -n x /root/.claude/projects/a.jsonl explorations/coordinator/BOOT.md')" "$(bash 'tail -300 explorations/x/gate.log')" "$(read_ /home/user/fortress/explorations/tools/x.py)"; do
  k=$((k + 1)); try pass "not the record: $(jq -r '.tool_input | .file_path // .command' <<<"$c" | tail -c 50)" PreToolUse "n$k" "$c"; done_ "n$k" "$c" 6000
  try stop "so the next call is stopped" PreToolUse "n$k" "$small"
done

head -c 11999 /dev/zero | tr '\0' x > "$HOME/small.java"; for i in {1..2000}; do echo "line $i"; done > "$HOME/big.java"; cp "$HOME/big.java" "$HOME/big.png"
try pass "a file under 4K as the first call" PreToolUse b1 "$(read_ "$HOME/small.java")"
try stop "a big file as the first call" PreToolUse b2 "$(read_ "$HOME/big.java")"; says 'This file is about 6K tokens'; done_ b2 "$small" 100
try pass "the big file, asked for again" PreToolUse b2 "$(read_ "$HOME/big.java")"
try pass "a part of the big file" PreToolUse b3 "$(read_ "$HOME/big.java" '{"offset": 100, "limit": 200}')"
try pass "an image" PreToolUse b4 "$(read_ "$HOME/big.png")"
try pass "a file that is not there" PreToolUse b5 "$(read_ "$HOME/none")"

try pass "a compaction" SessionStart ""
for i in 1 2 3; do try pass "call $i of the boot's turn" PreToolUse p3 "$talk"; done_ p3 "$talk" 30000; done
try pass "the first call of the turn after the boot" PreToolUse p4 "$small"; done_ p4 "$small" 6000
try stop "the turn after the boot is asked again" PreToolUse p4 "$small"
try pass "a compaction within a turn" SessionStart p4
try pass "the call after it" PreToolUse p4 "$small"
FORTRESS_HEADLESS=1 try pass "a headless session, by its variable" PreToolUse p5 "$(read_ "$HOME/big.java")"
CLAUDECODE=1 sleep 60 & pid=$!; sleep 0.2
export CLAUDE_PID=$pid
try pass "a headless session, by its process" PreToolUse p6 "$(read_ "$HOME/big.java")"
kill $pid
exit $bad
