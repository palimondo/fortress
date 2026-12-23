#!/bin/bash
# Run one coder: a headless Sonnet with no tools; the prompt comes from a file and the answer goes to a file.
D=/tmp/claude-0/s/942566632896/scratchpad/spiral-study; n=$1
mkdir -p $D/cwd; cd $D/cwd
FORTRESS_HEADLESS=1 timeout 1500 claude -p --model sonnet --effort high --tools "" --setting-sources "" --strict-mcp-config --session-id $(cat /proc/sys/kernel/random/uuid) --no-session-persistence --system-prompt "You code transcripts carefully by a form. You answer in text only." --output-format json < $D/prompts/$n.txt > $D/out/$n.json 2> $D/out/$n.err
echo "$n exit $? $(date -u +%H:%M:%S)" >> $D/out/log.txt
