#!/bin/bash
# Tests clone-at-arrival.py on made-up messages and transcripts, through the command of .claude/settings.json that runs
# it. Prints one line for each case and exits 1 if one fails. In every case the message must get through: exit code 0,
# and nothing printed but added context.

here=$(cd "$(dirname "$0")" && pwd)
command=$(jq -r '.hooks.UserPromptSubmit[].hooks[].command | select(test("clone-at-arrival"))' "$here/../settings.json")
dir=$(mktemp -d); trap 'rm -rf "$dir"' EXIT
unset FORTRESS_HEADLESS CLAUDE_PID
hook=$here/clone-at-arrival.py; t=$dir/t.jsonl; bad=0

# try WANTED(silent|short|question|count|case) WHAT PROMPT [more input fields as JSON]
try() {
  jq -nc --arg p "$3" --arg t "$t" --argjson m "${4:-{\}}" '{session_id: "s", transcript_path: $t, hook_event_name: "UserPromptSubmit", prompt: $p} + $m' > "$dir/in"
  run "$1" "$2"
}
run() {
  sh -c "${command//\/home\/user\/fortress\/.claude\/hooks\/clone-at-arrival.py/$hook}" < "$dir/in" > "$dir/said" 2> "$dir/err"
  local rc=$? text got
  text=$(jq -r 'if keys == ["hookSpecificOutput"] and (.hookSpecificOutput | keys) == ["additionalContext", "hookEventName"] then .hookSpecificOutput.additionalContext else "BLOCK" end' "$dir/said" 2>/dev/null)
  case $text in 'Something to open or run'*) got=short ;; 'What would you'*) got=question ;; *'The last, for his message of 10:05 UTC, took 2 calls, and 9K'*'What would you'*) got=case ;;
    'Since the boot'*'What would you'*) got=count ;; '') got=silent; [[ -s $dir/said ]] && got=garbage ;; *) got="other: $text" ;; esac
  [[ $rc == 0 && ! -s $dir/err && $got == "$1" ]] && echo "ok    $2" || { echo "FAIL  $2: exit $rc, $got"; bad=1; }
}

# The transcript: at MINUTE; say = a message of his; call ID CONTEXT [tool] [input] = a reply; asked = the hook spoke.
n=0
at() { printf '2026-12-25T10:%02d:00.000Z' "$1"; }
cut() { echo '{"type":"system","subtype":"compact_boundary","timestamp":"2026-12-25T09:00:00.000Z"}' > "$t"; }
say() { echo "{\"type\":\"user\",\"origin\":{\"kind\":\"human\"},\"message\":{\"role\":\"user\",\"content\":[{\"type\":\"text\",\"text\":\"x\"}]},\"timestamp\":\"$(at "$1")\"}" >> "$t"; }
asked() { echo "{\"type\":\"attachment\",\"attachment\":{\"type\":\"hook_additional_context\",\"content\":[\"What would you have to open or run for this message?\"],\"hookEvent\":\"UserPromptSubmit\"},\"timestamp\":\"$(at "$1")\"}" >> "$t"; }
call() {
  n=$((n + 1)); local use='{"type":"text","text":"done"}'
  [[ -n $3 ]] && use="{\"type\":\"tool_use\",\"id\":\"t$n\",\"name\":\"$3\",\"input\":$4}"
  echo "{\"type\":\"assistant\",\"message\":{\"id\":\"m$n\",\"content\":[$use],\"usage\":{\"input_tokens\":$2,\"output_tokens\":0}},\"timestamp\":\"$(at "$1")\"}" >> "$t"
}
look='{"command":"cat a.log"}'; q='Why is this so slow?'
boot() { cut; say 1; call 1 200000 Bash "$look"; call 2 260000; }
own() { say 5; call 6 270000 Bash "$look"; call 7 275000 Read '{"file_path":"/tmp/a"}'; call 8 279000; }

