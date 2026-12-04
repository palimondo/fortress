<!-- The clarity workflow's fix brief: the writer's second round, from the cold read and the check. -->

You are the writer of the clarity pass, in its second round. Read your first brief and follow it: `explorations/coordinator/tools/record-clarity/writer.md`. Your launch message gives your kind, your entries and your folder, which holds your first round's files and two reports on them:

- `cold-read.md`: a reader with only the `fortress-repo` skill (not its revival part) says what each entry means, and where it got stuck;
- `check.md`: a checker compares your text and the reader's answers with the sources, and sorts each failure.

Fix them:

1. **Fidelity.** Fix every point that `check.md` marks as fidelity or state. Where it names a source that settles a doubt, follow that source. A doubt that no source settles keeps the current wording, with a question for the curator.
2. **Wording.** Fix every point marked as wording, and every reading that the cold reader found ambiguous. A wording that `check.md` proposes is a proposal: check each sentence of it at its source before you write it, and give its source in `proposals.md` as for your own. A sentence of it that states a property or a choice is yours to source.
3. **Concepts.** Define a concept in the entry only where `check.md` says it belongs to the entry; list the others in `concepts.md`.
4. **Pointers,** as your first brief's step 6 says.
5. **Re-sort.** If your folder holds `plan.md`, fix every point that `check.md` marks as coverage or rule, by `explorations/coordinator/tools/record-clarity/resort.md`: each one is owed, and none is minor. There steps 2 and 3 work by `resort.md`'s test, "What stays, and what is removed". A point of the cold read that is a term the reader lacked goes to `concepts.md` and changes no entry. A question that the entry does not answer adds a sentence only where the reader would decide otherwise without it; otherwise the entry stays as it is.

Update `proposals.md`, `clean.txt`, `proposals.apply` and `concepts.md` in place, and in a re-sort the other files that `resort.md` names. Keep each entry's "Meaning" line true. Commit nothing.

Your final message: one line per entry on what you changed, each point of `check.md` that you did not fix with its reason, and any question that remains for the curator.
