<!-- Brief E: the pilot's entries reviewed one by one as the curator reviewed the first seven, with his questions on those answered, as a page for him. -->

# Brief E: the pilot's entries, reviewed as the curator reviews them

Read `brief-common.md` beside this file first. Then read `explorations/coordinator/curator-profile/PROFILE.md` (what the curator knows, by topic, and how to explain to him) and, from the `coordinator` skill, `SKILL.md`, the sections "Talking to the curator" and "Pages", and `references/record.md`, "What an entry is". Load the `artifact-design` skill before you write the page.

The curator read the pilot's first entries and asked of each, as a reader who knows software and learns Fortress: What does this tell me? Is any of it surprising, or does it only say that the tree does what the specification says? Is it a defect that should be fixed instead of carried as text? What would a worker do differently because of it? Could it leave FACTS, since its home (a ledger row, a report) already holds it? He asked the coordinator to review the rest in the same style, and to answer his questions on the ones he read. He takes this as a learning opportunity: he wants to understand what each entry says, in plain words, with a small Fortress example where it helps.

## Part 1: his questions on the entries that he read

Answer each from the source (the code, the specification, the report that the entry cites, the ledger row), not from the entry's words. Print an entry with `explorations/coordinator/tools/facts-extract.sh 'F-N'`.

- **F-351, compiled transactions.** Both rewrites name its tests by a wildcard. Several of its tests do not follow that naming and are left out. Which tests guard the entry's claims, which of them do the rewrites no longer name, and does a cited report name them?
- **F-279, shifted array views**, and row 808. What does the entry say, in plain words: what is a shifted `Array2`, what goes wrong, and what has `Array3` to do with it? A three-line example.
- **F-157.** What is the takeaway: what is slow, against what, and what should a worker or the curator do with it? Explain rows 298 and 299 in two sentences each.
- **F-63.** What does it say, and which of its sentences can a worker act on?
- **F-286, `String`'s abstract members.** Is `String` wholly abstract, and what are its implementations (`FlatString`, `CatString`, `EmptyString`, `SubString`): does a `SubString` work over a `CatString`? What do `verify` and `writeOn` do? Why does `String` exclude `Number`, `Char` and every `MultiplicativeRing`: what would break without it (he suspects a bug; look at juxtaposition and the overloading rules)? Why does `AnyList` exclude `String`, and what follows from it? What is row 607's defect, and is its fix small?
- **F-297, the export check.** What does "a component's field of an abstract getter's name and type also meets the getter" mean, with an example? Is row 842 the reverse case, and does the specification allow it? Which of the entry's sentences say more than "the tree does what the specification says"?
- **F-64.** What it says, in two sentences.

## Part 2: the rest, one by one

For every other entry of the pilot (both rounds: the entries are in `evidence/pilot-2/round-1.md` and `round-2.md`; take the old text from FACTS and look at both rewrites), give:

1. **What it says**, in two to four plain sentences that he can follow, with each term defined; a small example where the claim is about program behaviour.
2. **Is it news?** Does it state a departure from the specification or from what a programmer would expect, a choice among ways, a measurement, or only that the tree does what the specification says?
3. **Is it a defect carried as text?** Which ledger rows; and from the row and a bounded look at the code, whether the fix looks small.
4. **What a worker does differently with it**, in one sentence, or "nothing found".
5. **Verdict**, one of: stays as a fact; shrinks to one or two sentences (give them); leaves FACTS because its home holds it (name the home); leaves once the defect is fixed. Say how many characters the verdict leaves of the old text.

Judge by the source, and be as critical as he was: an entry that tells a worker nothing that changes a decision gets that verdict. Where you cannot tell without more work, say so.

## Part 3: the totals

A table: the verdicts by count and by characters, over all 49 entries; and what share of the old characters would remain if every verdict were carried out. Then three or four sentences on what the entries that leave have in common.

## The page

Build one page, "Pilot entries reviewed", in the house style: take the CSS, the Select script and the helpers from the pilot page's `house.py` and `build.py` (the common brief names their folder); write your own `build.py` in `/tmp/claude-0/-home-user-fortress/fe616d40-a9c6-56d7-9da1-7168a172765d/scratchpad/pilot-entries-reviewed/`. Sections: the totals first (part 3); then his questions (part 1), one item for each entry; then the rest (part 2), one item for each entry, in the order of the pilot's page. Each section and each item has its Select button. The rules of the text: plain short sentences, halfway to ASD-STE100, active voice, no sentence that starts with "So"; define each term where it is used; "the coordinator" and "the curator", never "you" or "we"; an entry's number never alone, always with its subject in a few words; no file path, commit or rule number inside a sentence, the references at the bottom of each section outside the Select range; Fortress code shown as code. Put no question to the curator on the page. Check it at a width of 400 px in both themes, as the pilot page's `check.js` does, and publish it with the Artifact tool as a new page with the icon word "document".

Also write the review as a file, `explorations/coordinator/postmortem-2026-11-24-record-regrowth/evidence/pilot-review/e-review.md`, and commit and push it. Your final message: the page's URL, the table of totals, and the five entries whose verdict the curator would least expect, each in one line.
