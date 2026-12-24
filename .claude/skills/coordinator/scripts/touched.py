"""touched.py: what a tool call of the base touched, and how (for workbench.py).

The base keeps of a call what was measured: its input without the texts that it carries (kept), and of its result

  entries   the entries of the record that lead a line of it, each with the characters of that line: "F-87=1240"
            (F- a fact, P- a position, R- a row of the gap ledger, Q- an item of the review queue)
  cites     the entries that it only mentions
  commits   the commits that it reports as made
  lines     of a file read with the Read tool: the first line, how many, and the file's length
  cut       true if the harness showed only a part of it
  saved     the file into which the harness then wrote the whole result: a later call can read it there

touches(call) reads the rest from these when it is asked: a list of what the call touched, each with how:

  read       path; range where it is a part ("5-20", "part", and "filtered" where a pipe cut it further); at (a commit)
             where it is an older text
  loaded     path: a skill or a part of one, whole
  listed     path: only names or counts came back
  searched   words, and the places
  written    path
  committed  hash, where the result shows it; paths
  ran        path: a script whose reading or writing its command does not show
  named      path: named inside a program that the command holds, read or written

and the words that open a command that this reader does not know, or "syntax" where the shell text can't be split. A path
is relative to the repository. The reader follows cd, variables with a plain value, and loops over plain words. It does
not run anything, so it does not see the files that a script or a program opens by itself.
"""
import json
import re
import shlex

ROOT = '/home/user/fortress/'
QUIET = set('''echo printf date uptime df du free ps pgrep pkill kill sleep wait true false test [ [[ : cd export set mkdir touch chmod rm rmdir
ln nohup nice timeout trap exit return local read shift unset stat basename dirname realpath readlink which type sort uniq cut tr paste
column xargs seq case break continue try top nproc strings dmesg strip split lsof time xxd od tty id whoami hostname tput watch expr bc numfmt md5sum sha256sum cmp env source . eval claude curl gh ant java make tar unzip gzip zcat sync renice
done fi esac else then do in while until if ! { } ( )'''.split())
FILTERS = set('head tail cut grep sed awk rg jq python3 python uniq wc'.split())
VALUED = {'head': 'nc', 'tail': 'nc', 'grep': 'emABCf', 'rg': 'egmABCt', 'sed': 'ef', 'awk': 'vF', 'cat': '', 'wc': '', 'ls': 'I', 'find': '', 'diff': 'U'}
ENTRY = re.compile(r'^(?:[\w./-]+[:-])?(?:\d+[:-])?(?:[+ -])?(?:- (?:\*\*)?([FP]-\d+)(?:\.?\*\*)? |\| (\d{2,4}) \| |(?:- \*\*)?(\d{3})\.(?:\*\*)? )')
CITED = re.compile(r'(?<![\w-])([FPR]-\d+)\b')


def relative(path, here=''):
    path = path if path.startswith(('/', '~')) or not here else here.rstrip('/') + '/' + path
    path = re.sub(r'/\./|^\./', '/', path) if '/./' in path or path.startswith('./') else path
    return path[len(ROOT):] if path.startswith(ROOT) else path.lstrip('/') if path.startswith('/explorations') else path


def records(text):
    """The record's entries in a result: those that came back themselves, and those only mentioned."""
    whole, cited = {}, set()
    for line in text.split('\n'):
        m = ENTRY.match(line)
        if m and (m.group(1) or '**' in line[:60] or m.group(2)):
            name = m.group(1) or ('R-' + m.group(2) if m.group(2) else 'Q-' + m.group(3))
            whole[name] = max(whole.get(name, 0), len(line))
        cited.update(CITED.findall(line))
    order = lambda x: (x[0], int(x[2:]))
    return ' '.join('%s=%d' % (x, whole[x]) for x in sorted(whole, key=order)), ' '.join(sorted(cited - set(whole), key=order))


# ---- the shell ----

