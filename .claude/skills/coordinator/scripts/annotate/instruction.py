"""instruction.py: what a reader is told, by SCHEME.md: the first go over the talk, the later goes over the points. marker.py puts the
text in and checks the answers. The examples here are invented, so that none gives away a stretch of the pilot. Whoever changes a
value changes SCHEME.md too; test_marks.py compares the names."""

ACTS = ('retract', 'accept', 'answer', 'question', 'request', 'suggest', 'reject', 'offer', 'promise', 'decide', 'inform')
DONE = 'executionPositive'
MEANT = ('conditional', 'uncertain', 'negative', 'standing', 'deferred')
ACROSS = ('autoNegative', 'autoPositive', 'alloPositive', 'alloNegative', 'feedbackElicitation')
LINKS = ('to', 'restates', 'replaces', 'retracts')
CLAIMS = ('direct', 'quotative', 'inferential', 'memory')
HELD = ('quotative',)          # of the claims: two readers did not agree on the others, which stay in the question so that each point has its place
ASKED = ('asked', 'own')        # tried in the pilot and fallen under its bar; no reading asks it

WHO = '''The curator directs the work and dictates on a phone, so words can be garbled. The coordinator is the AI session that plans, talks to the curator and briefs other agents, the workers.'''
ABOUT = '''%s a stretch of the conversation between two people who revive a programming language, Fortress. ''' + WHO + '''

A line that starts with "§" was written by a script: the number of the line, who speaks, and the time since the text opened. "curator" and "coordinator": the words below it are theirs, whole. "work": what the coordinator's tools did in between, in its own few words. "queued": written while the coordinator was at work, so the texts right after it may not know it yet. "interim": said between two calls. "after notice": no message came before it, a worker had ended. "page": a comment on a page, with the number of its thread; "at" and "on" name the passage it was put on. Lines after ">" are quoted; the script says from which line they come, or from which text B1, B2 before this stretch.
'''
TASK = '''Mark this conversation for an index. Scripts will answer questions such as "what do you still owe me?" from your lines alone, so what you leave out is lost. You answer with lines, each a JSON list, and with nothing else.
%(lead)s
**What gets a line.** A point is one thing that goes its own way from here on. The scripts follow each point alone: was it answered, done, refused, does it still hold? What lies inside another point shares that one's end: once a question counts as answered, the idea or the second question in the same line counts as dealt with too, and nobody ever looks for it again. So the test for one point or two is always this: **could the one be settled while the other still waits, or still holds? Then they are two,** however close they stand, and whoever speaks. In doubt they are two: a line too many costs a look, a thing that lies hidden in another's line is lost.
- "What? Why does that take an hour? Stop it." is three: a fault, a question and a wish.
- "I could use this for my taxes too. Does it do sums? And what does it cost?" is three: once the sums are answered, the use and the price still stand open.
- "First I sort the letters, then I write to them" is two promises: the second can be forgotten when the first is done.

- **The curator's: all of them.** Take every message sentence by sentence. Each sentence, and each part of one, that asks, wants, settles, finds wrong, suggests or tells something opens a line of its own. Only what would be of no use without its neighbour goes into the neighbour's words: its reason, a doubt about it, an example, the same thing said again. So nearly every word of a long message stands in some point. A message without any (thanks, a bare sign, a picture alone) gets ["N", line]. No message may be missing.
- **The coordinator's: only what the curator could hold it to, or was waiting for.** Its texts are long and mostly explanation, which gets no line. But go through each of them too, paragraph by paragraph to its last line, and take
  - what it asks, offers or suggests; if it lists ways to choose from, each way is a point;
  - what it promises or has begun, each step by itself, and what it puts off ("that comes back to you"), also in half a sentence;
  - what it did or settled without being asked, or takes as settled unless the curator objects;
  - work that it says is finished, one point for each thing that had been asked for, promised or begun as one;
  - what it takes back, or admits as its mistake;
  - the answer to each question of the curator's, one point for each;
  - the curator's meaning as it understood it, said back;
  - a number, a cause or a finding on which an offer, a suggestion or a decision of the same text rests.
  Apart from listed ways and steps seldom more than five from one text; most interim texts hold none. Easily passed over, deep in a long text or in its last line: an admission in half a sentence, a small promise such as "you'll hear from me", a matter put off, a thing that it settles in passing.

**The line of a point:** %(line)s
- line: the number of the line in which it stands.
- act: what the speaker does with it, one of the eleven below.
- words: where the point stands, from its first word to its last. Give the first four words or so, copied exactly, then " ... ", then the last four or so; a point of up to ten words whole. Lines after ">" are somebody else's words and never a point, unless they are plainly the curator's own.
%(says)s- subject: what it is about, in two to five words, as in the index of a book. Use the same words for the same subject.
%(fields)s
**The act.** The names are those of the standard for dialogue acts, ISO 24617-2. Judge by what the words do, not by their form. Go down this list and take the first that fits:
1. "retract": takes back something of their own, said or done, or admits it as a mistake. "You're right" alone accepts; as soon as the speaker's own fault is named, it retracts.
2. "accept": says yes to what the other put forward, or chooses among it. A yes to "shall I ...?" and to "if you want, I can" accepts, never answers. A choice among listed ways accepts the chosen one, also as a bare "2". Of the coordinator's only the bare yes ("Agreed", "You're right"): work that it takes on is a promise.
3. "answer": gives the words that the other asked for. "I'll look" answers nothing. Yes to somebody who only wanted to know is an answer. But where the curator, asked what is missing or how it shall be, says what shall be, that is a request.
4. What the speaker wants from the other:
   "question": wants words: to know something, to hear a view, to have a thing explained or said back. In any form: "tell me", "explain", "reflect that back to me", and also "I don't understand how we got here". With a reproach in it, it stays a question if any answer could be given: "Why did you start that?!"
   "request": wants something done, changed or stopped, or that it be so. In any form: "I'd like", "we need to", "it must", "can you", "let's", "then we'll". It stays a request when it replies to a question or finds fault: the words say how it shall be instead.
   "suggest": puts a way forward and leaves it to the other whether it is a good one: "can't we ...?", "could a script do that?", "maybe we should". The coordinator's: each way that it lists, and what it recommends.
5. "reject": says no, or that something said or done is wrong, and does not say what shall be instead. An outcry that no fact could answer is a reject. "No. Take the other one." is two points, a reject and a request.
6. The speaker binds themselves:
   "offer": will do it if the other agrees, and waits for the yes: "Shall I ...?", "May I ...?", "Do I have your go for ...?", "If you want, I can". Also without a question mark: "the launch waits for your go", "I could change it now". Never a question, since a yes sets work going; "is this the form that you mean?" is one, since a yes only tells. An ask for two things is two offers; the same ask twice in one text is one.
   "promise": will do it, is doing it, or has set a worker to it, whether it was asked for or not: "I'm rewriting it now", "a worker is counting them", "it's on the list", "I'll wait". All work that is not finished is a promise, never a decide.
7. "decide": settles how something shall be, or that it shall not be, and nobody had put it to them: a name, a form, a rule, an order, what is left out, what is stopped: "the old form goes", "no launch before noon", "I've told the builder to leave the pictures out". What the curator wants from the coordinator is a request.
8. "inform": tells how something is, and none of the others fits.
**Finished work** gets "+executionPositive" behind "inform", or behind "answer" where a question asked for it: a piece of work that was asked for, promised or begun is done, and nothing of it is still to come. %(done)s "Running", "started" and "a worker is on it" are promises. How the work was done, how long it took and what came out of it is no finished work but an answer or an inform.
%(more)s%(to)s%(episodes)s
**Names.** Where the coordinator says in plain words what a name, a code or a figure stands for, so that somebody who meets it there for the first time knows afterwards what it is: ["D", line, name, words]. words as above. A name that is only used gets no line, nor does the number or the heading of an item in a list of this same text.

**Rules**
- Mark nothing about health, home, politics or other people, and don't name it in a sentence. A message that holds only that gets ["N", line].
- Copy words from the lines of the curator and the coordinator, never from the script's.
- A script checks every number and every quote.

**An answer looks like this,** about another conversation:
%(example)s

Give the points in the order of the text, one line each, then the names%(last)s, then ["Z"] as the last line, and nothing around them.'''
LINE = '["P", line, act, words, says, subject%s]'
SAYS = {          # the sentence of a point: always, never, or only where its words can't be understood alone
    'always': '''- says: the point in one plain sentence of at most 20 words that can be understood without the conversation. Name the thing instead of "it", and mend what dictation garbled (%(garbled)s).
''',
    'never': '',
    'needed': '''- says: scripts show the words of a point and its subject, without the text around them. Where that is enough to know what is meant, "". Where it isn't, the point in one plain sentence of at most 20 words, which names the thing and mends what dictation garbled (%(garbled)s).
'''}
DONE_SAYS = {'always': 'Its sentence ("says") names just what is done and no more.', 'never': 'Its words hold just what is done and no more.', 'needed': 'Its words hold just what is done and no more.'}
FIELDS = '''- episode: the number of the matter that it belongs to (below).
- to, passage: what the point goes back to (below).
'''
TO = '''
**What it goes back to: to and passage.** The scripts take a tie for a proof. The question that an answer leads to counts as answered, the offer that a yes leads to as agreed, and the wish or the promise that finished work leads to as said to be done. So a wrong tie hides something that nobody will look for again, and a missing one only costs a look.
- **An answer, a yes, a no and finished work lead to the very thing.** Put the two passages side by side without the rest: do both name the same thing, and does this one settle the whole of what stands there? That it was said right after it, stands in a reply to it or belongs to the same matter proves nothing. "The backup ran" settles no wish for a new index, although it came as the reply to that wish, and "the first chapter is written" settles that chapter and not the book. Look back for what asked for just this or promised it, line by line: it is often not the newest text. If nothing that you see did, finished work leads to its line of work, and the others to "before".
- **Every other point leads to what set it off:** the line that a stranger would have to read first to see why this was said, for a promise the wish that it takes on. That too is often not the newest text: the curator reads long texts bit by bit and speaks to one that stands several lines back.
"to" can be
- the number of a line of either speaker, also the point's own;
- the number of a line of work, if the point is about something that was done, not said;
- "B1", for a text or a point from before that the script names so;
- "page", for a comment on a page that is about its passage;
- "before", if the words go on from something that you don't see here ("again", "still", "that idea");
- "-", if nothing did. That is rare: every other point of a reply goes back at least to the message that it replies to.
passage: the words there that the point goes back to, copied exactly, at most ten; where a point stands there, words of that point. For work, a few words of what was done. With "before", a few words to search for it. "" with "-" or if no words fit.
**Further places,** each a list behind the passage: [name, line, passage]. Most points have none, but ask it of each:
- ["to", ...]: a second thing that it goes back to, by the same test: one yes to two offers, finished work that was asked for and had also been promised, or a question that is asked again because the answer missed it, which goes back to that answer first.
- ["retracts", ...], with every "retract" and with no other act: the speaker's own words or work that were wrong, for work its line, or "before". "to" is then what made them see it. It falls away only where something was left out and nothing was wrong.
'''
EPISODES = '''
**The episodes.** An episode is what the talk and the work are about for a while: one matter, from what set it off to how it ended. Number them from 1 as they come, and give each point the number of its own. Two may run side by side: when the talk comes back to an earlier matter, its number comes back. A short question, such as how a run is doing, belongs to the matter that it asks about. An episode is seldom shorter than four messages of the curator's.
Its line, one for each number: ["E", number, subject, wanted, came]
- subject: as for a point. wanted: what the curator wanted. came: what came out of it so far. Each one plain sentence of at most 25 words, "" if there is nothing to say.
'''
KNOWN = '''The episodes so far keep their numbers; a new matter gets the next one. Give an "E" line only for a new episode, and for one that has moved on.
'''
EXTRAS = '''**How it is meant.** Any number of them, and only what the words say:
- "conditional": the speaker does it, wants it or agrees only if something holds: "yes, unless it breaks the build". Only of something to be done. A time is no condition ("when the run ends"), and neither is "if you want, I can", since every offer waits for a yes.
- "uncertain": the speaker says that they aren't sure of this very thing, that it is right or that they want it: "I guess", "by my estimate", "maybe", "I'm not really sure". "I think" and "like" alone are no doubt. A question isn't uncertain because its asker doesn't know the answer, and that something is still open, unsettled or not measured yet is a finding, no doubt.
- "negative", only of the curator's: beside what the point does, its words say that the coordinator or a worker did or said something wrongly, needlessly or too slowly: "Why did you have to ask three times?" Anger that names no fault is none, and neither is a fault of a program. A reject says it already and doesn't get it.
- "standing": it is to hold beyond this one time: a rule, a requirement, a measure to judge by: "ask me before you touch a second file", "the notes belong beside the text, not in it". Test: would a later change still have to obey it?
- "deferred": the matter is put off, not now, later, it will come back: "hold that for now", "two questions will come to you", "that waits until the plan is there". Test: could it have been settled now, and is left for later instead? Work that is under way or stands next in a plan is not put off, nor is "I'll tell you when it's done".
**Did it get across?** At most one of these, and only where the words say it:
- "autoNegative": the speaker could not follow: not understood, lost, too much at once: "I don't know what this means", "I don't understand how we got here". Not a question of somebody who has understood the text and wants to know more.
- "autoPositive": the speaker says back in their own words what the other meant, also as a question: "So what you want is ...", "Are you saying that it fails?", "Is this the form that you mean?" If a text says it back in several points, each of them has it, also those that only go on with the list. A yes alone says nothing back, and neither does a report of what was done with it.
- "alloPositive": the speaker says that the other understood rightly: "That's it", "You have it right", "We are aligned". It stands beside the yes or the answer.
- "alloNegative": the speaker says that the other did not understand, or misread: "That's not what I meant".
- "feedbackElicitation": the speaker wants to know whether the other understood: "Do you see what I'm after?", "Are we aligned?"
'''
MORE = '''
**What else holds of it.** Put these names behind the act too, each with "+". Most points have none.
''' + EXTRAS
EXAMPLE = [
    ['P', 4, 'request', 'undo it first', 'The curator wants the change to the wrong settings file undone.', 'settings file', 1, 3, "I've changed the settings"],
    ['P', 4, 'request', 'always ask me before ... touch a second one', 'The curator wants to be asked each time before a second file is changed.', 'settings file', 1, 3, "I've changed the settings"],
    ['P', 5, 'retract', 'I took the wrong file', 'The coordinator admits that it changed the wrong settings file.', 'settings file', 1, 4, 'undo it first', ['retracts', 3, "I've changed the settings"]],
    ['P', 5, 'suggest', '1. **Tonight,** with the ... whole set', 'One way is to run the whole test set tonight.', 'test run', 2, 2, 'when will the tests run'],
    ['P', 5, 'suggest', '2. **Tomorrow,** once the ... is mended', 'The other way is to run the tests tomorrow, after the slow one is mended.', 'test run', 2, 2, 'when will the tests run'],
    ['P', 6, 'accept', '2', 'The curator chooses to run the tests tomorrow, after the slow one is mended.', 'test run', 2, 5, '2. Tomorrow, once the'],
    ['P', 8, 'inform+executionPositive', "The wrong change is undone", 'The coordinator says that the change to the wrong file is undone.', 'settings file', 1, 4, 'undo it first'],
    ['D', 8, 'dry run', 'A dry run goes through ... and writes nothing'],
    ['N', 9],
    ['P', 10, 'inform', 'The old logs are what ... looks at first', 'The curator tells that the old logs are what a newcomer looks at first.', 'old logs', 3, 8, 'A dry run goes through'],
    ['P', 10, 'question', 'are they kept?', 'The curator asks whether the old logs are kept.', 'old logs', 3, 8, 'A dry run goes through'],
    ['P', 11, 'answer', 'For a month', 'The old logs are kept for a month.', 'old logs', 3, 10, 'are they kept?'],
    ['P', 11, 'promise', "First I'll copy them to the archive", 'The coordinator will copy the old logs to the archive.', 'old logs', 3, 10, 'what a newcomer looks at first'],
    ['P', 11, 'promise', 'then I write a page ... to read them', 'The coordinator will write a page on how to read the old logs.', 'old logs', 3, 10, 'what a newcomer looks at first'],
    ['P', 13, 'inform+executionPositive', 'The old logs are in the archive', 'The old logs are copied to the archive.', 'old logs', 3, 11, "First I'll copy them"],
    ['E', 1, 'settings file', 'The curator wanted the time limit raised in one file.', 'The coordinator changed a wrong file and undid it.'],
    ['E', 2, 'test run', 'The curator wanted to know when the tests run.', 'They run tomorrow.'],
    ['E', 3, 'old logs', 'The curator wanted to know whether the old logs are kept.', 'They are in the archive; the page on them is still to come.'],
    ['Z']]
