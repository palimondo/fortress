#!/bin/bash
# Tests clone-question.sh on made-up hook inputs, in a home folder of its own. Prints one line for each case and
# exits 1 if one fails.

hook=$(cd "$(dirname "$0")" && pwd)/clone-question.sh
export HOME=$(mktemp -d); mkdir "$HOME/.claude"; trap 'rm -rf "$HOME"' EXIT
unset FORTRESS_HEADLESS CLAUDE_PID
bad=0
# try WANTED(pass|stop) WHAT EVENT PROMPT [more input fields as JSON]
try() {
  jq -nc --arg e "$3" --arg p "$4" --argjson m "${5:-{\}}" '{session_id: "s", hook_event_name: $e, prompt_id: $p} + $m' | "$hook" > "$HOME/said" 2>&1
  case $?:$(jq -r .hookSpecificOutput.permissionDecision "$HOME/said" 2>/dev/null) in 0:) got=pass ;; 0:deny) got=stop ;; *) got=error ;; esac
  [[ $got == "$1" ]] && echo "ok    $2" || { echo "FAIL  $2: $got"; bad=1; }
}

try pass "the first call of a turn" PreToolUse p1
try stop "the second call" PreToolUse p1
grep -q 'You are a clone. Finish the ask and inform the main coordinator.' "$HOME/said" || { echo "FAIL  the question gives the clone's prompt"; bad=1; }
try stop "the third call of the same message" PreToolUse p1
try pass "the message ends" PostToolBatch p1
try pass "the call made again" PreToolUse p1
try pass "the message ends" PostToolBatch p1
try pass "a later call of the turn" PreToolUse p1
try pass "the next turn's first call" PreToolUse p2
try pass "the message ends" PostToolBatch p2
try pass "a clone's call" PreToolUse p2 '{"agent_id":"a1","agent_type":"fork"}'
try stop "the next turn's second call, in a message of its own" PreToolUse p2
sed -i -E 's/[0-9]+$/1/' "$HOME/.claude/clone-question.s"
try pass "a call long after the question, with no end of the message seen" PreToolUse p2
bash() { jq -nc --arg c "$1" '{tool_name: "Bash", tool_input: {command: $c}}'; }
try pass "the first call that counts" PreToolUse f1 "$(bash 'cat a.txt')"
try pass "the spend script" PreToolUse f1 "$(bash 'python3 explorations/coordinator/tools/turn-spend.py | tail -70')"
try pass "an entry of the record" PreToolUse f1 "$(bash "cd /home/user/fortress && explorations/coordinator/tools/facts-extract.sh 'F-87'")"
try pass "a sum of the workbench" PreToolUse f1 "$(bash 'python3 .claude/skills/coordinator/scripts/workbench.py --sum 2026-12-22 --by tool')"
try pass "a file of the record" PreToolUse f1 '{"tool_name":"Read","tool_input":{"file_path":"/home/user/fortress/explorations/coordinator/PLAN.md"}}'
try pass "a report under explorations" PreToolUse f1 '{"tool_name":"Read","tool_input":{"file_path":"/home/user/fortress/explorations/reviews/x.md"}}'
try pass "a skill" PreToolUse f1 '{"tool_name":"Read","tool_input":{"file_path":"/home/user/fortress/.claude/skills/coordinator/SKILL.md"}}'
try pass "the gap ledger, from the shell" PreToolUse f1 "$(bash "cd /home/user/fortress && sed -n '1,900p' explorations/fortress-gap-ledger.md")"
try pass "the record on a branch" PreToolUse f1 "$(bash 'git show wip/x:explorations/coordinator/BOOT.md')"
try pass "a commit" PreToolUse f1 "$(bash 'git commit -q -m x -- a.txt')"
try pass "a push" PreToolUse f1 "$(bash 'git push --atomic origin main')"
try pass "a file written from the shell" PreToolUse f1 "$(bash "$(printf "cat > a.txt <<'EOF'\ntext\nEOF")")"
try pass "a file written" PreToolUse f1 '{"tool_name":"Write","tool_input":{"file_path":"/tmp/a","content":"text"}}'
try pass "a long command" PreToolUse f1 "$(bash "echo $(printf 'x%.0s' {1..1100})")"
try stop "the second call that counts, a conversation of the workbench" PreToolUse f1 "$(bash 'python3 .claude/skills/coordinator/scripts/workbench.py 2026-12-24T06:43 2026-12-24T09:15')"
try stop "a push in the stopped message" PreToolUse f1 "$(bash 'git push --atomic origin main')"
try pass "the message ends" PostToolBatch f1
try pass "the call made again" PreToolUse f1 "$(bash 'python3 .claude/skills/coordinator/scripts/workbench.py 2026-12-24T06:43 2026-12-24T09:15')"
try pass "a turn that opens with a free call" PreToolUse f2 "$(bash 'git push origin main')"
try pass "its first call that counts" PreToolUse f2 '{"tool_name":"Read","tool_input":{"file_path":"/home/user/fortress/README.md"}}'
try stop "its second call that counts" PreToolUse f2 '{"tool_name":"Grep","tool_input":{"path":"/home/user/fortress/Library","pattern":"x"}}'
try pass "the message ends" PostToolBatch f2
for c in 'grep -n x /root/.claude/projects/a.jsonl explorations/coordinator/BOOT.md' 'tail -300 explorations/x/gate.log' 'sed -n 1,99p ProjectFortress/src/A.java'; do
  k=$((k + 1)); try pass "a first call" PreToolUse "n$k" "$(bash 'ls /tmp')"
  try stop "not the record: $c" PreToolUse "n$k" "$(bash "$c")"; try pass "the message ends" PostToolBatch "n$k"
done
try pass "a first call" PreToolUse o1 "$(bash 'ls /tmp')"
try pass "a second call that passes knowingly" PreToolUse o1 "$(bash 'cat a.log  # no-clone: this call finishes it')"
try pass "a third call after it" PreToolUse o1 "$(bash 'cat b.log')"
try pass "the keyword in an echo, as the first call" PreToolUse o2 "$(bash 'echo "no-clone: he wants the text itself"')"
try pass "a read after it" PreToolUse o2 '{"tool_name":"Read","tool_input":{"file_path":"/home/user/fortress/README.md"}}'
try pass "a first call, the turn after" PreToolUse o3 "$(bash 'ls /tmp')"
try stop "the keyword without a reason" PreToolUse o3 "$(bash 'cat a.log  # no-clone')"
try stop "the keyword in the stopped message" PreToolUse o3 "$(bash 'cat b.log  # no-clone: too late')"
try pass "the message ends" PostToolBatch o3
try pass "a compaction" SessionStart ""
for i in 1 2 3; do try pass "call $i of the boot's turn" PreToolUse p3; done
try pass "the first call of the turn after the boot" PreToolUse p4
try stop "the second call of the turn after the boot" PreToolUse p4
try pass "a compaction within a turn" SessionStart p4
try pass "the call after it" PreToolUse p4
FORTRESS_HEADLESS=1 try pass "a headless session, by its variable" PreToolUse p5
FORTRESS_HEADLESS=1 try pass "its second call" PreToolUse p5
CLAUDECODE=1 sleep 60 & pid=$!; sleep 0.2
export CLAUDE_PID=$pid
try pass "a headless session, by its process" PreToolUse p6
try pass "its second call" PreToolUse p6
kill $pid
exit $bad
