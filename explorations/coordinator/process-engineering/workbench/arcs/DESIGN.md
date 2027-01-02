<!-- The arc as a level of the workbench, for the curator and for whoever builds it: how the levels build on each other, with one real way from an arc down to the transcript; what the first arc on FACTS lacked, held against the report that was made from it; the requirements; the technical design with the IDs; how new talk becomes episodes and arcs by itself; the trial; and what is open. The third draft, of 2 January 2027, by his messages of that day (his words: evidence/his-words.md); the second is 9ef2f33fd4, and its analysis of the first iteration stands in evidence/first-iteration.md. A proposal: nothing of it is built but what "What stands already" names. -->

# The arc, second iteration

The workbench is the memory of our work. It has levels, and each level is made from the ones below it. The arc is the highest so far. This text first shows how the levels build on each other, because the arc follows from that. Then it says what the first arc on FACTS lacked, what an arc has to do, and how it is built.

## 1. How the workbench builds up what we know

### The levels, from the bottom

1. **The transcript.** The app writes down everything: what you and the coordinator say, each call of a tool, each result, and the work of every worker. It is far too large to read.
2. **The conversation.** A script cuts out of the transcript what you and the coordinator said to each other. That is some 17,000 messages with 11.8 million characters.
3. **The lenses.** A lens adds one kind of knowledge to the conversation, in a file of its own. Nothing in the conversation is changed. Some lenses are made by scripts: which files were touched, which commits were made, which workers ran, how a file grew day by day. The annotations are made by a small model. It marks the points of each message, 63,800 by now. For each point it says what the point does, such as ask, promise or refuse, which earlier point it answers, which one it takes back, and what its topic is.
4. **The episodes.** A strong model gets a stretch of the conversation together with its lenses. It writes down one matter of a few days: what brought it up, how it went, how it was done, and what came of it. There are 221 episodes with 1.3 million characters.
5. **The arcs.** A strong model gets all episodes on one subject, together with the lenses. It writes down how the subject went through all the months: what went wrong, what we tried, what came of it, and why.

### From one level to the next the same thing happens

- **A script gathers** the right pieces from the levels below.
- **A model reads them and writes a shorter account.** It keeps what matters for its own unit. For an episode that is one matter. For an arc it is one subject.
- **Each part of the account names the pieces that it was made from.** So what was left out is not lost. It stands one step further down.

Each of these steps makes the text some eight times shorter. The first arc on FACTS has 17,000 characters. The 23 episodes under it have some 140,000.

Then the loop closes. Somebody uses an arc to decide something or to do a piece of work. That is new conversation. It comes in at the bottom, gets its lenses, becomes an episode, and the episode goes into the arcs that it belongs to.

### One real way down

Question: why does the coordinator read only the first sentence of most facts?

1. **The arc** on FACTS has a section for that, `arc:facts#first-sentences-as-an-index`. It says that FACTS had become too long to read, and that shortening it had failed.
2. **The episode** `12-05-what-a-boot-reads` is named under that section. It tells how the coordinator made a wrong cut on 5 December and took it back within two hours.
3. **The annotated points** are named under that part of the episode. The point `2cd376aa-cc0d.1` is marked as "takes back", and leads to the promise that it takes back, `cca6f58c-3f8d.3`. It answers your point `af85e8c2-94c8.1`.
4. **The message** `af85e8c2-94c8` has your words: "I vaguely recall you arguing against this for the facts subset grounding the positions, before."
5. **The transcript** has the same message under the same ID. After it stands each file that the coordinator looked at before it answered.

It works upwards too. From your message one finds the episode, and from the episode the arcs.

### What goes from an episode into an arc

An arc takes from an episode only what matters for its own subject. So one episode gives different things to different arcs. The episode of 5 December is a good example:

- **The arc on FACTS takes:** the first sentences became an index that is read at each boot. The facts under your decisions are still read whole.
- **The arc on the boot takes:** the boot stayed at 260K tokens. 108K of them were there before anything was read.
- **The arc on the held list takes:** half of its points had been carried out, and nobody had taken them off.
- **The arc on fresh readers takes:** a reader passed the wrong cut, because the brief did not name your two orders.

That is the work of the model that writes the arc. It reads the episode whole and asks: what of this changed the course of my subject? Everything else stays in the episode.

And an arc is more than its episodes one after the other. Only across several of them one sees that a trouble came back, or that each cut of FACTS failed for the same reason. No episode can tell that, since each one ends with its days.

## 2. What the first arc on FACTS lacked

### How the report became good

You asked whether the report was shaped by prompts afterwards, or whether the way of writing arcs had become better. It was shaped afterwards.

- **The first report** was written from the arc in the night of 1 January. You could not stomach its style.
- **A new writer wrote it again** with a better brief. This writer had the arc, opened the episodes under it and read some 50 of our messages.
- **On 2 January the part on the boot was added,** after your comment.
- **Nothing of this went back into the brief by which arcs are written,** but a pointer to the style. So the next arc would have had the same faults.

### What the report took from the arc, and what it had to fetch

The arc and the report are two things. The arc is the material that a model works from. The report is one text made from it for you. So the two can be held against each other, and the difference shows what the arc lacked.

**From the arc came nearly everything:** the order of the story and all of its sections. Of the arc's thirteen sections twelve are in the story, and the last one is in the advice. So its form with named sections and fields was sound.

**The writer had to fetch these:**

- **What somebody had meant.** On 8 October only facts on our test tools were to leave the workers' lists. The arc said only that the facts were gone.
- **What you said about it later.** You accepted that clearer facts are longer. You wrote that a limit has to be soft. The arc lacked the one and had the other wrong.
- **An example.** The arc said that a repair brings a fact even when Fortress then does what everybody expects. The report names one: whole arrays print.
- **Three sentences of the arc were wrong,** all three on what you had said or had been told.
- **What FACTS did to the rest.** The coordinator carried the whole record in its context, and all its files together were too much. The arc had this only in pieces, because the coordinator had told its writer to leave the other files out.

The last one is what you missed, and it weighs most.

### What the draft of this morning got wrong

It threw the fields out. The reason was the page of 1 January that you called a "hodge podge". But on that page a script had printed the fields without their names. The fault lay in the print, and not in the fields. The draft was also built for a single use, and it put one line for each episode where the arc has to compress. [evidence/first-iteration.md has the whole analysis.]

