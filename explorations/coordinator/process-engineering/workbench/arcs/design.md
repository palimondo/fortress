<!-- The design of the arcs as a level of the project's memory: the curator's words on that level in order of time, where the three arcs of 1 January 2027 left them, and a form made from the words. Written by a clone of the coordinator on 2 January 2027, at his message of 08:50 UTC (3d62365d-3f49). A proposal that he has not seen; nothing of it is built but the trial script evidence/topics-join-episodes.py. -->

# The arc, designed from his words

## His words, in order of time

Found with one question to the annotations, in four seconds: `marks.py --who curator --about 'semantic index|hierarchical memory|topic map|associative memory|episodic'`.

- **24 December, 09:21 (`0d8252c0-b828.4`), the first time:** "build some kind of higher level hierarchy of annotations on top of that work, like what topic where we focus on in this part of the conversation, what are the connections between them, so that we can build a topical map next time and quickly find all the relevant references without searching through the transcripts using keywords, like an index."
- **09:25 (`8a75750b-e6cf`):** "some kind of hierarchical memory, a compressed layer on top of sessions, episodic memory. [...] Associative memory."
- **09:49 (`73d7007a-2528`):** "building this topic map [with] a cheap worker", with a "consistent vocabulary"; then a cheap model sets the older talk beside the current one, throws out what does not matter, and a clone can "reason from a [richer] context and get back to the main coordinator with a compressed message".
- **14:17 (`882b9a2e-7f1e`):** "what building blocks can I decompose this problem into, which produce another layer of the substrate that can feed other part[s] of this vision."
- **15:39 (`ef5c212a-3f73`):** "we are building here blocks to get next time through mostly mechanical manners a correct context to worker. [...] That's the vision of associative memory."
- **15:52 (`cc27fb93-7e63`):** "we are trying to build a semantic index using the workers by annotating the conversation and its points with a standard vocabulary that you can query using scripts and then get back relevant parts."
- **31 December, 07:48 (`930175b2-8260`):** "some kind of map that extracts chains of messages, and you should be able to build multiple overlapping lenses for them. [...] You need to be able to drill down and quickly grab relevant sections or episodes for further analysis."
- **13:00 (`093dcdfb-8883`),** on an episode that went on to later months: "The rest that connects this episode to later findings [...] should be at a different level, built on top of this lens, not here."
- **18:14 (`55d45099-fd2e`):** "if you search for diagonal matrix [...] and you go through annotated points, [...] is this a keyword that you can use, like diagonal, to grab all the context and see which episodes connect to it?"
- **1 January, 00:39 (`83f5b8f4-6e93`):** "another level of the memory hierarchy on top of everything that gets to level of compression seen in Claude.ai memory files." On these files, 24 December, 06:50 (`9b67a38f-1e86`): "it keeps just the nugget of the information needed to move your headspace into the right context."
- **01:39 (`fbb31153-8646`),** on the plan for the first arc: "it works from transcript > conversation > lenses (annotations, episodes, other lenses we have built already). [...] This is not [an] exercise in report writing. It is about building and improving the flexible context management toolbox".
- **2 January, 08:50 (`3d62365d-3f49`):** "We have the episodes, and they should connect to the arc, reoccurring episodes about the same topic that evolve. And [...] we should be able to build the basis and then append to it as the new episodes accrue to the arc. But it is not structured as a report. It needs to maintain the hierarchical drill down nature, going from arc to episode to conversation with annotations and other lenses combined into it."

The workbench's own papers have held this since 24 December: `../REQUIREMENTS.md`, 21 to 23 and 29, and `../DESIGN.md`, section 8 ("`topics`: each line an episode, its terms, and `about` with a kind: goes on from, overturns, answers").

## Where the three arcs left his words

1. **The coordinator's proposal of 1 January, 00:43 (`6dd2ae09-7d60`),** made the arc a judgement for the rewriting of the skills: what was tried, what held, why. He called it "mostly good" and said in the same message that it is a lens and no report.
2. **The answer to that was a file of fields in place of a text.** The fields (`trouble`, `before`, `done`, `came`, `held`, `after`) tell the episodes again in other words, and the conclusions stand below. So it stayed a report, only cut into fields. It has a limit of length, is finished at a date, and takes in nothing new.
3. **The workbench's own requirements were not used for it.** `README.md` and `write.md` here don't name sections 21 to 23.
4. **The basis that he means lay beside it all the time.** The blind reader of 1 January (`evidence/subjects/answer.md`) had put 209 of the 221 episodes under 54 recurring subjects, each with its episodes in order and a line on what each one adds; 134 episodes stand under two subjects or more. It was filed as evidence, to choose subjects from. The three arcs name 60 episodes.
5. **On 2 January the coordinator proposed one timeline for all,** again without asking the workbench for his words first.

## The form

