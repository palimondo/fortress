#!/usr/bin/env python3
# Which workers gave a report that may stand nowhere but in their last message to the coordinator? For the curator's review point of 2 January 2027
# (PLAN.md, "Review points", 1): does this failure occur, and does the coordinator catch it?
#
#   python3 explorations/coordinator/tools/reports-unsaved.py FROM [TO] [--clones]      times as 2027-01-02T03:10, in UTC; without TO, until now
#
# It reads the last message of each worker of the Agent tool and of each headless session in the main tree that ran in that time (workbench.py has both).
# It prints the workers in two groups, each with its ID and the sentence that put it there:
#   SAYS SO    the message says that a file or a commit could not be written
#   NO PLACE   the message of a worker of the Agent tool names no commit and no file, and is longer than 400 characters
# A hit is a place to look at and no verdict: many workers were only asked a question. To judge one: `workbench.py --brief ID` shows whether a report in a
# file was due, `--report ID` the message, and the messages after it (`workbench.py TIME TIME+1h --calls 'Write,Bash(git commit*)'`) whether the
# coordinator saved it. Clones answer a question by design, and are left out unless --clones is given. The agents of a workflow run hand their result to
# its script and are not read: what they wrote stands on their branches.
# Tried on 8 December 2026, when the Write tool refused workers their reports: it finds the three that said so. It takes some 10 seconds for a day.
import os, re, sys
ROOT = os.path.dirname(os.path.abspath(__file__)) + '/../../..'
sys.path.insert(0, ROOT + '/.claude/skills/coordinator/scripts')
import workbench as W
args = [a for a in sys.argv[1:] if not a.startswith('--')]
if not args: sys.exit('reports-unsaved.py FROM [TO] [--clones]')
FAILED = re.compile(r"[^.\n]*\b(?:(?:file|report|note|page|commit|it|text)\b[^.\n]{0,40}\b(?:is|was|are|were)(?: not|n't) (?:written|saved|committed|pushed|filed)|(?:could not|couldn't|cannot|can't) (?:write|save|commit|push|create)|(?:tool|check|hook)\b[^.\n]{0,20}\b(?:refused|blocked|denied)|whole (?:report|text) (?:is|follows|stands) (?:here|below|in this message))[^.\n]*", re.I)
PLACE = re.compile(r'\b[0-9a-f]{10,40}\b|[\w./-]+/[\w.-]+\.(?:md|yaml|html|py|js|fss|txt|csv|json)\b|\b[A-Z][\w-]+\.md\b')
says, none, read = [], [], 0
for r in W.workers(args[0], args[1] if len(args) > 1 else 'now'):
    name = r.get('agentId') or r.get('sessionId')
    if not name or r.get('runId') or (r.get('agentType') == 'fork' and '--clones' not in sys.argv): continue
    if not r.get('agentId') and r.get('folder') != '-home-user-fortress': continue
    told = list(W.brief_and_report(name))
    if not told: print('no transcript: ' + name); continue
    text = told[-1][2]
    read += 1; row = '%s  %s  %s' % (r['end'][:16], name, r.get('description') or 'headless session')
    if m := FAILED.search(text or ''): says.append((row, ' '.join(m[0].split())[:220]))
    elif r.get('agentId') and len(text or '') > 400 and not PLACE.search(text): none.append((row, ' '.join(text.split())[:120]))
for title, rows in (('SAYS SO', says), ('NO PLACE', none)):
    print('%s: %d' % (title, len(rows)))
    for row, words in rows: print('  %s\n      %s' % (row, words))
print('%d workers read' % read)
