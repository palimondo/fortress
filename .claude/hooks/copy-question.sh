#!/bin/bash
# Stops the coordinating session once in a turn that reads much, and asks whether a copy of itself can finish
# the work. Run from .claude/settings.json.
#
# The curator, 2026-12-24, 10:40 UTC: "we need to write a hook that stops your second consequent tool call to
# remind you to ask whether this is something that a copy of yourself can finish". Its first form stopped each
# second call, which he found too aggressive (11:48). This form goes by what the turn has read.
#
# It stops a call that reads:
#   - once the results of the turn's earlier calls come to 2K tokens, at 3 characters a token;
#   - or before the Read of one file of 4K tokens or more, also as the turn's first call.
#
# What never counts and is never stopped ("free" below):
#   - the record, whole and at any size. The curator, 12:2x: "Record is essential knowledge. You deprive yourself
#     of the context to make reasonable decisions. That's why reading record is exempted." It is everything under
#     explorations/coordinator/, each .md file under explorations/ (the gap ledger, the reports, the reviews) and
#     the skills, by Read, Grep, Glob or a shell command that names them. A command that names a transcript, a
#     .jsonl file, a log or workbench.py is not one of these;
#   - our own tools under explorations/coordinator/tools/, and the sums of workbench.py;
#   - each call that writes, git add, commit and push, and a long command, since to make it again costs its text;
#   - the tools that the matcher in settings.json does not name, whose work a copy cannot do: the launch of a
#     copy, a skill's loading, a check-in's arming.
# Replayed on 292 turns of 22 to 24 December: 7 stops, 2 of them with 3K tokens or more still to come.
#
# It runs on three events:
#   PreToolUse     asks, by the prompt_id in the hook's input.
#   PostToolBatch  adds the results of a message's calls to the turn's sum. It also ends the message whose call was
#                  stopped. The later calls of that message are stopped with it, so that no commit runs after an
#                  edit that did not. After it every call of the turn passes.
#   SessionStart   after a compaction, a /clear or a new start: the turn that boots is not asked.
#
# A subagent, a copy among them, has an agent_id. A headless session is started from another session's shell, so
# its process has CLAUDECODE in the environment that it started with. Both are left alone.
#
# The state is one line in ~/.claude/copy-question.<session>: the prompt, the stage, the characters read and the
# time. The question lapses after 30 seconds, so that a missed PostToolBatch cannot hold the session.
# Test: test-copy-question.sh, beside this file.

much=6000 big=12000
IFS='|' read -r agent session prompt event free sum offset limit file < <(jq -r '
  def record: test("(^|[\\s\u0027\"=:/])(explorations/(coordinator/|\\S*\\.md\\b)|\\.claude/skills/)")
    and (test("\\.jsonl|\\.log\\b|workbench\\.py|transcripts") | not);
  def free: (.tool_name // "") as $tool | (.tool_input // {}) as $in
    | if $tool | test("^(Write|Edit|NotebookEdit|Artifact)$") then true
      elif $tool == "Bash" then ($in.command // "") | length > 1000 or record
        or test("coordinator/tools/|batch[0-9]+[a-z]?/check\\.sh|workbench\\.py (--at|--sum)|\\bgit (-C \\S+ )?(add|commit|push)\\b|<<-?\\s*[\"\u0027]?\\w")
      else ($in.file_path // $in.path // "") | record end;
  def size: (.tool_response // "") | if type == "string" then length elif type == "array" then map(.text? // "" | length) | add // 0 else tojson | length end;
  [.agent_id // .agent_type, .session_id, .prompt_id, .hook_event_name, (free | tostring),
   ([.tool_calls[]? | select((.tool_name | test("^(Bash|Read|Glob|Grep|WebFetch|WebSearch|Artifact.*)$")) and (free | not)) | size] | add // 0 | tostring),
   (.tool_input.offset // "" | tostring), (.tool_input.limit // "" | tostring),
   (if .tool_name == "Read" and (.tool_input.pages | not) then .tool_input.file_path else "" end)] | map(. // "") | join("|")' 2>/dev/null)
[[ -n $agent || -z $session || -n ${FORTRESS_HEADLESS:-} ]] && exit 0
grep -qz '^CLAUDECODE=' "/proc/${CLAUDE_PID:-none}/environ" 2>/dev/null && exit 0

state=~/.claude/copy-question.$session
exec 9>>"$state" && flock -w 5 9
read -r p stage got at < "$state"
now=$(date +%s)
put() { printf '%s\n' "$1 $2 $3 $now" > "$state"; }
stop() {
  jq -nc --arg t "$1" '{hookSpecificOutput: {hookEventName: "PreToolUse", permissionDecision: "deny", permissionDecisionReason: $t}}'
  exit 0
}
ask() {
  put "$prompt" asking "$got"
  stop "$1 Stopped once, as the curator ordered. Can a copy of yourself finish this? If it can, launch it with the Agent tool, subagent_type \"fork\", and this prompt: \"You are a copy. Finish the ask and inform the main coordinator.\" It has everything that you have in context, so retell nothing. If the work must stay with you, or if this call finishes it, make the same call again: it passes, and you are not asked again in this turn. Reading the record is never stopped. The curator knows of this stop, so your answer needs no word on it."
}

case $event in
  SessionStart) put - boot 0 ;;
  PostToolBatch)
    [[ $p == "$prompt" ]] || exit 0
    case $stage in asking) put "$p" asked 0 ;; reading) put "$p" reading $((got + sum)) ;; esac ;;
  PreToolUse)
    if [[ $p == - ]]; then put "$prompt" boot 0; exit 0; fi
    if [[ $p != "$prompt" ]]; then stage=reading got=0; put "$prompt" reading 0; fi
    if [[ $stage == asking ]]; then ((now - at > 30)) || stop 'Stopped with the call before it in this message.'; fi
    [[ $free == true || $stage != reading ]] && exit 0
    ((got >= much)) && ask "This turn has already read about $((got / 3000))K tokens that are not the record."
    if [[ -f $file && ! $file =~ \.(png|jpe?g|gif|webp|pdf)$ ]]; then
      chars=$(tail -n "+${offset:-1}" -- "$file" | head -n "${limit:-100000}" | head -c 100000 | wc -c)
      ((chars >= big)) && ask "This file is about $((chars / 3000))K tokens, and it is not the record."
    fi ;;
esac
exit 0
