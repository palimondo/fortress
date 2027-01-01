"""words.py: writes ../01-his-words.md. Each quotation is looked up in the message that it names, and one that does not
stand there word for word stops the script. The size of the context is the whole input of the coordinator's last answer
before the message (workbench.states). The lines "Before" and "Answer" are the words of this study, except in quotes."""
import os, re, sys
sys.path.insert(0, '/home/user/fortress/.claude/skills/coordinator/scripts')
import workbench as w

E = []          # (part, id, [quotes], before, answer)
part = ''
def P(t):
    global part
    part = t
def e(i, quotes, before='', answer=''):
    E.append((part, i, quotes if isinstance(quotes, list) else [quotes], before, answer))

P('August: both ends seen within a week')
e('78a34778', "it looks like you are compacting quite often, which seems like a failure to use delegation to workers for keep your session context for high level coordination work", 'The app compacted by itself near 143K.', 'A scout was sent for the facts.')
e('79c0ba90', 'You have forgot our operating procedures do to repeated compactions!', '', 'A scout was sent for the protocol.')
e('15184110', ["I hate you losing half of our agree done. Things and also contact so quickly. I'm I'm raising the auto compact limit to one million, but I I set it up to two hundred k so to to avoid your dump zone, but I don't know what's worse. It is your dumb or you are amnesiac."], 'Another compaction had just passed.', 'On line breaks in commit messages. Not one word on this.')
e('54395b4a', "I'd like to come back to you so that you can attempt to do this in your optimal reasoning constellation? Because I worry you are... your contact is too large, and you are not at your optimal performance.", 'The first context that grew past 200K, a day after the limit went up.', 'A handover was written, and he compacted.')

P('September: the name becomes a working rule')
e('61399180', 'Or let that worker prepare it for you, if the issue is that you are already overwhelmed… what is your current context length length?', 'The coordinator had run a batch without the design that the two had prepared.', '"That\'s roughly 90–120k tokens" and "context pressure is not the explanation for the two failures" (`2c362075`). The context held 206K. When he sent the true number: "So context has never been a factor in anything that went wrong here" (`b208c7d0`).')
e('be40d9ec', 'Well, no pressure except the dump zone. Dumb. As in stupid.', 'The coordinator had said that nothing forces a compaction, the context being at 40 %.', '"the dumb zone is the pressure, quality falling as the window fills, and that is a real reason to compact early rather than late" (`f285af47`).')
e('bdae94ab', "I think like your brain is rotted from, from the boot up process where you listed a bunch of files. You, you sound like an idiot savant.", 'Seven open items in internal names. A boot had listed whole directories.', '"The listing at boot did not change what I know, but the writing after it was bad."')
e('2774c60b', 'Please be ultra careful as you are loading your protocol to protect your context window from accidental pollution by large directory listings!')
e('e69aa7fe', 'This is all a context management issue. Deficiencies in your memory system. Your amnesiac nature.', 'The coordinator had said that nobody had priced a step that had been priced.')
e('2e733651', "I think we have arrived at your dumb zone. I don’t trust your judgement at all on this. I want to hear what fresh Fable has to say on this.", 'The coordinator had taken back its own recommendation within minutes.', 'A fresh worker got the question without the coordinator\'s answers.')
e('3f5f3a3a', 'I think part of our success was that the boot up gave full context to session coordinator and I did not have to act as projects memory and Claude reminder. I’m am fine with paying 125k in each session for that peace of mind.')
e('be47e002', "250k after boot up is too much, I said in the post-mortem I want quality and am willing to pay for it. But I am also aware of model’s dumb zone when the context is too large.")
e('d14d75be', 'I see that your context is 500k so probably you are deep in your dump zone so maybe I should compact you now maybe we should discuss this in a fresh session', 'The coordinator had split one question into pieces and recommended to wait.', '"You\'re right, and I was wrong", and "At 490K my context is too full".')
e('ee36e2da', "probably your context being full to 627,000 tokens might be affecting your attention. So that could explain why you haven't noticed the cleanup efforts, weak results as a red flag.", 'The coordinator had passed on a weak result as done.', 'Six hours later, of itself: "my attention was already slipping this morning" (`6b4232ce`).')

