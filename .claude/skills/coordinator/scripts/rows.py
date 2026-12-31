"""rows.py: reads the lines of the conversation, as conversation.py writes them, into rows for the lenses and the outputs.
A raw transcript goes through that filter first, so the same code reads both.

A row is a dict with id, kind, context and ts; no row is stored. The id is the first twelve digits of the uuid of its
record, or of a page's comment; ".2" is the second message in one record. An answer, a call and a block can come from one
record and share its id, so name the kind too.

  context      the opening of a part: session, part, text (how it opened), full (the tokens before the cut)
  curator      a message at the time when it was sent, with read, the time at which it reached the coordinator; via: typed,
               queued or page, a comment, with its thread and its page
  coordinator  a text; final: it ended its turn; after "notice": something else than a message started the turn
  work         a block of calls between two messages
  call         one tool call: block, answer, tool, text (its description), input (what is kept of it), took (the seconds until
               the next line), failed, worker (the kind of agent that it started)
  answer       an answer of the model: input, written, cached, output (its tokens), stop, model, effort
"""
import collections
import re

from conversation import comments, seconds, text_of

ROWS = ('answer', 'call')       # the kinds that the text does not show by themselves


def squash(text):
    return ' '.join(text.split())


def short_id(uuid):
    """The ID of a record: the first twelve digits of its uuid. Random uuids share at most ten, over the 1.68 million of the
    transcripts on 2026-12-24."""
    return uuid[:13]


def tokens(usage):
    """The four token numbers of an answer: new input, written to the cache, read from it, and output."""
    u = usage or {}
    return dict(input=u.get('input_tokens') or 0, written=u.get('cache_creation_input_tokens') or 0,
                cached=u.get('cache_read_input_tokens') or 0, output=u.get('output_tokens') or 0)


def call_of(name, i):
    """A tool call in its own few words."""
    def short(path):
        return re.sub(r'^/home/user/fortress/(explorations/)?|^/tmp/claude-0/\S*?/scratchpad/', '', path)
    tool = name.split('__')[-1]
    if i.get('description'):
        what = i['description']
    elif name == 'SendMessage':
        what = 'SendMessage %s: %s' % (i.get('to'), i.get('summary') or '')
    else:
        what = tool + ' ' + short(next((str(i[x]) for x in ('skill', 'file_path', 'to', 'action', 'query', 'pattern', 'url', 'name', 'scriptPath', 'path') if i.get(x)), ''))[:80]
    return tool, squash(what)


