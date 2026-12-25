#!/usr/bin/env python3
"""class-check.py LOGS suites|models|step7: the gate's class check. Do the classes that the compiled path writes fit together?

link-check/ reads class files, and lists each call, field or method that the JVM would refuse if a program came to it. The
suites run into such a fault only where a program does. This step reads what the gate has compiled, called or not:

  suites   both libraries as step 2 of the gate built them, LOGS/onelib-jars and LOGS/suite-compiled/prelude/root/pristine,
           and the programs of the four compiled tracks of testFast. Their jars stand from the end of testFast to the start of
           testSystem, which deletes ProjectFortress/test-caches, so the step stands between the two. It copies them to
           LOGS/class-check/, where it finds them if it runs again, and whoever looks into a finding has the classes.
  models   the three quick programs of microGPT in LOGS/microgpt-compiled/, each run once more, for the classes that the class
           loader makes in a run. gate-beside.sh starts it once mg-compiled.sh has ended.
  step7    the programs of the interpreter's suite that step 7 compiled, one reading for each of its two libraries. They stand in
           LOGS/suite-compiled/<library>/compiled/files if suite-compiled/run.sh ran with SUITE_KEEP=1. Their jars go with the
           library's to LOGS/class-check/step7-<library>/, and what step 7 kept is deleted.

It prints a line for each folder that it read, CHECKED, and for each finding that link-check/known.tsv does not hold a line
NEW: the finding, how often each folder has it, and its first case. A finding goes into known.tsv with its row of the gap
ledger, and leaves it in the change that repairs it; what the check met then is NEW. Every case, the known ones too, is in
LOGS/class-check/<folder>.tsv: "new" or its row, the finding, the case in words, and the case in the JVM's names, for javap.
Beside these:
  NOT CHECKED   a folder is missing, holds no program, or could not be read: the step says nothing about it
  NOT RUN       mg-compiled.sh could not run the program either: what its folder holds is read, without the classes of a run
  NOT MET       in the part that ends last: no class that the three read has what this line of known.tsv stands for

Exit 0 if every folder was read and nothing is NEW, else 1. Run it from any folder, with the tree that it lies in."""
import glob
import os
import re
import shutil
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
KNOWN = os.path.join(HERE, 'link-check', 'known.tsv')
TRACKS = ['fast-onelibrary', 'fast-compiler', 'fast-othercompiler', 'fast-library']     # of build.xml's testFast; the fifth, misc, compiles no corpus
MODELS = [('MicroGptFlatQuick', 'c4/w/src'), ('MicroGptAplQuick', 'apl/x/mg'), ('MicroGptQuick', 'c5/w/src')]     # as mg-compiled.sh lays them out
LIMIT = 900         # seconds for one folder, against a hang
SHOWN = 40          # lines NEW at most


def jars(folder):
    return sorted(glob.glob(os.path.join(glob.escape(folder), 'bytecode_cache', '*.jar')))


def names(folder):
    return {os.path.basename(j) for j in jars(folder)}


def add(made, kept):
    """What the caches folder made has compiled goes into the folder kept, but for what stands there."""
    os.makedirs(os.path.join(kept, 'bytecode_cache'), exist_ok=True)
    own = names(kept)
    for j in jars(made):
        if os.path.exists(j) and os.path.basename(j) not in own:            # not a link to a jar that is not there: that one is the library's
            shutil.copy(j, os.path.join(kept, 'bytecode_cache'))
    wrappers = os.path.join(made, 'nativewrapper_cache')
    for d, _, files in os.walk(wrappers):
        to = os.path.join(kept, 'nativewrapper_cache', os.path.relpath(d, wrappers))
        os.makedirs(to, exist_ok=True)
        for f in files:
            if not os.path.exists(os.path.join(to, f)):
                shutil.copy(os.path.join(d, f), to)