def heredocs(command):
    """The command without the bodies of its heredocs, and the bodies."""
    bodies, out, lines = [], [], command.split('\n')
    while lines:
        line = lines.pop(0)
        out.append(line)
        for m in re.finditer(r'<<-?\s*([\'"]?)(\w+)\1', line):
            body = []
            while lines and lines[0].strip() != m.group(2):
                body.append(lines.pop(0))
            if lines:
                lines.pop(0)
            bodies.append('\n'.join(body))
    return '\n'.join(out), bodies


def substitutions(text):
    """The text with a plain word in place of each $( ), and the commands that stood in them."""
    out, inner, n, single = '', [], 0, False
    while n < len(text):
        if text[n] == "'" and '"' not in text[text.rfind('\n', 0, n) + 1:n]:
            single = not single
        if text.startswith('$(', n) and not text.startswith('$((', n) and not single:
            depth, m = 1, n + 2
            while m < len(text) and depth:
                depth += {'(': 1, ')': -1}.get(text[m], 0)
                m += 1
            inner.append(text[n + 2:m - 1])
            out, n = out + '$_', m
        else:
            out, n = out + text[n], n + 1
    return out, inner


def tokens(command):
    lex = shlex.shlex(command.replace('\\\n', ' ').replace('\n', ' ; '), posix=True, punctuation_chars=';&|<>()')
    lex.whitespace_split, lex.commenters = True, ''
    return list(lex)


def simple_commands(command):
    """Each simple command as (its words, its redirections, the filters behind it in the pipe)."""
    out, words, redirect, pipe, after = [], [], [], [], None
    for t in tokens(command) + [';']:
        if after is not None:
            if not re.fullmatch(r'&?\d|&?-|/dev/null', t):
                redirect.append((after, t))
            after = None
        elif t and set(t) <= set('<>&') and ('<' in t or '>' in t):
            after = t
            if words and words[-1].isdigit():
                words.pop()
        elif t and set(t) <= set(';&|()'):
            if words or redirect:
                pipe.append((words, redirect))
            words, redirect = [], []
            if t not in ('|', '|&') and pipe:
                for n, (w, r) in enumerate(pipe):
                    out.append((w, r, [x[0][0] for x in pipe[n + 1:] if x[0]]))
                pipe = []
        else:
            words.append(t)
    return out


def options(words, valued):
    """The options of a command, with their values, and its other words."""
    given, rest, words = {}, [], list(words)
    while words:
        w = words.pop(0)
        if w == '--':
            rest += words
            break
        if w.startswith('--'):
            name, _, value = w[2:].partition('=')
            given[name] = value
        elif len(w) > 1 and w[0] in '-+' and not re.fullmatch(r'-\d+', w):
            for n, c in enumerate(w[1:], 1):
                if c in valued:
                    given[c] = w[n + 1:] or (words.pop(0) if words else '')
                    break
                given[c] = ''
        elif re.fullmatch(r'-\d+', w):
            given['n'] = w[1:]
        else:
            rest.append(w)
    return given, rest


def expand(words, values):
    def one(w):
        return re.sub(r'\$\{?(\w+)\}?', lambda m: values.get(m.group(1), m.group(0)), w)
    return [x for w in words for x in (one(w).split() if re.fullmatch(r'\$\{?\w+\}?', w) else [one(w)])]


def paths_in(program):
    return sorted(set(re.findall(r'[\'"]((?:/home/user/|/tmp/|~/|explorations/|\.claude/|Specification/|Library/|ProjectFortress/|CLAUDE)[\w./~-]*\w)[\'"]', program)))


