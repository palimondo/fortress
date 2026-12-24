#!/usr/bin/env python3
"""skills-lint.py [--since REV] [--stats] [--sets NAMES] [--self-test] [FILE...]:
find the coordinator's agenda, and the slipped register, in the project skills.

The agenda sets and their scopes are the "Lint pattern list" of
explorations/reviews/skills-agenda-audit.md:

  fortress-repo and cloud-container, SKILL.md and parts: every set but sources;
  coordinator, SKILL.md and parts: handles (coordinator form), status, stale,
  toolpath;
  every references/sources.md: the sources set only.

The toolpath set flags the full path of facts-extract.sh: a part writes the
`$T` that fortress-repo's records.md defines, or an entry's number alone.

A file's skill is the folder after "skills/" in its path, so a copy made with
`git show REV:.claude/skills/...` into a folder of the same layout is linted
as the file it copies. A skill not named above takes every set.

The register set is the "Detector" of
explorations/reviews/register-regression-2026-12-08.md. It reads every
Markdown file but a sources.md, and only the sentences that are new since REV
(--since, default HEAD, so by default the lines not yet committed): a sentence
of a line added since REV that the file at REV does not hold. The file at REV
is the file's own path in its repository, else the skill part that it copies
(.claude/skills/<skill>/...); a file that neither holds is new, all of it.
The agenda sets read whole files, as before. The register markers, per
sentence, narrowed where the note's form fired on good text:

  so_open       the sentence opens with "So", "Thus" or "Hence" ("So is" and
                the like, meaning "also", left out);
  semicolon     a semicolon between two clauses that each have a verb, before
                any colon: not one that ends a list item, not one in a series;
  long25        over 25 words, a code span one word; a lead label ("Sonnet:")
                and each item of a series after a colon count apart, and the
                examples after "such as" do not count;
  clause_stack  two or more of as, unless, since, where, while, which, once,
                until, because, whether, except, though, although, whereas in
                one sentence or one item of a series; "which" only after a
                comma; as, since, until and once only before a verb ("as `x`
                says", not "as `x`" or "since launch"); "such as", "as well
                as", "as soon as", "so as" and "at once" left out;
  noun_of       a determiner, a noun of an act and "of", where the verb would
                do ("the reviews of plans", "no commit of its files"): the
                note's lexicon, less "call" and a few nouns that name no act;
  fragment      "No" or "Not" and a noun, and no verb of a short list.

A sentence is split at ".", "!" or "?" before a capital, after links, bold and
list marks are stripped. Headings, tables, comments, code blocks, the front
matter and glossary definitions (": ...") are not prose.

With no FILE, every file under the repository's .claude/skills/. Prints
`path:line: set: text` for each hit, the text clipped around the match
(register: `path:line: register: <marker>: [evidence] sentence`), and exits 1
if there is any. Patterns are case-insensitive unless they say (?-i:...).
ALLOW lists hits read and passed, by file, set and a substring of the line.

--sets NAMES   run only these sets, comma-separated (register alone for a
               writer's task file: --sets register).
--stats        no hits: for each file, the whole text and the text new since
               REV, its markers per 1,000 words and words per sentence, beside
               the ASD-STE100 pass's, and each marker's count. The rate counts
               the note's seven: the six markers above and the inanimate
               possessive. The possessive, nominal suffixes, ", not" and
               mid-sentence colons are counted here only, never as hits.
--self-test    the markers on the curator's examples and on text he praised.
"""
import difflib, os, re, subprocess, sys

