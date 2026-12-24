#!/bin/bash
# Snapshot session transcripts into this worktree's orphan branch and push.
# Runs unattended from a Claude Code Stop hook, so it must never hold up or
# fail the session:
#
#   backup.sh        (the hook) records a request and starts a runner in the
#                    background, which waits for one at work; returns at once,
#                    always with status 0.
#   backup.sh --run  (the runner) makes one pass per request until none is
#                    left: backup_transcripts.py, commit, push, gc, then the
#                    workbench's step, then the look at new talk (below).
#                    Silent; one line per pass in .backup.log. Run by hand, it
#                    waits for any runner at work, then makes a pass.
#
# Layout assumption: this script lives in <worktree>/scripts/ where
# <worktree> is a git worktree checked out to the orphan branch
# `transcripts`. Re-arm in a fresh container with:
#   git -C <repo> worktree add /home/user/fortress-transcripts transcripts
#   (then wire this script into a Stop hook or run it manually)
#
# Local files in <worktree>, never committed (the branch's .gitignore):
#   .backup.lock     flock(1) lock, held by the runner for as long as it runs
#   .backup.pending  a request that no pass has taken up yet
#   .backup.state    backup_transcripts.py's record of what it last read/wrote
#   .backup.workbench      workbench.py's mark of its last run
#   .backup.workbench.log  one line per step of the workbench
#   .backup.new-talk/      the working files of new_talk.py
#   .backup.log      one line per pass, after one for each old snapshot that
#                    the pass kept beside the new one; the last 200 are kept
#
# No request is lost: the hook creates .backup.pending before it tries the
# lock; a pass removes it before it starts; and a runner looks for it once
# more after letting the lock go, taking the lock back for it unless a newer
# runner already has. A runner that had to wait and finds no request left has
# nothing to do. Each session has a network proxy of its own on this machine,
# which ends with it, and a runner uses that of the session that started it.
# The runner of a headless session (claude -p) outlives its session: it then
# commits, logs push=left, puts the request back and stops, and the next pass
# of a living session pushes. The runner inherits the lock from the hook that
# starts it (fd 9), so no second runner can start in between. Every command a pass
# runs gets fd 9 closed: until 2026-09-29 the detached `git gc --auto`
# inherited it and held the lock for as long as it ran, and every snapshot
# requested meanwhile was silently skipped.
#
# BACKUP_PROJECTS_DIR, if set, replaces /root/.claude/projects (for tests).

set -u
WT="$(cd "$(dirname "$0")/.." && pwd)" || exit 0
LOCK="$WT/.backup.lock"
PENDING="$WT/.backup.pending"
LOG="$WT/.backup.log"
exec </dev/null >/dev/null 2>&1

# A headless session (claude -p) was started from another session's shell, so its
# process has CLAUDECODE in the environment that it started with.
if [ "${1:-}" != --run ]; then
  if [ -n "${FORTRESS_HEADLESS:-}" ] || grep -qz '^CLAUDECODE=' "/proc/${CLAUDE_PID:-none}/environ"; then
    export BACKUP_HEADLESS=1
  fi
  touch "$PENDING"
  exec 9>>"$LOCK" || exit 0
  flock -n 9            # if one is at work, the new runner waits for it
  setsid nohup "$WT/scripts/backup.sh" --run &
  exit 0
fi

cd "$WT" || exit 0