P('October: he tests it, and builds on it')
e('6afcef58', ['Pre-compaction, you were around 600 or 700 tokens into your context window. And your coordinator knowledge probably encumbered your writing skills.', 'I want to have a backup plan that you keep a writer sub-agent on the side and you task it from a clean context'], 'Before that compaction the coordinator itself had written: "my context is heavy and the wording slips show it" (`a1c02a5f`).', '"My overfull context hurt my writing before the compaction."')
e('2297c509', 'Okay, I think you are neck deep in the dump zone, which explains why I have to point out the obvious. Get ready to be compacted.')
e('6349b0c7', "I know your context is very much full. You are at 759K.", '', 'In the evening: "I can\'t see my own degradation from inside, and I won\'t guess at it" (`a1dfea0a`).')
e('3d8da3e2', ['Like, is this because it was sitting in, in a full context? Then I asked you to persist everything. I rebooted your context and the essence got lost. Is that it? Is the compaction what\'s biting us?'], 'A rewrite had cut nothing, because the measure had dropped out of the brief.', '"Neither by itself." The measure had been weakened four times, once at 400K and then on fresh boots.')
e('85818fdb', ['Your context window is at 537k. I’m going to strobe your 💩 performance in communicating and explaining this ask to you being deep in your dumb zone. Please launch a fresh Opus worker and a fresh Fable worker'], 'Three attempts to explain one question, none understood.')
e('1b3f4f92', 'it will not be a blind test of their ability to express it, which is the point which I\'m testing whether your context length is the cause of the problem or whether it\'s how the position is framed', 'The coordinator had given the fresh workers its own failed attempts.', 'A third worker got only the first situation.')
e('1920fbf4', ['by a separate worker with small fresh context — not the coordinator in the dumb zone!', 'You claiming they agreed puts you into dumb zone. I don’t need the gaslighting.'], 'The three drafts were back, and the coordinator (386K) said that two of them agreed.')
e('94851b1f', 'I got three attempts to explain this from the agent that was overwhelmed with long context, and then I asked for three fresh agents with low context.', 'After a light boot (160K) the coordinator had corrected his reading, and he thanked it for that.')
e('c8a9904c', "Feels like anything you tell me right now wouldn't be your best judgment. So how about you hold this question for me and we do another light boot after compaction?")
e('015ee3c3', "Oh my god, you are 579k of in your context window. I feel like you are deep in the dumb zone. Run the archaeology for what I said.", 'The coordinator had put to him again what he had settled five hours before.', '"I re-asked it by mistake. You weren\'t wrong."')
e('1d03c2c8', "I don't think it's the problem of the system. I am currently blaming you to be in the dumb zone with a full context, unable to speak in a clear register. You are slipping into the agentic shorthand again.")
e('947e18a7', 'What was your context length at the time you made the critical mistakes? Were you in the dump zone?', 'The coordinator had listed what went wrong with the thirteen texts.', '"Yes. The two decisions that started this were made at the largest context of that stretch": 685K and 714K (`678d2547`).')
e('71c2c4e7', "I was aware of the full context of the model. I didn't want that model to dabble in the positions writing itself, because I knew it was already compromised.")
e('4a6c8b40', 'Is this a failure of large context where those nuanced rules about you helping me as executive assistants to guide a project were simply too weak a signal given the direct words of mine in the prompt?', '', '"It is a rule that loses to a concrete instruction when the context is full or a fresh boot inherits a plan marked \'already approved\'" (`a589ee7a`).')
e('a58f67bc', "Because I think we were doing very well at the beginning. You were delegating tasks and the context window growth was very well managed.", '', '')

