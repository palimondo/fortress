#!/usr/bin/env python3
"""What Claude Code puts back of a project's skills after a compaction, and what a new load brings.

    skills-put-back.py TRANSCRIPT.jsonl [SINCE]        SINCE as 2026-12-14, the default is the start

For each compaction in the transcript, a line for each skill of the project that the app put back (the
attachment `invoked_skills`): the commit whose SKILL.md it is, whether it is whole, the version that was
last loaded, and the newest commit on any branch. Then a line for each load with the Skill tool: `note`, if the
app sent only the note that the skill was loaded already, or `text`, with its version. The versions come
from git, so a text that was loaded before its commit is shown as `no commit`. What the app did in
December 2026: explorations/coordinator/process-engineering/skill-reload-2026-12-31/REPORT.md.
"""
import json, re, subprocess, sys
from datetime import datetime


def git(*a):
    return subprocess.run(['git', *a], capture_output=True, text=True).stdout


ROOT = git('rev-parse', '--show-toplevel').strip()
known = {}


def versions(name):
    """Each committed text of the skill without its header: time, commit, text; oldest first."""
    if name not in known:
        path = '%s/.claude/skills/%s/SKILL.md' % (ROOT, name)
        known[name] = sorted(
            (int(t), h[:10], re.sub(r'\A---\n.*?\n---\n', '', git('show', '%s:./.claude/skills/%s/SKILL.md' % (h, name)), flags=re.S).strip())
            for h, t in (l.split() for l in git('log', '--all', '--format=%H %ct', '--', path).splitlines()))
    return known[name]


def which(name, text, at):
    text = re.sub(r'\ABase directory for this skill: [^\n]*\n', '', text).strip()
    same = [v for v in versions(name) if v[2] == text]
    if same:
        return ([v for v in same if v[0] <= at] or same)[-1][1], 'whole'
    part = [v for v in versions(name) if v[2][:15000] == text[:15000]]
    return (part[-1][1], 'CUT') if part and 'truncated for compaction' in text[-400:] else ('no commit', '')


def main(path, since=''):
    last, seen = {}, set()
    for line in open(path, errors='replace'):
        if not re.search('Base directory for this skill|invoked_skills|compact_boundary|was loaded earlier', line):
            continue
        r = json.loads(line)
        ts = r.get('timestamp') or ''
        if ts < since or r.get('uuid') in seen:
            continue
        seen.add(r.get('uuid'))
        if r.get('subtype') == 'compact_boundary':
            print(ts[:16], 'compaction', r.get('version') or '')
            continue
        at = datetime.fromisoformat(ts.replace('Z', '+00:00')).timestamp()
        a = r.get('attachment') or {}
        if a.get('type') == 'invoked_skills':
            for s in a.get('skills', []):
                if versions(s['name']):
                    newest = [v[1] for v in versions(s['name']) if v[0] <= at][-1:]
                    print(ts[:16], '  put back %-14s' % s['name'], *which(s['name'], s['content'], at),
                          '| last loaded', last.get(s['name'], '-'), '| newest', *newest)
            continue
        c = (r.get('message') or {}).get('content')
        for b in [{'text': c}] if isinstance(c, str) else c or []:
            text = b.get('text') or ''
            m = re.match(r'(Skill /|Base directory for this skill: \S*/skills/)([\w-]+)', text)
            if not m or not versions(m[2]):
                continue
            if m[1] == 'Skill /':
                print(ts[:16], '  load     %-14s' % m[2], 'note')
            else:
                last[m[2]] = which(m[2], text, at)[0]
                print(ts[:16], '  load     %-14s' % m[2], 'text', last[m[2]])


if __name__ == '__main__':
    main(*sys.argv[1:]) if len(sys.argv) > 1 else print(__doc__)
