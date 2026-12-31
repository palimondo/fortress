#!/bin/bash
# Stops the coordinating session's second tool call of a turn once, and asks whether a clone of itself can
# finish the work. Not run since clone-at-arrival.py is on trial in its place (2026-12-25): .claude/settings.json named
# it for SessionStart, PreToolUse and PostToolBatch until then.
#
# The curator, 2026-12-24, 10:40 UTC: "we need to write a hook that stops your second consequent tool call to
# remind you to ask whether this is something that a copy of yourself can finish".
#
# What it is for, in his words of 2026-12-22, 11:34: "all those tool calls, all those rereading of stuff to answer
# that simple question is sitting in the coordinator's context ... Working yourself, doing the work and getting
# you back the answer, just this sedimentation pattern is the benefit". So it asks at the moment when work has
# begun, whatever its size. A form that measured how much a turn had read (897c2c8d15) missed this and is gone.
#
# It runs on three events:
#   PreToolUse     counts the calls of the turn, by the prompt_id in the hook's input. It counts only the tools
#                  that the matcher in settings.json names, those whose work a clone can do. So the launch of a
#                  clone, a skill's loading, a check-in's arming and the like pass and do not count.
#                  Of the named tools, these calls pass and do not count either ("free" below):
#                  - reading the record, at any size: "Record is essential knowledge. You deprive yourself of the
#                    context to make reasonable decisions. That's why reading record is exempted." (the curator,
#                    11:59). It is everything under explorations/coordinator/, each .md file under explorations/
#                    and the skills, by Read, Grep, Glob or a shell command that names them. A command that names a
#                    transcript, a .jsonl file, a log or workbench.py is not one of these;
#                  - our own tools under explorations/coordinator/tools/, and the sums of workbench.py;
#                  - each call that writes, git add, commit and push, and a long command, since to make it again
#                    costs its whole text.
#                  A shell command that holds "no-clone: " and a reason, in a comment or an echo, passes knowingly:
#                  the coordinator has asked itself, and the rest of the turn is not asked ("own" below). The
#                  reason stands in the transcript, where clone-hook-stops.py lists it. The curator, 12:3x: "some kind
#                  of override keyword that you echo or somehow use in a shell script if you want to bypass it
#                  knowingly".
#   PostToolBatch  ends the message whose call was stopped. The later calls of that message are stopped with it,
#                  so that no commit runs after an edit that did not. After it every call of the turn passes.
#   SessionStart   after a compaction, a /clear or a new start: the turn that boots is not asked.
#
# A subagent, a clone among them, has an agent_id. A headless session is started from another session's shell, so
# its process has CLAUDECODE in the environment that it started with. Both are left alone.
#
# The state is one line in ~/.claude/clone-question.<session>: the prompt, the stage and the time. The question
# lapses after 30 seconds, so that a missed PostToolBatch cannot hold the session.
# Test: test-clone-question.sh, beside this file.

IFS='|' read -r agent session prompt event free own < <(jq -r '
  def record: test("(^|[\\s\u0027\"=:/])(explorations/(coordinator/|\\S*\\.md\\b)|\\.claude/skills/)")
    and (test("\\.jsonl|\\.log\\b|workbench\\.py|transcripts") | not);
  def free: (.tool_name // "") as $tool | (.tool_input // {}) as $in
    | if $tool | test("^(Write|Edit|NotebookEdit|Artifact)$") then true
      elif $tool == "Bash" then ($in.command // "") | length > 1000 or record
        or test("coordinator/tools/|batch[0-9]+[a-z]?/check\\.sh|workbench\\.py (--at|--sum)|\\bgit (-C \\S+ )?(add|commit|push)\\b|<<-?\\s*[\"\u0027]?\\w")
      else ($in.file_path // $in.path // "") | record end;
  def own: .tool_name == "Bash" and (.tool_input.command // "" | test("\\bno-clone: *\\w"));
  [.agent_id // .agent_type, .session_id, .prompt_id, .hook_event_name, (free | tostring), (own | tostring)] | map(. // "") | join("|")' 2>/dev/null)
[[ -n $agent || -z $session || -n ${FORTRESS_HEADLESS:-} ]] && exit 0
grep -qz '^CLAUDECODE=' "/proc/${CLAUDE_PID:-none}/environ" 2>/dev/null && exit 0

state=~/.claude/clone-question.$session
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
    [[ $own == true && ! ($p == "$prompt" && $stage == asking) ]] && { put "$prompt" asked; exit 0; }
    [[ $free == true && ! ($p == "$prompt" && $stage == asking) ]] && exit 0
    if [[ $p != "$prompt" ]]; then put "$prompt" looked; exit 0; fi
    case $stage in
      looked) put "$prompt" asking
        stop 'This is your second tool call in this turn, stopped once, as the curator ordered. Is the answer all that you need from this work? Then a clone of yourself can finish it: launch it with the Agent tool, subagent_type "fork", and this prompt: "You are a clone. Finish the ask and inform the main coordinator." It knows everything that you know, so retell nothing, and only its answer settles in your context. If the work must stay with you, or if this call finishes it, make the same call again: it passes, and you are not asked again in this turn. When you know it beforehand, end the first command with a comment, # no-clone: and why; then you are not stopped at all. The curator knows of this stop, so your answer needs no word on it.' ;;
      asking) ((now - at > 30)) || stop 'Stopped with the call before it in this message.' ;;
    esac ;;
esac
exit 0
