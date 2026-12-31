#!/bin/bash
# What a session is told after a compaction or a /clear, run as a SessionStart hook from .claude/settings.json.
#
# A subagent's compaction runs this hook too, and only the hook's input tells it from the main session's: it
# holds the subagent's agent_id (Claude Code's hooks reference, "Common input fields"; seen for a compaction
# on version 2.1.355, 2026-12-22, where the main session's input held none). The subagent is sent back to its
# brief. Until then every compacted worker was told to boot as the coordinating session: climb batch 42d's
# gather did, and wrote about 250K tokens.
#
# A headless session's input holds no agent_id, so the first sentence of the main session's text turns it away.
# After a /clear only the last text is given.

input=$(cat)
agent=$(jq -r '.agent_id // empty' <<<"$input" 2>/dev/null)

if [[ -n $agent ]]; then
  text="Your conversation was just compacted. Go on with your brief from where the summary leaves your work, and do not start it again. First load the fortress-repo skill again with the Skill tool, and read again from disk each of its parts that your next step needs, since a copy from before the compaction can be cut."
  # The brief is what stands in the subagent's own transcript before its first reply. A fork's opens with a reply.
  transcript=$(jq -r '.transcript_path // empty' <<<"$input" 2>/dev/null)
  own=$(find "${transcript%.jsonl}/subagents" -name "agent-$agent.jsonl" 2>/dev/null | head -1)
  brief='if .type == "assistant" then halt elif .type == "user" then (.message.content | if type == "string" then . else map(.text // empty) | join(" ") end) else empty end'
  [[ -n $own && $(jq -r '.agent_type // empty' <<<"$input" 2>/dev/null) != fork ]] &&
    text+=" This prints the whole text of your brief, which can be long, so write it to a file: jq -r '$brief' $own"
else
  # On the branch probe/session only: this container's main session builds probes and does not coordinate.
  text="If you were launched with a brief, as a headless session (claude -p) is, load the fortress-repo skill again with the Skill tool, go on with your brief from where the summary leaves your work, and skip the rest of this message. You are the probe session of the Fortress revival, not its coordinating session. Your context was just compacted or cleared. Load the fortress-repo skill, then the coordinator skill, with the Skill tool, but skip the coordinator's boot. Then read your brief, explorations/coordinator/probes-2026-12-31/README.md, whole (of the older explorations/coordinator/PROBE-SESSION.md, sections 4 and 5 still hold), and explorations/coordinator/PROBE-STATUS.md, look which of your workers still run, and go on from there."
fi

jq -n --arg t "$text" '{hookSpecificOutput: {hookEventName: "SessionStart", additionalContext: $t}}'
