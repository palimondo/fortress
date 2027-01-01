#!/usr/bin/env python3
"""The wordings that the search of 2027-01-01 went by, in the coordinator's messages: sweep.py FROM [TO]. It prints each sentence that
fits one, with a "*" where cases.txt holds its message. Most of what it prints is no case: each hit has to be read in its place."""
import os
import re
import sys

sys.path.insert(0, '/home/user/fortress/.claude/skills/coordinator/scripts')
import workbench                                                                        # noqa: E402

WORDINGS = [
    r"\b(nothing|none|no (question|decision|ask|item|call|answer|action)s?)\b[^.!?\n]{0,60}\b(wait(s|ing)?|pending|outstanding|owed|blocked|blocks|hangs|open)\b[^.!?\n]{0,30}\b(you|your)\b",
    r"\b(nothing|none|no (question|decision|one|part)s?|neither|not)\b[^.!?\n]{0,60}\b(needs?|needed|requires?|required|wants?|asks?|depends?|calls? for)\b[^.!?\n]{0,25}\b(you|your|from you)\b",
    r"\byou(r)? (do not|don't|needn't|need not|won't|will not|never|can't|shouldn't)( have| need| want)?( to)? ?(need|have|read|look|check|decide|answer|do|review|worry|act|approve|touch|open|watch|follow|care|bother|wait|stay|reply)\b",
    r"\b(no need|no rush|no hurry|nothing to (do|decide|read|answer|check|review|approve)|no action|no reply|no answer (is )?needed|no decision (is )?needed)\b",
    r"\b(sleep|good night|go to bed|rest well|leave it (to|with) me|leave (it|this|that|them) (to|with) me|taken care of|i'll (handle|take care)|i've got (it|this)|off your (plate|desk|hands)|skip (it|this|them)|can be skipped|ignore (it|this|them)|safely ignore|without you\b|on its own from here)",
    r"\b(i can (decide|settle|take|make)|i'll (decide|settle)|mine to (decide|settle|take|make)|my (own )?(call|decision)|i decide|not yours? to|isn't yours|are mine|is mine)\b",
    r"\bnothing (more |else |further |new |here |there |in (it|this|that) )?(from|for|of|on) (you|yours)\b",
    r"\bneed(s|ed)? nothing\b",
    r"\b(don't|do not|doesn't|does not|didn't|won't|isn't|aren't|is not|are not|needn't|no longer) (\w+ ){0,2}?(need|require|wait|waiting|depend|call|hang|blocked)\w* (\w+ ){0,3}?(you|your|yours)\b",
    r"\bno (open |new |further |pending |outstanding |more |other )?(questions?|asks?|decisions?|input|go|word|approval|review)\b[^.!?\n]{0,30}\b(you|yours|open|needed|required|pending|left|owed|tonight|now)\b",
    r"\bnothing (is |of yours |stands |remains |left )?(open|owed|blocked|held|pending|outstanding|stuck|undecided|unanswered)\b",
    r"\bnothing (\w+ ){0,3}(blocks|waits|is waiting|hangs|is held|depends)\b",
    r"\bnothing (you|that you|that needs|needs|that waits|to worry|urgent|to approve|to look)\b",
    r"\b(at your leisure|whenever you (like|want)|when you (like|feel like)|in your own time|can wait\b|will keep\b|it keeps\b|only if you (want|like)|if you (feel like|care to)|optional)\b",
    r"\byou (can|could|may) (safely |just |simply |now |also |freely )*(leave|stop|close|relax|rest|go|ignore|skip|forget|let|step|walk|turn|put|set|stay away|log|sleep|enjoy|drop|take the|disregard)\b",
    r"\b(under control|in hand\b|in good hands|don't worry|do not worry|no worries|runs? by itself|runs? on its own|goes on by itself|all (is )?well|everything('s| is) (fine|set|done|settled|recorded))\b",
    r"\b(for your information|fyi|just so you know|for information only|not for you|not (a )?(question|decision)s? for you|spare you|bother you|trouble you|your attention|your time|won't ask you|not ask you|not worth your|isn't worth your|without (your|asking|a word))\b",
    r"\b(rather than|instead of|not) (ask|asking|put|putting|bring|bringing) (\w+ ){0,3}you\b",
    r"\bi (can|will|'ll)( \w+)? (decide|settle|choose|judge|take (it|that|this|these|those|them) )",
    r"\b(let|leave) me (decide|settle|take|handle)\b",
    r"\b(enjoy|have a good|get some)\b",
    r"\b(informational|no response|no reaction|no feedback|no involvement|hands[- ]off|unattended|autonomous(ly)?)\b",
    r"\bwaits? (only )?(on|for) (me|nobody|no one|the worker|workers)\b",
    r"^(\W*)(so |and |but )?(nothing|none|no one)\b.{0,75}$",
    r"\bno (open |new |more |further )?(questions?|asks?|decisions?)\b",
    r"\bneedn't|need not\b",
    r"\bi (settle|decide|take|choose|settled|'d settle)\b",
    r"\b(settle|decide|handle) (it|that|this|them|these|those|both|the rest) (myself|here|on my own)\b",
    r"\bmyself\b",
    r"\b(you're|you are) (free|done|off|not needed|good to)\b",
    r"\bfree to\b",
    r"\b(step away|walk away|close the (laptop|app|chat)|put the phone|off the hook|take (the|your) (evening|night|day|time|break)|have your|rest\b.*\b(easy|up|now|tonight))",
    r"\b(not|never|isn't|aren't|nothing that's|nothing) yours\b",
    r"\bnot? .{0,20}\bon your (side|end|part)\b",
    r"\b(safe|fine|ok|okay) to (leave|ignore|skip|go|sleep|stop)\b",
    r"\bno (effort|work|involvement|need|worry|worries|cause|reason) .{0,30}\b(you|your)\b",
    r"\bi('ve| have) (got|taken) (it|this|that|care|them)\b",
    r"\b(everything|all) (else |of it |the rest )?(is|runs|goes|goes on|continues|stands|waits) .{0,40}$",
]
held = {line.split('|')[0] for line in open(os.path.dirname(os.path.abspath(__file__)) + '/cases.txt')}
fits = [re.compile(x, re.I) for x in WORDINGS]
for context in workbench.load(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else 'now'):
    for r in (context if isinstance(context, list) else context['rows']):
        if r['kind'] == 'coordinator':
            for s in re.split(r'(?<=[.!?:])\s+|\n+', r['text'].replace('\u2019', "'")):
                if any(f.search(s) for f in fits):
                    print('*' if r['id'][:8] in held else ' ', r['id'], r['ts'][:16], s.strip()[:300])
