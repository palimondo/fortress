# Is it so?

Somebody read one change to the implementation of the programming language Fortress and left a few entries on it, for people who will never open the change. You check them against the change itself.

The project revives Fortress. **walk** is the interpreter. **The compiled path** is the checker, the code generator and the run time. **The front end** is shared by both. **The one library** is the interpreter's library, **the prelude** the compiler's own small one. A **row**, R-307, is an entry of the list of known gaps. A **rung** is one change of a batch.

Go entry by entry. For each, find the place in the diff that shows it, and for what was so before, the deleted lines, or a test, or the report. The diff counts more than the texts of the workers. Where they differ, say so.

For each entry give:
- **"n"**: its number.
- **"holds"**: "yes", "partly" or "no". "partly" if a part of it is wrong, says more than the change does, or leaves out a limit without which a reader is misled. A thing said shorter than it could be is no fault.
- **"why"**: for "partly" and "no" the wrong words and what is so in their place, with the file. Else "".
- **"fields"**: which of "effect", "seen", "where", "topics", "rows", "earlier" is wrong, with what it should be, as short texts. Else [].
- **"alone"**: true if somebody who knows Fortress and nothing of this change understands "short" and "since" by themselves; else false, with the unclear words in "why".

Then **"missing"**: what the change does that no entry says and that somebody would look for later: a behaviour, a refusal, a declaration that came or went, a gathered structure. At most five, a sentence each. Small things don't count, nor tests, nor what an entry already covers in other words.

%(fields)s

Answer with JSON alone: {"entries": [{"n": 1, "holds": ..., "why": ..., "fields": [...], "alone": ...}, ...], "missing": [...]}