def shell(command, here=ROOT):
    out, unread, values = [], [], {}
    text, bodies = heredocs(command)
    text, inner = substitutions(text)
    if inner:       # what they touch, as if they ran on their own from the folder where the call starts
        first = re.match(r'\s*cd (/[\w./-]+)', text)
        for x in inner:
            found, strange = shell(x, first.group(1) if first else here)
            out += found
            unread += strange
    try:
        commands = simple_commands(text)
    except ValueError:
        return [dict(how='named', path=relative(p)) for p in paths_in(command)], ['syntax']
    loops, todo = [], []
    for words, redirect, behind in commands:        # unroll the loops over plain words
        if words[:1] == ['for'] and 'in' in words[:3]:
            loops.append((words[1], words[3:]))
            continue
        words = words[1:] if words[:1] in (['do'], ['then'], ['else'], ['{'], ['!'], ['if'], ['while']) else words
        if words[:1] == ['done']:
            loops = loops[:-1]
            continue
        todo.append((words, redirect, behind, list(loops)))
    for words, redirect, behind, inside in todo:
        rounds = [{}]
        for name, over in inside:
            over = expand(over, values)
            rounds = [dict(r, **{name: x}) for r in rounds for x in over[:60]] if over and not any('$' in x or '*' in x for x in over) else rounds
        for given in rounds:
            now = dict(values, **given)
            w = expand(words, now)
            while w and re.fullmatch(r'\w+=.*', w[0], re.S):
                name, _, value = w.pop(0).partition('=')
                if not w and '$(' not in value and '`' not in value:
                    values[name] = value
            if w[:1] == ['timeout'] or w[:1] == ['nice'] or w[:1] == ['nohup'] or w[:1] == ['env']:
                w = [x for n, x in enumerate(w) if n and not re.fullmatch(r'-\w*|\d+[smh]?|\w+=.*', x)] or w
            for how, target in [(h, expand([t], now)) for h, t in redirect]:
                for t in target:
                    if '>' in how and t:
                        out.append(dict(how='written', path=relative(t, here)))
            if not w:
                continue
            if w[0] == 'cd':
                here = (w[1] if len(w) > 1 and w[1].startswith('/') else here.rstrip('/') + '/' + w[1] if len(w) > 1 else ROOT).rstrip('/') + '/'
                continue
            found = one(w, behind, here, bodies)
            if found is None:
                unread.append(w[0][-60:])
            else:
                out += found
    return out, unread


def one(w, behind, here, bodies):
    """What one simple command touches; None if it is not known."""
    verb, args = w[0].split('/')[-1], w[1:]
    part = any(x.split('/')[-1] in FILTERS for x in behind)

    def read(path, range_=None):
        range_ = (range_ + (', filtered' if part else '')) if range_ else 'part' if part else None
        return dict(how='read', path=relative(path, here), **(dict(range=range_) if range_ else {}))
    if verb in ('cat', 'nl', 'tac', 'less', 'zcat'):
        return [read(p) for p in options(args, '')[1]]
    if verb in ('head', 'tail'):
        o, files = options(args, 'nc')
        n = o.get('n') or o.get('c') or '10'
        unit = ' bytes' if 'c' in o else ''
        return [read(p, ('1-%s' % n if verb == 'head' else 'from %s' % n[1:] if n.startswith('+') else 'last %s' % n) + unit) for p in files]
    if verb == 'sed':
        o, rest = options(args, 'ef')
        program, files = (o['e'], rest) if 'e' in o else (rest[0] if rest else '', rest[1:])
        if 'i' in o or any(a.startswith('-i') for a in args):
            return [dict(how='written', path=relative(p, here)) for p in files]
        lines = re.findall(r'(\d+)(?:,(\d+|\$))?p', program) if 'n' in o else []
        return [read(p, ' '.join(a + '-' + (b or a) for a, b in lines) or 'part') for p in files]
    if verb == 'awk':
        files = options(args, 'vF')[1][1:]
        return [read(p, 'part') for p in files]
    if verb in ('grep', 'egrep', 'rg', 'fgrep', 'zgrep'):
        return search(args, here, VALUED['grep' if verb != 'rg' else 'rg'])
    if verb in ('ls', 'find', 'wc', 'tree', 'file'):
        rest = [a for a in options(args, 'I')[1] if a not in ('.',)]
        rest = rest[:next((n for n, a in enumerate(args) if a.startswith('-') and verb == 'find'), len(rest))] if verb == 'find' else rest
        return [dict(how='listed', path=relative(p, here)) for p in rest]
    if verb in ('diff', 'comm', 'join'):
        return [read(p, 'part') for p in options(args, 'U')[1]]
    if verb in ('cp', 'mv', 'install'):
        files = options(args, '')[1]
        return [dict(how='written', path=relative(files[-1], here))] if files else []
    if verb == 'tee':
        return [dict(how='written', path=relative(p, here)) for p in options(args, '')[1]]
    if verb == 'git':
        return git(args, here, part)
    if verb in ('facts-extract.sh', 'facts-extract.py'):
        return [dict(how='read' if re.fullmatch(r'(doc:|history:)?[^:]*(#.*)?|[FPR]-\d+\+?', a) and not a.startswith('index:') else 'searched',
                     **(dict(path='the record', range=a) if re.fullmatch(r'(doc:|history:)?[^:]*(#.*)?|[FPR]-\d+\+?', a) else dict(words=a, places=['the record'])))
                for a in args if not a.startswith('--')]
    if verb == 'positions-facts.sh':
        return [dict(how='read', path='explorations/coordinator/FACTS.md', range=' '.join(args) or 'part 1')]
    if verb in ('record.py', 'ledger.py'):
        return tool(verb, args)
    if verb in ('python3', 'python', 'node', 'bash', 'sh'):
        rest = [a for a in args if not a.startswith('-')]
        if rest and '-c' not in args and '-' not in args:
            name = rest[0].split('/')[-1]
            if name in ('record.py', 'ledger.py', 'facts-extract.py', 'positions-facts.sh', 'facts-extract.sh'):
                return one([name] + args[args.index(rest[0]) + 1:], behind, here, bodies)
            return [dict(how='ran', path=relative(rest[0], here))]
        program = args[args.index('-c') + 1] if '-c' in args[:-1] else bodies.pop(0) if bodies else ''
        return [dict(how='named', path=relative(p)) for p in paths_in(program)] or None
    if verb in QUIET or not re.match(r'[\w./~]', verb) or '=' in verb:
        return []
    if '/' in w[0]:
        return [dict(how='ran', path=relative(w[0], here))]
    return None


