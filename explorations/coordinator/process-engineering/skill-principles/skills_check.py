#!/usr/bin/env python3
"""skills_check.py: a rewritten skill set against the text that it replaces, by script alone.

  skills_check.py old COMMIT OUT        both skills as COMMIT has them, copied to OUT/coordinator and OUT/fortress-repo
  skills_check.py kept OLD NEW [PART..] what stands in code form in the old text (commands, paths, names, lines of code blocks)
                                        and which entries (F-, P-, R-) it names, and what of that no file of the new skill holds.
                                        A thing on this list is a question, not a fault: it may have gone for a reason.
  skills_check.py pointers OLD NEW      pointers of the new text to a file or a section that is not there, and lines of the
                                        repository's live files that cite a heading of the old text which the new one lacks
  skills_check.py cited OLD             the headings of the old text that live files cite, with the number of these files
  skills_check.py size OLD NEW          characters of each file, old and new
  skills_check.py lint NEW              the skills' lint (tools/skills-lint.py), its sets on wording that belongs elsewhere

OLD and NEW are folders of one skill, with SKILL.md and references/. A file that NEW lacks counts as not rewritten, and the
old one stands in for it (sources.md and revival-changes.md are never looked at). --with FILE=PATH gives a file of the new
skill that lies elsewhere, such as references/delegating.md=.../skill-principles/delegating.md.
"""
import os, re, shutil, subprocess, sys, tempfile

ROOT = subprocess.run(['git', '-C', os.path.dirname(os.path.abspath(__file__)), 'rev-parse', '--show-toplevel'], capture_output=True, text=True).stdout.strip()
MAIN = '/home/user/fortress'
LEFT = ('sources.md', 'revival-changes.md')
LIVE = ['.claude/hooks', '.claude/skills', '.claude/agents', 'CLAUDE.md', 'README.md', 'explorations/coordinator/BOOT.md',
        'explorations/coordinator/HELD.md', 'explorations/coordinator/PLAN.md', 'explorations/coordinator/review-queue.md',
        'explorations/coordinator/FACTS.md', 'explorations/coordinator/POSITIONS.md', 'explorations/coordinator/batch-roles',
        'explorations/coordinator/tools', 'explorations/coordinator/climb-batch-workflow.js',
        'explorations/coordinator/climb-batch-workflow.md', 'explorations/coordinator/skill-writer-brief.md',
        'explorations/coordinator/skill-cold-read-brief.md', 'explorations/coordinator/positions-audit/README.md']


def read(path):
    with open(path, encoding='utf-8') as f:
        return f.read()


def files(folder, extra=()):
    out = {}
    for base, _, names in os.walk(folder):
        for n in sorted(names):
            if n.endswith('.md') and n not in LEFT:
                p = os.path.join(base, n)
                out[os.path.relpath(p, folder)] = read(p)
    for e in extra:
        name, path = e.split('=', 1)
        out[name] = read(path)
    return dict(sorted(out.items()))


def headings(text):
    return [m.strip() for m in re.findall(r'(?m)^#+ (.+)$', text)]


def places(text):
    """What a pointer can name: headings, and the bold words that open a paragraph or a list item."""
    return headings(text) + [m.rstrip('.,:') for m in re.findall(r'(?m)^\s*(?:[-*\d.]+ +)?\*\*([^*]+)\*\*', text)]


def one(s):
    return re.sub(r'\s+', ' ', s).strip()


def things(text):
    """Code spans, lines of code blocks and entries, each with its line."""
    out, fence = [], False
    for n, line in enumerate(text.split('\n'), 1):
        if line.strip().startswith('```'):
            fence = not fence
            continue
        block = fence or (line.startswith('    ') and not re.match(r'\s*([-*]|\d+\.) ', line))
        if block:
            if line.strip():
                out.append((n, one(line)))
            continue
        out += [(n, one(m)) for m in re.findall(r'(?<!`)`([^`]+)`(?!`)', line)]
        out += [(n, m) for m in re.findall(r'\b[FPR]-\d+\b', line)]
    return out


def kept(old, new, parts):
    a, b = files(old), new
    whole = one('\n'.join(b.values()))
    total = gone = 0
    for name, text in a.items():
        if name not in b or (parts and name not in parts):
            continue
        seen, miss = set(), []
        for n, t in things(text):
            if t in seen:
                continue
            seen.add(t)
            if t not in whole:
                miss.append('  %d: %s' % (n, t))
        total += len(seen); gone += len(miss)
        print('%s: %d of %d are nowhere in the new skill' % (name, len(miss), len(seen)))
        print('\n'.join(miss)) if miss else None
    print('In all: %d of %d' % (gone, total))