HANDLES = [
    r"\bQ\d+(\.\d+)?\b",
    r"\bitems? (1\d|[2-9]\d|\d{3})[a-z]?\b",
    r"\b(climb )?batch(es)? \d+('s)?\b",
    r"\brung (?!-)[A-Z]\b|\brung's\b",
    r"\b(review|gather|coldread|delta-unfolded|review-routed|judge-review)\.\d+\b",
]
HANDLES_COORDINATOR = HANDLES[:3] + [r"\brung (?!-)[A-Z]\b"]
STATUS = [
    r"\b(pending|unanswered|not (yet )?answered|has not answered|awaiting|still open|leaves the question|to be applied)\b",
    r"\bdoes not yet say\b|\b(is|are) not yet (decided|known|answered)\b",
    r"\bthe default of (Q\d|item \d|way)|\bat (its|the) default\b|\bway \d+[a-z]?\b",
]
PROVENANCE = [
    r"\bcurator('s)? (decided|kept|chose|ruled|answered)\b",
    r"\bthe curator (gives|weighs|keeps)\b",
    r"\bcurator's (answer|decision|ruling|choice)\b",
    r"\bis a decision of the curator\b",
    r"\b(his|her) (answer|decision|word|go|review|choice)\b",
    r"\b(taken|decided|landed) on the recommendation\b",
    r"\baccepted (limit|default)\b",
    r"\b(listed|filed) for (his|the curator's) review\b",
    r"\bPavol\b",
]
AUTHORITY = [
    r"CLIMB-BATCH-\d+|(?-i:\bPLAN(\.md)?\b)|review-queue|held[- ]list|boot note|For Pavol",
    r'POSITIONS(\.md)?,? "',
    r"explorations/reviews/batch-\d+-review",
]
STALE = [
    r"\b(next|this|last|previous) batch\b",
    r"\b\d+ of the \d+\b",
    r"\bopen (ledger )?rows?\b",
    r"\bhas added (none|no|\d+)\b",
    r"\b\d+(\.\d+)?[KM] tokens\b",
    r"\bdistance (to the switch-over )?(is|fell|rose|of) \d",
]
STRUCTURE = [
    r"\bthe (gather|skeptic|judge|cold reader|commit stage)\b|\bmerged-diff review\b|\brung worker\b",
    r"climb-batch-workflow\.(js|md)",
    r"\bthe revival's batches\b",
    r"\bwhen the results land\b",
]
# The full path of the record's reader: a part writes `$T`, which records.md
# defines, or an entry's number alone.
TOOLPATH = [
    r"explorations/coordinator/tools/facts-extract\.sh",
]
SOURCES = [
    r"\b(unanswered|not (yet )?answered|has not answered|awaiting|still open|leaves the question|to be applied|next batch)\b|\bpending\b(?![- ](script-)?edit)",
]

def compiled(sets):
    return [(name, [re.compile(p, re.I) for p in pats]) for name, pats in sets]

EVERY = compiled([("handles", HANDLES), ("status", STATUS), ("provenance", PROVENANCE),
                  ("authority", AUTHORITY), ("stale", STALE), ("structure", STRUCTURE),
                  ("toolpath", TOOLPATH)])
COORDINATOR = compiled([("handles", HANDLES_COORDINATOR), ("status", STATUS), ("stale", STALE),
                        ("toolpath", TOOLPATH)])
SOURCES_ONLY = compiled([("sources", SOURCES)])

# Hits the audit read and passed: (path ending, set, substring of the line).
ALLOW = [
    ("fortress-repo/SKILL.md", "authority", "session upkeep (compaction, boot notes"),
    ("fortress-repo/references/records.md", "provenance", "needs the curator's decision"),
    ("coordinator/references/agents.md", "stale", "45K tokens"),
    ("coordinator/references/boot.md", "stale", "25K tokens"),
    ("coordinator/references/decisions.md", "stale", "the next batch"),
    # The lines that introduce the record's reader, and the shorthand's definition.
    ("fortress-repo/SKILL.md", "toolpath", "Read a slice of the record with"),
    ("coordinator/SKILL.md", "toolpath", "Search the record with"),
    ("fortress-repo/references/records.md", "toolpath", "T=explorations/coordinator/tools/facts-extract.sh"),
    # cloud-container's readers do not load records.md, so `$T` is not defined there.
    ("cloud-container/references/hooks.md", "toolpath", "#Three traps"),
]