SPEAKS = ('undo it first', '2', 'For a month')           # the words of the example that say too little without the text around them


def says_out(line, says):
    """A line of the example, by the setting for the sentence."""
    if line[0] != 'P' or says == 'always':
        return line
    return line[:4] + ([line[4] if line[3] in SPEAKS else ''] if says == 'needed' else []) + line[5:]


CHECKED = '''
**This text has been marked already.** Those points stand here with a number, by their line, without what set them off. Two acts with "or" between them mean that two readers differed. Hold each point against the text.
- A point that is right gets its line with "#" and its number in place of words, says and subject: %(line)s
- If the act is wrong, or the sentence, put the right one there. Leave out what is no point, and one of two that say the same.
- What it missed gets a whole line.

%(points)s
'''

OVER = '''Below stand points of a conversation between two people who revive a programming language. ''' + WHO + ''' Each point has a number, who speaks, what they do with it (the act, by ISO 24617-2), and their words. "to" gives the words that it goes back to.

%s

'''
ASKS = {
    'extras': '''Say for each point what else holds of it. Hold it against every name below, one after the other. Most points have none, some have two.

''' + EXTRAS + '''
Answer with one line for each number and nothing else, a JSON list: [number, name, ...], or [number] if none holds.''',
    'claims': '''Each point states something as a fact. Say what it rests on by its own words, not by what you believe. Go down this list and take the first that fits:
1. "memory": recalled or guessed, and the speaker says that nothing was looked at: "from memory", "that's my guess, I didn't check it".
2. "quotative": somebody else said it, a worker, a report, a document: "the reviewer found", "the brief says", "by a worker's count". A source that the speaker opened for just this is direct.
3. "inferential": concluded from something in hand, for it can't be seen: a cause, a forecast, an estimate, a judgement of what something means or is worth: "so most of the time went there", "it should drop to 20 minutes", "that is why it felt different".
4. "direct": the speaker looked, ran, read or counted. The words say so ("I've measured it", "all 24 cases passed"), or they give what only a look gives: a time, a count, a name in a file, what a run printed.
5. "-": none of these.
Answer with one line for each number and nothing else, a JSON list: [number, name].''',
    'asked': '''Each point is something that the coordinator did, is doing or settled. "to" gives the words that set it off, shortened. Could somebody point to words of the curator's that wanted, allowed or chose this?
- "asked": yes. It is what they wanted, the plain way to do it, or its result.
- "own": no. They had wanted something else, had only asked how something is, or had found a fault, and the coordinator added, launched, changed, put off or settled this by itself. A form, a name, a number or a rule that it chose where they had left that open is its own too.
Answer with one line for each number and nothing else, a JSON list: [number, name].'''}
CUT = '''Below stand points out of a conversation between two people who revive a programming language. ''' + WHO + ''' A reader has marked them, but sometimes two things ended up in one point. A script has put a letter before each sentence.

%s

Scripts follow each point alone: was it answered, done, refused, does it still hold? What lies inside another point shares that one's end, and nobody looks for it again. So say which sentences are one thing. Two sentences stay together if the one would be of no use without the other: it is its reason, a doubt about it, an example, the same thing said or asked again, a false start. They part if the one could be settled while the other still waits, or still holds: two questions that need two answers, a wish beside a complaint, an idea or a fact beside a question, two steps of which the second could be forgotten.
Answer with one line for each number and nothing else, a JSON list: the number, the letters of the first thing, and for each further thing a list of its letters, what the speaker does with it, and one plain sentence of at most 20 words that says it: [1, "a"], [2, "ab", ["c", "question", "The curator asks what it costs."]]. What the speaker does is one of these: %s.'''
CUT_SAYS = {'never': (', what the speaker does with it, and one plain sentence of at most 20 words that says it', ' and what the speaker does with it', ', "The curator asks what it costs."', ''),
            'needed': ('one plain sentence of at most 20 words that says it', '"", or one plain sentence of at most 20 words that says it, if its own words can\'t be understood alone', '"The curator asks what it costs."', '""')}