def pointers(old, new):
    skill = os.path.basename(os.path.normpath(old))
    a = files(old)
    other = {}
    for s in ('coordinator', 'fortress-repo', 'cloud-container'):
        base = os.path.join(MAIN, '.claude/skills', s)
        for name, text in files(base).items():
            other.setdefault(os.path.basename(name), []).append((s, text))
        for n in LEFT:
            p = os.path.join(base, 'references', n)
            if os.path.exists(p):
                other.setdefault(n, []).append((s, read(p)))
    mine = {}
    for name, text in new.items():
        mine.setdefault(os.path.basename(name), []).append((skill, text))
    known = {k: mine.get(k, []) + [x for x in v if x[0] != skill or k not in mine] for k, v in {**{k: [] for k in mine}, **other}.items()}
    bad = 0
    for name, text in new.items():
        for n, line in enumerate(text.split('\n'), 1):
            for f in re.findall(r'\breferences/([\w-]+\.md)', line):
                if f not in known:
                    bad += 1; print('%s:%d names references/%s, which is not there' % (name, n, f))
            for f, h in re.findall(r'\b([\w-]+\.md)`?(?:\'s)?,? (?:section )?"([^"]+)"', line):
                if f in known and not any(p.startswith(h.rstrip('.,')) or h.rstrip('.,').startswith(p) for _, t in known[f] for p in places(t)):
                    bad += 1; print('%s:%d names "%s" in %s, which has no such heading' % (name, n, h, f))
            for h in re.findall(r'\((?:see )?"([A-Z][^"]{2,70})"\)', line):
                if not any(p.startswith(h.rstrip('.,')) for t in new.values() for p in places(t)):
                    bad += 1; print('%s:%d names the section "%s", which no file of the skill has' % (name, n, h))
    print('%d pointers of the new text lead nowhere' % bad)
    print()
    lost = 0
    for name, text in a.items():
        if name not in new:
            continue
        there, f = places(new[name]), os.path.basename(name)
        for h in dict.fromkeys(headings(text)[1:] + [p for p in places(text) if len(p) > 6]):
            if h in there:
                continue
            for hit in cites(h, f, skill):
                lost += 1; print('%s, "%s" is gone; cited by %s' % (name, h, hit))
    print('%d lines of live files cite a heading that is gone' % lost)


def cites(h, f, skill, short=True):
    """Lines of live files outside the skill itself that name the heading in quotes and speak of its file."""
    r = subprocess.run(['git', '-C', MAIN, 'grep', '-n', '-F', '"' + h, '--'] + LIVE, capture_output=True, text=True).stdout
    out = []
    for l in r.split('\n'):
        m = re.match(r'([^:]+):(\d+):(.*)', l)
        if not m or m[1].endswith('sources.md') or m[1].startswith('.claude/skills/%s/' % skill) and m[1].endswith('.md') and not m[1].endswith(LEFT) or m[1].endswith('INDEX.md'):
            continue
        near = m[3][max(0, m[3].find('"' + h) - 200):m[3].find('"' + h)]
        if (f if f != 'SKILL.md' else skill) in near or (f == 'SKILL.md' and 'SKILL.md' in near):
            out.append('%s:%s' % (m[1], m[2]))
    return out


def cited(old):
    skill = os.path.basename(os.path.normpath(old))
    for name, text in files(old).items():
        for h in headings(text)[1:]:
            c = cites(h, os.path.basename(name), skill)
            if c:
                print('%s, "%s": %d lines, such as %s' % (name, h, len(c), ', '.join(c[:3])))


def size(old, new):
    a = files(old)
    ta = tb = 0
    for name in sorted(set(a) | set(new)):
        x, y = len(a.get(name, '')), len(new.get(name, ''))
        ta += x; tb += y
        print('%-36s %7d %7d' % (name, x, y) + ('' if x and y else '   not rewritten' if x else '   new'))
    print('%-36s %7d %7d' % ('in all', ta, tb))


def lint(new, skill):
    with tempfile.TemporaryDirectory() as t:
        base = os.path.join(t, 'skills', skill)
        for name, text in new.items():
            os.makedirs(os.path.dirname(os.path.join(base, name)), exist_ok=True)
            with open(os.path.join(base, name), 'w', encoding='utf-8') as f:
                f.write(text)
        r = subprocess.run([sys.executable, MAIN + '/explorations/coordinator/tools/skills-lint.py', '--sets', 'handles,status,stale,toolpath']
                           + [os.path.join(base, n) for n in new], capture_output=True, text=True)
        print((r.stdout + r.stderr).replace(base + '/', '') or 'The lint finds nothing.')


def main(argv):
    extra = [argv.pop(i + 1) for i in [k for k, a in enumerate(argv) if a == '--with'][::-1]]
    argv = [a for a in argv if a != '--with']
    if not argv or argv[0] in ('-h', '--help'):
        return print(__doc__)
    what, rest = argv[0], argv[1:]
    if what == 'old':
        commit, out = rest
        for s in ('coordinator', 'fortress-repo'):
            shutil.rmtree(os.path.join(out, s), ignore_errors=True)
            names = subprocess.run(['git', '-C', MAIN, 'ls-tree', '-r', '--name-only', commit, '.claude/skills/%s/' % s], capture_output=True, text=True, check=True).stdout.split()
            for n in names:
                if n.endswith('.md') and '/scripts/' not in n and '/evals/' not in n:
                    p = os.path.join(out, s, n.split('/', 3)[3])
                    os.makedirs(os.path.dirname(p), exist_ok=True)
                    with open(p, 'wb') as f:
                        f.write(subprocess.run(['git', '-C', MAIN, 'show', '%s:%s' % (commit, n)], capture_output=True, check=True).stdout)
        return print('written to', out)
    if what == 'cited':
        return cited(rest[0])
    if what == 'lint':
        return lint(files(rest[0], extra), os.path.basename(os.path.normpath(rest[0])))
    old, new = rest[0], files(rest[1], extra)
    {'kept': lambda: kept(old, new, rest[2:]), 'pointers': lambda: pointers(old, new), 'size': lambda: size(old, new)}[what]()


if __name__ == '__main__':
    main(sys.argv[1:])
