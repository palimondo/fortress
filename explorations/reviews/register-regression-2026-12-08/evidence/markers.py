#!/usr/bin/env python3
"""Markers of the slipped register in Markdown skill text. No dependencies.

markers.py text FILE      -> per-sentence hits for a text file
import: sentences(lines), score(sentence) -> dict of marker counts
"""
import re, sys, json, os

AUX = set("""is are was were be been being am isn't aren't wasn't weren't has have had hasn't haven't hadn't
does do did doesn't don't didn't can cannot can't could couldn't must mustn't may might will won't would wouldn't
shall should shouldn't needs need""".split())
# irregular present forms and common verbs that the -s rule misses
IRREG = set("""goes says holds keeps gives takes makes runs reads writes sets puts cuts gets comes leaves finds
tells shows knows means brings builds sends spends lands loads fails passes stops waits starts ends stays""".split())
DET = set("""the a an no each every its their your his her our another own whose""".split())
STOP_NOM = set("""comment comments document documents environment environments argument arguments element elements
statement statements department moment moments instance instances sentence sentences reference references
experience evidence sequence sequences difference differences performance balance distance distances
government licence license audience presence absence question questions section sections function functions
option options position positions version versions session sessions expression expressions exception exceptions
extension extensions declaration declarations description descriptions specification specifications annotation annotations
mention mentions condition conditions action actions decision decisions""".split())
ZERO_NOUNS = set("""review reviews fetch fetches use uses read reads cut cuts fix fixes commit commits push pushes run runs
check checks rewrite rewrites change changes pass passes call calls launch launches load loads search searches
query queries start end edit edits install installs cost lack hold holds sort sorts split splits merge close
return returns ask asks reply replies fold folds catch match""".split())
SUBORD = re.compile(r"\b(as|unless|since|where|while|which|once|until|because|whether|except|though|although|whereas)\b", re.I)
ANIMATE = set("""curator coordinator worker writer agent reader judge team user person he she pavol steele
session's skeptic planner reviewer author""".split())

def verb_lexicon(texts):
    """Base forms of verbs: words after a modal, do/does/did not or to; the first word of an imperative
    sentence (followed by a determiner); an -s word after a subject pronoun or a code name."""
    base = set()
    modal = re.compile(r"\b(can|cannot|must|may|might|will|would|should|shall|could|does not|do not|did not|to)\s+([a-z]+)\b")
    imp = re.compile(r"(?:^|[.!?]\s+|^\s*[-*]\s+|^\s*\d+\.\s+)([A-Z][a-z]+)\s+(?:the|a|an|its|your|each|every|this|that|it|them|`)", re.M)
    subj = re.compile(r"(?:\b(?:it|they|you|we|he|she|which|who|already|also|only|then|now|still|never|always|often|first)|`[^`]*`)\s+([a-z]+?)(e?s)\b")
    for t in texts:
        lt = t.lower()
        for m in modal.finditer(lt):
            w = m.group(2)
            if w not in DET and w not in AUX and len(w) > 1:
                base.add(w)
        for m in imp.finditer(t):
            w = m.group(1).lower()
            if w not in DET and w not in AUX and w not in ("if", "when", "for", "in", "on", "at", "by", "with", "from", "after", "before", "once", "where", "while", "as", "since", "unless", "until", "every", "each", "only", "also", "then", "here", "there", "both", "not", "no", "never", "and", "or", "but", "so", "thus", "of", "into", "under", "over", "about", "between", "without", "within", "through", "like", "near", "per"):
                base.add(w)
        for m in subj.finditer(lt):
            base.add(m.group(1)); base.add(m.group(1) + m.group(2)[:-1])
    return base - NOTVERB

def finite_forms(base):
    f = set(AUX) | IRREG
    for b in base:
        f.add(b)
        f.add(b + "s"); f.add(b + "es")
        if b.endswith("y") and len(b) > 2 and b[-2] not in "aeiou":
            f.add(b[:-1] + "ies")
    return f

CODE = re.compile(r"`[^`]*`")
LINK = re.compile(r"\[([^\]]*)\]\([^)]*\)")
SPLIT = re.compile(r'(?<=[.!?])["\')\]]*\s+(?=[A-Z"`(\[*\'])')
WORD = re.compile(r"[A-Za-z][A-Za-z'\-]*|\d+(?:[.,]\d+)*")

