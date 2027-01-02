#!/usr/bin/env python3
"""Tests reads-back.py on made-up transcripts, run as settings.json would run it: one line for each case, exit code 1 if one fails.
In every case the message must get through: exit code 0, nothing on the error stream, and nothing printed but added context."""
import json, os, subprocess, sys, tempfile
HOOK = os.path.dirname(os.path.abspath(__file__)) + '/reads-back.py'
at = lambda m: '2026-12-23T%02d:%02d:00.000Z' % (4 + m // 60, m % 60)
mine = lambda m, t: dict(type='assistant', timestamp=at(m), message=dict(content=[dict(type='text', text=t)]))
he = lambda m, t: dict(type='user', origin=dict(kind='human'), timestamp=at(m), message=dict(content=t))
waited = lambda m, t: dict(type='attachment', timestamp=at(m), attachment=dict(type='queued_command', origin=dict(kind='human'), prompt=t))
hook = lambda m, t: dict(type='attachment', timestamp=at(m), attachment=dict(type='hook_additional_context', hookEvent='UserPromptSubmit', content=[t]))
bad = 0


def run(rows, prompt, minute, env={}, **more):
    with tempfile.NamedTemporaryFile('w', suffix='.jsonl', delete=False) as f: f.writelines(json.dumps(r, separators=(',', ':'), ensure_ascii=False) + '\n' for r in rows)
    clean = {k: v for k, v in os.environ.items() if k != 'FORTRESS_HEADLESS'}
    p = subprocess.run(['sh', '-c', 'timeout -k 1 5 %s || true' % HOOK], input=json.dumps(dict(transcript_path=f.name, hook_event_name='UserPromptSubmit', prompt=prompt, **more)), capture_output=True, text=True, env=dict(clean, READS_BACK_NOW=at(minute), **env))
    os.unlink(f.name)
    if p.returncode or p.stderr: return 'exit %d %s' % (p.returncode, p.stderr)
    if not p.stdout: return ''
    d = json.loads(p.stdout); assert list(d) == ['hookSpecificOutput'] and sorted(d['hookSpecificOutput']) == ['additionalContext', 'hookEventName']
    return d['hookSpecificOutput']['additionalContext']


def want(what, got, *parts, no=()):
    global bad
    ok = (got == '') if not parts else all(p in got for p in parts) and not any(p in got for p in no)
    bad |= not ok; print('ok   ' if ok else 'FAIL ', what, '' if ok else ': ' + repr(got[:300]))


talk = [mine(0, 'Seven tests are red, and **three of them** were red before.'), he(2, 'Hm.'), mine(3, 'The cache holds [41 files](https://a.b/c) from yesterday.'), he(5, 'Fine.'),
        mine(6, 'Shall I launch batch 43 with three workers?')]
SIGN, FAR = 'Write 🧱📚🌀', 'of his messages back'
want('no quote', run(talk, 'Four, not three.', 7))
want('a quote of the newest text', run(talk, '> launch batch 43 with three workers\n\nNo.', 7))
want('one message back', run(talk, '> The cache holds 41 files\n\nDelete them.', 7))
want('two back: the place, and no sign yet', run(talk, '> three of them were red before\n\nWhich?', 7), 'text of 04:00 UTC, 2 ' + FAR, no=[SIGN])
want('a quote of something else', run(talk, '> a sentence from a page that nobody said here\n\nWhat is that?', 7))
want('two words are no quote', run(talk, '> Seven tests\n\nWhich?', 7))
more = talk + [he(8, '> The cache holds 41 files\n\nDelete them.'), mine(9, 'Deleted.')]
want('two back after another that went back: the sign', run(more, '> Seven tests are red\n\nWhich?', 12), '3 ' + FAR, SIGN)
want('the same, two hours later', run(more, '> Seven tests are red\n\nWhich?', 140), '3 ' + FAR, no=[SIGN])
told = more + [he(12, '> Seven tests are red\n\nWhich?'), hook(12, 'He is reading back, the wall of text spiral. Write 🧱📚🌀 in this reply'), mine(13, 'These: a, b, c.')]
want('the sign once in a stretch', run(told, '> three of them were red before\n\nSince when?', 20), FAR, no=[SIGN])
want('a selection cut inside a word', run([mine(0, 'The compiled checker refuses a local function that has no type at all.'), he(1, 'a'), he(2, 'b')], '> iled checker refuses a local function that has no typ\n\nWhy?', 7), '2 ' + FAR)
want('a message that waited counts as his', run(talk[:3] + [waited(4, 'And?'), he(5, 'Well?')], '> The cache holds 41 files\n\nDelete them.', 7), '2 ' + FAR)
want('this message stands in the transcript already', run(talk + [he(7, '> The cache holds 41 files\n\nDelete them.')], '> The cache holds 41 files\n\nDelete them.', 7))
far = '> Seven tests are red\n\nWhich?'
want('a text of the day before', run([dict(mine(0, 'Seven tests are red, and that is all.'), timestamp='2026-12-22T09:30:00.000Z')] + talk[1:], far.replace('red', 'red, and that'), 7), '09:30 UTC on 12-22, 2 ' + FAR)
want('a worker\'s report', run(more, '<task-notification>\n' + far, 12)); want('a subagent', run(more, far, 12, agent_id='a1')); want('a headless session', run(more, far, 12, env=dict(FORTRESS_HEADLESS='1')))
want('a transcript that is not there', subprocess.run(['sh', '-c', HOOK], input=json.dumps(dict(transcript_path='/none', prompt=far)), capture_output=True, text=True).stdout)
sys.exit(bad)