## 3. The requirements

1. **Each level is made from the levels below it.** An arc is made from episodes and lenses. Its writer goes down to the conversation where an episode is silent.
2. **An arc keeps what is essential for its subject.** What went wrong, what was meant, what was tried, what came of it, why it worked or didn't, and what you said about it. Your words: "So that you have the full picture instead of partial understanding of the topic." [5130786c-2abe]
3. **Everything has an ID that never changes,** and each part names the IDs that it was made from. The IDs follow one scheme, and the same thing has the same name on every level. So one gets from any level to any other by a command.
4. **A subject is seen together with the others.** Where one part of the record pushes on another, both arcs say so and name each other's section.
5. **The form has a fixed frame and room for more.** A script needs some fields to work. A writer needs to add a field where the matter asks for one, as in the episodes.
6. **An arc grows with the episodes, and by itself.** New points become an episode, and the episode goes to its arcs. The writer then only looks "which sections were affected" and adds the change there. What stands there stays. [b25043ec-c179]
7. **It serves any use.** The coordinator before a decision, a planner, a worker with a design question, a report for you, the improvements to the skills: each takes from the same arcs what it needs. No use shapes the form.
8. **Several arcs fit into one context together.** Your words: "they still fit your memory". [5130786c-2abe]
9. **The subjects come out of the workbench.** Your words: "These things should come up as arcs unprompted if that workbench lens works well". [f6f9f11b-7d50]
10. **It is tested by using it,** one arc at a time, and you see the result before there is another one.
11. **Every level is written, checked and read through its scripts.** A model supplies what is to be said. A script puts it into the file, in one form, and refuses what is wrong. So we keep control over the system, and no level depends on a model that types a file correctly. What a user still has to do by hand becomes the next command. The episodes have worked like this since 31 December, when you asked: "What writes the YAML? Is there a script the workers call?" [7d78b92f-11a3, e6f8ac1b-2858]
12. **Every sentence rests on something one level down, and that is proved.** A script checks that each pointer leads somewhere. Then a small model checks that the sentence can be found in what the pointers lead to. For that the script puts both side by side. Your words on the arc: "it's the high-level summary which must be rock solid." [95e15255-be35, comment b1987b16-df4d]
13. **Scripts put the right context before each model,** so that none has to search for it. The annotations say what each passage does, what it goes back to, and what took its place later. Every writer and every reader of the levels above gets material that is drawn by these marks. Your words: "we should mechanize as much as possible of getting the right context in front of a model doing the whatever work". [7b42ae99-2863]
14. **Episodes and arcs are written halfway to ASD-STE100.** One thought in a sentence, first who acts and then what they do, the same name for the same thing all through, and no Claudisms. You asked for that on 1 January for the report, and on 2 January for the arcs too. It serves the one who loads an arc as well: a riddle costs a model the same second look, and what is said twice under two names looks like two things. The briefs for episodes and for arcs both end with the same section on style. The second reader marks each sentence at which one has to guess who did what. **No episode and no arc defines a term.** The skills have the glossary, and whoever reads an arc has the skills loaded. If a term is missing there, it goes into the glossary and not into the text. [bcd4a668-4c60, comment b1987b16-df4d]

## 4. The technical design

### The folder

All arcs stand in one folder, `arcs/`, one YAML file for each subject: `facts.yaml`, `boot.yaml`, `held-list.yaml`. The episodes stand beside them in the same way, with a folder for each year: `episodes/2026/12-05-what-a-boot-reads.yaml`. Briefs, checks and reports stand elsewhere.

### The IDs

An ID does two things. It names one thing and nothing else, and it should say to whoever reads it what the thing is about. So episodes, arcs and the sections of an arc have a name as their ID, and no number. Your words: "There it's much more useful to have the ids be semantic." [1cc52a72-e1a4] Numbers stand only where nobody could give names, such as for the 63,800 points, and where things have had a number for long, such as the facts.

- **A message** is eight and four digits: `af85e8c2-94c8`. These are the first twelve digits of the ID that the app gives to each record. It is the same in the transcript, the conversation and every lens.
- **An episode** is its date and its name: `12-05-what-a-boot-reads`.
- **An arc** is the word arc and its name: `arc:facts`. The word in front shows the level, since a bare name could be anything.
- **A batch** has its number: `batch:31`. A phase of the conversation has one too: `phase:79`. Today this number is only the place in a list. If one phase is added, all later numbers move, and the episodes point to the wrong phase. So each phase gets its number written down.
- **The rest** keeps the ID that it has: a fact `F-87`, a decision `P-48`, a gap `R-307`, a commit, a worker.

**A part is named by the whole and the part, by one rule on all levels:**

- **A part with a name stands behind a #.** A section of an arc is `arc:facts#searching-in-place-of-reading`, as you wrote it. A field of an episode is `12-05-what-a-boot-reads#course`. A rung of a batch is `batch:31#K`.
- **A part with a number stands behind a dot.** A point in a message is `af85e8c2-94c8.1`, and two points are `af85e8c2-94c8.1,3`. You settled this form with the coordinator on 31 December. [b7c51832-f83e, 04abba06-0b9a]

So one sees from the sign whether a name or a number follows. It changes nothing that stands: the points have the dot already, and no file yet writes a section together with its arc. Only the lens on the batches writes `31/K` today.

**In a text made from an arc** the sources stay as you liked them in the report on FACTS: short names in brackets that one can read. Two things are added. A section has the # in front, and the episode is named too. Such a source reads `#a-cut-without-a-yes`, `11-24-facts-grew-back`, `41d5414f-5012`. So one sees at a glance what is a section, what an episode and what a message. The arc itself is named once, at the head of the text.

These rules hold for all of them:

