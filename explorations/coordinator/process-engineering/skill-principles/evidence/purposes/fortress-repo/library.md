# What the rules of library.md, specification.md and worktrees.md are for

This is for the writer who writes the rules of `fortress-repo` anew. It gives the purposes of the rules that were taken out of `references/library.md`, `references/specification.md` and `references/worktrees.md`. The marks `[[library n]]` in the three copies show where the rules stood. The facts are in the copies.

**curator**
: Person in charge of the restoration of Fortress. He dictates, so his words hold slips of dictation. They stand here unchanged, with `…` where something is left out.

**coordinator**
: Session that talks with him and sends the workers.

**worker**
: Agent that was sent to build, test, change, measure or review something. It is the reader of the skill. It has a brief, and cannot ask the curator.

**skill writer**
: Agent that kept the skill up to now, and settled some of its wording by itself.

How to read a purpose:

- **Moment:** when the worker should think of it.
- **Protects against:** what happened, or would happen, without it. Where nothing that happened is on file, it says so.
- **His words:** each line is one message, by its ID and its time in UTC. `/home/user/fortress/.claude/skills/coordinator/scripts/workbench.py ID -C 2` shows it in its place.
- **Rests on:** whose word it is.
- P-N is an entry of the record. `/home/user/fortress/explorations/coordinator/tools/facts-extract.sh 'P-27'` prints it, `'history:P-27'` how it came about.
- "core n" is a purpose in `core.md` of this folder, "compiler n" one in `compiler.md`.

---

## The library

### 1. What is general goes into the library. What is the program's own stays in the program

**Moment:** a program had to write something for itself, and the worker asks where it belongs.

A program such as microGPT has two parts. One states its algorithm. The other builds machinery that has nothing to do with language models, and that a more mature library would hold. The library is there so that the next program finds this second part ready. So the question is not whether microGPT needs a thing, but whether it has the shape of a thing in a library.

It is a judgement, and he wants it as one. His word on it moved from "all the extensions" in September to "an obvious extension" on 9 October, and on 29 October to "upon reasonable judgment". The clearest sign is a gap in a family: an operation that arrays of one rank have and those of the next lack.

Both directions count. A form that only serves one program does not go in.

**Protects against:** a library with forms made for microGPT. And a program that keeps for itself what every program needs. An earlier wording of the rule read as if each invention of microGPT goes into the library. He did not recognise his position in it, twice.

**His words:**
- `9657e246-bbdf`, 10-29 06:39, the word that holds: "if we discovered a pattern during the micro GPT that upon reasonable judgment is not a user extension but should have been built into the library if it were more mature, then it belongs there. That is the whole thing."
- `6411525a-bc70`, 10-09 05:20: "if it was missing an obvious extension... like something that is on Array or Matrix of lower dimensionality and is missing on higher level... like adding the scalar addition to the Matrix would be an example of desired change."
- `c350722a-a155`, 10-29 06:42, on the old wording: "that the extensions from MicroGPT go to the library is worded too strongly for my taste"
- `4c1e5d6b-5ba9`, 09-20 07:20: "the point of a standard library is to have generic reusable shapes that allow building a stuff like micro GPT easy" and "I don't want that we extend the library f with some uh, forms that are specific to our use case"

**Rests on:** him; P-27.

**Facts that stay:** what P-27 says, with its plainest case. It is a decision.

**One case of another purpose:** a declaration is moved out of the model program only if the brief asks. The move changes lines of the model, and that is one of the four conditions of `exploring.md` (core 2). No word of his was found for it in the sources. They name the coordinator, 2026-11-16.

### 2. The library is extended in its own way

**Moment:** the worker has an idea how a new piece could look. Or a rule of the language or of the checker has just refused that idea.

This is core 12, and `library.md` is its home. The words and the reason stand there: most problems of a new piece have been solved in the library once, for another type or rank. So the look at the library comes before the design. The specification says what is allowed. The library shows what the team did with it.

