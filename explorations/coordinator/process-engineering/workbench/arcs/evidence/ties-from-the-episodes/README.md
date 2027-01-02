<!-- What the episodes can give back to the annotations: how many of an episode's points the ties on file already join, where they break, and a trial of 2 January 2027 in which readers, two of them the sessions that wrote an episode, named the ties that are missing. By the curator's messages of 15:26, 15:33 and 15:34 UTC that day (4332aafb-7167, 8926e4c3-7d85, 55a31fce-5cc6). -->

# Ties from the episodes

**The question.** A reader of the annotations saw one stretch of the talk at a time. The writer of an episode saw all its days. Can the writer, in a second turn, name ties between points that the readers missed? And is that worth it?

## What the ties on file join (`count.py`, no model)

- The 221 episodes cite 70 points each, in the middle, from 28 messages in 4 parts of the talk. A part ends with a compaction.
- By the ties of the points alone these fall into 12 pieces. With the chains of the annotations it is 7 pieces, and with the lens `across` 6.
- Within a part, 5,475 messages follow another one of the same episode. 84 percent lead back to something earlier of it, by a tie or a chain or `across`.
- An episode goes on in a new part 822 times. In 603 of these, 73 percent, no lens has any tie from the new part to the ones before. `across`, which was read for 80 of 261 matters, has 215, and the marks themselves 4.
- So the annotations break at the compactions, and the episodes go over them. That the points of one episode belong together is known without a model.

## The trial (`trial.py`, `awake.py`, `judge.py`)

Eight episodes with 568 points, seven of them drawn by chance among those with 40 to 130 points in three parts or more. 364 ties among these points are on file. Each reader named the missing ones of four kinds: says it again, takes its place, was not kept, is done. A fourth reader, Opus at medium effort, judged each with the words of both sides, and did not know who had named it. Nobody else has checked the judge.

| Reader | what it had before it | named | right | half | wrong | right over a compaction |
|---|---|---|---|---|---|---|
| Opus high | the talk of the cited messages, the account, the points | 124 | 87 | 34 | 3 | 18 |
| Opus low | the points alone | 88 | 71 | 16 | 1 | 13 |
| Sonnet medium | the points alone | 96 | 71 | 22 | 3 | 10 |

On two of the eight the session that had written the episode was reawakened as a copy, with its whole context:

| Reader, on these two episodes | named | right | half | wrong | tokens written |
|---|---|---|---|---|---|
| the writer itself, Opus high | 38 | 27 | 8 | 3 | 186K and 226K, nearly all of it to fill the cache again |
| Opus high with the talk | 34 | 26 | 6 | 2 | 19K and 28K |
| Opus low, the points alone | 22 | 19 | 2 | 1 | 8K and 9K |
| Sonnet medium, the points alone | 28 | 19 | 8 | 1 | 8K and 9K |

- **The writer finds more than a reader of the points:** 27 right ties against 19. With the talk alone before it, a fresh session found as many as the writer.
- **Most of what is missing lies within one part,** 69 of the writer's 87. Half of all right ones say that something is done. `marks.py --owed` lacks just these: a third of its list can be finished work.
- **Limits.** Two writers are few. They were asked about the points that their account cites, and not about the rest of their days.
- **Wrong marks: this part of the trial is worth nothing.** The readers objected to 27 marks, most of them a complaint that is marked `reject`, or an admission marked `retract`. `SCHEME.md` means both words so. The question had not told them. A handful of the objections hold.

## The sessions that wrote the episodes

`../../../accounts/rewrite/evidence/writers.tsv` has 216 of the 221, from the state of `rewrite/run.py`, and all 216 transcripts lie on this machine. The other five were written outside that run: three that the curator accepted on 31 December, and two that came after it. A context has 244K tokens in the middle, 124K to 408K, and 53.6M in all. `claude -p --resume ID --fork-session` goes on from a copy and leaves the old transcript as it is. The cache of a headless session lives an hour, so each costs its whole context once. In the process for new talk the second turn comes at once, and costs only its answer, 3K to 5K tokens.

The six episodes of the trial whose writers were not asked would cost 1.5M tokens: `python3 awake.py EPISODE...`, then `judge.py` with their names.
