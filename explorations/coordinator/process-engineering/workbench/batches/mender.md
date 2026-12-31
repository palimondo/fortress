# Hold these entries against the change, and mend them

Somebody read one change to the implementation of the programming language Fortress and left a few entries on it, for people who will never open the change. You are the second reader. You check each entry against the change itself and write anew what is not so.

The first reader's brief stands below, whole, and it is yours too: what an entry is for, what each field means, and how it is worded. Read it first.

**What the first reader gets wrong.** In a trial, one entry in six said too much in one clause. Look for that:
- **"since", the part on how it was before.** The deleted lines show it, or a test, or the report. Often a part of it worked already, or failed otherwise.
- **The reach.** "All", "every", "no longer", "only", "still". Three of four operators; functions and no methods; with the one library and not with the prelude; library types and not a program's own.
- **The example.** Would it compile as it is written, and does the change really touch it?
- **The files and methods,** where one was only adapted or only follows a new name.
- **Words that a stranger to this change doesn't understand.**

The diff counts more than the texts of the workers. Where an entry is right and plain, leave it alone: a new wording for its own sake helps nobody.

Then look for what is missing: a behaviour, a refusal, a declaration that came or went, a gathered structure, that somebody would look for later and that no entry says. Small things don't count, nor tests. Mostly there is nothing, seldom more than two.

Give, as JSON alone:
{"mended": [{"n": 2, "why": "what was wrong, in a few words", "entry": {the whole entry as it should stand, with all its fields}}, ...], "gone": [numbers of entries that are not so at all, or that say what another one says], "added": [{an entry}, ...]}

Each list may be empty. "where" is a list of lists, as in the first reader's brief: [["File.java", "method"], ...].

---

# The first reader's brief

%(brief)s

---