P('November: rules fade, and he becomes the reminder')
e('4cc2dbb6', "I don't think this is a good way to write skills, because those instructions get lost in a full context.")
e('3a295779', ["do you think you are at your best at 546k context window? Like, I would have expected you to say something like, now is a good time to compact the session"], '', '"At 542K I should have said so myself."')
e('db0dde70', "after the full boot, we were at 503K in your context window, 50% used just by booting up.")
e('1788404b', 'how can we make sure that you are on top of your game when you are asking me these questions?', 'At 629K the coordinator was putting the numeral design to him, seven questions in a row.', 'It took up another sentence of his and went on with the next question. That evening\'s design was then corrupted in the brief.')
e('6ab882a7', 'Is this like the lost in the middle issue? Like your 1 million contact window, you are simply in the dump zone right now?', 'The coordinator had asked him again what he had said the evening before.', '"Partly yes" and "A full context makes that lazier move likelier, because checking costs more, but it was still a choice" (`6864fef4`).')
e('eff7ddf1', ["always the model went back and found my original intended meaning, but I was always functioning as a reminder. So I believe, like, it is problem of attention in large context windows, and the solution is not just a cold read, it is reminder to recover the meaning that is already in context, but the model is not attending to it correctly."])
e('4334c3a4', "You're booted light, context at 428k, which should not make you this dumb…", 'Against his own account: he says that the size does not explain this one.', '"The context size is not the cause. Nothing was pushed out at 428K. The text was never loaded" (`3be592a4`).')
e('f9d64848', "You are so deep into the dump zone. You should report it. Like, I'm sorry, my context is overflowing, and I am dumb as a rock.", 'The coordinator had put settled decisions to him as open.', '"It\'s about 709K, deep past where I work well" (`29cd6739`).')
e('bdeeae8b', 'Are you dumb? Is this because your context is at 678k?', '', 'The mistake was mended, the question not answered.')
e('2340c6c1', "I worry that your context will be full and you mess up because you will be in the dump zone, and the compaction will run.")
e('ce906a28', "when we load it in full, it takes over 500,000 of your context window, and then you are in a dump region and we have a problem. But on the other hand, like I dislike the way you usually work. Like when you launch, every worker needs to reestablish its own context by searching and grabbing stuff")
e('257d89c6', "simply the model with that much context preloaded is overwhelmed and already in a dump zone. Like, even though you theoretically support 1 million context, the skill is simply too large.", '', '"By your own measure I am now well inside the zone where my work gets worse, and you should weigh what I say accordingly" (`ebc7f96c`).')

P('December: he says what it is, and asks for the data')
e('9d987a4c', "You are at 582K in your context, not exactly your prime thinking region. I worry you are in a dump zone again and we'll lose the nuance of the discussions that we are currently in.")
e('6411d734', 'I need you fresh and intelligent out of the dump zone?')
e('0bb7e2b3', 'It is a common failure mode of LLM so deep in a large context that you forget some nuance.', '', 'The sweep found something that it had called queued and had queued nowhere, the third such case of the day (`6ee24d08`).')
e('011454eb', 'That seems wrong. Are you in the dumb zone of your context window?', 'A wrong place in the talk.', '"And your \'dumb zone\' jab caught something real": it had written times by feeling all afternoon (`88a83a38`).')
e('9ea9c86c', 'I think you are so deep in a dumb zone that I need to clear or compact you soon. Like, your last response is a lot of filler and no signal.')
e('6b9883b0', 'You piss me off again. Probable cause:', 'He pasted the usage screen: 577.4K.', '"Tonight\'s errors are the kind a 577K context makes", with four of them named (`3651fbc4`).')
e('2fc9b2cc', ["what I'm worried is about how you as coordinator are having trouble to follow instructions deep into your context. Like, for example, now we are at 501K, and I suspect that this is past your prime ability.", 'I believe you were pre-trained with context length. Under 200,000, and then this million token window is done as a post-training step', "we should do some review where I am accusing you of being in a dumb zone and then angrily compacting. And those compactions usually lose important details from the record. We several times had to recover them from context.", 'this should be done based on data, and we should go back at least a few months to see how this occurred and whether we can go and analyze what is dropped from the promises'], 'The longest word of his on it.', '"I can\'t judge my own decline. The data can: count your rebukes and my faults by context size, across the months of transcripts, and compare what each compaction dropped with what we later had to recover" (`66d2936a`). It then asked his yes for another test.')
e('2ba02937', ['write this down for later investigation, like what your context size was at this moment, whether these skills were in your context', 'So these are failures of instruction following. And you clearly can do this if I point you to it.'], 'He had won a bet of a dollar that the rule stood in the skill.', '"The text was there and I could recall it, but I didn\'t consult it" (`59cb52fe`).')
e('266258b7', 'you keep making the same mistakes over and over again. Is this instruction following caused by my skills prompts, or is this how you were reinforcement learning trained?')
e('fd4070f2', ['Nothing saves the extra work. It is your nature of how you split yourself and work.'], 'On the clone: the work costs the same, and only the answer settles.')
e('fcf4ab7b', 'I think you should get a compaction now because you are really stupid in the dumb zone.')
e('1ebcd944', "I'm officially declaring you to be in the dump zone, and you need to compact. I'm not talking to you anymore. This is a waste of my time.")
e('ef5c212a', ["This is the pattern that I'm always seeing towards the long context sessions, that you are giving me perfectly aligned answers in the chat, reflecting back what I want to hear, and then when I tell you to go and implement it, it falls completely apart.", 'And this is why we are doing this correlation between the context length and your ability to follow instructions correctly.'], '', 'It was written into the plan as a third study, with a script that "adds how full my context was" (`d52eb977`).')
e('5b2593c6', ['we should check documentation for the reasons they lowered the defaults. I guess my dumb zone accusations are vindicated?'], 'Newer versions of the app compact near 400K by themselves.', 'The count was started 35 seconds later (`b0bcfd81`).')
e('97663946', ["I would very much like to talk to you in fresher contexts. But we've been through several designs where you were proposing that you will search this or search that before you answer, and you never do. So my remedy was always to load your context with more than necessary as a coordinator"])
e('7ae47682', "Separate worker with a fresher context without the burden of all the facts and positions.")
e('c572ee8a', ["I'm gonna count it as your context being at 636K. Okay? And you will next time swear that the long context doesn't affect your reasoning, as you always do."], 'The coordinator had asked for a yes that he had just given.', '"And I won\'t swear anything about the long context."')
e('0da5bc28', ['make me talk to a model that is in an exhausted context and does not do what I tell it to do, because you are probably confused from all those facts. You have serious instruction following issues.'])
e('e4a4550f', "Who's doing the editorializing here?", 'The count of 25 December stood as a rejoinder in an account of September.')
e('1ffdcf07', "I guess you're in a dumb zone again. Persist what needs it, we should compact")
e('85dba6e7', "You are at 459k of your context, and I start to feel you are dumb again.")