def clean_line(line):
    s = line.rstrip("\n")
    st = s.strip()
    if not st or st.startswith("#") or st.startswith("|") or st.startswith("<!--") or st.startswith("```"):
        return None
    if re.match(r"^(name|description|---)\b", st):
        return None
    if st.startswith(": "):          # glossary definition, verbless by design
        return None
    st = re.sub(r"^(\s*[-*+]\s+|\s*\d+[.)]\s+|>\s*)", "", st)
    st = LINK.sub(r"\1", st)
    st = CODE.sub("CODE", st)
    st = st.replace("**", "").replace("__", "")
    return st

def sentences_of_line(line):
    st = clean_line(line)
    if st is None:
        return []
    # protect abbreviations
    st2 = re.sub(r"\b(e\.g|i\.e|etc|vs|cf|no)\.(?=\s)", lambda m: m.group(0).replace(".", "§"), st)
    out = []
    for s in SPLIT.split(st2):
        s = s.replace("§", ".").strip()
        if s:
            out.append(s)
    return out

def words(s):
    return WORD.findall(s)

def is_fragment(s, finite):
    ws = [w.lower() for w in words(s)]
    if len(ws) < 3 or s.rstrip().endswith(":"):
        return False
    if not re.match(r"^[A-Z\"]", s) or re.search(r"[=;{}\\]|\(\)", s) or s.rstrip('.').endswith('"'):
        return False
    head = s.split(":")[0] if ":" in s else None
    if head is not None and len(words(head)) <= 4:
        return False
    # a lead label such as "Marked:" or "Example:" before the sentence
    for i, w in enumerate(ws):
        prev = ws[i - 1] if i else ""
        if prev == "to":
            continue
        if prev in DET or prev.endswith("'s"):
            continue
        if w in finite:
            return False
    return True

def score(s, finite):
    ws = words(s)
    n = len(ws)
    low = s.lower()
    r = {}
    r["long25"] = 1 if n > 25 else 0
    r["so_open"] = 1 if re.match(r"^(So|Thus|Hence)\b", s) else 0
    r["semicolon"] = s.count(";")
    r["fragment"] = 1 if is_fragment(s, finite) else 0
    nounof = 0
    for m in re.finditer(r"\b(the|a|an|no|each|every|its|their|any|this|that|one|his)\s+([a-z]+)\s+of\b", low):
        w = m.group(2)
        if w in ZERO_NOUNS or (re.search(r"(tion|sion|ment|ance|ence|ing|al|ure)s?$", w) and w not in STOP_NOM):
            nounof += 1
    r["noun_of"] = nounof
    nom = 0
    for w in ws:
        lw = w.lower()
        if re.search(r"(tion|sion|ment|ance|ence)s?$", lw) and lw not in STOP_NOM and len(lw) > 6 and lw not in BASE:
            nom += 1
    r["nominal"] = nom
    r["not_contrast"] = len(re.findall(r",\s+not\s+(?!only\b|yet\b)", s))
    poss = 0
    for m in re.finditer(r"\b([A-Za-z][\w\-]*)'s\b", s):
        if m.group(1).lower() not in ANIMATE and m.group(1) != "CODE":
            poss += 1
    r["possessive"] = poss
    s_cs = re.sub(r"\b(such as|as well as|as soon as|so as)\b", "", s, flags=re.I)
    r["clause_stack"] = 1 if len(SUBORD.findall(s_cs)) >= 2 else 0
    # a colon inside a sentence, after at least four words of it
    col = 0
    for m in re.finditer(r":\s", s):
        if len(words(s[:m.start()])) >= 4:
            col += 1
    r["colon"] = col
    r["_words"] = n
    return r

MARKERS = ["fragment", "so_open", "semicolon", "long25", "noun_of", "nominal", "not_contrast", "possessive", "clause_stack", "colon"]

NOTVERB = set("nothing something anything everything none it them all one ones this that these those there here which what who to of in on at by for with from and or but as if so not no nor than then also only".split())
BASE = set("implement increment document comment experiment supplement complement augment advance enhance influence reference commence balance mention question function position condition section".split())
def lexicon_from_repo(paths):
    texts = []
    for p in paths:
        try:
            texts.append(open(p, encoding="utf-8").read())
        except Exception:
            pass
    BASE.update(verb_lexicon(texts))
    return finite_forms(BASE)

if __name__ == "__main__":
    pass
