#!/usr/bin/env python3
"""names-gone.py [--now] OLD NEW [HAND-OVER ...]: the entries of FACTS that name something which stands in the tree at OLD and no longer at NEW.

For a batch or a probe that renames or removes code: a fact that names a method or a class tells nobody when that name is gone.
OLD and NEW are commits or branches, and FACTS is read at OLD. Each line has the entry and the names that are gone.
With --now, FACTS is read as it lies in the working tree: what is still to be put right while the record is being written.

A HAND-OVER is the path, at NEW, of a file in which the change already says which facts it touches, such as a probe's record.md.
The entries that stand in its sections with "fact" in their heading are marked "handed over", the others "NOT HANDED OVER", and
the last line counts both. Without one, each entry stands without a mark.

A name is a word of mixed case with more than six letters, between backticks in the entry: BaseTask, cellAccess. So it does not
see a method that keeps its name and does something else, a name of one case such as `choose`, or a name that still stands
somewhere else in the tree. It reads `ProjectFortress` and `Library`, and no heading of the specification. What it prints is a list to look at, and no fault by itself.

Reads git alone, in the repository of the working directory, and changes nothing. Written for the final report on FACTS of
1 January 2027 (process-engineering/workbench/arcs/facts/reports/final.md, "Second"). test_names_gone.py tries it."""
import collections
import io
import re
import subprocess
import sys
import tarfile

FACTS = 'explorations/coordinator/FACTS.md'
CODE = ('ProjectFortress', 'Library')
KINDS = ('.java', '.scala', '.rats', '.ast', '.fss', '.fsi', '.test', '.xml')
WORD = re.compile(r'[A-Za-z_$][\w$]*')


def git(*args):
    r = subprocess.run(['git', *args], capture_output=True)
    if r.returncode:
        sys.exit('git %s: %s' % (' '.join(args[:2]), r.stderr.decode('utf-8', 'replace').strip()))
    return r.stdout


def words(commit):
    """Every word of the code at a commit, and the names of its files."""
    found = set()
    have = git('ls-tree', '--name-only', commit, *CODE).decode().split()
    with tarfile.open(fileobj=io.BytesIO(git('archive', commit, *have))) as tree:
        for member in tree:
            if member.isfile():
                found.add(member.name.split('/')[-1].split('.')[0])
                if member.name.endswith(KINDS):
                    found |= set(WORD.findall(tree.extractfile(member).read().decode('utf-8', 'replace')))
    return found


def gone(old, new, now=False):
    """The entries of FACTS at `old`, or with `now` in the working tree, by number, each with the names that `new` lacks."""
    before, after = words(old), words(new)
    found = collections.defaultdict(set)
    facts = open(git('rev-parse', '--show-toplevel').decode().strip() + '/' + FACTS, 'rb').read() if now else git('show', '%s:%s' % (old, FACTS))
    for line in facts.decode().split('\n'):
        entry = re.match(r'- (F-\d+) ', line)
        for word in set(WORD.findall(' '.join(re.findall(r'`([^`]+)`', line)))) if entry else ():
            if len(word) > 6 and re.search(r'[a-z][A-Z]', word) and word in before and word not in after:
                found[entry[1]].add(word)
    return found


def handed(new, paths):
    """The entries that the sections on facts of these files name."""
    found = set()
    for path in paths:
        text = git('show', '%s:%s' % (new, path)).decode()
        for head, body in re.findall(r'(?ms)^(#{1,6} [^\n]*)\n(.*?)(?=^#|\Z)', text):
            if 'fact' in head.lower():
                found |= set(re.findall(r'F-\d+', body))
    return found


def main(args):
    now = args[:1] == ['--now']
    args = args[now:]
    if len(args) < 2 or args[0].startswith('-'):
        sys.exit(__doc__)
    old, new, paths = args[0], args[1], args[2:]
    entries, known = gone(old, new, now), handed(new, paths)
    for n in sorted(entries, key=lambda x: int(x[2:])):
        print(n, *(['handed over' if n in known else 'NOT HANDED OVER'] if paths else []), ' '.join(sorted(entries[n])))
    print(len(entries), 'entries name something that is gone' + ('; %d of them stand in no hand-over' % sum(n not in known for n in entries) if paths else ''))


if __name__ == '__main__':
    main(sys.argv[1:])
