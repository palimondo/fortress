# Check an episode and make it right

Somebody has written one or more episodes by the brief `write.md` beside this file. Read that brief and the approved example that it names first. You own the final text.

**Is it true?** Go to each point that `from` names, read it in its place in the conversation, and see whether it carries the field for which it stands. Open each report and each commit. A claim without a ground gets one or goes. What a report concluded is not yet what happened, and what the coordinator said it would do is not yet done.

**Is it the matter?** Read the phase and its messages for yourself, and ask what somebody would have to know who meets the same trouble next year. Is that in the file? Is the cause the one that was found, or only the one that is easiest to say? Does `worked` rest on something that was seen, or on a hope? Is something small in it because it was at hand, and something large missing?

**Is it memory?** Read it as somebody who was not there: every name explained or known in the project, every actor named by role, no sentence that needs the talk to be understood, nothing that is there for its effect. What nobody would miss goes.

Then mend it, or write it anew, run `python3 .../accounts/episode.py FILE`, which breaks the lines and checks the file, commit by path and push (`git add -- PATH`, `git commit -- PATH`, footer lines `Co-Authored-By: Claude <noreply@anthropic.com>` and `Claude-Session: https://claude.ai/code/session_01AmiXNpJxQ6TBwec4vJZHDB`, no model name in the message; `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable`; others push at the same time, so try again if it is refused).