- **An ID never changes, and is never used again,** also where it is a name. What one wants to say better goes into the title, which can be written anew at any time, since nobody points to a title. You said the same about the facts on 13 October: with a stable identifier "we are free to rewrite the titles and contents freely". [74e154d0-1ec3]
- **If two episodes are joined or one is split,** the new file names the old IDs in the field `replaces`, and the commands still find them. We did not do that on 1 January. When the episodes were written anew, 119 of 281 names went.
- **The year of an episode is its folder,** and its name begins with the month and the day, as it does now. That was your idea, and it is simpler than a year in the name: all episodes have one form, and no ID changes. The name alone stays the ID. So a script refuses a new name that stands in another year already, and the commands look in all years. [comment d384a17b-c980]
- **From an ID one knows the file.** `arc:facts` is the file `arcs/facts.yaml`. Inside its own file a section is named without the arc, as the annotations name a point by its number alone.
- **A part points only downwards,** or sideways to another arc. The way up is found by a script, from the same pointers. So no link has to be kept in two places.
- **No level is skipped.** A text made from an arc names the section, and where its writer went further down, also the episode and the message. The report on FACTS names sections and messages and no episode, so there you could not see the level between them.
- **A script refuses a file** with an ID that leads nowhere, and a source that skips a level.

### One name for one thing

On 2 January the coordinator looked through the fields of all lenses, the episodes and the arcs. The same thing has different names on different levels, and some names mean two things. These are the names for all levels:

- **`id`** stands in a lens, and is the message that the line is about. That is so already. An episode, an arc and a section have their ID as the name of the file or of the section, so it is not written a second time.
- **`title`** is the one line that says what something is about. Today it is called `episode` in an episode, `arc` in an arc and `what` in a section of an arc. Below `known`, at the end of an arc, `what` is not the title but the text.
- **What the transcript has keeps the transcript's name.** You asked for that on 24 December: no "same information under different fields". The conversation and the lenses follow it: `timestamp` is the time of a message on every level, and `model`, `effort` and `usage` are called so too. [4205b4fa-469c, comment b7ff2f6d-ae3a]
- **`start` and `end`** say from when to when an episode, an arc or a section goes, each in a field of its own. You want to see the dates in the file. The transcript has no such pair: each record has one `timestamp`, and nothing there has a beginning and an end. Our lens on the workers has the pair and calls it `start` and `end`, in the form of the `timestamp`. So episodes, arcs and sections take the same, to the minute, such as `2026-12-05T09:23Z`. A date alone is allowed where no minute is known. With these two times `workbench.py` opens the talk between them. Today there is one field `when`, such as "2026-12-05 to 2026-12-07", which a script has to take apart. [comment 28765168-ef23]
- **A source has the name of the level to which it leads:** `points`, `episodes`, `arcs`, `commits`, `workers`, `docs`. Today the points stand in a field `from`. In the lens of the phases `from` is the point with which a phase begins. The field `arcs` is new. It names the sections of other arcs on which this one pushed, or which pushed on it.
- **`replaces`** names what something takes the place of. The annotations already use the word so, for a point that replaces an earlier one.
- **`made`, `model`, `effort`, `by` and `on`** say when something was made, by which model at which effort, by which brief or program, and from which state of the levels below. Today `by` holds the model and the brief together, in words. Nearly every lens says that in its first line. The arcs say it in other words, and the episodes don't say it at all.
- **`chain`** is for the points in the conversation that belong to one matter. The annotations call that `episode` today, so the word stands for two different levels.

In a list of IDs a space stands between two of them, because the comma joins the numbers of one whole. Today some fields use one and some the other.

What a lens found keeps its own names, such as `act` and `to` in the annotations. There the things differ, and one name for all would say less.

**The change comes before the trial,** so that the new arcs are written in the new form. A script renames the fields in the episodes, the three arcs, the phases and the annotations, and then compares: every text must be the same as before. For `start` and `end` the script takes the times of the first and the last point within the days of an episode. That was tried on 2 January: 215 of the 221 episodes have a point on both days. The other six get the date alone. The commands that read the fields change in the same step, and so does the program that marks new conversation.

### The fields

**The frame is fixed.** A script needs it.

- **For an episode and for an arc:** `title`, `start`, `end`, `made`, `model`, `effort`, `by`, `on`, and the sources.
- **For an arc:** also its sections, and what we know now.
- **For a section of an arc:** its name, which is its ID, `title`, `start`, `end`, `held`, which says whether it lasted, and its sources: `episodes`, `points`, `arcs`, and commits or reports where there are some.

**An arc is divided by topic, as the first ones were.** An episode tells one matter of a few days, so it needs no sections. An arc goes through months, so it has two parts. Each section in them has a name that says what it is about.

- **The sections,** in order of time, such as `arc:facts#a-few-hundred-bytes-each` or `arc:facts#searching-in-place-of-reading`. One section can join several episodes. In the files and in the drafts before this one they were called steps.
- **What we know now,** at the end, such as `arc:facts#a-clean-up-does-not-last`. It stands under `known`. Such an entry says what works or doesn't, and names the sections that show it, across all months. The first arc on FACTS has fifteen of them.

What we know now says only what the sections show. What you have seen yourself counts as seen.

**The story has the same four fields on both levels:** `matter`, what it was about and what was wrong, `course`, what was done, `outcome`, what came of it, and `open`, what was left. All 221 episodes have them. In the first arcs the same things were called `trouble`, `done` and `came`.

**Beside them a writer adds the fields that a matter needs.** In an episode that is `method` or `measured`, for example. In an arc it is mostly `meant`, what somebody wanted to reach, `why`, the reason that it lasted or didn't, and `curator`, what you said about it later.

**Each source stands under the field that rests on it,** on both levels. The episodes have that already for their points. In the first arcs the sources stood below a whole section, so no script could say which sentence rests on which source.

### An episode and an arc side by side

Both are shortened, and written by hand as they would stand in the new form.

The episode, `episodes/2026/12-05-what-a-boot-reads.yaml`:

```
title: >-
  The boot reads FACTS by its first
  sentences, after a wrong cut was
  taken back
start: 2026-12-05T09:23Z
end: 2026-12-07T02:15Z
matter: >-
  The curator asked whether FACTS was
  not being loaded by its openings.
  That was the last step of a plan, and
  nobody had taken it.
course: >-
  The coordinator cut the facts under
  the decisions, the one part that was
  to be read whole. Two hours later it
  took that back.
outcome: >-
  Each boot reads the openings of all
  facts, and the cited facts whole. The
  boot did not get smaller.
open: >-
  Nothing takes a line off the held
  list when its point is done.
method: >-
  One worker judged each of the 71
  points on the held list, with
  evidence for each.
points:
  matter: d6c8d9a7-1b08.2,3,4
  course: cca6f58c-3f8d.1,2,3,4
  outcome: cd3e4161-dd19.1,2
  open: ebf95d65-f6bd.5
  method: ae163f4e-930e.7,8
commits:
  course: 5e335f6f88 fff9c360b8
```