AGAIN = '''Below stand points of a conversation between two people who revive a programming language, in the order in which they were said. ''' + WHO + ''' Each has a number, who speaks, what they do with it, and one sentence that says it.

%s

Find the points, from number %d on, that say again what was said before, or put something in its place. Go through them one by one and look back over the whole list, not only at the last few.
- "restates": an earlier point of the same speaker is the same question, wish, order, complaint, offer or rule, in whatever words. Test: whoever has answered or done the one has answered or done the other. A point that goes on with the matter, asks for one more thing, or says how far it has come is none.
- "replaces": an earlier point, of either speaker, no longer holds because of this one: another form, number, order, rule or plan stands in its place now, or it is called off. Test: whoever went by the earlier one would now do it wrongly. Work that carries the earlier one out or finishes it replaces nothing, nor does an admission that it was wrong.
Take the latest earlier point that fits. Most points have neither. Answer with one line for each find and nothing else, a JSON list: [number, "restates" or "replaces", earlier number], and ["Z"] as the last line.'''
TOPICS = '''Below stand subjects from the index of a long conversation about reviving a programming language, one a line: its number, the words, and in brackets what was said under it, once.

%s

Readers chose the words freely, so one thing stands here under several names. Group them into topics, on two levels: some twelve wide ones, and under each the narrow ones, as many as are needed. A narrow topic is what somebody would ask for by name: "the time that the gate takes", not "the gate" and not "minutes of batch 12". Go by what is meant, not by the words. Every number stands in exactly one narrow topic.
%sAnswer with one line for each narrow topic and nothing else, a JSON list: [wide topic, narrow topic, [numbers]].'''
AGAIN_SAYS = ('and one sentence that says it.', 'its subject in brackets, and the words themselves; behind "=", where they say too little alone, what is meant.')


def by_words(text, says):
    """The question of "cut" or "again" where points have no sentence, or not all."""
    if says == 'always':
        return text
    a, b, *more = CUT_SAYS[says] if text == CUT else AGAIN_SAYS
    text = text.replace(a, b)
    return text.replace(*more) if more else text


TOPICS_KNOWN = '''These topics are there from other parts of the talk, a wide one with its narrow ones in each line. Put a subject under one of them wherever it fits, in the very same words, and make a new one only where none does.
%s
'''
DISPUTES = '''Two readers marked the same conversation and differ on the points below. ''' + WHO + ''' Decide each by these rules, and by nothing else:

%s

The points, each with the text around it, its words, and what the two said:

%s

Answer with one line for each number and nothing else, a JSON list: [number, "a"] or [number, "b"].'''