REPO = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))

def skill_of(path):
    parts = os.path.normpath(path).split(os.sep)
    if "skills" in parts:
        i = len(parts) - 1 - parts[::-1].index("skills")
        if i + 1 < len(parts):
            return parts[i + 1]
    return None

def is_sources(path):
    parts = os.path.normpath(path).split(os.sep)
    return parts[-1] == "sources.md" and len(parts) > 1 and parts[-2] == "references"

def sets_for(path):
    if is_sources(path):
        return SOURCES_ONLY
    if skill_of(path) == "coordinator":
        return COORDINATOR
    return EVERY

def allowed(path, name, line):
    p = os.path.normpath(path).replace(os.sep, "/")
    return any(p.endswith(f) and name == s and sub in line for f, s, sub in ALLOW)

def clip(line, m, width=70):
    a, b = max(0, m.start() - width), min(len(line), m.end() + width)
    return ("..." if a else "") + line[a:b] + ("..." if b < len(line) else "")

def lint(path, lines, only):
    hits = []
    for n, line in enumerate(lines, 1):
        line = line.strip()
        for name, pats in sets_for(path):
            if only and name not in only or allowed(path, name, line):
                continue
            for pat in pats:
                for m in pat.finditer(line):
                    hits.append(f"{path}:{n}: {name}: {clip(line, m)}")
    return hits

# ---- The register set ------------------------------------------------------

CODE = re.compile(r"`[^`\n]*`")
PH = re.compile(r"\ue000(\d+)\ue001")              # a code span, kept aside
LINK = re.compile(r"!?\[([^\]]*)\]\([^)]*\)")
WORD = re.compile(r"\ue000\d+\ue001(?:'s)?|[A-Za-z][A-Za-z'\-]*|\d+(?:[.,]\d+)*")
END = re.compile(r"[.!?][\"')\]]*(?=\s+[A-Z\"'(\[\ue000])")
ABBR = re.compile(r"\b(e\.g|i\.e|etc|vs|cf|no)\.(?=\s)")
ITEM = re.compile(r"\s*([-*+]|\d+[.)])\s+")

def prose(lines):
    """{line number: the line's text} for its prose lines, stripped of list and quote marks."""
    out, fence, comment, front, items, code, blank = {}, None, False, False, None, None, True
    for n, raw in enumerate(lines, 1):
        line = raw.rstrip("\n").expandtabs(4)
        st = line.strip()
        if n == 1 and st == "---":
            front = True
            continue
        if front:
            front = st != "---"
            continue
        if comment:
            comment = "-->" not in st
            continue
        if fence:
            fence = None if st.startswith(fence) else fence
            continue
        if not st:
            blank = True
            continue
        indent = len(line) - len(line.lstrip(" "))
        m = ITEM.match(line)
        if re.match(r"```|~~~", st):
            fence, code = st[:3], None
        elif code is not None and indent >= code:
            pass
        elif m:
            items, code = m.end(), None
        elif blank and indent >= (items or 0) + 4:
            code = (items or 0) + 4
        else:
            code = None
            if indent == 0 and blank:
                items = None
        blank = False
        if fence or code is not None:
            continue
        if st.startswith("<!--"):
            comment = "-->" not in st
            continue
        if st.startswith(("#", "|", ": ")):
            continue
        out[n] = re.sub(r"^(>\s*)?([-*+]|\d+[.)])?\s*", "", st) if m or st.startswith(">") else st
    return out

