# Writes one episode that is missing, by the steps and briefs of run.py: a reader of the days, who then writes the account; a second reader, who
# reads the days first and then the account; and the writer, who mends and cuts it. Nothing is put in place or committed.
#
#   python3 one.py EPISODE DAYS.md      EPISODE is the name of its file, such as 10-24-review-before-the-next-phase. DAYS.md says to the readers
#                                       the topic, the days, and where the talk of it lies. The same command goes on after a stop
#
# What comes of it lies under tmp/one/EPISODE/ of the repository: episodes/, pages/, second/ and, in state.json, what the writer said at each step.
import os, shutil, sys
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, A + '/rewrite'); import run
n = key = sys.argv[1]; days = open(sys.argv[2], encoding='utf-8').read().strip()
run.T = '%s/tmp/one/%s/' % (run.ROOT, n); run.STATE = run.T + 'state.json'; run.STOP = run.T + 'stop'; run.state = run.load(run.STATE, {})
for d in ('calls', 'pages', 'episodes', 'account', 'second'): os.makedirs(run.T + d, exist_ok=True)
page, second = run.T + 'pages/%s.md' % n, run.T + 'second/%s.md' % n; new, copy = run.T + 'episodes/%s.yaml' % n, run.T + 'account/%s.yaml' % n
done = lambda step: step in run.state.get(key, {}).get('steps', {})
brief = lambda f: 'Read your brief and follow it: %s/rewrite/%s\n\n' % (A, f)
w = run.session_for(key, 'reader')
if not done('read'):
    run.mark(key, 'read', run.call(key, 'read', brief('read.md') + days + '\nYour file: %s\nThe account, for later: there is none. Nobody has written these days down as an episode. So leave out of your report what the brief asks about an old account; the days are your whole task.' % page, w, True))
if not done('anew'):
    a = run.call(key, 'anew', brief('anew.md') + 'Your file: %s\nThere is no old account of these days: it is an episode that was missing.' % new, w, False); run.mend(key, 'anew', new, w); run.mark(key, 'anew', a)
if not done('second'):
    shutil.copy(new, copy); run.mark(key, 'second', run.call(key, 'second', brief('read.md') + days + '\nYour file: %s\nThe account, for later: %s' % (second, copy), run.session_for(key, 'fresh'), True))
if not done('cut'):
    a = run.call(key, 'cut', brief('cut.md') + "Your file: %s\nThe reader's report: %s\nWords in your fields of text: %d" % (new, second, run.words(new)), w, False); run.mend(key, 'cut', new, w)
    if run.words(new) > run.WORDS: run.put(key, running=None); run.call(key, 'cut', 'The fields of text of %s still have %d words, and some 1,000 can be heard. Cut it to that, by the same brief, and run episode.py on it. Your last message is one line.' % (new, run.words(new)), w, False); run.mend(key, 'cut', new, w)
    run.mark(key, 'cut', a)
print(run.words(new), 'words,', run.state[key]['tokens'], 'tokens')
for step in ('anew', 'cut'): print('\n**%s.** %s' % (step, run.state[key]['answers'][step]))