class Reading:
    """One caches folder, and what link-check.sh says of it."""

    def __init__(self, name, folder, program=None, cwd=None, wrong=None):
        self.name, self.folder, self.program, self.cwd, self.wrong = name, folder, program, cwd, wrong
        self.new, self.known, self.ran, self.counts = {}, {}, '', ''        # new: finding -> [its cases, the first in words]

    def read(self, out):
        if self.wrong:
            return self
        table = os.path.join(out, self.name + '.tsv')
        if os.path.exists(table):
            os.remove(table)
        cmd = ['timeout', '-k', '10', str(LIMIT), 'bash', os.path.join(HERE, 'link-check', 'link-check.sh'), '-o', table]
        cmd += (['-run', self.program] if self.program else []) + [self.folder]
        r = subprocess.run(cmd, cwd=self.cwd or ROOT, stdin=subprocess.DEVNULL, capture_output=True, encoding='utf-8', errors='replace')
        with open(os.path.join(out, self.name + '.txt'), 'w', encoding='utf-8') as f:
            f.write(r.stdout + r.stderr)
        counts = re.search(r'^([\d,]+ classes) read, .*$', r.stdout, re.M)
        ran = re.search(r'^run of \S+: (exit (\d+), .*)$', r.stdout, re.M)
        self.ran = ran.group(1) if ran else ''
        if r.returncode or not counts or not os.path.exists(table):
            last = ([l for l in (r.stdout + r.stderr).splitlines() if l.strip()] or ['it printed nothing'])[-1]
            self.wrong = {124: 'it met its limit of %d s' % LIMIT, 137: 'the system stopped it'}.get(r.returncode, last)
        elif self.program and (not ran or ran.group(2) != '0'):
            self.wrong = 'the system stopped it' if ran and ran.group(2) == '137' else 'the run that makes the classes failed: ' + (self.ran or 'no word of it')
        if counts:
            self.counts = counts.group(1)
        if os.path.exists(table):
            with open(table, encoding='utf-8') as f:
                for line in f:
                    row, finding, text = line.rstrip('\n').split('\t')[:3]
                    if row == 'new':
                        self.new.setdefault(finding, [0, text])[0] += 1
                    else:
                        self.known[row] = self.known.get(row, 0) + 1
        return self


def of_the_suites(logs, out):
    one, prelude = os.path.join(logs, 'onelib-jars'), os.path.join(logs, 'suite-compiled', 'prelude', 'root', 'pristine')
    todo = []
    for name, folder, jar in (('one-library', one, 'fortress.FortressLibrary.jar'), ('prelude', prelude, 'fortress.CompilerBuiltin.jar')):
        todo.append(Reading(name, folder, wrong=None if jar in names(folder) else 'no ' + jar + ' in ' + folder))
    made = {t: os.path.join(ROOT, 'ProjectFortress', 'test-caches', t) for t in TRACKS}
    just_made = any(os.path.isdir(m) for m in made.values())        # else testSystem has run, and what this step copied before it counts
    for t in TRACKS:
        kept, library = os.path.join(out, t), one if t == 'fast-onelibrary' else prelude
        if just_made:                                               # what the testFast before left goes, also where this one left nothing
            shutil.rmtree(kept, ignore_errors=True)
            add(made[t], kept)
        if not names(kept) - names(library):
            todo.append(Reading(t, kept, wrong='testFast left no program in ' + made[t]))
            continue
        add(library, kept)                                          # a track compiles of its library only what its programs need
        todo.append(Reading(t, kept))
    with ThreadPoolExecutor(4) as pool:
        return list(pool.map(lambda r: r.read(out), todo))