A refusal is the most useful moment. The team met the same rule, and the library shows what they wrote instead. Whoever only reads the refusal gives up a way that is open.

The library's way is what running programs use. In `Library/incomplete/` stands a lot that looks alive in a search and was never finished. The team may have had a good reason not to finish it.

**Protects against:** the diagonal matrix (core 12). Its way, to override the method `mul`, was the library's own, and nobody but him saw it.

**His words,** beside those under core 12:
- `4c1e5d6b-5ba9`, 09-20 07:20: "we should be very humble in following their footsteps" and "when they comment out something in the library and we just take and run with it, like there must have been a good reason why they left it commented out. And we need to be very careful in reusing that work"
- `c1d3d4ac-e099`, 09-19 18:31, on exclusion, which was the answer in the case at hand: "it is a practice that is all over the standard library, and it looks like you are designing solution without the full context."
- `c350722a-a155`, 10-29 06:42, on the limit: the old wording "stated the library's own practices, the standard, as like too categorically"

**Rests on:** him; P-27. The limit is in P-27 too: the library's practice says how the library is extended. It does not choose between two designs of the team (core 3).

**Rules that name one case of it:**
- To make a new method dotted or functional as its family does. The team's proposal for a family without a practice is a fact and stays. He read this rule on 10-09 and only asked for plainer words (`db5fd251-af58`). It comes from the coordinator's audit of the skills (`explorations/reviews/skills-distillation-audit.md`, A15).
- To write the element type of a `SUM` inside the library, as its own sites do. The skill writer's, from F-285 and F-59.
- To check that a running program can reach a declaration before it is cited as the library's way. The audit's, A11, for the reason given above.

### 3. A gap of the library is closed in the library

**Moment:** a program fails or gets clumsy because the library lacks something or does it wrongly, and a few lines in the program would get it going.

The lines help this program only. The gap stays, and the next program meets it. Nobody sees it any more, because the program works.

It does not ask a worker to stop its task and rebuild the library. What is large, or not its area, is recorded like any defect (core 2, core 18).

**Protects against:** the skill itself taught workarounds for defects that nobody repaired. That angered him, and it was the reason for a rewrite of the skills in autumn.

**His words:**
- `db1993b9-c261`, 12-01 05:13: "I was angered by skill teaching workarounds for issues instead of fixing them."

**Rests on:** him, for the anger at workarounds. That it holds for the design of a library piece is the coordinator's reading of the diagonal matrix. It stood in P-27 until 10-29, as "No fix is designed from the specification alone or from a workaround on the user's side". He had it cut there as history and not action (`9657e246-bbdf`), and did not dispute what it says.

**For the writer:** compiler 3 speaks of the opposite case. A limit of today's compiled path is met in the program, because the prelude goes away. The two must not seem to contradict each other.

---

## The specification

### 4. What is brought as evidence is able to prove something

**Moment:** the worker cites a passage as the reason for a change.

The specification's listings of the library are made from the library's `.fsi` files. So they agree with the library whatever it says, also where it is wrong. Whoever takes such a listing as the specification's word lets the library justify itself. What can be cited is the `.fsi` file, as what the library does. Whether it is right is said by the prose of the specification or by another source of the team.

The unreachable files of `Library/incomplete/` are the same trap on the other side (2).

**Protects against:** a circle that looks like two sources that agree. No case is on file.

**Rests on:** the coordinator, from reading how the listings are made. No message of his is named.

A strong model sees the circle at once when it knows that the listings are generated. So the fact does most of the work.

### 5. The team often said itself what it did not build

**Moment:** the worker finds that a feature of the specification does not work, and is about to record it as a gap.

Many of the team's notes, which a release build hides, say that a feature was not built, and sometimes why. Then the gap is not a discovery, and the note belongs to it as its source.

This is one case of core 4, and the command that prints the notes stays in the copy.

**Protects against:** a gap written down as new that the team knew. No case is on file.