def found_in(lines, part):
    """What the lines of one part say, in their order: messages, texts, calls and answers."""
    first, found, group, clock, after, by_line = lines[0], [], [], '', 'curator', {}

    def add(r, ts, kind, **more):
        row = dict(id=short_id(r['uuid']), kind=kind, ts=ts, **more)
        found.append(row)
        return row
    for r in lines:
        ts, content = r['timestamp'], (r.get('message') or {}).get('content')
        clock = max(clock, ts)
        for call in [x for x in found[-40:] if x['kind'] == 'call' and 'took' not in x and (x not in group or r['type'] == 'user')]:
            call['took'] = round(max(0, seconds(ts) - seconds(call['ts'])), 1)
        if r['type'] == 'attachment':
            a, after = r['attachment'], 'curator'
            add(r, a.get('timestamp') or ts, 'curator', read=clock, via='queued', text=text_of(a.get('prompt')).strip())
        elif r['type'] == 'user' and isinstance(content, list) and content and content[0].get('type') == 'tool_result':
            if content[0].get('is_error') and by_line.get(r.get('parentUuid')):
                by_line[r['parentUuid']]['failed'] = 'refused' if r.get('toolDenialKind') else 'failed'
            for c, there, m in comments(content[0].get('content') or '', (r.get('toolUseResult') or {}).get('threads') or []):
                at, on = re.search(r'\[location\] (.*)', there), re.search(r'\[on text\] (.*)', there)
                body = re.sub(r'^      [0-9a-f]{8}\| ?', '', m.group(3), flags=re.M).strip()
                if body:
                    own = c.get('role') == 'assistant'
                    add(dict(uuid=c['id']), c['created_at'], 'coordinator' if own else 'curator', read=clock, via='page', thread=short_id(there[7:43]), text=body,
                        page=' | '.join(filter(None, [at and at.group(1)[:80], on and 'on: ' + on.group(1)[:240]])), **(dict(final=True, after='curator') if own else {}))
        elif r['type'] == 'user' and r is not first or r['type'] == 'user' and not part.startswith('clear'):
            text, sent, after = text_of(content).strip(), (r.get('workbench') or {}).get('sent') or [], 'curator'
            for n, (at, size) in enumerate(sent or [[ts, len(text)]], 1):
                row = add(r, at, 'curator', read=clock, via='typed', text=text[:size])
                row['id'] += '.%d' % n if len(sent) > 1 else ''
                text = text[size:].strip()
        elif r['type'] == 'assistant':
            for b in content:
                if b['type'] == 'text':
                    group.append(add(r, ts, 'coordinator', via='chat', text=b['text'].strip(), after=after))
                else:
                    tool, what = call_of(b['name'], b['input'])
                    group.append(add(r, ts, 'call', tool=tool, text=what, input={x: y for x, y in b['input'].items() if x != 'description'}))
                    if b['name'] in ('Agent', 'Task'):
                        group[-1]['worker'] = ' '.join(filter(None, (b['input'].get('subagent_type') or 'worker', b['input'].get('model'))))
                    by_line[r['uuid']] = group[-1]
            if 'usage' in r['message']:         # the last record of the answer
                calls = any(x['kind'] == 'call' for x in group)
                add(r, group[0]['ts'] if group else ts, 'answer', **tokens(r['message']['usage']), stop='tool_use' if calls else 'end_turn',
                    model=re.sub(r'^claude-', '', r['message'].get('model') or '?'), effort=r.get('effort'))
                for x in group:
                    x.update(answer=short_id(r['uuid']), **(dict(final=not calls) if x['kind'] == 'coordinator' else {}))
                group, after = [], after if calls else 'notice'
    return found


def rows_of(lines, session, part):
    """The rows of one part, in order of time; the first one opens it. Empty if nobody wrote anything in it."""
    first, found = lines[0], found_in(lines, part)
    trigger = (first.get('compactMetadata') or {}).get('trigger')
    if not any(x['kind'] in ('answer', 'curator') for x in found):
        return []
    # a comment that was sent to Claude can also reach the chat as a typed message
    typed = [x for x in found if x.get('via') == 'typed' and 'rtifact comment' in x['text']]
    found = [x for x in found if x.get('via') != 'page' or x['kind'] != 'curator' or not any(
        abs(seconds(x['ts']) - seconds(t['ts'])) < 900 and x['text'][:60] in t['text'] for t in typed)]
    name = short_id(first['uuid']) if part != 'start' else found[0]['id']
    out = [dict(id=name, kind='context', context=name, ts=first['timestamp'], session=short_id(session), part=part, text='an automatic compaction' if trigger == 'auto' else
                'a compaction by the curator' if trigger else 'a /clear' if part.startswith('clear') else 'a new session',
                **(dict(full=first['compactMetadata']['preTokens']) if (first.get('compactMetadata') or {}).get('preTokens') else {}))]
    block = None
    for x in sorted(found, key=lambda x: (x['ts'], x['kind'] != 'answer')):
        row = dict(id=x['id'], kind=x['kind'], context=name, **{y: z for y, z in x.items() if y not in ('id', 'kind') and z not in (None, '')})
        if row['kind'] == 'coordinator':
            row.setdefault('final', False)      # an answer that still goes on
            row.pop('read', None)
        if row['kind'] == 'call':
            if block is None:
                block = dict(id=row['id'], kind='work', context=name, ts=row['ts'])
                out.append(block)
            row['block'] = block['id']
        elif row['kind'] != 'answer' or row['stop'] != 'tool_use':
            block = None        # a message or a turn's end closes the block
        out.append(row)
    twice = [x for x, n in collections.Counter((r['kind'], r['id']) for r in out).items() if n > 1]
    if twice:
        raise SystemExit('workbench.py: two rows of one kind share an id: %s' % twice[:5])
    return out
