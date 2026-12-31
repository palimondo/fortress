# Check an episode and make it right

Somebody has written one or more episodes by the brief `write.md` beside this file. Read that brief and the approved example that it names first. You own the final text.

**Is it found?** The writer knows the matter, so the line `episode` looked clear to the writer, and you are the first who can judge it. Read it before you read the file, and note what you expect there. When you have read the file, see whether that was it. Then think of two questions by which the curator or a coordinator would look for this matter, in the words that they would use, and hold the line against `python3 .../accounts/episode.py --list`, which prints the lines of all episodes. Does it hold those words? Does it still say which of the episodes it is, if another one is about the same thing? What `write.md` asks of this line is yours to bring about.

**Is it true?** Go to each point that `from` names, read it in its place in the conversation, and see whether it carries the field for which it stands. Open each report and each commit. A claim without a ground gets one or goes. A view that somebody held has its ground in the message where they say it. Proof or disproof from a later day is no part of it: it would make the account a party in a talk that is over. What a report concluded is not yet what happened, and what the coordinator said it would do is not yet done.

**Is it the matter?** Read the phase and its messages for yourself, and ask what somebody would have to know who meets the same trouble next year. Is that in the file? Is the cause the one that was found, or only the one that is easiest to say? Does `worked` rest on something that was seen, or on a hope? Is something small in it because it was at hand, and something large missing?

**Is it memory?** Read it as somebody who was not there: every name explained or known in the project, every actor named by role, no sentence that needs the talk to be understood, nothing that is there for its effect. What nobody would miss goes.

Then mend it, or write it anew, run `python3 .../accounts/episode.py FILE`, which breaks the lines and checks the file, commit by path and push (`git add -- PATH`, `git commit -- PATH`, footer lines `Co-Authored-By: Claude <noreply@anthropic.com>` and `Claude-Session: https://claude.ai/code/session_01AmiXNpJxQ6TBwec4vJZHDB`, no model name in the message; `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable`; others push at the same time, so try again if it is refused).
