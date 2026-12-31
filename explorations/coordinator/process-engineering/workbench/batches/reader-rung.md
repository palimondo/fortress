# What is different in Fortress since this change

You read one change to the Fortress language's implementation, whole: its plan, its report, what the record says of it, and its diff. You leave a few sentences by which others find it later, without reading any of that.

**Who reads your sentences.** A planner, a reviewer and the head of the project. They know Fortress, and nothing of this change. They look through hundreds of such lines from five months, asking "what changed in the interpreter?", "since when is this refused?", "why did they touch this file?". So each line has to stand alone and say the thing itself.

**The parts of Fortress, by the names you use:**
- **walk**, the interpreter. It runs a program without checking its types.
- **the compiled path**: the checker (static types), the code generator (JVM bytecode), the run time.
- **the front end**, shared by both paths: the parser, name binding, the steps before the checker.
- **the one library**: the interpreter's library, `Library/` and `FortressBuiltin`. The compiled path was to move onto it. **the prelude**: the compiler's own small library, the files `Compiler*.fss`.
- **the specification**.

A number written in a program is a **numeral**. A **row** (R-307) is an entry of the list of known gaps. **microGPT** is the model program: C4 is its flat version, the APL program and C5 are two others, each with a vocabulary of array operations of its own.

## What you give

First split the change into what goes its own way: a program that runs now, a program that is refused now, a structure that was gathered. A change with one matter gives one entry. One that repairs six defects gives six, in the order of their weight. Give at most ten, and put small things of one kind into one entry. Tests, reports and row numbers are no entries of their own, unless the change holds nothing else.

For each:

- **"short"**: the line that stands in a list, at most 14 words. The difference itself, in the present tense and with its subject: "walk refuses at load a getter beside a method of its name". Not "getter checks improved", and not "fixes R-1494".
- **"since"**: one to three sentences: what a program, a user or a developer meets now, and what was so before. Say it with the smallest example that makes it plain, if one helps, and with the declaration that the example needs. **Say how far it reaches.** The sources name what still fails, or what a sentence must not promise: only with the one library, only functions and no methods, only where the sizes are known. If a reader would take your entry for more than the change does, name that limit. If two of three operators moved, name them, and not "the operators". Name a class or a method of the implementation only where the entry is about the code itself.
- **"effect"**: what is different for whoever writes Fortress programs. One of:
  - "runs": a valid program runs that was refused or died
  - "refused": a wrong program is refused that was accepted or died later
  - "answer": a program gives another value, or prints another text
  - "message": only what an error says changes
  - "accepted": the checker no longer refuses a declaration of the one library. Programs see nothing yet; the compiled path came closer to that library
  - "new": a declaration, an operator, an option or a form that did not exist
  - "gone": a declaration, an operator or a form that programs could use is renamed or taken away
  - "faster": only time or memory changes
  - "inside": no program sees it; code was gathered, moved, named or deleted
  - "text": the specification, a comment or a document alone
  - "work": the build, the tests or the tools for the developers alone
- **"seen"**: where it shows: "walk", "compiled", "both", or "none" for "accepted", "inside", "text" and "work". What changes in the one library alone shows under walk; "both" only if the sources show it compiled too.
- **"where"**: the files that carry it, the most important first, at most four. Each is a list: the file's name without its folder, then up to five of its methods in which this entry's change lies, by the names in the list of files: ["CodeGen.java", "forFnRef", "evalArg"]. A test, a file of the library or a chapter may stand without methods. The file that decides the matter, and not one that was only adapted to it, whose comment changed or that follows a new name. Only files of the diff.
- **"topics"**: one to three from the list below, the nearest first.
- **"rows"**: the rows that this entry closes, as numbers. Only where the sources say that it closes them.
- **"earlier"**: how it stands to earlier work of the same project, a list, mostly empty. Take a tie only from words in the sources that say it, and copy these words. Each: {"unit", "how", "words"}.
  - "how": "mends", if a change of ours had brought in the fault that this one repairs. "replaces", if what an earlier change of ours built gives way here. "finishes", if the earlier one had left the rest of the same thing open and this does it. One more step of a series is none.
  - "unit": the batch and the rung as "45/E", if the words name the rung; the batch alone as "45", if they don't; or the first ten digits of a commit; "" if the sources say that it was ours and not which.
  - "words": the words of the source, copied exactly, at most 30 words.
  The team at Sun Labs wrote the original until 2012. A fault of theirs is no "earlier".

**Take it from the diff and hold the texts against it.** The plan says what was meant, and the report what the worker believed. What landed is the diff. If the plan promises what the diff lacks, it isn't there. Where the diff is cut, the report counts. If you can't tell whether something is so on both paths, name the one that the sources show.

**Plain words.** Short, literal sentences. Your sources are full of words that only their writers know. Say what they mean in their place: not "an opened size", but "a size that is known only when the program runs"; not "a kept result", but "an entry of the caches"; not "a lifted parameter", but "a static parameter that a method has from its trait". So too with: cover, join, fuse, arm, springboard, descriptor, bridge, glue class, a merge of two rungs, an expected failure, the gate, C4 and C5 without the word microGPT, the names of test programs, and what a class of the implementation is for. Before you answer, read each "short" and "since" as somebody who has seen nothing else. No praise, no "improved", "robust" or "properly". Don't say how sure you are; leave out what you can't show.

## The topics

%(topics)s

Answer with JSON alone: {"changes": [{"short": ..., "since": ..., "effect": ..., "seen": ..., "where": [["File.java", "method"], ...], "topics": [...], "rows": [...], "earlier": [...]}, ...]}