def sentences(text):
    """The sentences of one prose line, each with its code spans kept aside as \\ue000N\\ue001."""
    spans = []
    def keep(m):
        spans.append(m.group(0))
        return "\ue000%d\ue001" % (len(spans) - 1)
    t = CODE.sub(keep, text)
    t = LINK.sub(r"\1", t).replace("**", "").replace("__", "")
    t = ABBR.sub(lambda m: m.group(0).replace(".", "\ue002"), t)
    out, a = [], 0
    for m in END.finditer(t):
        out.append(t[a:m.end()])
        a = m.end()
    out.append(t[a:])
    return [(s.strip().replace("\ue002", "."), spans) for s in out if s.strip()]

def shown(s, spans):
    return PH.sub(lambda m: spans[int(m.group(1))], s)

SUBORD = re.compile(r"\b(as|unless|since|where|while|which|once|until|because|whether|except|though|although|whereas)\b", re.I)
FIXED = re.compile(r"\b(such as|as well as|as soon as|so as|at once)\b", re.I)
# A word of these is a subordinator only before a clause with a verb: "as `x` says", not "as `x`" or "as a list".
NEEDS_VERB = {"as", "since", "until", "once"}
DET_OF = re.compile(r"\b(the|a|an|no|each|every|its|their|any|this|that|one|his)\s+([a-z]+)\s+of\b")
# Nouns that are the verb itself; nouns with a suffix of an act that name no act.
ZERO_NOUNS = set("""review reviews fetch fetches use uses read reads cut cuts fix fixes commit commits push pushes run
runs check checks rewrite rewrites change changes pass passes launch launches load loads search searches
query queries start edit edits install installs cost lack hold holds sort sorts split splits merge close return
returns ask asks reply replies fold folds catch match""".split())
STOP_NOM = set("""comment comments document documents environment environments argument arguments element elements
statement statements department moment moments instance instances sentence sentences reference references experience
evidence sequence sequences difference differences performance balance distance distances government licence license
audience presence absence question questions section sections function functions option options position positions
version versions session sessions expression expressions exception exceptions extension extensions declaration
declarations description descriptions specification specifications annotation annotations mention mentions condition
conditions action actions decision decisions essence sibling siblings string strings thing things setting settings
total totals interval intervals signal signals original originals literal literals terminal terminals structure
structures nature signature signatures feature features variance covariance contravariance intersection
intersections assumption assumptions binding bindings""".split())
NOM = re.compile(r"(tion|sion|ment|ance|ence|ing|al|ure)s?$")
DET = set("the a an no each every its their your his her our another own whose this that these those any one all".split())
ARTICLE = set("the a an no every its their your his her our another own whose one".split())   # never a subject
# The short list of verbs. A clause also has a verb if a word in -s takes an object ("causes it", "becomes an ask"),
# or, for a clause that gives an order, if its first word is a plain lowercase word ("; act on their summaries").
AUX = set("""is are was were be been being am has have had does do did can cannot could must may might will would
shall should needs need isn't aren't wasn't weren't hasn't haven't hadn't doesn't don't didn't can't couldn't
mustn't won't wouldn't shouldn't""".split())
VERBS = set("""act add apply ask become break bring build call carry catch cause change check choose close come
commit compile copy count cut decide define delete differ end fail fall fetch find fit fix follow get give go hold
keep know land lead leave let list load look make mark matter mean move name need open pass pay pick print push put
reach read remove report rest return run say see seem send set show split stand start state stay stop take tell
test touch try turn use wait want win work write""".split())
IRREG = set("""goes says holds keeps gives takes makes runs reads writes sets puts cuts gets comes leaves finds tells
shows knows means brings builds sends lands loads fails passes stops waits starts ends stays went made took gave
kept held left found told knew meant wrote built sent stood ran came""".split())
FINITE = AUX | IRREG | VERBS | {v + "s" for v in VERBS} | {v + "es" for v in VERBS} | \
    {v[:-1] + "ies" for v in VERBS if v.endswith("y")}
