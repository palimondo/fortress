"""screens.py: the usage and context screens of the Claude app that the curator pastes into a message, for the lens "screens".

A screen has a fixed form, a heading and its numbers below it, so a script reads it. The form has changed since September, in the
order of its lines and in some words; read() knows all that the talk holds up to 25 December 2026. A line of the lens is one screen:

  id       of the message, whose time the conversation holds
  at       the range of characters in the message
  screen   what it is: "usage", the limits of the subscription; "context", how full the coordinator's context was; "credits", the
           money for use beyond the limits; "words", where the curator tells a percent of the weekly limit in a sentence
  session, all, fable     percent used, of the session of five hours, of the week for all models, and of Fable's own limit
  reset    when the week resets, as it stands there: "Fri 11:00"; session_reset for the session's
  offer    what the limits are multiplied by while an offer runs, and offer_until, as it stands there
  tokens, of, percent     of a context: how many it holds, of how many, and the percent if it is there
  balance, spend_limit    of credits, in euros

  python3 screens.py       prints the screens that it reads from the standard input
"""
import json
import re
import sys

HEAD = {'current session': 'session', 'all models': 'all', 'this week': 'all', 'fable only': 'fable', 'fable this week': 'fable', 'opus only': 'other',
        'sonnet only': 'other', 'context window': 'context', 'monthly spend limit': 'spend_limit', 'current balance': 'balance', 'usage credits': 'balance'}
PERCENT = re.compile(r'(\d+)\s?% ?used\b', re.I)
BARE = re.compile(r'\s*(\d+)\s?%\s*$')
TOKENS = re.compile(r'(\d+(?:[.,]\d+)?)\s?([KM]?) of (\d+(?:[.,]\d+)?)\s?([KM]) tokens', re.I)
RESET = re.compile(r'\bResets (.+?)\s*$')
OFFER = re.compile(r'(\d+)x usage until ([^•\n]*[^•\s])')
EURO = re.compile(r'^\s*€(\d+(?:[.,]\d+)?)')
# "Quota at 99% now", "All models quota is at 88%", "usage limit is at 94%"; not what is planned, nor the context or Fable's limit
WORDS = re.compile(r'\b(?:[Qq]uota|[Uu]sage limit|model weekly)\b(?: (?:is|still|currently|now|at|usage|limits?|already|again))*? (\d+)\s?%')
TOLD = re.compile(r'\bat (\d+)\s?% used on all models')
FREE = re.compile(r'(\d+)\s?% (?:All models usage quota still available|of your weekly limit is available)')
MANY = dict(K=1000, M=1000000)
FIELDS = dict(session='usage', all='usage', fable='usage')


def number(n, unit=''):
    return round(float(n.replace(',', '.')) * MANY.get(unit.upper(), 1), 2)


def heading(line):
    """The field that a heading opens, also where its number stands in the same line."""
    bare = re.sub(r'\s+[vV^]$', '', line.strip()).strip(' *:').lower()
    found = [x for x in HEAD if bare == x or bare.startswith(x + ' ') and re.search(r'\d\s?%|\d ?[km] of', bare)]
    return HEAD[max(found, key=len)] if found else None


def read(text):
    """The screens in a message, in their order."""
    out, new, head, began, place = [], {}, None, 0, 0

    def note(kind, at, **fields):
        """Fields of a screen of this kind; one that stands there already opens another screen."""
        s = new.get(kind)
        if s is None or any(x in s and x in ('session', 'all', 'fable', 'tokens', 'percent', 'balance') for x in fields):
            s = new[kind] = dict(at=list(at), screen=kind)
            out.append(s)
        s['at'] = [min(s['at'][0], at[0]), max(s['at'][1], at[1])]
        for x, y in fields.items():
            s.setdefault(x, y)

    for line in text.split('\n'):
        start, end, place = place, place + len(line.rstrip()), place + len(line) + 1
        if line.lstrip().startswith('>') or not line.strip():
            continue
        opened = heading(line)
        if opened:
            head, began = opened, start
        at = (began if head and start - began < 300 else start, end)
        t, p, r, o, e = TOKENS.search(line), PERCENT.search(line) or head and BARE.match(line), RESET.search(line), OFFER.search(line), EURO.match(line)
        if t:
            note('context', at if head == 'context' else (start, end), tokens=int(number(t[1], t[2] or 'K')), of=int(number(t[3], t[4])))
        if p and (head == 'context' or t):
            note('context', at if head == 'context' else (start, end), percent=int(p[1]))
        elif p and head in FIELDS:
            note('usage', at, **{head: int(p[1])})
        if o and head in ('all', 'fable'):
            note('usage', at, offer=int(o[1]), offer_until=o[2])
        if r and head in ('session', 'all'):
            note('usage', at, **{'session_reset' if head == 'session' else 'reset': r[1]})
        if e and head in ('balance', 'spend_limit'):
            note('credits', at, **{head: number(e[1])})
            head = None
    kept = [s for s in out if any(x in s for x in ('session', 'all', 'fable', 'tokens', 'balance', 'percent'))]
    if not any('all' in s for s in kept):
        for m, percent in [(m, int(m[1])) for x in (WORDS, TOLD) for m in x.finditer(text)] + [(m, 100 - int(m[1])) for m in FREE.finditer(text)]:
            line = text.rfind('\n', 0, m.start()) + 1
            if not text[line:].lstrip().startswith('>') and not re.search(r'[Cc]ontext|Fable', text[max(line, m.start() - 25):m.start()]):
                kept.append(dict(at=[m.start(), m.end()], screen='words', all=percent))
    return kept


if __name__ == '__main__':
    print('\n'.join(json.dumps(s) for s in read(sys.stdin.read())))
