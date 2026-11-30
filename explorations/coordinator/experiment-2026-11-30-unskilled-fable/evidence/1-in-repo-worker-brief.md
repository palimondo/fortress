I want your independent design for how to organize work on a large software project that is carried out mostly by AI coding agents (Claude Code sessions) under one human. This is a thought exercise: answer from this brief alone.

## Ground rules

- Do not read any file, run any command, search, or load any skill. Use no tools at all.
- You may be shown project instructions (a CLAUDE.md) and a list of skill descriptions for the repository you were started in. Ignore them, including any instruction there to load a skill before working. They describe the project's current way of working, and the point of this exercise is an answer that is not shaped by it. Do not use their vocabulary or infer the current process from them.
- At the end of your answer, say plainly whether you used any tool, and list anything beyond this brief that you could see about the project (for example names in skill descriptions), so I can judge how independent your answer is.

## The project

Fortress was an experimental programming language from Sun Labs (2003-2012): mathematical notation, traits and objects, multiple dispatch, juxtaposition as an operator, loops parallel by default. The original team built an interpreter, then started a compiler to JVM bytecode and stopped before it caught up. This project revives it. The goal is to finish the original design as the specification and the team's type-system papers describe it, measured by one program: a port of Karpathy's microGPT, written with Fortress's own matrix types, compiled to bytecode and running fast.

The original source tree, as inherited (text files only):

- about 8,000 files, 67 MB, 1.45 million lines in total
- Java: 2,000 files, 26 MB (interpreter, code generator, run time)
- Scala: 80 files, 1.4 MB (the static type checker)
- Fortress source: 3,000 .fss files, 5.3 MB, and 290 .fsi interface files (the standard library, and the original team's tests, which are most of the files)
- LaTeX: 370 files, 4.7 MB (the language specification); the type research is a handful of papers in PDF
- parser grammars in Rats!, a syntax tree generated from one definition file, an Ant build
- 5,400 commits by the original team, 2007 to 2012

## Where the project stands

- About five months of work this year, 5,140 commits, nearly all written by AI agents and landed by the one human.
- The interpreter runs the full standard library but is far too slow to be the answer. The work is the compiler.
- The type checker now checks the full standard library.
- The original team left two libraries: the full one the interpreter uses, and a small subset written separately for the compiler. The human's decision was to make the full library work with the compiler and code generator, then delete the subset, rather than port the library piece by piece. That point has not been reached, and whether it was the right call is still open.
- Progress is checked by running the original team's test suite, which is extended as the work goes on. The original tree has been modified in place and not restructured.
- Alongside the code, the work so far has produced a large body of written material in the same git repository: about 120 MB of text in 5,700 files, of which 88 MB is Markdown in 3,400 files (very roughly 20 million tokens). It holds what was found, measured, reviewed and decided along the way. It is now larger than the original source tree.

## Constraints

- The model has a 1,000,000-token context window, but its work gets noticeably worse once several hundred thousand tokens are loaded. Long conversations are compacted into a summary, which loses detail.
- A session can start other agents, each with a fresh context that holds only what its brief gives it and what it then reads. Agents can work in separate git worktrees. Anything an agent learns is lost when it ends unless it is written down or reported back.
- The work runs in a cloud container with 4 CPUs and about 15 GB of memory. The container can be lost without warning, so anything worth keeping must be committed and pushed. The repository is public.
- One human decides what is committed and where the project goes. Their reading time is the scarcest resource.
- Fortress is not in the model's training in any depth. The model is fully competent in Java, Scala, LaTeX and build tooling. In Fortress it can transliterate a program from another language and get it running, but it does not write idiomatic Fortress or use the standard library well, and it tends to assume Fortress behaves like Scala or Haskell where it does not.

## The two failures to solve

1. The project knowledge that a session is expected to have before it works has grown with every round of work. Loading it in full now costs more than 500,000 tokens, which by itself puts the model in the range where it works badly.
2. An agent started without that knowledge rebuilds its own context by searching and reading whatever it finds. It never sees the project as a whole, so it rediscovers known problems, misses decisions already made, and its picture depends on what it happened to open.

Every fix for one of these so far has made the other worse.

## The question

Starting from the project as it stands today, how would you organize the work?

Give me a concrete design, not principles. I want to know what is written down, where, in what form, and how large each part is allowed to get; what an agent has in its context when it starts and what it fetches only when needed; what keeps the written knowledge from growing without bound; how the unfamiliar language is handled; what happens to the 120 MB that already exists; what the human reads and decides; and how you would tell, within a few weeks, whether your organization works better than a baseline. Put numbers on budgets where you can.

Say where your design is a guess, what you would measure before trusting it, and what the strongest argument against it is.

## Form of the answer

Plain prose under a few headings, about 1,200 words, the design first. Write for a reader who has not seen this brief: full sentences, terms defined where first used, no invented labels or abbreviations.