The arc, `arcs/facts.yaml`, with one of its sections and one entry of what we know now:

```
title: >-
  FACTS, what we have found out about
  Fortress, and how it reaches whoever
  needs it
start: 2026-08-24
end: 2026-12-31
sections:
  first-sentences-as-an-index:
    title: >-
      The first sentences of FACTS as
      an index
    start: 2026-11-30T15:06Z
    end: 2026-12-07T02:15Z
    matter: >-
      FACTS took some 170K tokens when
      it was read whole. To shorten it
      had failed the week before.
    meant: >-
      The coordinator sees of every
      fact what it is about, and reads
      it whole before it acts on it.
    course: >-
      Each fact was brought to one
      subject, with a first sentence
      that tells it. Nobody told the
      boot to read these sentences,
      until the curator asked.
    outcome: >-
      Each boot reads them. The boot
      did not get smaller.
    held: yes
    episodes:
      matter: 11-30-facts-by-openings
      course: 11-30-facts-by-openings
      outcome: 12-05-what-a-boot-reads
    points:
      meant: 15c192df-793c.2
      course: af85e8c2-94c8.1
    arcs:
      outcome: arc:boot#before-the-record
known:
  a-clean-up-does-not-last:
    title: >-
      A clean-up of FACTS does not last
    state: does not work
    text: >-
      After each cut the file came back
      to about its old size, because
      new facts kept coming in.
    sections: the-great-cut-of-october
```

So they differ only where the levels differ:

- **Only an arc has** `sections` and `known`, and in a section `held`, `episodes` and `arcs`.
- **Only an episode has** what leads to the days themselves: the workers, the phases of the conversation, and its kind of matter.

### How an arc is written

1. **The subject.** The annotations have topics, and a list joins those that belong together. A reader who knew nothing of our lists has also sorted the episodes under 54 subjects. The subjects come from these two.
2. **A script gathers** the episodes of the subject by the topics of their points, the ties between them, and the lenses that fit: how the file grew, what we had agreed, the mistakes. It also lists what else was changed in the record in the same weeks.
3. **A writer reads the episodes whole,** in order of time. For each one it asks what changed the course of its subject. It puts episodes together where they belong to one section, and goes down to the messages for what somebody meant and for what you said later.
4. **The writer looks sideways.** At each section: what else in the record pushed here, and what did this change push on? This question was forbidden in the first iteration.
5. **The writer hands over each section,** and `arc.py put` writes it into the file and checks the frame and every ID. Nobody types in the file itself.
6. **A second reader holds the sections against the episodes:** what is wrong, and what is essential and missing.

The brief for the writer exists, `write.md`. It gets steps 3 and 4 and the two new fields. The section on style stands in it since 1 January, but the three arcs were written before that.

### The commands

These exist since 1 January, and work:

- `arc.py facts` prints an arc. `arc.py facts first-sentences-as-an-index` prints a section, and below it its episodes and points, a sentence for each.
- `arc.py --of ID` goes up: to which arcs and sections does this message, episode, commit or file belong?
- `arc.py --steps 'came back'` asks across all arcs.
- `arc.py --stale` shows what was said on the subject since the arc was written.

These are added:

- **A print with the names of the fields,** so that one hears what is what.
- **Several arcs together,** in one order of time: `arc.py facts boot`. A section that another one names in `arcs` is printed beside it.
- **A choice of fields.** With the story alone the arc on FACTS has some 9,500 characters in place of 17,000. Twelve arcs of that size would take some 40K tokens together, and most subjects are smaller than FACTS. The rest stays one call away. So the size is settled when one prints, and the writer need not leave out what matters.
- **An arc as it stood on a day,** for tests.
- **The context for a question:** from a message or a few words to the fitting arcs, their sections, their episodes and your own words on it.

### Every level goes through its scripts

**How it came about with the episodes.** In the morning of 31 December the workers typed the files by hand. A script only looked afterwards whether the IDs led somewhere. You could not fit the lines on your phone, and asked what writes the YAML. Since then `episode.py` writes each file. The worker fills in the fields. The script wraps every line under 80 characters, compares that no word has changed, and checks the fields, the IDs, the commits and the paths. Later it got the commands for reading: the episodes on a subject, those of one kind, one episode whole, and its sources.

**What the arcs have of that.**

- **For the form and the check: the same.** `arc.py --check` wraps the lines and checks an arc, as the script of the episodes does.
- **For writing: nothing.** The three writers changed the text in the file directly, 251 times. On the morning of 2 January a clone added the part on the boot in the same way. No command puts one section in, and nothing would notice if another section changed with it.
- **For reading: only in part.** The writer of the report that you liked read the arc as a plain file, and not through `arc.py`. It copied the names of 26 episodes and 50 messages into loops of its own. It cut the output off where it was too long, so the ends of four episodes stayed unseen. It opened no annotation.
- **For the reports: nothing checks the sources.** A source in brackets can lead nowhere or skip a level, and no script says so.

**The commands that are added for writing:**

- **`arc.py put facts#a-limit-of-length FILE`** puts one section into an arc, a new one or one in place of the old. It writes in the one form, checks every ID, and adds the day, the episode and who wrote it. It refuses the text if any other section would change. The process of section 5 uses this command too.
- **`episode.py put`** does the same for a field of an episode.
- **The check runs before each commit of the folder.** A file that fails is not taken.
- **A check for reports** looks up each source, and says which one leads nowhere or skips a level.

**And for reading:**

- **A section with everything under it:** `arc.py facts#a-few-hundred-bytes-each --whole` prints the section, its episodes whole, and each message with its annotations and the talk around it.
- **Several messages at once.** Today `workbench.py` takes one ID, so each list of messages needed a loop.
- **Long output in parts.** A command says how much is left and how to go on, so nothing falls off at the end without a word.
- **The size of a file on given days,** a line for each.