def of_step_7(logs, out):
    done = []
    for library, jar in (('one', 'fortress.FortressLibrary.jar'), ('prelude', 'fortress.CompilerBuiltin.jar')):
        work, kept = os.path.join(logs, 'suite-compiled', library), os.path.join(out, 'step7-' + library)
        asked, files, pristine = (os.path.join(work, *p) for p in (['subset.txt'], ['compiled', 'files'], ['root', 'pristine']))
        if os.path.exists(asked) and not os.path.getsize(asked):
            continue                                                # step 7 had no program for this library
        if os.path.isdir(files):
            shutil.rmtree(kept, ignore_errors=True)
            for made in [pristine] + sorted(glob.glob(os.path.join(glob.escape(files), '*', '*'))):       # <corpus>/<program>, each as a caches folder
                add(made, kept)
            os.rename(files, files + '.read')                       # a stop in the middle leaves no half of them for the next run
        shutil.rmtree(files + '.read', ignore_errors=True)
        own = names(kept)
        done.append(Reading('step7-' + library, kept, wrong=None if jar in own and own - names(pristine) else 'step 7 left no program of it in ' + files).read(out))
    return done


def of_the_models(logs, out):
    done = []
    for program, source in MODELS:
        log = os.path.join(logs, 'microgpt-compiled', program + '.txt')
        runs = sorted(glob.glob(os.path.join(glob.escape(logs), 'microgpt-compiled', 'run-' + program + '-*')), key=os.path.getmtime)
        if not runs or not jars(os.path.join(runs[-1], 'caches')):
            done.append(Reading(program, '', wrong='no jars of it in %s/microgpt-compiled' % logs))
            continue
        passed = os.path.exists(log) and re.search(r'^rc=0 ', open(log, encoding='utf-8', errors='replace').read(), re.M)
        r = Reading(program, os.path.join(runs[-1], 'caches'), program=program if passed else None, cwd=os.path.join(runs[-1], source)).read(out)
        done.append(r)
        if not passed:
            print('NOT RUN\t%s\tmg-compiled.sh could not: %s' % (program, log))
    return done


PARTS = {'suites': of_the_suites, 'models': of_the_models, 'step7': of_step_7}


def main(argv):
    if len(argv) != 2 or argv[1] not in PARTS or not os.path.isdir(argv[0]):
        sys.exit(__doc__.splitlines()[0])
    logs, part, t0 = os.path.abspath(argv[0]), argv[1], time.time()
    out = os.path.join(logs, 'class-check')
    met = os.path.join(out, 'met-%s.txt')
    os.makedirs(out, exist_ok=True)
    for p in PARTS if part == 'suites' else [part]:                 # suites comes first in a gate: what an earlier one met is gone
        if os.path.exists(met % p):
            os.remove(met % p)
    readings = PARTS[part](logs, out)
    new = {}
    for r in readings:
        print('\t'.join(['CHECKED', r.name, r.counts, 'new %d' % len(r.new), 'known ' + (', '.join('%s %d' % k for k in sorted(r.known.items())) or 'none')] + ([r.ran] if r.ran else []))
              if not r.wrong else 'NOT CHECKED\t%s\t%s' % (r.name, r.wrong))
        for finding, (n, text) in r.new.items():
            new.setdefault(finding, ([], text))[0].append('%s %d' % (r.name, n))
    for finding, (where, text) in sorted(new.items())[:SHOWN]:
        print('NEW\t%s\t%s\t%s' % (finding, ', '.join(where), text))
    if len(new) > SHOWN:
        print('NEW\tand %d more findings, in %s/*.tsv' % (len(new) - SHOWN, out))
    rows = {k for r in readings for k in r.known}
    with open(met % part, 'w', encoding='utf-8') as f:
        f.writelines(k + '\n' for k in sorted(rows))
    if all(os.path.exists(met % p) for p in PARTS):
        for p in PARTS:
            with open(met % p, encoding='utf-8') as f:
                rows |= set(f.read().split())
        with open(KNOWN, encoding='utf-8') as f:
            lines = [l.split('\t')[0] for l in f if l.strip() and not l.startswith('#')]
        for row in lines:
            if row not in rows:
                print('NOT MET\t%s\tno class that was read has it. If its row is closed, its line of known.tsv goes' % row)
    unread = sum(1 for r in readings if r.wrong)
    print('class check of %s: %d folders, %d not checked, %d new, in %d s' % ({'step7': 'step 7'}.get(part, 'the ' + part), len(readings), unread, len(new), time.time() - t0))
    return 1 if new or unread else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
