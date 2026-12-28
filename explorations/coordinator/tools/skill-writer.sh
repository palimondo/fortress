#!/usr/bin/env bash
# Starts or resumes the skill writer: a headless Claude session that edits the
# project skills. A headless session writes its prompt cache with the one-hour
# life, where an Agent-tool subagent gets five minutes, so a writer resumed
# within the hour reads its context from the cache.
#
# Usage:
#   skill-writer.sh new <task-file>     a fresh writer: the standing brief
#                                       (../skill-writer-brief.md), then the task
#   skill-writer.sh resume <task-file>  the task, sent to the current writer
#
# The session id and each task's JSON output are kept under the repository's
# tmp/skill-writer/, which is ignored, or under SKILL_WRITER_STATE if it is set:
# the record-landing workflow keeps its writer there, so that its run leaves the
# coordinator's writer session as it was. The script prints the writer's report,
# its session id and the tokens the task wrote to the cache.
set -euo pipefail
. "$(dirname "$0")/tiers.sh"
repo=$(cd "$(dirname "$0")/../../.." && pwd)
state="${SKILL_WRITER_STATE:-$repo/tmp/skill-writer}"
mkdir -p "$state"
mode=${1:?new or resume}
task=$(cd "$(dirname "${2:?task file}")" && pwd)/$(basename "$2")
tools=(Read Edit Write Glob Grep
       "Bash(git add:*)" "Bash(git commit:*)" "Bash(git diff:*)" "Bash(git log:*)"
       "Bash(git status:*)" "Bash(git show:*)" "Bash(git grep:*)" "Bash(wc:*)"
       "Bash(git push -u origin wip/*)" "Bash(git push origin wip/*)"   # main's push is in .claude/settings.json
       "Bash(explorations/coordinator/tools/facts-extract.sh:*)"
       "Bash(python3 explorations/coordinator/tools/skills-lint.py:*)")
out="$state/$(date -u +%Y%m%dT%H%M%SZ)-$mode.json"
cd "$repo"
case $mode in
  new)
    id=$(python3 -c 'import uuid; print(uuid.uuid4())')
    echo "$id" > "$state/session"
    { cat explorations/coordinator/skill-writer-brief.md
      printf '\n# Your first task\n\n'
      cat "$task"; } |
      claude -p --model "$WRITER_MODEL" ${WRITER_EFFORT:+--effort "$WRITER_EFFORT"} --session-id "$id" --permission-mode acceptEdits \
        --allowedTools "${tools[@]}" --output-format json > "$out" ;;
  resume)
    id=$(cat "$state/session")
    claude -p --model "$WRITER_MODEL" ${WRITER_EFFORT:+--effort "$WRITER_EFFORT"} --resume "$id" --permission-mode acceptEdits \
      --allowedTools "${tools[@]}" --output-format json < "$task" > "$out" ;;
  *) echo "usage: $0 new|resume <task-file>" >&2; exit 2 ;;
esac
python3 - "$out" <<'EOF'
import json, sys
d = json.load(open(sys.argv[1]))
u = d.get('usage') or {}
print(d.get('result', ''))
print('---')
print('session', d.get('session_id'), 'turns', d.get('num_turns'),
      'cache writes', u.get('cache_creation_input_tokens', 0) + u.get('input_tokens', 0),
      'reads', u.get('cache_read_input_tokens', 0), 'output', u.get('output_tokens', 0),
      'labels', u.get('cache_creation'))
EOF
