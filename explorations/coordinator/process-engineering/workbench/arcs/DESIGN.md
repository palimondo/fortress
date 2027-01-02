<!-- The arc in its second iteration, for the curator and for whoever builds it: first what went wrong in the first iteration, step by step, and what of it stays; then the requirements, each with his words, the failure that it ends and the test that shows it met; the technical design; the design held against each failure; the trial; and what is open. By his messages of 2 January 2027, 10:21 to 10:31 UTC (4411bab7-bcea, 639fd31e-3f66, 5130786c-2abe, b99841e6-3848). A proposal: nothing of it is built but the sample and the counts (evidence/sample-boot.yaml, evidence/counts.py). His words on the arc in order of time: evidence/his-words.md. -->

# The arc, second iteration

An arc follows one topic of our work through all the months, such as the boot or FACTS. It lies above the episodes. This text begins with what went wrong in the first iteration. The requirements and the design follow from that. At the end stands the trial. All times are UTC.

## 1. What went wrong the first time

### Step by step

- **24 December.** You described a level above the annotations: topics, "the connections between them", "like an index". It was to bring a worker the right context "through mostly mechanical manners". The coordinator wrote that into the requirements of the workbench, as numbers 21 to 23. [0d8252c0-b828, ef5c212a-3f73]
- **31 December, 07:48.** You asked for a "map that extracts chains of messages". The coordinator gave an example that was right: your order to mend the gaps as we go, followed over five weeks. Nobody built it. Our work went into the episodes, which tell a few days each. [930175b2-8260, 0c0af977-bcd7]
- **31 December, 16:47.** You asked where the layer above the episodes was, because it was to feed the rewrite of the skills. Here the idea changed. The coordinator proposed a file for each topic that ends with what works and what doesn't. That is a verdict for the skills, and no map. You did not answer this proposal. Your next message was about the cost. [03c24e58-d13b, ff307d25-5c52]
- **31 December, 22:07 to 22:31.** The coordinator planned the layer with you. It looked up its own proposal of the afternoon, and not your words of 24 December. It made up six "handovers", and you threw them out. Then it went back to its proposal and took that for agreed. [d2c6e4ff-db93, 1ba50663-c324]
- **1 January, 01:39.** You wrote that an arc is a lens and "not an exercise in report writing". The coordinator answered that an arc is data. But it kept the purpose, and only cut the report into fields: trouble, done, came, held. [fbb31153-8646, ce20d480-a5eb]
- **1 January, 01:44.** A reader who knew nothing of our lists had sorted 209 of the 221 episodes under 54 topics that come back, in order of time. That was the map. The coordinator used it only to choose the next topic. [76d3f287-0ab8]
- **The cut.** The coordinator wrote what belongs to the arc on FACTS. The other files of the record belonged to it "only where the way of a fact leads through them". So nobody told how FACTS, the boot and your decisions act on each other.
- **The writing.** One writer had 2,500 words for everything. All three writers say that they cut things which mattered.
- **The checks.** Readers held each arc against git and your messages, and found four, five and three claims that would have misled somebody. They asked whether the arc is true. Nobody asked it a real question to see whether it helps.
- **The same night.** The second arc began 17 minutes after the first was done, and the third right after the second. Neither you nor the coordinator had looked at the first.
- **1 January, 07:52.** You met the arcs as a page to read from top to bottom. You called it an "incoherent hodge podge".

### Why nobody noticed

- **Each step looked at the step before it, and none at your first words.** Between 24 and 31 December the coordinator was compacted more than ten times. After that it had its own version of what you wanted.
- **Your short answers were taken for more than they said.** You agreed with the example on FACTS. You never agreed with the form.
- **Every check asked whether the text is true.** None asked what it is for.

### The failures, by number

1. It was no trial. Three arcs were made before anybody had looked at one.
2. It was designed from memory. Your words and our own requirements were on file, and nobody asked for them.
3. It had the wrong purpose, a verdict for the skills.
4. The coordinator cut the topic, and left out what you missed.
5. One length limit took out things that mattered.
6. It stood still. All three end on 31 December, and nothing adds to them.
7. It was tested for truth and never for use.
8. You got it as a page to read, and not as something to ask.
9. It turned a missing count into a doubt about what you had seen yourself.