OBJECT = DET - {"that"} | set("it them you him her us what which how whether nothing something anything".split())
OBJECT_AFTER = re.compile(r"(?<!\bthe )(?<!\ba )\b[a-z]{2,}[^su's]s (%s)\b" % "|".join(sorted(OBJECT)))
FUNCTION = DET | OBJECT | set("""to of in on at by for with from into under over about after before between
through without within and or but nor if when where while as since until unless once because whether though
although so then also only not never here there who he she they we i""".split())
ANIMATE = set("""curator coordinator worker writer agent reader judge team user person he she pavol steele skeptic
planner reviewer author""".split())
NOM_VERBS = set("""implement increment document comment experiment supplement complement augment advance enhance
influence reference commence balance mention question function position condition section""".split())

HIT_MARKERS = ["so_open", "semicolon", "long25", "clause_stack", "noun_of", "fragment"]
STATS_MARKERS = ["possessive", "nominal", "not_contrast", "colon"]
RATE_MARKERS = HIT_MARKERS + ["possessive"]
# The ASD-STE100 pass, (markers per 1,000 words, words per sentence) by these markers: its new sentences in
# coordinator 7b434aae52, and in fortress-repo 075e55d447, c13db03228, 03449ec9f4, 8de47c11c9, 073d3f6070,
# 8f307941e5, fd02879ad2 and 24af7743b6, sources.md left out. The note's wider markers gave 20.7 and 24.4.
BASELINE = {"coordinator": (15.6, 11.7), "fortress-repo": (19.9, 12.3)}

def words(s):
    return WORD.findall(s)

def has_verb(text, order=False, base=True):
    """Whether a clause has a verb: one of the short list, not after an article or "to" (without base, not
    a plain form, which can be a noun: "a call"); a word in -s before its object; with order, a first word
    that can only be a verb of an order."""
    lw = [w.lower() for w in words(text)]
    for k, w in enumerate(lw):
        prev = lw[k - 1] if k else ""
        if w in FINITE and prev not in ARTICLE and prev not in ("to", "not") and (base or w not in VERBS):
            return True
    if OBJECT_AFTER.search(text.lower()):
        return True
    return bool(order and lw and lw[0] not in FUNCTION and re.fullmatch(r"[a-z]+", lw[0])
                and not re.search(r"(tion|sion|ment|ance|ence|ity|ness|ing|ed|s)$", lw[0]))

def parts(s):
    """A sentence's units: the text before a colon that a series of items after it follows, or a lead label of up to
    three words before a colon, stands apart, as does each item of the series."""
    i = s.find(":")
    if i >= 0 and ";" in s[i:]:
        return [s[:i]] + s[i + 1:].split(";")
    if i >= 0 and len(words(s[:i])) <= 3:
        return [s[:i], s[i + 1:]]
    return [s]

def subordinators(part):
    t = FIXED.sub(" ", part)
    out = []
    for m in SUBORD.finditer(t):
        w = m.group(1).lower()
        if w == "which" and not re.search(r",\s*$", t[:m.start()]):
            continue
        if w in NEEDS_VERB and not has_verb(re.split(r"[,;:()]|\b(?:that|which|who)\b", t[m.end():])[0], base=False):
            continue
        out.append(w)
    return out