**How we find what is still missing.** The writer of the first arc could run nothing but the commands of the workbench and git. A script counted its calls, and at the end it had to say what the workbench lacked. It named seven things, and five of them were built the same night. The coordinator launched the writer of the good report by hand, outside that process. So nobody asked, and nothing was built. From now on every writer starts through the process, also the writer of a report. A script sorts its calls into three: commands of the workbench, files opened past them, and shell code of its own. What was done by hand more than once becomes a command or an option.

### The annotations bring each model its context

You asked whether the episodes and the arcs make good use of the annotations and their classes. [96e9b84d-46d7, 7b42ae99-2863]

**Hardly, so far.** Each point of the talk has a role: a question, an order, a yes, a no, a promise, a statement, something taken back. Beside the role can stand that it is to hold from now on, holds under a condition, is not sure, or is put off. Ties lead from a point to what it answers, and to what it replaces or takes back. The makers of the episodes used the points as addresses only. The writer of the first arc on FACTS asked the annotations 43 times, mostly by day and by speaker, and once by a role. No check has used a role or a tie.

**The role stands beside each passage, and the model that checks reads both.** The arc said that you refused limits of length. None of the three passages below it is a no. All three are marked "to hold from now on", and two of them "under a condition". The model sees the sentence, your words and these roles on one sheet. A script alone can't make that comparison, because nothing in a summary says which kind of point its sentence speaks of. The trial script had a list of words for it, such as "refused", and that is out (you, 2 January).

**One script draws the context, in two widths.** [evidence/context-by-marks.py, tried on 2 January]

**The narrow one is for the simple check:**

- the passage, with its role
- your whole message, if the passage is yours and the message has up to 1,500 characters; that holds for three of four
- what the passage answers
- the last word on it, where a mark leads there

For a whole episode, in the middle, that is some 21,000 characters, or 6,000 tokens.

**The wide one is for a conflict:**

- all points of the message in their order, each with its role
- what the passage goes back to, and what it replaces
- what replaced it later, took it back or said it again
- what the other one said to it
- the nearest points of the same chain
- what you said later on the same topic, as far as it is a no, a decision, a rule or a fault that you found

For one passage that is 2,500 characters in the middle, and 14,000 at most.

**The script goes wide by itself** when one of three things is so: the small model found no full support, a later word took the place of the passage, or the same message holds a yes beside a no or beside something put off.

**Two real cases:**

- **One message that says both.** On 24 November you wrote: "Then yes, it covers the go". The next sentence was: "but do not launch it right now." The mark says that the second takes the place of the first. So the script shows both already in the narrow width, and a reader sees at once that you did not want the launch then. [c8e391fb-a318]
- **The soft limit.** The wide context has 14 passages with 2,100 characters. Among them is the coordinator's answer: "the work doesn't compress to that size". Nothing in it is a refusal. [5713c0ea-260e.4]

**The last word comes for nothing.** The episodes cite 16,200 points. 801 of them were replaced or taken back within the days of the same episode, and for 211 the episode doesn't name the later word. Of nine that the coordinator looked at, four mattered. In one the coordinator said that it was recording a decision, and a minute later that it was taking this out again.

**What the marks miss.** You can correct yourself within one message, and the marks often don't say so. The coordinator searched your messages for words such as "I meant" and "on the other hand", and found some thirty places where you really correct yourself or weigh two sides. In twelve of them a mark says it. So the script does not rely on a tie there. It gives the whole message, and the model reads it.

**The same script serves those who write:**

- **The writer of an episode** gets the material sorted by role: what you wanted, what was decided, refused, admitted and put off, each with the last word on it. What stood open at the end comes from the same marks: orders and promises to which nothing finished leads.
- **The second reader** looks for what is missing, and gets a list for that. The chains under the episodes hold 5,900 points of yours that are a no, a decision, a rule or a fault that you found. 1,970 of them stand in no field, and neither does another point of the same message. That is nine for each episode. Most are left out rightly. But in the episode on light and full boots one of them reads: "we stop the review practice because we rely on the behavior encoded in the workflow". [daa588c7-4cd3.14]
- **The writer of an arc** gets for each remedy what the marks say of its fate: who said the same again, who found that it was not kept, what took its place. The command for that exists, `marks.py --became`. The first writer used it once.

### Is every sentence grounded?

You asked whether our workflows had a step that checks an account against its sources. They had, and each in another way. [95e15255-be35]

- **The annotations.** A script checks each answer of a model: the words that it marks have to stand in the message, and each pointer has to lead to a point. No second model looks at the marks each day. But for the ties between points that lie far apart there was just the step that you describe. A script put the words of both points side by side, and a model judged each of the 6,906 ties. Five in a hundred were wrong. [reading-blocks/ACROSS.md]
- **The episodes.** In the first workflow, of 31 December, a second worker, Opus, went to each point that a field names and asked whether it carries the field. Then nearly all episodes were written anew. In that run the second worker held the account against the days, and nobody asked for it point by point any more.
- **The arcs.** A checker took the sentences at the end one by one, those on what we know now. The sections before them were held against the history as a whole, and not sentence by sentence.

So we never had it as a mechanical step. Each checker had to open the sources by itself.

**That the pointers exist is solid.** The 221 episodes have 17,500 pointers to points, and none leads nowhere. The script that writes the files sees to that. Only 21 of their 1,208 fields name no point at all. [evidence/grounding-sizes.py]

**That a sentence is true to its pointers is not.** The first arc on FACTS had three wrong sentences that got past all checks. They show the three things that can happen:

1. **The source says something else.** The arc said: "In November the curator refused limits of length." The pointer below it leads to your words: "So the limit is soft, and when the entry requires it, it can go over the limit." Whoever puts the two side by side sees it at once.
2. **The pointers don't tell it.** The arc said that the rewriting of 8 October "dropped the limit unnoticed". In truth it kept the words "a few lines" and dropped the number. None of the three pointers says anything about that day.
3. **Something is said not to have happened.** The arc said that you were not told what the landing does. No single source can show that. One has to search, and a search would have found that you were told on 24 November.

**The check, in six steps:**