def search(args, here, valued):
    o, rest = options(args, valued)
    words, places = (o['e'], rest) if 'e' in o else (rest[0] if rest else '', rest[1:])
    if not places and not ('r' in o or 'R' in o):
        return []       # a filter in a pipe
    return [dict(how='searched', words=words[:300], places=[relative(p, here) for p in places] or [relative(here) or '.'])]


def git(args, here, part):
    o = []
    while args[:1] and args[0] in ('-C', '-c', '--no-pager'):
        if args[0] == '-C' and len(args) > 1:
            here = args[1].rstrip('/') + '/'
        args = args[1 if args[0] == '--no-pager' else 2:]
    if not args:
        return o
    verb, args = args[0], args[1:]
    if verb == 'show':
        after = args[args.index('--') + 1:] if '--' in args else []
        for a in options(args[:args.index('--')] if '--' in args else args, '')[1]:
            commit, colon, path = a.partition(':')
            o.append(dict(how='read', path=relative(path, here), at=commit, **(dict(range='part') if part else {})) if colon else
                     dict(how='read', path=' '.join(['commit', commit] + [relative(x, here) for x in after]), **(dict(range='part') if part or '--stat' in args else {})))
    elif verb == 'grep':
        o = search(args + ([] if '--' in args else []), here, 'emABC')
        for x in o or []:
            x['places'] = [p for p in x['places'] if p != '--']
        o = o or [dict(how='searched', words=next((a for a in args if not a.startswith('-')), '')[:300], places=['.'])]
    elif verb == 'commit':
        paths = args[args.index('--') + 1:] if '--' in args else []
        o = [dict(how='committed', **(dict(paths=[relative(p, here) for p in paths]) if paths else {}))]
    elif verb == 'log':
        words = [a for a in args if re.match(r'-[SG]|--grep', a)]
        if words:
            o = [dict(how='searched', words=' '.join(words)[:300], places=['git log'])]
        else:
            o = [dict(how='listed', path=('git log ' + ' '.join(a for a in args if not a.startswith('-'))[:120]).strip())]
    elif verb in ('diff', 'blame'):
        o = [dict(how='read', path='git %s %s' % (verb, ' '.join(a for a in args if not a.startswith('-'))[:160]), range='part')]
    elif verb == 'mv':
        o = [dict(how='written', path=relative(p, here)) for p in args if not p.startswith('-')]
    return o