now_ms() { local t=${EPOCHREALTIME//[!0-9]/}; echo $((t / 1000)); }

log() {
  printf '%s %s\n' "$(date -u +%Y-%m-%dT%H:%M:%SZ)" "$*" >>"$LOG"
  if [ "$(wc -l <"$LOG")" -gt 400 ]; then
    tail -n 200 "$LOG" >"$LOG.tmp" && mv -f "$LOG.tmp" "$LOG"
  fi
}

# A git process killed mid-command (with its container, say) leaves
# index.lock behind, and every later `git add` fails on it. Remove one that
# is at least 10 s old and that no process has open; wait out a younger one,
# since git keeps its lock open only while it writes.
clear_stale_index_lock() {
  local lk f pid mtime age tries=0
  lk=$(git rev-parse --path-format=absolute --git-path index.lock) || return
  while [ -e "$lk" ] && [ "$tries" -lt 3 ]; do
    tries=$((tries + 1))
    for f in /proc/[0-9]*/fd/*; do
      if [ "$f" -ef "$lk" ]; then
        pid=${f#/proc/}
        log "index.lock is open in pid ${pid%%/*}; left in place"
        return
      fi
    done
    mtime=$(stat -c %Y "$lk") || return
    age=$(($(date +%s) - mtime))
    if [ "$age" -ge 10 ]; then
      rm -f "$lk" && log "removed stale index.lock (${age}s old)"
      return
    fi
    sleep $((10 - age))
  done
}

# Is there a proxy that takes no connection any more? Then its session is over.
proxy_gone() {
  local at=${HTTPS_PROXY:-}
  at=${at%/} at=${at##*[/@]}
  [ -n "$at" ] && ! (exec 3<>"/dev/tcp/${at%:*}/${at##*:}")
}

# What follows push= in the log: of a failure, the line of git's message that
# names it, since its last lines are hints or even "Everything up-to-date".
why() {
  case $push in
    left) echo " (the session's proxy is gone)" ;;
    failed) echo " $({ grep -m 1 '^fatal:\|^error:\|^ ! ' || tail -n 1; } <<<"$said" | cut -c1-300)" ;;
  esac
}

pass() {
  local t0 c0 c1 rc kept line commit=none ahead said
  push=none
  t0=$(now_ms)
  clear_stale_index_lock
  c0=$(now_ms)
  kept=$(python3 "$WT/scripts/backup_transcripts.py" --dest "$WT" \
    ${BACKUP_PROJECTS_DIR:+--projects-dir "$BACKUP_PROJECTS_DIR"})
  rc=$?
  c1=$(now_ms)
  # Of the copier's output, only the snapshots it kept (see its docstring).
  kept=$(grep '^kept ' <<<"$kept")
  [ -z "$kept" ] || while IFS= read -r line; do log "$line"; done <<<"$kept"
  git add -A projects/
  if ! git diff --cached --quiet; then
    commit=failed
    git commit -q -m "Transcript snapshot $(date -u +%Y-%m-%dT%H:%M:%SZ)" \
      -m "Automated backup of live session JSONL (redactions per scripts/backup_transcripts.py)." \
      ${kept:+-m "$kept"} \
      && commit=$(git rev-parse --short HEAD)
  fi
  # Push whenever the branch is ahead of its upstream (or has none yet), not
  # only after this pass's own commit: a pass cut off between its commit and
  # its push leaves the push to the next. Retry with 2/4/8/16 s backoff.
  ahead=$(git rev-list --count '@{u}..HEAD') || ahead=no-upstream
  if [ "$ahead" != 0 ]; then
    push=failed
    for delay in 2 4 8 16 0; do
      proxy_gone && { push=left; break; }
      said=$(LC_ALL=C git push -u origin HEAD 2>&1) && { push=ok; break; }
      [ "$delay" = 0 ] && break
      sleep "$delay"
    done
  fi
  # Pack loose objects when enough have piled up. A snapshot rewrites whole
  # JSONL files, and a loose object is stored with no delta against the near-
  # identical blob before it, so this branch grows the object store by tens of
  # megabytes per commit: 21.3 GiB of loose objects by 2026-09-17, which packed
  # down to 609 MB. Git does this by itself at its default gc.auto of 6700, but
  # the container's clone ships gc.auto=0, so -c restores a threshold here
  # rather than in .git/config, which a fresh container would not carry. Under
  # the threshold this costs a directory scan; over it, git detaches and packs
  # only the loose objects -- with fd 9 closed, so the lock is not held by it.
  git -c gc.auto=1000 gc --auto 9>&-
  log "pass pid=$$ t0=$t0 ms=$(($(now_ms) - t0)) copier_ms=$((c1 - c0))" \
    "copier_rc=$rc commit=$commit ahead=$ahead push=$push$(why)"
}

# The step behind the backup: brings workbench/, the base that the studies of
# the conversation read, up to date from the snapshot that was just pushed, and
# pushes it in a commit of its own. It runs as a process of its own, under the
# runner's lock, since two writers at one index block each other. Nothing here
# reads how it ends: it stops after 90 s, and what it did shows in a log of its
# own, .backup.workbench.log, so that the last line of .backup.log stays the
# backup's. Its script is the coordinator skill's, in the main checkout.
WORKBENCH="${WORKBENCH_SCRIPT:-/home/user/fortress/.claude/skills/coordinator/scripts/workbench.py}"
if [ "${1:-}" = --run ] && [ "${2:-}" = --workbench ]; then
  proxy_gone && exit 0
  t0=$(now_ms)
  said=$(nice -n 10 python3 "$WORKBENCH" --write "$WT" 2>&1 | tail -n 1)
  commit=none push=none
  git add -A workbench/ && ! git diff --cached --quiet -- workbench/ && {
    commit=failed
    git commit -q -m "Workbench $(date -u +%Y-%m-%dT%H:%M:%SZ)" -- workbench/ && commit=$(git rev-parse --short HEAD)
    push=failed
    git push origin HEAD && push=ok
  }
  LOG="$WT/.backup.workbench.log"
  log "ms=$(($(now_ms) - t0)) commit=$commit push=$push ${said:0:300}"
  exit 0
fi

# The step behind that one: has the newest talk marked by readers once enough
# of it has gathered (new_talk.py, whose settings hold the switch). It is only
# started here. It runs by itself, for minutes, without the lock, and takes the
# lock for a moment when it stores. Two never run at once: it has a lock of its
# own. The runner of a headless session doesn't start it, and neither does one
# whose session is over, since its readers need the session's proxy.
NEW_TALK="${NEW_TALK_SCRIPT:-/home/user/fortress/.claude/skills/coordinator/scripts/annotate/new_talk.py}"
new_talk() {
  [ -z "${BACKUP_HEADLESS:-}" ] && ! proxy_gone || return
  setsid nohup nice -n 10 python3 "$NEW_TALK" --start 9>&- &
}

# Hold the lock: inherited from the hook that started this runner, or, run
# by hand, taken here once any runner at work has finished.
if ! [ /proc/$$/fd/9 -ef "$LOCK" ]; then
  touch "$PENDING"
  exec 9>>"$LOCK" || exit 0
fi
flock -w 600 9 || exit 0
while :; do
  while [ -e "$PENDING" ]; do
    rm -f "$PENDING"
    pass 9>&-
    [ "$push" != left ] || { touch "$PENDING"; exit 0; }
    [ -e "$PENDING" ] || timeout -k 5 90 "$WT/scripts/backup.sh" --run --workbench 9>&- || :
    [ -e "$PENDING" ] || new_talk
  done
  flock -u 9
  # A hook that found the lock held left its request for this runner.
  [ -e "$PENDING" ] && flock -n 9 || break
done
exit 0