P('The night to 1 January: the other end')
e('83f5b8f4', "Since I hope you're not in the dumb zone, let's brainstorm good name")
e('a047223c', "See, when you are not in the dumb zone with overloaded context, you're showing very good situational awareness.")
e('c9e4f9b7', 'Good job! I like you with fresh context and diligent cloning. This is fun collaboration.', '', 'Half an hour later, at 272K: "One finding goes against what we both like to believe" (`76d3f287`).')
e('d4fb5dd4', 'Shall we compact and continue after light boot, in the diligent cloning regime?')
e('aa4bb2fe', "You repeatedly keep gaslighting me about this.")

def model(m):
    """The tier and its version, as the repository's texts name a model: 'Fable 5.1'."""
    tier, *n = (m or 'unknown').replace('claude-', '').split('-')
    return ' '.join([tier.capitalize(), '.'.join(n)]).strip()


def flat(t):
    return re.sub(r'\s+', ' ', t)

def main():
    found, every = {}, []
    for c in w.load('2026-08-01', 'now'):
        for r, s in w.states(c):
            if r['kind'] in ('curator', 'coordinator'):
                d = dict(ts=r['ts'], full=s['full'], model=s['model'], text=r['text'], id=r['id'], who=r['kind'])
                every.append(d)
                found.setdefault(r['id'], d)
    def get(i):
        hits = [v for k, v in found.items() if k.startswith(i)]
        assert hits, i
        return hits
    told = ' '.join(flat(d['text']) for d in every if d['who'] == 'coordinator').replace('**', '')
    out, last = [], ''
    for part, i, quotes, before, answer in E:
        hit = [h for h in get(i) if all(flat(q) in flat(h['text']) for q in quotes)]
        if not hit:
            sys.exit('not word for word: %s %s' % (i, [q for q in quotes if not any(flat(q) in flat(h['text']) for h in get(i))]))
        for q in re.findall(r'"([^"]{12,})"', before + ' ' + answer):
            if flat(q).rstrip('.,') not in told:
                print('not the coordinator\'s words:', i, q[:90])
        h = hit[0]
        if part != last:
            out.append('\n## %s\n' % part)
            last = part
        full = '%dK' % round(h['full'] / 1000) if h['full'] else 'just compacted'
        out.append('**%s UTC, %s** (`%s`, %s)\n' % (h['ts'][:16].replace('T', ' '), full, h['id'], model(h['model'])))
        out += ['> %s\n' % q for q in quotes]
        if before:
            out.append('- Before: %s' % before)
        if answer:
            out.append('- Answer: %s' % answer)
        out.append('')
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, 'words-head.md')) as f:
        head = f.read()
    with open(os.path.join(here, '..', '01-his-words.md'), 'w') as f:
        f.write(head + '\n'.join(out).rstrip() + '\n')
    print(len(E), 'places')

main()