On 2 January the coordinator began to repeat the first two. It proposed one timeline for everything without looking up your words. Then it began this design without an analysis of the first one, until you asked for that.

### What worked, and stays

- **The episodes as the way in.** They tell what was done and why, and each leads down to its messages.
- **The sources under each part,** checked by a script.
- **The reader who does not know our lists.** This reader found topics that were on no list of ours, such as orders that fall out when a text is written anew.
- **The reader who goes through the raw messages first.** This reader found claims that would have misled somebody.
- **The commands that were built on the way:** the episodes on a topic, the growth of a file day by day, and the cost of each boot.

## 2. The requirements

Each one says which failure it ends and how we see that it is met.

1. **An arc tells the whole story of its topic.** For each episode it says what went wrong, what we tried, what came of it, and why it worked or didn't. Your words: "So that you have the full picture instead of partial understanding of the topic." It ends failure 3. It is met when a reader who has only the arc can say these four things for each link. [5130786c-2abe]
2. **All arcs on the record fit into the coordinator's context together, beside the boot.** Your words: "they still fit your memory". The limit is 30,000 tokens. It ends failure 5, because the size is set for all arcs together and no longer forces a single writer to drop things. It is met when a script counts it. [5130786c-2abe]
3. **Arcs that are read together show how the parts of the record act on each other.** It ends failure 4. It is met when the arcs on FACTS and on the boot answer what you missed this morning: what everything together cost the coordinator at each boot, and how a change in one file moved the load to another. [db934507-2a1e]
4. **One goes down in single steps,** from the arc to an episode, from there to the conversation with its annotations, and then to the raw transcript. The other lenses can be called at each step. It ends failure 8. It is met when each step is one command, and its answer leads to the next one. [3d62365d-3f49]
5. **It is added to, and never finished.** A new episode brings a new link, and the old links stay. Between two episodes the arc shows what has been said on its topic since. It ends failure 6. It is met when an episode that was held back finds its place. [3d62365d-3f49]
6. **The topics come from the workbench.** Your words: "These things should come up as arcs unprompted if that workbench lens works well". The coordinator does not write what belongs to a topic. Whoever asks can see which episodes lie near and were left out. It ends failure 4. [f6f9f11b-7d50]
7. **A script brings the right context for a decision.** One gives it a question or a message, and gets the fitting arcs, their episodes and your own words on the matter. Your words: a "quick mechanical way to build the correct context. For doing informed decisions." It ends failure 2. It is met when your message of 31 December, 16:47, brings up your words of 24 December. [3d62365d-3f49]
8. **The arc gives no verdict on the skills.** It gives the picture, with the reasons as they were seen at the time. From this picture the coordinator writes the improvements to the skills. What you have seen yourself counts as evidence. It ends failures 3 and 9. [b99841e6-3848, 30769b94-8a8e]
9. **It is tested by use, one arc at a time.** Real questions of yours are put to it, and you see the result before there is another arc. It ends failures 1 and 7.
10. **It is a building block.** It is a plain file that any script, worker or later lens can use. Nothing that stands in a lens is copied into it. Your words: "leaving behind useful reusable building blocks for others". [fbb31153-8646]
11. **It costs little.** A script does what a script can, and a model reads each episode once for each arc. The first arc cost 2.7 million tokens, with its control sample and reports, and the two others 1.6 and 1.4. An arc of the new form should cost some 0.15 million, with its check.

## 3. The technical design

### The file

Each arc is one file, `arcs/NAME.yaml`, in the repository, so that each worker has it too. It has four parts.

- **`arc`:** the topic, in the words that somebody would search for.
- **`matters`:** the groups of topics from the annotations that belong to it. By these a script finds new points and new episodes.
- **`now`:** where the topic stands today, in four sentences at most, with a date. Only this part is written anew.
- **`chain`:** a link for each episode, in order of time.

A link has two fields:

- **`told`:** two to five sentences. What went wrong, what was tried, what came of it, and why. There are no separate fields for these. On 31 December you found that the timeline had been pressed into the form that its writer was given. [87435225-5e1d]
- **`how`:** how this episode follows from an earlier one, which is named. There are five words for it: begins, goes on, came back, replaces, ends. The earlier episode can belong to another arc.

