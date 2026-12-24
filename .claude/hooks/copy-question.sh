#!/bin/bash
# Stops the coordinating session's second tool call of a turn once, and asks whether a copy of itself can
# finish the work. Run from .claude/settings.json.
#
# The curator, 2026-12-24, 10:40 UTC: "we need to write a hook that stops your second consequent tool call to
# remind you to ask whether this is something that a copy of yourself can finish".
#
# It runs on three events:
#   PreToolUse     counts the calls of the turn, by the prompt_id in the hook's input. It counts only the tools
#                  that the matcher in settings.json names, those whose work a copy can do. So the launch of a
#                  copy, a skill's loading, a check-in's arming and the like pass and do not count.
#   PostToolBatch  ends the message whose call was stopped. The later calls of that message are stopped with it,
#                  so that no commit runs after an edit that did not. After it every call of the turn passes.
#   SessionStart   after a compaction, a /clear or a new start: the turn that boots is not asked.
#
# A subagent, a copy among them, has an agent_id. A headless session is started from another session's shell, so
# its process has CLAUDECODE in the environment that it started with. Both are left alone.
#
# The state is one line in ~/.claude/copy-question.<session>: the prompt, the stage and the time. The question
# lapses after 30 seconds, so that a missed PostToolBatch cannot hold the session.
# Test: test-copy-question.sh, beside this file.

IFS='|' read -r agent session prompt event < <(jq -r '[.agent_id // .agent_type, .session_id, .prompt_id, .hook_event_name] | map(. // "") | join("|")' 2>/dev/null)
[[ -n $agent || -z $session || -n ${FORTRESS_HEADLESS:-} ]] && exit 0
grep -qz '^CLAUDECODE=' "/proc/${CLAUDE_PID:-none}/environ" 2>/dev/null && exit 0

state=~/.claude/copy-question.$session
exec 9>>"$state" && flock -w 5 9
read -r p stage at < "$state"
now=$(date +%s)
put() { printf '%s\n' "$1 $2 $now" > "$state"; }
stop() {
  jq -nc --arg t "$1" '{hookSpecificOutput: {hookEventName: "PreToolUse", permissionDecision: "deny", permissionDecisionReason: $t}}'
  exit 0
}

case $event in
  SessionStart) put - boot ;;
  PostToolBatch) [[ $stage == asking ]] && put "$p" asked ;;
  PreToolUse)
    if [[ $p == - ]]; then put "$prompt" boot; exit 0; fi
    if [[ $p != "$prompt" ]]; then put "$prompt" looked; exit 0; fi
    case $stage in
      looked) put "$prompt" asking
        stop 'This is your second tool call in this turn, stopped once, as the curator ordered. Can a copy of yourself finish this? If it can, launch it with the Agent tool, subagent_type "fork", and this prompt: "You are a copy. Finish the ask and inform the main coordinator." It has everything that you have in context, so retell nothing. If the work must stay with you, or if this call finishes it, make the same call again: it passes, and you are not asked again in this turn. The curator knows of this stop, so your answer needs no word on it.' ;;
      asking) ((now - at > 30)) || stop 'Stopped with the call before it in this message.' ;;
    esac ;;
esac
exit 0