**Rests on:** the coordinator, from the audit (A13). The sources say that he approved the audit's items on the review page on 2026-10-08, and give no words of his.

### 6. The specification says what the language is, not what is wrong with our implementations

**Moment:** the worker edits a chapter, and knows that walk or the compiled path does not do what the sentence says.

A reader of the specification wants to know Fortress. A defect is a state of our work. It is repaired, and the sentence about it is then false, while the language has not changed. So the two are kept apart, and the pointer goes one way: a row of the ledger cites the passage that shows what is right, and the passage knows nothing of the row.

**Protects against:** what had come about by the first of December. The specification held 223 mentions of rows of the gap ledger. A worker cleaned them out on 24 December.

**His words:**
- `db1993b9-c261`, 12-01 05:13: "We are putting into the text of the specification list of bugs? That seems extremely wrong." and "definitely specification should never be pointing to gap ledger. If anything, it must be the other way around. Like, if you have in a gap ledger a defect, you are grounding it in part of your like evidence that this is a bug might be a pointer to the specification where you verify which is the desired behavior, right?" and "Like no bug mentions in specs."
- `9b67a38f-1e86`, 12-24 06:50, the order: "You can launch the specification without mentions of our gap ledger. Please do that, or now."

**Rests on:** him. The exception, where a decision of his asks the text to say what an implementation lacks, is a fact and stays. The sources name P-59, P-97 and P-179 for it.

### 7. Everybody can see what the revival changed in the team's text, and can undo it

**Moment:** the worker changes a sentence of `Specification/`.

The text is the team's, and it is the measure for the revival's work. If somebody changes it without a trace, a reader takes our word for theirs, and nobody can go back. So a change shows itself at the passage. It gives the old words, the reason and what a return would need. The team marked its own revisions in this way.

The other half is that text and implementation do not contradict each other openly. A change of the language and the change of the text belong together.

It also means that as little as possible is changed. A sentence of the team's that is right stays as it is. An example that our rule refuses stays, and is marked. A calculus keeps its rules.

**Protects against:** a rewrite of chapter 2 in November that went far beyond what was false in it.

**His words:**
- `259802e5-3263`, 09-24 07:03: "our plan needs to update the spec with the change that we do and, and somehow properly record why, why we decided that way, so that there is no like open discrepancy between the spec and our implementation that would be confusing to people. We need to preserve the original historic record somewhere in a document with …"
- `74b56693-fc36`, 09-26 07:48, his choice of the form: "S1 — 1, teams’ way."
- `d3fba827-9972`, 09-26 08:07, on the examples that the rule refuses: "S2 yes, take the verdicts for rung S"
- `72779ec0-0730`, 11-16 15:38: "you should stick as close as possible to the original wording and just cut everything that is not true and update it so that it is true. … Keep the original spec and just fix it."

**Rests on:** him; P-95, P-96 and P-97. That a worker gives a decision or its brief as the reason, and no reason of its own, is the coordinator's ruling of 10-07: a worker does not settle a conflict (core 2).

**Facts that stay:** the four parts of the form, the mark "Not allowed", the callout at a calculus, and that the frozen copy is left alone. The decisions set them.

**Missing in the old text:** P-179, which says for the preface and chapters 1 and 2 that the revival adds no prose of its own, and nothing about building the implementation. No part of the skill names it. The purpose covers it. The entry's number beside it would help whoever edits these chapters.

### 8. A changed sentence of the specification is true

**Moment:** the sentence is written, and no test will ever run it.

An edit of prose has no failing test. Two things can still be wrong. The sentence can go against a decision of the curator, and it can say of walk or the compiled path what they do not do. The first shows in the record, the second when a program is run.

**Protects against:** chapters that describe what is not there. He met this when he read the opening chapters as a new user would.

**His words:**
- `dccd6e82-5c0d`, 11-16 13:08: "I want to be able to use this repo, it must not be misleading."
- `143808dd-eac4`, 11-16 13:05: "We should bring this chapter up to date with the current state of the repo. It is utterly confusing. To have it describe some alternate reality."