**Whether something held is not written down as a judgement.** One reads it from the chain. A remedy held until a later link says that the trouble came back. So a new link corrects the picture, and nobody has to change an old one.

### A real one

To see how long such links are, the coordinator wrote the arc on the boot by hand, from its twelve episodes. Three of the links, as they stand there:

- **29 September to 2 October.** The context stood at 323K right after a boot. Two clean-ups of FACTS brought little, because they took out what was old, and nearly all was current. A count by commit showed the cause: each worker of a batch wrote its whole finding into FACTS. Entries of a few hundred bytes brought the boot from 285K to 250K. The next batch kept to that length only by half. (It came back after 24 September.)
- **5 to 7 December.** FACTS had been rewritten so that its first sentences serve as an index, but nobody had told the boot to read them. The coordinator then cut the wrong part, the facts under the decisions, because it had not looked up why they are read whole. The curator had it taken back within hours. Now the boot reads all first sentences, and the cited facts whole. It stayed at 260K: 108K stand there before the first step, and no cut in the record reaches them. (It goes on from an episode of the arc on FACTS.)
- **17 and 18 December.** Measured alone, a boot took 290K, some 35K more than twelve days before. Each new decision brings the facts that it cites in whole, 63 in place of 49, and the held list had grown. The coordinator offered smaller forms, one of them the cut of 5 December that had been taken back, and did not say so. The curator refused them all. Nothing was done about the causes, so they went on. (It came back after 5 December.)

The whole arc has 5,600 characters. The first arc on FACTS has 21,000. [evidence/sample-boot.yaml]

Two sample links that the coordinator gave you today were wrong, because it had written them without the episodes. One put the reading by first sentences at 30 November, and the other said that it made the boot smaller. It began on 5 December, and the boot stayed as large. So a link is written only with the whole episode in hand.

### How large they get

193 links would be enough for the whole record, if an episode belongs to each part of the record that its first line names. At the length of the sample links that is 82,000 characters, or some 28,000 tokens. That is about as much as the first sentences of all facts take at a boot. [evidence/counts.py]

These arcs would grow by some 6,000 tokens a month at the pace since August, so they reach the limit within weeks. Then a writer tells several old links of one round in a single link above them. The old ones stay in the file, one step further down. So nothing gets lost, and the coordinator still reads the whole story.

### What the arcs are built on

Most of it is there and was not used.

- **The annotations** have 63,800 marked points with 1,583 topics.
- **A list of 25 December** says which of these topics belong together. It has 261 groups, and holds 97 percent of all points. 230 of the groups join two episodes or more. For the boot, one group holds eleven of the twelve episodes that the reader had named, for FACTS nine of twelve. So the topics that are things, such as FACTS, PLAN or the held list, can come from here.
- **The reader's 54 topics** are mostly troubles that come back in many places, such as orders that get lost. The groups miss these. So both are needed.
- **The ties between episodes** are mostly on file too: a message, a commit or a find in both, or a mark that one point repeats or replaces another. Of 371 links to earlier episodes, 281 have such a tie. A script shows them to the writer, who chooses.

### Building one

1. **A script gathers.** It takes the topic groups, and lists the episodes that have points on them, with the ties between them. It adds the reader's episodes, and shows what lies near.
2. **A writer, Opus,** reads these episodes whole, leaves out those that don't belong, and writes the links and `now`.
3. **A script checks** that each episode exists, that the order is right, that each `how` names an earlier episode, and whether a tie is on file for it.
4. **A second reader, Opus,** holds each link against its episode with the four questions of requirement 1, and says what the episode has that matters for this topic and the link lacks.
5. **Then it is used,** as the trial below says.

### The way down

- `arc` prints all arcs, each with its `now`. This is the top level, and it is to become as dense as the memory that the Claude app keeps.
- `arc boot` prints one arc. `arc boot facts` prints two together in order of time, and an episode that stands in both only once, with both links.
- `arc boot 12-05` prints the episode. With `--talk` come the messages on which it rests, with their annotations.
- `arc boot --until 2026-12-17` prints the arc as it stood on a day. The trial needs that.
- `arc boot --since` prints what has been said on the topic after the last episode.
- `arc boot --near` prints the episodes that lie near and are not in the arc.
- `arc boot --with sizes` puts another lens between the links, such as the sizes of the boots, the commits, what we had agreed, or the coordinator's mistakes.
- `arc --for` takes a question or the ID of a message, and prints the context for it up to a given length.