def markers(s):
    """{marker: (count, evidence)} for one sentence, its code spans kept aside."""
    ws = words(s)
    lw = [w.lower() for w in ws]
    low = s.lower()
    r = {}
    if re.match(r"^(So|Thus|Hence)\b", s) and not (len(lw) > 1 and lw[0] == "so" and lw[1] in AUX):
        r["so_open"] = (1, ws[0])
    body = s.rstrip().rstrip(";")
    colon = body.find(":")
    segs = body.split(";")
    semis = sum(1 for k in range(len(segs) - 1)
                if (colon < 0 or colon > len(";".join(segs[:k + 1])))
                and has_verb(segs[k]) and has_verb(segs[k + 1], order=True))
    if semis:
        r["semicolon"] = (semis, "")
    longest = max(len(words(re.split(r"\bsuch as\b", p, flags=re.I)[0])) for p in parts(s))
    if longest > 25:
        r["long25"] = (1, "%d words" % longest)
    stack = max((subordinators(p) for p in parts(s)), key=len)
    if len(stack) >= 2:
        r["clause_stack"] = (1, ", ".join(stack))
    found = [m.group(0) for m in DET_OF.finditer(low)
             if m.group(2) in ZERO_NOUNS or NOM.search(m.group(2)) and m.group(2) not in STOP_NOM]
    if found:
        r["noun_of"] = (len(found), "; ".join(found))
    if len(ws) >= 3 and lw[0] in ("no", "not") and not re.match(r"^No,", s) and not s.rstrip().endswith(":") \
            and (lw[0] == "no" or lw[1] in DET or ws[1].startswith("\ue000")) \
            and not has_verb(s) and not any(w.endswith("ed") for w in lw):
        r["fragment"] = (1, "")
    poss = [m.group(1) for m in re.finditer(r"\b([A-Za-z][\w\-]*)'s\b", s) if m.group(1).lower() not in ANIMATE]
    if poss:
        r["possessive"] = (len(poss), "")
    nom = [w for w in lw if re.search(r"(tion|sion|ment|ance|ence)s?$", w) and len(w) > 6
           and w not in STOP_NOM and w.rstrip("s") not in NOM_VERBS]
    if nom:
        r["nominal"] = (len(nom), "")
    nc = len(re.findall(r",\s+not\s+(?!only\b|yet\b)", s))
    if nc:
        r["not_contrast"] = (nc, "")
    col = sum(1 for m in re.finditer(r":\s", s) if len(words(s[:m.start()])) >= 4)
    if col:
        r["colon"] = (col, "")
    return r

def git(cwd, *args):
    try:
        p = subprocess.run(["git", "-C", cwd] + list(args), capture_output=True, text=True, errors="replace")
    except OSError:
        return 1, ""
    return p.returncode, p.stdout

_tops = {}
def base_text(path, rev):
    """The text that the file had at rev: its own path in its repository, else the skill part that it copies."""
    real = os.path.realpath(path)
    d = os.path.dirname(real)
    if d not in _tops:
        rc, out = git(d, "rev-parse", "--show-toplevel")
        _tops[d] = os.path.realpath(out.strip()) if rc == 0 else None
    tops = [t for t in (_tops[d], REPO) if t]
    parts = real.split(os.sep)
    copied = None
    if "skills" in parts:
        i = len(parts) - 1 - parts[::-1].index("skills")
        copied = "/".join([".claude", "skills"] + parts[i + 1:])
    for top in tops:
        own = os.path.relpath(real, top).replace(os.sep, "/") if real.startswith(top + os.sep) else None
        for cand in (own, copied):
            if cand:
                rc, out = git(top, "show", "%s:%s" % (rev, cand))
                if rc == 0:
                    return out.splitlines()
    return []

def new_lines(base, lines):
    sm = difflib.SequenceMatcher(None, [l.rstrip("\n") for l in base], [l.rstrip("\n") for l in lines], autojunk=False)
    return {j + 1 for op, _, _, j1, j2 in sm.get_opcodes() if op in ("insert", "replace") for j in range(j1, j2)}

def register_sentences(lines, base):
    """[(line, sentence, spans, new)] for every prose sentence; new: on an added line and not in base."""
    old = {shown(s, sp) for t in prose(base).values() for s, sp in sentences(t)} if base is not None else set()
    added = new_lines(base or [], lines) if base is not None else set(range(1, len(lines) + 1))
    out = []
    for n, t in prose(lines).items():
        for s, sp in sentences(t):
            out.append((n, s, sp, n in added and shown(s, sp) not in old))
    return out