**Rests on:** him, for the aim. The two checks are the coordinator's and the skill writer's. Whether these messages led to the rule was not looked up: the rule is older, from October.

**Who cites it:** `tests-writing.md` sends an edit of prose to `specification.md`, "Changing the text: the revision form", for this check. So the principle has to stand in that section.

### 9. Where the text and an implementation disagree, a decision settles it, and not the worker

**Moment:** the specification says one thing, and walk, the compiled path or the library does another.

This is core 1 and core 2, at the place where it happens most. If the curator has decided which side is right, the other side is a defect: it is mended if it belongs to the worker's area, and otherwise recorded. If nobody has decided, it is a conflict, and exploring begins.

The trap is to take one side as right without noticing, because the other one is the side that the worker happens to be editing.

**Protects against:** see core 1.

**Rests on:** him, through core 1 and 2. The two cases in this form are the coordinator's, 10-07.

**For the writer:** `library.md` points to this section by its name, for a disagreement between the library's practice and the text.

### 10. What the world reads is made anew only when somebody asked for it

**Moment:** the worker's edit of the LaTeX is done and builds, and the published pages or `Specification/fortress.pdf` still show the old text.

The pages and the PDF are made from the whole specification. Somebody makes them once, for all changes together. If each worker does it, large generated files change in each branch and collide, and a page is published that shows a half of the changes. The worker's part is to see that its own text can be shown.

The rule was: both are made again only if the brief asks for it. The copy now says so too, as a plain sentence.

**Protects against:** as said. No case is on file.

**Rests on:** the coordinator, through the batch's script and the skill writer. The reason given here is this reader's inference. The sources give none.

### 11. What cites a passage goes with it

**Moment:** a section of the specification gets a new name or goes away.

Tests cite sections by their names. The citation changes in the same commit, or it leads nowhere and nothing reports it.

It is a case of compiler 2, and the principle belongs in one place for both. `git grep` finds the citations. A strong model does it once it knows that tests cite sections.

**Protects against:** a test whose reason nobody can look up. No case is on file.

**Rests on:** the coordinator, from the practice of the batches.

---

## Worktrees and the old code

### 12. What did not go as the brief assumed stands in the report

**Moment:** the worker had to choose its own base, could not seed its worktree and built it, or the converter could not show a part of its change.

These are three cases of core 18, and need no sentences of their own if core 18 is said well. Each is small, and the work goes on. But whoever reads the result has to know on which commit it rests, or that something in the machinery does not work.

**Protects against:** a result that is measured against another base than its reader thinks. No case is on file.

**Rests on:** the coordinator, through the batch's script.

**For the writer:** if a line stays at one of the three, the base commit is the one that counts most. A reader cannot see it from the change.

### 13. Each worker has a tree of its own, and leaves the one that all are made from as it is

**Moment:** the worker is about to build or run something, and asks itself in which tree.

A build and a run write into the caches of the tree in which they run. Two workers in one tree change the ground under each other, and a wrong result looks like a defect of the code. The base build is worse: every other worktree is copied from it, so a fault in it reaches all.

A tree of one's own costs three seconds. A build of one's own costs minutes and the four processors that all share. So a worker takes a base build that stands, first the one that the brief names, and seeds from it.

**Protects against:** results that nobody can explain. In climb batch 38 a worker tried to run the test harness inside the base build. The automatic permission check stopped it.

**Rests on:** the coordinator, from the exploration of the build and its caches (`explorations/coordinator/build-cache-exploration.md`). No message of his is named.

**Facts that stay:** which runs write where, that a run in the base build goes only through `old-fortress.sh`, that a build is reused only through the seeding script, and the steps. The caches and the batch's brief set these conditions. Only two rules went out: to take the base build that the brief names, and to seed a tree of one's own if the brief gives none and to work only there.

**What the model does by itself:** it uses what its brief names. It does not know that a run changes the tree.

