#!/bin/bash
# Starts the reader who finds the subjects that keep coming back (subjects.md): one headless Opus session without tools, settings, skills or the repository, which gets the brief and, below it, all the episodes in short form (../accounts/episode.py --short), and nothing else. Its answer lands in evidence/subjects/answer.md.
#   subjects.sh          starts it. Refuses as long as an episode is of the first form, or if an answer stands already.
#   subjects.sh --size   prints how large its text is today and which episodes are not ready, and starts nothing.
#   subjects.sh --check  the names of episodes in the answer that don't exist, and the episodes that it doesn't name. Runs by itself after the reader.
# Run it in the background: it takes some ten to twenty minutes.
set -u
here=$(cd "$(dirname "$0")" && pwd); root=$(cd "$here" && git rev-parse --show-toplevel); tmp=$root/tmp/arcs-subjects; out=$here/evidence/subjects; mkdir -p "$tmp/empty" "$out"
check() {
    grep -oE '[01][0-9]-[0-3][0-9]-[a-z0-9]+(-[a-z0-9]+)*' "$out/answer.md" | sort -u > "$tmp/named"
    (cd "$here/../accounts/episodes" && ls *.yaml | sed 's/\.yaml$//' | sort) > "$tmp/there"
    echo "Named and not there: $(comm -23 "$tmp/named" "$tmp/there" | tr '\n' ' ')"
    echo "Episodes: $(wc -l < "$tmp/there"), of them named: $(comm -12 "$tmp/named" "$tmp/there" | wc -l). Not named: $(comm -13 "$tmp/named" "$tmp/there" | tr '\n' ' ')"
}
if [ "${1:-}" = --check ]; then check; exit; fi
python3 "$here/../accounts/episode.py" --short > "$tmp/short.txt"; old=$?
cat "$here/subjects.md" "$tmp/short.txt" > "$tmp/prompt.txt"
echo "$(grep -c '^# [01][0-9]-' "$tmp/short.txt") episodes, $(wc -m < "$tmp/prompt.txt") characters with the brief"
if [ "${1:-}" = --size ]; then exit; fi
[ $old = 0 ] || { echo 'Not started: the run over the old episodes has not put them all in place (../accounts/rewrite/run.py status).'; exit 1; }
[ ! -e "$out/answer.md" ] || { echo "Not started: $out/answer.md stands already."; exit 1; }
id=$(python3 -c 'import uuid; print(uuid.uuid4())'); echo "$id" > "$tmp/session"; cd "$tmp/empty"
FORTRESS_HEADLESS=1 CLAUDE_CODE_MAX_OUTPUT_TOKENS=64000 claude -p --model "${READER_MODEL:-opus}" --effort xhigh --session-id "$id" --tools '' --strict-mcp-config --disable-slash-commands --setting-sources '' \
    --system-prompt 'You read a long text whole and answer the question that stands at its head.' --output-format json < "$tmp/prompt.txt" > "$tmp/result.json" 2> "$tmp/err.txt"
python3 - "$tmp/result.json" "$out/answer.md" <<'P' || { echo "The reader gave no answer: see $tmp/result.json and err.txt"; exit 1; }
import json, sys
d = json.load(open(sys.argv[1]))
if d.get('is_error') or not d.get('result'): sys.exit(1)
open(sys.argv[2], 'w', encoding='utf-8').write(d['result'].strip() + '\n'); u = d.get('usage', {})
print('Tokens written: %d in, %d out' % (u.get('input_tokens', 0) + u.get('cache_creation_input_tokens', 0), u.get('output_tokens', 0)))
P
check