1. **A script looks, without a model.** Does each pointer lead somewhere? Does each field name a source? Does each quotation stand word for word in the source? Which numbers and dates of a sentence are not in the source?
2. **The script puts the sheet together.** For each section it prints the sentences with a number, and below them what the pointers lead to, in the narrow width. A bare "Yes" tells a reader nothing without the question. Below a step of an arc also stand the fields of its episodes.
3. **A small model answers one narrow question for each sentence:** which of these sources carries it, and does it carry all of it? It can say "all", "only this part", "the source says otherwise" or "nothing here". The script refuses an answer that names a source which isn't on the sheet. If all sentences are carried, the section has passed.
4. **If the source says otherwise, or two passages pull against each other,** a larger model gets the wide context and says what holds. The writer corrects the sentence by that, and it goes through step 3 again.
5. **If nothing is there, or only a part,** the model gets the whole material that the writer had before it, and looks for the place. The script adds that pointer and asks step 3 once more. If the place isn't there either, the sentence goes back to the writer, who mends it or takes it out.
6. **What was made from the sentence is checked too.** A script lists the arcs and reports that name this section, so that the old sentence does not live on above.

This works because the process of section 5 gives a writer all its material in one piece. So we know what the writer had before it. For the episodes that stand, the script gathers the same material anew from their days.

**What the form needs for that:**

- **Each field names all its sources,** also the commits, the reports and what a worker was told. An episode names those once for the whole file today. So no script can say which sentence rests on a commit, and many quotations come from a brief.
- **A sentence that draws a conclusion says so.** In an arc the writer may see what no episode says, such as that each cut failed for the same reason. Such a sentence names the sections from which it follows, and the question is whether it follows from them.

**What it costs.** A field in the middle has nine sentences on six pointers. An episode in the middle has some 6,000 characters of text. With the narrow context that is some 27,000, or 8,000 tokens. That is little beside the writing. All 221 episodes together would be some two million tokens for a small model.

**What it can't find** is what is missing, and whether the account tells the matter rightly as a whole. For that the second reader stays. But that one need not open each source any more.

### What stands already

The transcript, the conversation, the lenses and the episodes stand, with their IDs. So do the commands above and three arcs in the first form. Their sections and sources can be kept. What they need is the new fields and the look sideways. The three wrong sentences of the arc on FACTS are mended by hand, and the trial has the process do it again. For the two other arcs nobody has gone back to the sources since they were checked on 1 January, so nothing is built on them before they have passed the check of "Is every sentence grounded?".

## 5. How new talk becomes episodes and arcs by itself

You asked on 2 January why this does not run yet, since the pieces for it are there. [b25043ec-c179]

### What runs today

After each turn a hook saves the transcript, and a script cuts the new conversation out of it. When some 38,000 characters have come together, or when a compaction has ended a part of the talk, models read it, most of them small ones. They mark the points, say which earlier point each one answers, and gather the points on one thing into a chain. All this is committed and pushed with the transcripts. The talk of 2 January up to 10:37 was marked at 10:58.

A command already prints a line for each chain: what you wanted, and what came of it. Two of the lines of 2 January:

- "The curator wanted the next step on the critical path. The FACTS synthesis was written, points 1 to 3 landed and point 4 was dropped."
- "The curator wanted arcs that give the coordinator the full picture of the record with drill-down. Analysis, requirements and technical design of the second iteration are written; the trial is still to come."

So the points do gather upwards. They stop one level below the episode.

### Why it stops there

- **A chain is smaller than an episode.** Half of the larger chains are over within 40 minutes. An episode draws on ten of them, in the middle of all 221. On 31 December the coordinator put them together by hand, in a list that it typed.
- **Each writer had to look for its own material.** It searched the talk, the reports and the work of the workers with tools. So one episode took 0.4 million tokens. The coordinator held that for too much to run each day, and did not ask what a script could gather.
- **It was built as one run over the old talk.** You said on 31 December that the process for new talk has to become good enough by trying, looking and mending. The coordinator had a plan for that and never began. [efc11998-707c, cd71ac3c-ba2a]

And there is a leak, found on 2 January. **When a clone takes your comments on a page, they don't reach the conversation.** Your two comments on the report on FACTS, of 06:35 and 06:41, stand only in the transcript of the clone. So no episode would know what you missed in the report. The script that cuts the conversation has to take your comments from there too. This comes first.

### The steps

1. **The points are marked,** as today.
2. **A small model joins the chains.** It gets the lines of the new chains, and for each one the last three episodes on its subject, however old they are. It says which chains go on from an episode and which begin something new. What decides that stands below, under "When does new talk still belong to the last episode?"
3. **A script gathers the material.** For each episode: the talk of its chains, the role of each point with the last word on it, the sentence on each point, what the workers of these hours were told and gave back, and the commits. The talk alone is some 52,000 characters for an episode in the middle, which is 14,000 tokens. So a writer can get it whole.
4. **A strong model writes the episode,** from this material and with no tools. If the talk goes on from an episode, the writer also gets the account that stands. It writes the account anew from the talk itself, and not from the old account alone. Otherwise a mistake or a gap would go from one version to the next.
5. **The account is checked twice.** First sentence by sentence against its pointers, as section 4 says under "Is every sentence grounded?". Then a second model holds the whole account against the same material, and says what is missing and what is told wrongly. The writer mends it once.
6. **The writer gets one more question,** in the same session: which ties between the points of this episode are missing? What it names goes back into the annotations. That stands below, under "The writer gives something back".
7. **The episode goes to its arcs.** A script finds them by the topics of its points. For each one a strong model gets the arc and the episode, and answers only with what changes: a new section, a sentence more in a named section, or a sentence there that is no longer true. A script puts this in with the date and the episode's ID. It refuses the answer if any other section would change. What was added is checked against its pointers too. If the episode adds nothing to an arc, nothing is written. An episode that fits no arc waits. When a second one on the same subject comes, a new arc begins.
8. **All of it is committed and pushed,** with the annotations.

An episode is written again only when something joins it, and then its section in an arc is written again too. Otherwise neither is touched. A new episode adds something below.

### The writer gives something back

You asked whether the writer of an episode, who has the whole matter before it, can take a second turn and mend the annotations. [4332aafb-7167, 8926e4c3-7d85, 55a31fce-5cc6]

**Yes, and it is worth it.** The coordinator counted first, and then tried it. [evidence/ties-from-the-episodes/README.md]