**An arc is a chain of episodes on one topic.** It holds the chain and where the matter stands today, and nothing that stands in an episode already.

    topic: What the coordinator reads at its start, and how much
    words: boot, start, compaction, light boot, openings
    now: 2027-01-02. The start takes 186K tokens, 127K of them before anything is read. Since 29 December the curator has ordered the short
      one after each compaction; the skill still asks for the full one.
    chain:
      09-19-own-reading            The first fixed list of what is read after a compaction.
      09-29-boot-size              Shorter facts cut the start from 285K to 250K.                     goes on
      11-02-light-and-full-boots   Two forms: full to plan a batch, light to run one.                 goes on
      11-16-held-list-cut          Almost half of the light start was the held list; it is cut.       again
      11-30-facts-by-openings      FACTS is read by its first sentences.                              replaces 09-29-boot-size
      12-18-boot-at-290k           It has grown again, by cited facts and new decisions.              again
      12-25-why-the-boot-is-large  Which reasons for the size hold.                                   goes on

(A sample, shortened, from the blind reader's list, the episodes' first lines and `boots.py`.)

- **`chain`: a line for each episode, in order of time, and only appended to.** It says in one sentence what the episode adds to this topic. The last column says how it hangs on what came before, in the words of the lens `across`: goes on, again (the trouble came back), replaces, done. So "what came back after it was settled?" is a question to a script, over all arcs.
- **`now`: the nugget,** three sentences at most, with its date. It is the only part that is written anew, when the chain has grown.
- **No limit of length, and no end.** A chain of forty episodes is forty lines.
- **An episode stands in as many arcs as it belongs to.** That is where the parts of the record meet: `arc boot facts` prints both chains as one, in order of time, with the shared episodes marked. No arc has to be cut so that it takes in another.

## The way down

| Level | What one sees | Command |
|---|---|---|
| all arcs | the topic and `now` of each: the level that is to become as dense as Claude's memory file | `arc` |
| one arc | `now` and the chain | `arc boot` |
| one episode | its matter, course and outcome | `arc boot 11-30` |
| the talk | the messages on which the episode rests, with the marks at each point: what it does, what it answers, what became of it | `arc boot 11-30 --talk` |
| the raw transcript | everything | `workbench.py ID`, as today |

**The other lenses hang on the same IDs and dates, and a script puts them in when somebody asks:** the commits and the size of the file between two links (`workbench.py --trail`), what the two agreed and what became of it (`agreements`), the coordinator's mistakes (`mistakes`), the entries of the record that were named (`entries`), the sizes of the starts (`boots.py`). Nothing of it is copied into the arc.

**The context for a decision comes from one command:** `arc --for 'WORDS or a message's ID' --length N` finds the arcs by the topics of the annotations, and prints for each its `now`, its chain, the episodes that fit best, and his own words on it (`marks.py --context`). That is what a clone or a worker starts from, and what the coordinator asks before it proposes anything. Later a hook can ask it at each message of his: his associative memory.

## How it grows

1. **New talk is annotated** by itself, as today.
2. **New episodes are written** from it. This step stands still: no episode exists after 31 December, and the process for new stretches is an open point.
3. **A script finds the arcs of a new episode,** by the topics of the points on which it rests. A small model gets the episode and the `now` and chains of these arcs, and answers: to which it belongs, the line, and how it hangs on the last one. What belongs to none waits in a list, and when a second episode on it comes, an arc begins: a topic that recurs.
4. **The script appends, and `now` is written anew** for the arcs that have grown.

**That the annotations can do step 3 was tried on 2 January, without a model** (`evidence/topics-join-episodes.py`): each of the 221 episodes has topics through its points. The word "boot" finds all 12 episodes that the blind reader had named for the start, and "facts" 10 of 12. It finds more than belongs there, 54 and 36, so a reader has to choose.

## What stands, and what would be built

- **Stands:** the episodes with their points, the annotations with 1,055 topics, the blind reader's 54 chains, the lenses, and the commands for each single level.
- **To build:** the file form, the command with its way down, `--for`, and the step that appends.
- **The basis:** a script turns the 54 chains into files. Then a small worker for each arc gets the further episodes that the topics name, takes in what belongs there, sets how the links hang together, and writes `now`.
- **The three arcs of 1 January** stay as studies and are no arcs any more. What they found about remedies is looked up in the episodes when somebody asks.

**A trial first, on two arcs that touch: FACTS and the start.** It is good if it does three things:
1. It answers what he missed on 2 January: how the boot and the rest of the record act on FACTS.
2. It answers questions whose answers are known: `explorations/reviews/project-memory-2026-12-24/QUESTIONS.md` has 28 real ones, and requirement 22 names them as the test of this level.
3. An episode that is held back at first finds its place when it is added.

## What he has not said, and the form assumes

- That the arc holds no judgement of its own, such as "a rule in a text comes back". It would be asked over the chains.
- That matters from plain work on Fortress, which have no episodes yet, get some when an arc needs them. The births of FACTS, POSITIONS, INDEX and PLAN lie in such days.
- That all 54 subjects become arcs, those of the language with them.
