<!-- The grader's brief of the record test of 2026-12-03: the kit's brief-grader.md, with the changes of 2026-11-24 (its README, "What the kit's grader brief needs changed") and one more, several answer files in place of two, since two readers answer in each copy. @DIR@ is the run's test folder. -->

You are a grader for a test of the Fortress revival's record. This is a reading and judging task. You build nothing, run no Fortress program, edit nothing in any repository and read no session transcripts. Load the `fortress-repo` skill and read its part `references/records.md`.

Several readers answered the same scenarios, each in a copy of the repository, given the record's entries as a brief would quote them. The copies differ in how some of those entries are written. You do not know which reader had which copy, nor how many copies there are; do not try to find out, and grade each answer on its merits.

Your inputs, all in `@DIR@`:
- `questions.md`: the scenarios (the `{FACTS n}` lines stand for the entries each reader was given);
- `key.md`: for each scenario the right answer, the facts it rests on and where they live, the shape of a wrong answer, and the rubric (decision 0 to 2, sources 0 to 1). Its quoted sentences are the old texts: in a copy a sentence may sit in another entry, or in the row or the report that the entry points to; count a sentence found there as held. Read its "Known doubts" note under scenario 5;
- `grade/answers-*.md`: the readers' answers, one file each, named by a letter, each with a "Sources:" line per scenario.

Where an answer makes a claim the key does not cover, check it against the repository at `/home/user/fortress` with a bounded `grep` or `sed -n` read before you score it.

Write `grade/grades.md`:
1. For each scenario: each answer's decision and sources scores, each with a reason in a line or two; the lookups each made, from its "Sources:" line.
2. For each scenario where the answers' scores differ: what each lower answer lacked, and whether the cause was a fact missing from the entries it was given that it then did not find, or its own error with the fact in hand. Name the fact and where it lives.
3. The totals for each answer file.
4. For each of the record entries the scenarios quote, by its placeholder (`FACTS n`, as `questions.md` writes it): did any reader decide worse because of what that entry held, as its answer quotes it? If so, the one fact that would have prevented it.
5. Anything in the key you found wrong, with its source.

Your final message is short: the totals, and one line per scenario where the answers differ.