**Where the annotations break: at the compactions.** A reader of the annotations sees one stretch of the talk at a time. Within one part of the talk, 84 percent of the messages of an episode lead back to an earlier one of it. But an episode goes on after a compaction 822 times, and in 73 percent of these no tie at all leads back over it. The lens that was to close this gap has read 80 of 261 subjects.

**What comes for nothing.** An episode names all its points, on both sides of a compaction. So a script can go from a point up to its episode, and from there to all its other points. That closes the gap as far as what belongs together. No model has to read anything for it.

**What the writer adds** is how two points hang together: it says the same again, it takes the place of the other, it shows that the other was not kept, or it says that the thing is done. In the trial, eight episodes had 364 such ties on file. Readers with the talk and the account before them found 87 more that a judge called right, and 3 that were wrong. 34 were a matter of view.

**With the real writers:** the sessions that wrote two of these episodes on 31 December were reawakened, each with the context that it had then. They found 27 right ties in these two. A reader who got only the points found 19. So what the writer knows does help.

**So the writer is asked right after the episode is written.** Its context is still in the cache then, and the answer has 3,000 to 5,000 tokens. The script refuses a tie that leads nowhere or is on file already. The second model of step 5 says of each whether it is right, half right or wrong. Then they go into the lens for ties over long distances, with the name of the episode from which they came. The marks of the readers stay as they are.

**What the writer is not asked:** whether a role is wrong. Most of its objections fell on words that our scheme means otherwise. A complaint is marked as a no there, for example.

### What stands open helps the marking

The model that marks new talk sees only the last points before it. So it can't tie a message of today to an order of three weeks ago. What stands open could help it, and that list exists: `marks.py --owed`, built on the annotations at your word of 24 December ("You know, the open points"). Each open matter in it is a point with an ID already, so nothing in the episodes has to be marked for this. [ed63b51f-05b0]

Today the list is far too long, 2,248 matters with 9,796 entries. Most of them are done, and no tie says so. Of the ties that the trial above found missing, half say just that. So the two belong together: the writer's second question closes what is done, and what is left is short enough to be given to the model that marks, for the topics of the new talk. The Sonnet inventory stays beside it: it reads the last stretch whole and holds it against the files, which the marks can't do.

To be tried: ties over long distances that are known, once with the open matters of the topic and once without.

### When does new talk still belong to the last episode?

The draft before this one closed an episode after three days without news. That number was a guess of the coordinator's. You asked what the episodes that we have say about it. [ac726435-8f74, evidence/episode-ends.py]

**How we split them on 31 December.** No clock was used. First a writer had made a file for each fault, and that tore one talk into several files. So for each stretch of the talk one worker read all files and decided anew which of them are one talk. The question was whether one message led to the next. 78 accounts were joined from several files that way, and 62 files or parts were kept apart, each with its reason.

- **Joined:** one question or one finding led to the next, or one message of yours began both.
- **Kept apart:** the talk had a new occasion, or went its own way with a question of its own. That also holds for two talks on the same subject in the same night. In 14 of the 62 cases the reason says too that both would not fit into one account.

**What a clock would have done.** The coordinator counted the silences inside the 221 episodes, and the time between an episode and the next one on the same subject.

- **After a day without news,** the matter still came back in the same episode in 28 percent of the cases. After two days it was 9 percent, after three days 5, and after a week 1.
- **Three days would have cut ten episodes in two.** The longest silence was seventeen days. On 1 December you forbade the specification to name rows of the gap ledger. The clean-up was done on 24 December. That is one matter.
- **A short silence doesn't join either.** Of the new episodes on a subject that we had already, 41 percent began within three days after the last one, or beside it. They were new matters all the same.

So time says how likely it is, and it can't decide.

**Do episodes on one subject overlap?** Yes, and that is why it is not enough to keep only the last one open. 101 pairs of episodes on one subject ran side by side for a while, in 39 of the 54 subjects. There were never more than three at once. From 30 November to 5 December there were three on FACTS: its first sentences became an index, the workflow after a batch was corrected, and the two of you settled what goes into the record at all. An arc has a wide subject, and an episode is one matter in it. Two episodes on the same matter don't exist, because those were joined.

Then the coordinator counted to which episode the talk came back after a pause of more than six hours. That happened 317 times. In 90 percent it was the last one that had been talked about on its subject. In all 317 it was one of the last three. [95e15255-be35, evidence/episode-ends.py]

**The rule from the data: the last three episodes on a subject stay open, and all older ones are closed.** No clock closes one. For each new chain the model asks two questions about these three:

1. **Does the new talk go on from the episode?** It answers the last step, or carries out or takes up what stood open there. Then it joins, also after weeks.
2. **Or does it have a new occasion and go its own way?** Then it is a new episode, also if it is the same subject and the same night. The arc ties the two together, and says when a trouble came back.

If an account would no longer fit into five minutes of listening, the part with a question of its own becomes an episode of its own.

A script gives the model what it can find: what stood open in the episode, how long it has been silent, and whether a point of the new talk is linked to one of its points. Such a link helps and does not decide either. It was there in 47 percent of the cases where the matter came back after more than a day, and in 24 percent of the new episodes within a week.

**What this data can't tell.** It shows how one reader for each stretch cut the talk, and the coordinator had chosen the stretches before. You accepted three accounts and did not look at the cuts.

### When it runs

**When a part of the talk ends,** by a compaction or a `/clear`, and after a pause of three hours. At these moments the coordinator loses its own view of the talk. After each turn would be too often, because an episode would then be written ten times a day.

It takes some minutes until the last talk is marked and the episodes are written. The boot does not wait for that. For the last hours the coordinator has the summary and the inventory.

### Where episodes and arcs lie

**The annotations go with the backup of the transcripts. The episodes and the arcs do not.** They lie on `main`, and somebody commits them by hand.

They move to the other lenses, into the folder of the workbench that the backup commits and pushes. You agreed to this and to the pause of three hours. [ac726435-8f74] A step that runs by itself can't write to `main`: while a batch is gathered there, nobody may commit. In the workbench's folder one lock and one commit serve all levels. The briefs and the programs stay on `main`. In the same move the 221 episodes go into the folder `2026`. So the links from our reports to an episode have to be changed only once.

### What keeps it safe