def register_hits(path, lines, sents):
    hits = []
    for n, s, sp, new in sents:
        if not new or allowed(path, "register", lines[n - 1].strip()):
            continue
        r = markers(s)
        for mk in HIT_MARKERS:
            if mk in r:
                text = shown(s, sp)
                text = text if len(text) <= 240 else text[:237] + "..."
                ev = r[mk][1]
                hits.append("%s:%d: register: %s: %s%s" % (path, n, mk, "[%s] " % ev if ev else "", text))
    return hits

def tally(sents):
    w = c = 0
    counts = dict.fromkeys(HIT_MARKERS + STATS_MARKERS, 0)
    for _, s, _, _ in sents:
        w += len(words(s))
        c += 1
        for mk, (k, _) in markers(s).items():
            counts[mk] += k
    return w, c, counts

def stats_line(label, sents, base):
    w, c, counts = tally(sents)
    if not c:
        return "%s: no sentences" % label
    rate = 1000.0 * sum(counts[m] for m in RATE_MARKERS) / max(w, 1)
    vs = " (pass %.1f, %.1f)" % base if base else ""
    return "%s: %d words, %d sentences; %.1f markers per 1,000 words, %.1f words per sentence%s; %s" % (
        label, w, c, rate, w / c, vs, ", ".join("%s %d" % (m, counts[m]) for m in HIT_MARKERS + STATS_MARKERS))

# ---- The self-test ---------------------------------------------------------

# The curator's two examples of the slipped register (bfbc8cf6a3, coordinator delegating.md and SKILL.md), and
# change 97's first text, before its rewrite in ASD-STE100, that he also called a Claudism (42b7d97c85, SKILL.md:81).
SLIPPED = [
    ("example 1, the commit bullet",
     "- No order to commit nothing. The worker commits and pushes its own report and work, as `fortress-repo`'s "
     "committing part says, unless the workflow that runs it or this skill sets who commits and pushes. So no "
     "commit of its files costs your context.",
     {"fragment", "so_open", "long25", "clause_stack", "noun_of"}),
    ("example 2, the context bullet",
     "- Keep your context for high-level decisions. Give workers the planning, the reviews of plans, the "
     "implementation and the verification, except a step that a part gives to you by name. Give them also "
     "exploration, tracing, transcripts, ledger rows, source and long reports, and act on their summaries.",
     {"noun_of"}),
    ("change 97's first text",
     "- Keep your context for high-level decisions. Have workers plan, review plans, implement, verify, explore, "
     "trace, and read transcripts, ledger rows, source and long reports; act on their summaries. Do yourself a step "
     "that this skill's reference files give you by name, such as the record's pass after a lone worker "
     "(`references/record.md`).",
     {"semicolon"}),
]
# Text he praised, at 1cca59c324: coordinator SKILL.md:81 (change 97), and in references/delegating.md the
# bullet on commits (change 102) and the tier map (change 101).
PRAISED = [
    ("SKILL.md:81",
     "- Keep your context for high-level decisions. Have workers plan, review plans, implement, verify, explore and "
     "trace. Have workers also read the transcripts, the ledger rows, the source code and the long reports. Act on "
     "their summaries. A reference file of this skill can name a step as yours. Do that step yourself. For example, "
     "when a worker outside a batch finishes, you run the pass over the record (`references/record.md`, \"The pass\")."),
    ("delegating.md, the bullet on commits",
     "- Do not tell the worker to commit nothing. The worker commits and pushes its own report and work, as "
     "`fortress-repo`'s `references/committing.md` says. If the workflow that runs the worker, or this skill, sets "
     "who commits and pushes, follow that setting. Committing and pushing are the most menial part of the work that "
     "you delegate. When you do them yourself, you waste your context and only add steps that can fail."),
    ("delegating.md, the tier map",
     "- Choose the tier by the task:\n"
     "  - Sonnet: make a small judgement on a small context, such as whether one hunk of a diff is right, or what "
     "one reference or one ledger row means; do archaeology; fetch exact words.\n"
     "  - Opus: turn evidence into a report; condense a long report into a summary, or into the exact quotes that "
     "you need."),
]