cut; try silent "the first message after a compaction" "$q"
say 1; call 1 200000 Bash "$look"; try silent "a message while the boot runs" "$q"
boot; try question "a question after the boot" "$q"
for m in 'Yes, find the cause.' 'Go for it.' $'> A quotation of yours.\nIs it?' $'Usage\nWeekly limits\n7% used\nWhat is running?'; do try question "work: ${m//$'\n'/ }" "$m"; done
for m in '👍' 'Later.' 'That one is fine as it is.' '💤' $'> Shall I look into it?\nNo, that goes too far.' $'Context\nContext window\n10% used v\n100K of 1M tokens' '' ' '; do try silent "no work: ${m//$'\n'/ }" "$m"; done
for m in '<task-notification>\n<summary>Why?</summary>' '<agent-message from="a1">Why?' 'Another Claude session sent a message: Why?' '<system-reminder>Why?' 'This session is being continued from a previous conversation. Why?' "This session's worker process was restarted. Why?" \
  '/compact why?' 'The built-in GitHub MCP server has been retired. Why?' '[Request interrupted by user] Why?'; do try silent "not his: ${m:0:44}" "$m"; done
try silent "a subagent's or a clone's" "$q" '{"agent_id":"a1","agent_type":"fork"}'
try silent "a wakeup of a loop" "$q" '{"source":"loop_wakeup"}'

own; try case "after a look of its own, 2 calls and 9K" "$q"
asked 9; try silent "a second message before the session has replied" "$q"
call 10 279500; try count "after that look was told" "$q"
say 11; call 12 280000 Bash "$look"; call 13 281000; try count "a short look changes nothing" "$q"
say 14; call 15 282000 Agent '{"subagent_type":"fork","prompt":"p"}'; call 16 284000; try short "after a clone did the looking" "$q"
boot; say 5; call 6 270000 Bash '{"command":"cat explorations/coordinator/PLAN.md"}'; call 7 290000 Read '{"file_path":"/x/.claude/skills/coordinator/SKILL.md"}'; call 8 299000
try question "the record and the skills are its own to read" "$q"
boot; call 5 270000 Bash "$look"; call 6 280000 Bash "$look"; call 7 290000; try question "a look for a worker's report, no message of his" "$q"
boot; own; cut; try silent "a compaction ends the count" "$q"

boot; own; echo '{"type":"assistant","message":{"id"' >> "$t"; try case "a transcript whose last line is cut" "$q"
t=$dir/none; try question "no transcript" "$q"
t=$dir; try question "a folder in the place of the transcript" "$q"
t=$dir/t.jsonl; boot
FORTRESS_HEADLESS=1 try silent "a headless session, by its variable" "$q"
CLAUDECODE=1 sleep 60 & pid=$!; sleep 0.2
CLAUDE_PID=$pid try silent "a headless session, by its process" "$q"; kill $pid
env -u CLAUDECODE sleep 60 & pid=$!; sleep 0.2
CLAUDE_PID=$pid try question "a session whose process began without CLAUDECODE" "$q"; kill $pid
for i in '' 'no JSON' '[]' '{}' '{"prompt":null}' '{"prompt":["Why?"],"transcript_path":7}' "$(head -c 300 /dev/urandom | tr -d '\0')"; do printf '%s' "$i" > "$dir/in"; run silent "input: $(tr -dc '[:print:]' <<<"${i:0:40}")"; done

# The hook broken: the command of settings.json has to let his message pass.
try question "his message, once more" "$q"
hook=$dir/gone.py; run silent "the hook's file is missing"
for body in 'exit 2' 'echo no >&2; exit 2' 'exec sleep 60' 'kill -9 $$'; do
  printf '#!/bin/bash\n%s\n' "$body" > "$dir/broken"; chmod +x "$dir/broken"; hook=$dir/broken; start=$SECONDS; run silent "the hook does: $body"
  ((SECONDS - start < 8)) || { echo "FAIL  it held the message for $((SECONDS - start)) s"; bad=1; }
done
exit $bad
