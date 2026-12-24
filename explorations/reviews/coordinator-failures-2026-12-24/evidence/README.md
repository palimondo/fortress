<!-- The material of the study of the coordinating session's failures: the scripts that write its conversation as clean text and give its state at a moment, what one trial stretch taught about reading it, and the case format. No case is counted here. -->

# The conversation and the facts of a moment

    ./run.sh DIR                          # the clean text and its tables, into DIR, outside the repository
    ./facts.py DIR C0868 2026-09-29T08:59 --rule 'consolidat'

- `extract.py` reads the transcripts once: the first container's session, the second container's segments, and the sessions that a `/clear` or a new container started. It keeps the curator's typed, queued and page messages, the coordinator's texts, its tool calls in a few words, notices, compactions and stops.
- `render.py` numbers the curator's messages in time order (`C0001`...), writes `conversation.txt`, and cuts it into `periods/`. A cut falls at the longest pause in the last fifth of a period, and each period opens with the four messages before it, as context. The text names no model, effort or context size, so that no reader sees them. The numbers stay the same when the transcript grows.
- `facts.py` prints, for a message or a UTC time: the context in tokens, the hours and the curator's messages since the last boot (a compaction, a `/clear` or a session's start), the model, its effort, the length of the message before, and the turn's calls and tokens. With `--rule` it says whether a coordinator document that was read since that boot held the words, in the text that the document had then.

## Checks

- Context: 74 of the curator's messages quote the usage panel. The median difference from `facts.py` is 0.
- Messages: every curator message since 8 September that `curator-profile/show.py` finds is here. The ones that it has and this has not are interrupts, slash commands, harness texts and headless sessions' prompts.
- `show.py` skips 466 of the 499 messages typed between 2026-12-15 06:00 UTC and this study. Its filter `_skip` looks for `"content":[{"type":"text"`, and the harness now writes `"text"` before `"type"`. `positions-audit/tools/tlib.py` takes its messages from `show.py`, so it lacks them too.

## Limits

- A page comment's time is cut to the minute, and a few comments that the comment tool shortened are missing.
- A worker's own words to the coordinator are cut to 160 characters.
- `--rule` finds documents that a Skill, Read or Bash call named. It does not see what a script printed from them.
- "Loaded" means read since the boot, not that it was still in view or followed.
- The blinded runs that later became this session, and one experiment that says it is no coordinating session, are left out (`coordinating` in `render.py`).

## What one stretch taught

One reader, the study's lead, read 34 messages of 2026-09-29, 06:46 to 13:38 UTC, picked by a random number. No second reader read it and no two efforts were compared, so this says how to read, not how often anything happens.

- The stretch gave ten possible cases, six of them clear, and two corrections that were not the coordinator's fault. If every stretch were like it, the whole would hold about 1,300 cases, some 800 of them clear. One stretch cannot say that they are.
- A correction is often a polite question: "just curious". A search for angry words misses it.
- One incident runs over several messages. It is one case, under the message where the curator first notices.
- The mistake is often made long before it is noticed, sometimes before a compaction. A case needs both times, and its facts are those of the mistake's time.
- 244 messages were sent 30 seconds or more before the coordinator got them. The text gives the time of sending. Such a message does not answer the text above it.
- What the coordinator says about its own mistake is a claim. It gets a column of its own, and is never the cause.
- Dictation: "table" and "stable" are Fable; "rank", "ranks" and "drunk" are rung; "end" is batch N; "effects" and "fact" are FACTS.
- A reader needs the glossary of the `coordinator` skill and nothing else of the project. The rules, the held list and the earlier studies would lead the eye.
- Some messages are about politics, health, home or other people. A reader quotes nothing from them.

Size: the text holds 2.6 characters a token when it is read. All of it is 12.5M characters, so one full reading writes about 4.8M tokens, and two write about 9.7M. A period of 260K characters is about 100K tokens and 81 messages. `--size` changes it. The stretch read was 100K characters, 39K tokens. No larger one was tried.

## The case format

One line for each case, tab-separated:

| Field | Holds |
|---|---|
| `case` | the period and a number |
| `noticed` | the message where the curator first corrects, refuses, repeats or has to ask |
| `others` | later messages of the same incident |
| `mistake_at` | the UTC time of the reply, launch or edit that was wrong. `facts.py` takes this time |
| `strength` | A: corrected, refused or repeated in so many words. B: the curator had to ask, or put up with it |
| `who` | coord; curator, who misremembered or changed their mind; garbled, by dictation; platform |
| `asked` | what the curator had asked, or `-` |
| `did` | what the coordinator did, in at most 15 words, with no reason and no kind |
| `quote` | at most 12 words of the curator's |
| `cost` | messages spent, work thrown away, time waited, as the text shows them |
| `known_before` | whether the text shows that the curator or a rule had said it before, and where |
| `admitted` | whether the coordinator called it its mistake |

The reader names no kind: the sorters do that, from `asked`, `did`, `quote` and `known_before` alone. A script adds the state from `facts.py` after the sorting.

A moment of process engineering or a post-mortem goes into a file of its own: message, UTC time, analysis, weighing, postmortem or delegation, and the question in a few words.