def tool(verb, args):
    """record.py writes FACTS and POSITIONS; ledger.py reads and writes the gap ledger."""
    place = 'explorations/fortress-gap-ledger.md' if verb == 'ledger.py' else 'FACTS or POSITIONS'
    if not args:
        return []
    if args[0] in ('find', 'search', 'grep'):
        return [dict(how='searched', words=' '.join(args[1:])[:300], places=[place])]
    if args[0] in ('show', 'row', 'print', 'list', 'check', 'next', 'count'):
        return [dict(how='read', path=place, range=' '.join(args)[:120])]
    return [dict(how='written', path=place, range=' '.join(args[:3])[:120])]


def touches(call):
    """What a call touched: (a list as at the top of this file, the words that this reader could not read)."""
    name, i, out, unread = call['tool'], call.get('input') or {}, [], []
    if name == 'Bash':
        out, unread = shell(i.get('command') or '')
    elif name == 'Read':
        entry, first = dict(how='read', path=relative(i.get('file_path') or '')), 0
        if call.get('lines'):
            first, lines, total = call['lines']
            if first > 1 or first + lines - 1 < total:
                entry['range'] = '%d-%d of %d' % (first, first + lines - 1, total)
        elif i.get('offset') or i.get('limit'):
            entry['range'] = 'part'
        out = [entry]
    elif name in ('Write', 'Edit', 'NotebookEdit'):
        out = [dict(how='written', path=relative(i.get('file_path') or i.get('notebook_path') or ''))]
    elif name in ('Grep', 'Glob'):
        out = [dict(how='searched', words=i.get('pattern') or '', places=[relative(i.get('path') or ROOT) or '.'])]
    elif name == 'Skill':
        out = [dict(how='loaded', path='.claude/skills/%s/SKILL.md' % i.get('skill'))]
    seen, unique = set(), []
    for x in out:
        if x['how'] == 'read' and x['path'].startswith('.claude/skills/') and 'range' not in x:
            x['how'] = 'loaded'
        if x['how'] == 'committed' and call.get('commits'):
            x['hash'] = call['commits'][0]
        key = json.dumps(x, sort_keys=True)
        if key not in seen and (x.get('path') or x['how'] in ('searched', 'committed')):
            seen.add(key)
            unique.append(x)
    return unique, sorted(set(unread))


# ---- what the base keeps of a call ----

def kept(name, i):
    """The input of a call without the texts that it carries: a command up to 2,000 characters, the bodies of its
    heredocs cut first."""
    if name == 'Bash':
        command = i.get('command') or ''
        if len(command) > 2000:
            for body in sorted(heredocs(command)[1], key=len, reverse=True):
                if len(command) > 2000 and len(body) > 400:
                    command = command.replace(body, body[:400] + '…', 1)
        return dict(command=command[:2000] + ('…' if len(command) > 2000 else ''))
    return {x: y if not isinstance(y, str) or len(y) <= 300 else y[:300] + '…' for x, y in i.items()
            if x not in ('content', 'new_string', 'old_string', 'prompt', 'script', 'description') and (isinstance(y, (str, int, float)))}


def brought(name, result, more):
    """What the result shows by its text: entries, mentions, new commits, the lines of a file, and whether it was cut."""
    entries, cites = records(result)
    f = more.get('file') if isinstance(more, dict) and isinstance(more.get('file'), dict) else {}
    commits = re.findall(r'^\[\S+(?: \([^)]*\))? ([0-9a-f]{7,12})\]', result, re.M) if name == 'Bash' else []
    lines = [f['startLine'], f['numLines'], f['totalLines']] if all(isinstance(f.get(x), int) for x in ('startLine', 'numLines', 'totalLines')) else None
    cut = bool(f.get('truncatedByTokenCap')) or '<persisted-output>' in result[:200] or bool(re.search(r'\[\d+ characters truncated\]', result))
    m = re.search(r'(?:saved to|full output): (/\S+?)[\]\s]', result[:600] + ' ') if cut or 'full output: /' in result[:200] else None
    return {x: y for x, y in dict(entries=entries, cites=cites, commits=commits, lines=lines, cut=cut or bool(m), saved=m and m.group(1)).items() if y}
