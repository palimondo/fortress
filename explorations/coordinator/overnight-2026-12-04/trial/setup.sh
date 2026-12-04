#!/usr/bin/env bash
# setup.sh KIND WT BRANCH COMMIT N [FROM BASE]: one stage's worktree for the trial of the landing workflow's
# corrections (trial.js beside this script, its README in the header there), on the local branch
# workflow-corrections-draft. KIND is sort, admission or fixes; WT the worktree to make, on the new local branch
# BRANCH, at COMMIT, the record and the skill as the replayed landing found them; N the climb batch.
#
# Every kind: the worktree, made from the branch's repository unless it exists on BRANCH; then the branch's text of
# each brief under tools/record-landing/ and tools/orientation/ that the branch changed (since its merge base with
# main), so that a brief that cites another by a relative path reads the branch's, and no other file of a later
# tree, such as the regression quiz's key, reaches the worktree; and the curator's words that the branch's admission.md cites
# (postmortem-2026-11-24-record-regrowth/HIS-WORDS.md), where COMMIT is older than that file.
#   sort       removes climb-batch-N/record-landing/ when COMMIT holds it (a landed run's folder): prepare.sh keeps
#              a run.env that it finds, and would hand the sorter that run's evidence.
#   admission  makes the orientation update's folder, climb-batch-N/orientation/.
#   fixes      FROM, the commit that holds climb-batch-N/skills/ and orientation/ as the landing's first skill round
#              left them, and BASE, that round's base.txt: copies them in (not task-2.md or writer-2.md, the round
#              that the trial replays), with /home/user/fortress/ read as WT/; writes base.txt, the skill writer's
#              standing brief with its repository named WT (tmp/trial/skill-writer-brief.md), and task-2.md as
#              ../../tools/record-landing/skills.sh writes it, from the branch's skill-fixes.md, with HEAD where
#              skills.sh names main, since main is not this worktree's branch.
# It writes nothing outside WT but the worktree's entry in the repository, and refuses a WT inside the main tree or
# the branch's worktree. A marker under WT/tmp/trial/ (ignored) makes a second run print READY and change nothing.
set -euo pipefail
here=$(cd "$(dirname "$(readlink -f "$0")")" && pwd)
drafts=$(cd "$here/../../../.." && pwd)
KIND=${1:?usage: setup.sh KIND WT BRANCH COMMIT N [FROM BASE]}; WT=${2:?worktree}; BRANCH=${3:?branch}; COMMIT=${4:?commit}; N=${5:?batch}
case "$KIND" in sort|admission|fixes) ;; *) echo "setup.sh: the kind is sort, admission or fixes" >&2; exit 2 ;; esac
case "$WT/" in /home/user/fortress/*|"$drafts"/*) echo "setup.sh: $WT is inside a tree that the trial does not write" >&2; exit 2 ;; esac
if [ -e "$WT" ]; then
  cur=$(git -C "$WT" rev-parse --abbrev-ref HEAD 2>/dev/null || echo none)
  [ "$cur" = "$BRANCH" ] || { echo "setup.sh: $WT exists and is not on $BRANCH (it is on $cur)" >&2; exit 1; }
  echo "worktree $WT on $BRANCH: kept"
else
  git -C "$drafts" rev-parse --verify --quiet "refs/heads/$BRANCH" >/dev/null &&
    { echo "setup.sh: the branch $BRANCH exists without its worktree $WT; remove it or name another" >&2; exit 1; }
  mkdir -p "$(dirname "$WT")"
  git -C "$drafts" worktree add -q -b "$BRANCH" "$WT" "$COMMIT"
  echo "worktree $WT on $BRANCH at $(git -C "$WT" rev-parse --short=9 HEAD): made"
fi
mark="$WT/tmp/trial/setup-$KIND.done"
if [ -f "$mark" ]; then echo "setup of $KIND: done before"; echo "READY $WT"; exit 0; fi
mkdir -p "$WT/tmp/trial"
git -C "$drafts" diff --name-only "$(git -C "$drafts" merge-base main HEAD)" HEAD -- 'explorations/coordinator/tools/record-landing/*.md' 'explorations/coordinator/tools/orientation/*.md' |
  while read -r f; do
    [ -f "$drafts/$f" ] || continue
    mkdir -p "$(dirname "$WT/$f")"; cp "$drafts/$f" "$WT/$f"; echo "the branch's $f"
  done
hw=explorations/coordinator/postmortem-2026-11-24-record-regrowth/HIS-WORDS.md
if [ ! -f "$WT/$hw" ]; then mkdir -p "$(dirname "$WT/$hw")"; cp "$drafts/$hw" "$WT/$hw"; echo "copied $hw, which the branch's admission.md cites"; fi
CB="$WT/explorations/compile-ladder/climb-batch-$N"
case "$KIND" in
  sort)
    if [ -d "$CB/record-landing" ]; then rm -rf "$CB/record-landing"; echo "removed climb-batch-$N/record-landing/, a landed run's folder at $COMMIT, so that prepare.sh writes this range's evidence"; fi ;;
  admission)
    mkdir -p "$CB/orientation"; echo "the admission's folder: $CB/orientation/" ;;
  fixes)
    FROM=${6:?the commit that holds the first skill round}; BASE=${7:?the base of the first round}
    for d in skills orientation; do
      git -C "$drafts" ls-tree -r --name-only "$FROM" -- "explorations/compile-ladder/climb-batch-$N/$d/" |
        while read -r f; do
          case "$f" in */skills/task-2.md|*/skills/writer-2.md) continue ;; esac
          [ -e "$WT/$f" ] && continue
          mkdir -p "$(dirname "$WT/$f")"
          git -C "$drafts" show "$FROM:$f" | sed "s#/home/user/fortress/#$WT/#g" > "$WT/$f"
          echo "copied $f from $FROM"
        done
    done
    echo "$BASE" > "$CB/skills/base.txt"
    sed "s#\`/home/user/fortress\`#\`$WT\`#g" "$drafts/explorations/coordinator/skill-writer-brief.md" > "$WT/tmp/trial/skill-writer-brief.md"
    { cat "$drafts/explorations/coordinator/tools/record-landing/skill-fixes.md"
      printf '\n## This round'"'"'s data\n\nThe cold read: `%s`. Your first task: `%s`. The commits before the cold read: `git log --format="%%h %%s" %s..HEAD -- .claude/skills/`.\n' \
        "$CB/skills/cold-read.md" "$CB/skills/task-1.md" "$BASE"; } > "$CB/skills/task-2.md"
    echo "wrote skills/base.txt, skills/task-2.md and tmp/trial/skill-writer-brief.md" ;;
esac
touch "$mark"
echo "READY $WT"