### 14. The old behaviour is looked at beside the change, and the change stays where it is

**Moment:** the edit is made, and the worker wants to know what the code did before. Mostly it wants to see its new test fail.

The habit is to take the edit back for a moment, with `git stash` or a checkout, build, look, and put it back. Here this costs two builds and starts the caches again, and an edit can get lost. The base build stands ready with the old code, so the question costs one run.

**Protects against:** minutes of building, and lost edits. No case is on file.

**Rests on:** the coordinator, from the same exploration and the batch's manual.

A strong model does not find this way by itself, since it cannot know the tool. The fact in the copy, that the old code runs beside the edit, does most of the work.

---

## For the writer

**What a strong model does without a rule**

- It uses the base build and the tree that its brief names (13).
- It searches for the citations of a name that it changes, once it knows that there are some (11).
- It does not cite a generated listing as proof, once it knows that it is generated (4).

**What it does not do by itself, going by what happened**

- It designs from the specification or from its program, and not from the library (2).
- It gives up a way when a rule refuses it, and does not look how the team got around that rule (2).
- It works around a gap (3).
- It writes the state of our implementations into the specification, also with the best intentions (6).
- It improves the team's prose when it was sent to correct it (7).

**What only names one case of a purpose**

- Dotted or functional, the element type of a `SUM`, and reachability: 2.
- No move out of the model program: core 2.
- To print the notes of a chapter first: 5, which is itself a case of core 4.
- 9 is a case of core 1 and 2, 11 of compiler 2, and 12 of core 18.

So this group needs six principles of its own: 1, 2 with 3, 6, 7 with 8, 13 and 14. For the others a fact in its place is enough, or a half sentence.

**What belongs elsewhere**

- Nothing belongs to a role's file.
- How to make and check the published pages is in the README of `explorations/coordinator/tools/spec-html/`. The copy keeps the call that a worker needs, and points there.

**What stays in the copies though it sounds like a rule**

- In `library.md`, the whole of what the export check and the binding of natives ask for, and which side of a header gives way in the three cases. The checker sets it, and for natives P-58.
- That the desugarer's calls are no precedent for code that names one library function. It is the reach of P-190. In December a blind review had cited exactly these names as a precedent.
- The section "Editing" of `library.md`, on comments in a source span. He was asked about it and wants it to stay until the parser is mended: `e9b32786-698a`, 10-09 04:44, "the paragraph should go out only when we fix that ledger when we improve the parcel" (parser).
- In `specification.md`, how each copy is cited, the four parts of a change, and the steps of the build.
- In `worktrees.md`, almost all.

**What the old text leaves out of a decision**

P-190 has a second half that no part of the skill gives. A native is for what the language cannot express, such as arithmetic on machine numbers, input and output, or the clock. It is never there to make code faster that Fortress can express. Whoever reads "Write a new native as …" in `library.md` stands just at the place where this matters. His words behind it: `1b71bdad-b719`, 12-12 13:11: "You are putting hacks into the compiler that build fast paths only for specific library functions that we are optimizing now for performance??" On the Java body for the matrix product: `7a355c43-3784`, 12-13 00:01, "question answers itself by applying principles that are already on record." The principle is core 13. A sentence here with the entry's number would be right by the record, but it would be new in the skill, so the writer says that it was added.

**Where the old text did not agree with itself**

- `library.md` told the worker to check microGPT under walk after a change of the library, without a condition. `interpreter.md` says: when the brief asks for it. The copy now only points to `interpreter.md`.

**Where two purposes pull apart**

- 6 and 8. The text names no defect, but it must not promise what does not run. A sentence that says what the language is may stand although an implementation lacks it: the ledger holds that. A sentence that tells the reader what the implementation does has to be true. For the opening chapters P-179 has decided it.
- 2 and core 3. The library's way says how to extend it. Which of two designs of the team's holds is another question, and there the later word counts.
- 1 and core 13. Something goes into the library because it is general, and not because microGPT would run faster with it.