### How it grows

1. **New talk is annotated by itself,** as today. Its points show up under `--since` at once, without a model.
2. **New topics go into the groups.** 89 topics have come since 25 December. One small reading sorts them.
3. **New episodes get written.** This step stands still since 31 December. An episode costs some 0.4 million tokens by the way of that day, and we had 1.7 a day. That would be over one percent of your week, each week.
4. **A reader gets the new episode and the list of all arcs,** names the arcs to which it belongs, and writes the link for each. If it belongs to none, it waits. When a second episode on the same topic comes, a new arc begins.

### Your messages and the arcs

Later a hook can do this at each message of yours: it looks whether the topic has come up before, and shows the coordinator the arc. That is your associative memory of 24 December. Two counts say how:

- **A script alone is not enough.** For 317 times when a topic came back, it was given only your first message on it. It had the right topic among its first three in 57 percent, and among its first ten in 80 percent. For your short message of this morning, 07:08, it found nothing of use.
- **A small model has to read the message with the list of all arcs,** and name the ones that fit. You had described it so on 24 December. [73d7007a-2528]

It comes after the arcs have shown their worth, and only with your yes.

## 4. Would it fail again?

1. **No trial.** One arc is made, and the next one waits until you have seen the result.
2. **From memory.** This design starts from your words, and they stand in a file with their places. The command `arc --for` is there so that looking them up is one step. But until the hook runs, the coordinator still has to think of it.
3. **The wrong purpose.** The arc has no part for a verdict. The danger is now in `now`, where one could slip in. So it holds only the state and what is open, and the second reader checks that.
4. **The cut.** Topics come from the annotations and from a reader, and `--near` shows what was left out. The writer still chooses, and can choose wrongly. The talk with you is the last test of that.
5. **The length.** Nobody has to drop an episode for length. But a link of five sentences leaves things out too. The second reader looks for what matters and is missing, and the episode is one step away.
6. **Standing still.** `--since` works without a model. The links still depend on new episodes, and nobody writes them yet. This failure is not ended until that step runs.
7. **Truth and no use.** The trial is a test of use.
8. **A page to read.** The coordinator loads the arcs, and you talk with it. A page for you would unfold from the arc to the episode, and comes only if you want one.
9. **The doubt.** A link says what people saw at the time. It asks for no count.

## 5. The trial

**The first arc is the boot.** You missed it in the arc on FACTS, and the sample exists.

**It is tested with four real questions of yours,** whose right answers we know. For each one the arc is cut at the day before the question. A fresh session answers from the arc. Another one answers from what the record offers without arcs. A third compares both with what we know now, and is not told which is which.

1. **5 December:** isn't FACTS loaded by its openings? The coordinator cut the wrong part then.
2. **17 December:** why has the boot grown? The coordinator offered a cut then that you had had taken back twelve days before.
3. **25 December:** how did this way of working come about?
4. **2 January:** what did the whole record cost the coordinator at each boot, and how did the parts act on each other?

**Then comes the test that counts:** the coordinator loads the arc, and you talk with it about the boot.

**The cost** is some 0.9 million tokens, a quarter of a percent of your week: 0.3 for the commands, 0.15 for the arc and its check, and 0.4 for the questions. These are estimates.

**After that,** as the coordinator reads your words of 10:31:

1. The arc on FACTS, and both together on the fourth question.
2. The arcs on the rest of the record, some 1.5 million tokens.
3. The coordinator loads them all, and you talk until you see that it has the full picture.
4. From there it writes the improvements to the skills.
5. Then the batch is planned.

## 6. What is open

- **New episodes.** Without them nothing is added. The question is how often they are written, and whether a cheaper way is good enough. The trial does not need the answer.
- **Topics of the language,** such as numerals or arrays. Most days of plain work on Fortress have no episodes. Another lens tells what each batch changed there, and a chain could take its entries as links. This design leaves the way open and does not build it.
- **The first three arcs.** They stay on file as studies, and nothing is added to them.