def self_test():
    bad = 0
    def fired(text):
        lines = (text + "\n").splitlines(True)
        return register_hits("t.md", lines, register_sentences(lines, None))
    for name, text, want in SLIPPED:
        got = {h.split(": ")[2] for h in fired(text)}
        ok = want <= got
        bad += not ok
        print("%s: slipped, %s: fires %s, wants %s" % ("ok" if ok else "FAIL", name, sorted(got), sorted(want)))
    for name, text in PRAISED:
        hits = fired(text)
        bad += bool(hits)
        print("%s: praised, %s: %d hits" % ("FAIL" if hits else "ok", name, len(hits)))
        for h in hits:
            print("    " + h)
    # Only new sentences: a line where one sentence changed shows that sentence alone.
    base = ["# T\n", "\n", "Keep it short. Run the test.\n"]
    cur = ["# T\n", "\n", "Keep it short. So run the test.\n"]
    got = [h.split(": ")[2] for h in register_hits("t.md", cur, register_sentences(cur, base))]
    ok = got == ["so_open"]
    bad += not ok
    print("%s: a changed line, its new sentence alone: %s" % ("ok" if ok else "FAIL", got))
    # A code span is one word, and its full stops split nothing.
    s = sentences("Run `a.b. C.d` and stop. Then wait.")
    ok = len(s) == 2 and len(words(s[0][0])) == 4
    bad += not ok
    print("%s: a code span, one word: %s" % ("ok" if ok else "FAIL", [shown(x, sp) for x, sp in s]))
    print("self-test: %s" % ("FAIL, %d" % bad if bad else "ok"))
    return 1 if bad else 0

# ---- Main ------------------------------------------------------------------

def main(argv):
    if any(a in ("-h", "--help") for a in argv):
        print(__doc__)
        return 0
    if "--self-test" in argv:
        return self_test()
    since, stats, only, files = "HEAD", False, None, []
    args = iter(argv)
    for a in args:
        if a == "--since":
            since = next(args, None)
        elif a.startswith("--since="):
            since = a.split("=", 1)[1]
        elif a == "--stats":
            stats = True
        elif a == "--sets":
            only = set(next(args, "").split(","))
        elif a.startswith("--sets="):
            only = set(a.split("=", 1)[1].split(","))
        elif a.startswith("--"):
            print("skills-lint.py: unknown option %s (--help)" % a, file=sys.stderr)
            return 2
        else:
            files.append(a)
    if not since or git(REPO, "rev-parse", "--verify", "--quiet", since + "^{commit}")[0]:
        print("skills-lint.py: --since needs a revision of %s: %r" % (REPO, since), file=sys.stderr)
        return 2
    if not files:
        files = [os.path.relpath(os.path.join(REPO, ".claude", "skills"))]
    paths = []
    for a in files:
        if os.path.isdir(a):
            paths += sorted(os.path.join(d, f) for d, _, fs in os.walk(a) for f in fs if not f.endswith(".pyc"))
        else:
            paths.append(a)
    hits, total = [], []
    for p in paths:
        with open(p, encoding="utf-8") as f:
            lines = f.readlines()
        reg = p.endswith(".md") and not is_sources(p) and (only is None or "register" in only)
        sents = register_sentences(lines, base_text(p, since)) if reg else []
        if stats:
            if reg:
                total += [x for x in sents if x[3]]
                b = BASELINE.get(skill_of(p))
                print(stats_line("%s, whole" % p, sents, b))
                print(stats_line("%s, new since %s" % (p, since), [x for x in sents if x[3]], b))
            continue
        hits += lint(p, lines, only) + register_hits(p, lines, sents)
    if stats:
        print(stats_line("all files, new since %s" % since, total, None))
        return 0
    for h in hits:
        print(h)
    return 1 if hits else 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