- The models get no tools, so they can change nothing. A script writes the files.
- If a step fails, what stood before stays, and the step comes again at the next turn.
- There is a limit for each day, a switch, and a command that says whether all is well, as for the annotations.
- Each episode says that it was written by this process, until a person has looked at it.

### What it costs

Some 0.1 million tokens each time an episode is written, with its check and its arcs, in place of 0.4. With two episodes a day, each written twice on average, that is some 2.8 million tokens a week, or 0.7 percent of your week. These are estimates, and the trial counts them.

**What the upkeep really costs is counted by itself,** as you asked on 2 January. The command `workbench.py --week FROM TO` says what each day of the workbench took of your week, apart from the talk, the clones and the batches. Each step that runs by itself works in a folder with its own name, and by that name a script counts it. So the episodes and the arcs will show up there from their first run.

The steps that run today, the annotations and the inventory, took 0.4 percent in the week to 1 January, between nothing and 0.13 a day. Once the episodes and the arcs run as well, this number should come to rest at a new height. If it goes on growing, something is wrong. [scripts/week.py]

## 6. The trial

### First: the newest talk

The talk about FACTS and the arcs since 31 December is a good case. It has run over three parts, with compactions between them, and your feedback is in it.

1. **The process writes the walkthrough of 25 December,** and is not shown any account of it. We hold the result against the one that you accepted. So we see whether a writer without tools is good enough, before it writes anything new.
2. **The episode on FACTS and the arcs is written three times,** after each of the three parts, as if the process had run. Then it is written once more, in one go from everything. If the third version lacks something that the single one has, then writing again and again loses things.
3. **We look for your feedback in it:** the style that you refused, the order of the reports, the doubt about what facts are worth, the page that you called a hodge podge, the weight of the whole record, an arc that is no report, the way down, the fields, the names as IDs. Each has to be there, with what it changed.
4. **The small model decides sixty old cases,** without seeing how we cut them: thirty where a matter came back after more than a day, and thirty where a new episode began on the same subject within a week. Where it decides otherwise than we did, somebody reads the talk and says who was right.
5. **Sonnet and Haiku check the sources,** each at low, medium and high effort, and Opus at low beside them. They get sheets whose faults we know. One is the arc on FACTS as it was first written, with its three wrong sentences and those that its checker found. The others are six episodes, the three that you accepted among them, in which we plant faults: a number changed, another actor, a "not" left out, a pointer taken away or led elsewhere. We count the faults that each reader finds, its false alarms, and what it costs. The cheapest that finds nearly all with few false alarms does the check from then on. The sheets come in the narrow width. For each fault that a reader misses, we look whether the wide one would have shown it.
6. **The process mends the arc on FACTS, and nobody does it by hand.** The coordinator has corrected its faults by hand. That helps this one arc and shows nothing about the process. So the trial begins with the arc as it stood after its checks on 1 January, with the three wrong sentences and a wrong number in it. [6cd821de48] The reader chosen in step 5 goes through all sections. Where a sentence fails, the writer gets that section again with the passages, and a script puts the new one in. A section that passes stays as it is, to the letter, also in its old style: here only the truth is tried. The new style is tried on the arcs of the second part, which are written anew. So the same arc should come out, without the faults. The arc that was mended by hand is only the answer key, and no writer sees it. If a fault is left, or a good section has changed, the process is mended and runs again, and not the arc. Your words: "shouldn't we just rerun the prompts on the sections with these checks we want to trial". [comment b1987b16-df4d]
7. **This arc gets the episode of step 2.** On the morning of 2 January a clone added the short start and the weight of all files by hand. The process has to find these two places by itself, and leave the other sections as they are.
8. **Six more writers are reawakened,** if you want it. Two were asked already. With all eight we would know how much the real context adds. It costs 1.5 million tokens, since their cache has run out, and it is not in the sum below.

There is some ground for the fifth step already. In the trial of 24 December a cheap reader did well where the question was narrow and it needed only the points. It did badly as the first reader of a whole text that a larger one then corrected. And when episodes were read on 31 December, Haiku missed a passage that Sonnet found at medium and at high effort. So the coordinator expects Sonnet, and the trial decides. [reading-blocks/PILOT.md, accounts/README.md]

You hear the episode and see the changed sections of the arc. What you find goes into the briefs. After that the process is switched on.

### Then: FACTS once more, and the boot beside it

This arc on FACTS is written from the episodes by the new brief, and its writer gets no earlier arc. FACTS, because there is a first arc and a report to compare with. The boot, because you missed it there, and because one arc alone cannot show whether two fit together.

1. **The report from the arc alone.** A writer gets the new arc on FACTS and nothing else, and writes the report. It is held against the one that you have read. What is missing there, the arc still lacks.
2. **Both arcs together.** A fresh session gets them and your question of 2 January: how did the record as a whole weigh on the coordinator, and how did its parts act on each other?
3. **The calls of each writer are sorted.** What did it do by hand, and which command was missing? No file of an arc may have been changed without the command.
4. **What is still wrong gets counted.** An Opus that had no part in the writing or in the check takes both arcs, sentence by sentence, to the talk itself, and not only to the pointers. What it finds has got past the check, as the three sentences did on 1 January. Each fault is mended, and the step that should have caught it too. No other arc is begun while this reader still finds a sentence that would mislead somebody.
5. **Then the coordinator loads both,** and you talk with it.

### The cost of both

Some 2.6 million tokens, or a little over half a percent of your week:

- 0.1 for the new names of the fields
- 0.4 to build the steps of section 5
- 0.5 for the trial on the newest talk, with the sixty old cases
- 0.2 for the check of the sources: the script, and the seven readers on the same sheets
- 0.1 for the mending of the first arc on FACTS by the process
- 0.4 for the two arcs with their check
- 0.35 for the commands, those for writing included
- 0.35 for the tests of the two arcs
- 0.2 for the count of what is still wrong in them

After that come the arcs on the rest of the record.

## 7. What is open

- **The days since 31 December.** No episode stands for them yet. The trial writes those on FACTS and the arcs. The others follow when the process is switched on.
- **Arcs on Fortress itself,** such as numerals or dispatch. The form fits them. But most days of plain work on Fortress have no episodes, and an arc can't be made from what is not there.
- **The names of the episodes.** They stay as they are from now on. For the 119 that went, the lists of 1 January say what became of each, and a script can fill in `replaces`.
