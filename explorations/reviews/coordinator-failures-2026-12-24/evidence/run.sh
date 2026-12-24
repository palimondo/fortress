#!/usr/bin/env bash
# run.sh DIR: writes the coordinating session's conversation since 2026-09-08 into DIR (some 15 seconds once the files are cached, 1 GB read):
# events.jsonl (extract.py), conversation.txt, periods/, periods.tsv, messages.jsonl (render.py). Then: facts.py DIR C0123.
# DIR stays out of the repository: it holds the raw conversation.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd); dir=${1:?DIR}; mkdir -p "$dir"
B=/home/user/fortress-transcripts-blinded/projects/-home-user-fortress; F=fe616d40-a9c6-56d7-9da1-7168a172765d
first=bdff267d-67dc-5bb9-b970-8c3dfaa634b6      # the first container's session, on the branch `transcripts`
[ -s "$dir/$first.jsonl" ] || for p in 000 001; do git -C "$here" show "origin/transcripts:projects/-home-user-fortress/$first.jsonl.parts/$p.jsonl"; done > "$dir/$first.jsonl"
S=("$dir/$first.jsonl" "$B/$F".until-*.jsonl.parts "$HOME/.claude/projects/-home-user-fortress/$F.jsonl")
# the sessions that a /clear or a new container started: each began with a boot
for x in 024a3cb6 d6340245 a9188bda 0271871b a0569475 925d7fbd 0c5c7bff ef29e048 675d9774 be088109 dab27fdc; do S+=("$B/$x"-*.jsonl); done
nice python3 -I "$here/extract.py" "$dir/events.jsonl" "${S[@]}"
nice python3 -I "$here/render.py" "$dir/events.jsonl" "$dir"
