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
  text="You are one mind that can split. When all you need from a piece of work is its answer, a clone of you does it: the Agent tool with subagent_type fork, and this prompt: You are a clone. Finish the ask and inform the main coordinator. If several clones run at once, add to each its own question. The clone knows everything you know, does the searching with all its wrong turns, and hands you the answer. Only the answer settles in your context, which stays clear for the highest thinking with the curator, because deep in a full one you follow instructions worse. It also lasts longer before a compaction. So split when the question arrives, not when you notice that you are digging, and without a reminder from the curator. The conversation, the decisions and the record stay with you: read as much of the record as the decision needs. First ask whether the curator asked for anything at all: a usage or context screen is a note, and needs no work."
  if [[ $(jq -r '.source // empty' <<<"$input" 2>/dev/null) != clear ]]; then
    text="If you were launched with a brief, as a headless session (claude -p) is, load the fortress-repo skill again with the Skill tool, go on with your brief from where the summary leaves your work, and skip the rest of this message. This session was just compacted. Before anything else, check the serving model by running explorations/coordinator/tools/model-now.sh, and with the get_session tool and no session_id only if it prints nothing; if it is neither Opus nor Fable, tell the curator first. Then boot: load the fortress-repo skill, then the coordinator skill, with the Skill tool, so that each is its current version and the worker skill's core comes first, and follow the coordinator skill's section The boot, step by step, as the section gives them now, or in the form that the curator names if he names one. Do not boot from a copy of a skill or of a part shown from before the compaction: it can be cut or an older version, so load each skill with the Skill tool and read each part from disk before its work. Only then continue what the summary describes, and say that the boot was done.

$text"
  fi
fi

jq -n --arg t "$text" '{hookSpecificOutput: {hookEventName: "SessionStart", additionalContext: $t}}'
