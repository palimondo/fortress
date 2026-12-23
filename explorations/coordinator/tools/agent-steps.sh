#!/bin/bash
# agent-steps.sh <label> [id]: what an agent of the newest Workflow run did, from its transcript, for a skeptic or a
# reviewer that checks an order of steps and must not read a transcript whole.
#
#   agent-steps.sh rung:S          each edit, commit, build and test run of the agents with that label, attempts
#                                  included, oldest first: the time (UTC), the last six characters of the call's id,
#                                  the tool, and the start of the command
#   agent-steps.sh rung:S a1b2c3   that one call: its command and its output, at most 80 lines
#
# The run is the one that holds the newest agent with that label, under ~/.claude/projects/*/*/subagents/workflows/.
set -u
L=${1:?usage: agent-steps.sh <label> [id]} ID=${2:-}
A=${AGENT_RUNS:-$HOME/.claude/projects}
M=$(ls -t "$A"/*/*/subagents/workflows/*/agent-*.meta.json 2>/dev/null | xargs -r grep -lE "\"description\":\"$L(:attempt[0-9]+)?\"" | head -1)
[ -n "$M" ] || { echo "no agent with the label $L" >&2 ; exit 1 ; }
for T in $(ls -tr "$(dirname "$M")"/agent-*.meta.json | xargs grep -lE "\"description\":\"$L(:attempt[0-9]+)?\"" | sed 's/[.]meta[.]json$/.jsonl/') ; do
    if [ -z "$ID" ] ; then
        echo "# $T"
        jq -r 'select(.type == "assistant") | .timestamp as $t | .message.content[]? | select(.type == "tool_use")
               | select(.name == "Edit" or .name == "Write" or (.name == "Bash" and (.input.command | test("git (commit|stash|apply)|junit|harness|nohup|wait_for|fortress compile|compileAll|ant "))))
               | [$t[11:19], .id[-6:], .name, ((.input.command // .input.file_path) | gsub("[[:space:]]+"; " ") | .[0:150])] | join("  ")' "$T"
    else
        jq -r --arg id "$ID" 'select(.message.content | type == "array") | .timestamp as $t | .message.content[]
               | select((.type == "tool_use" and (.id | endswith($id))) or (.type == "tool_result" and (.tool_use_id | endswith($id))))
               | $t[11:19] + "  " + (if .type == "tool_use" then (.input.command // .input.file_path // (.input | tostring))
                                     else (.content | if type == "array" then map(.text // "") | join("\n") else . end) end)' "$T" | head -80
    fi
done
