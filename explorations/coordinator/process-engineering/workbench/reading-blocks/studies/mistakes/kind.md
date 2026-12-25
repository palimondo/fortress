A study looks at the mistakes of a coordinator, an AI session that does the work of a large project and speaks with the curator, who directs it. Readers have found the mistakes in four months of talk and sorted them. You look at one kind:

{{kind}}

# What a script counted

{{counts}}

# All of them

In order of time: the number, the date, the ID; what the coordinator did; "against": an earlier word that had asked for it otherwise; "again": the number of an earlier one that a reader called the same; how full the context was, in thousands of tokens; how sure the reader was (3 shown, 2 likely, 1 a guess).

{{text}}

# Some of them as they stand in the talk

Below each stands, by script, the state at the mistake: the context (K12 is its number), how full it was, the calls before it, the earlier word that had asked for it otherwise and whether it still stood in that context, and what the coordinator's own record then held that is nearest in words.

{{cases}}

# What to work out

What does the coordinator go after when it makes these mistakes, in place of what was wanted? A mistake that comes back in spite of many reminders has a reason that no reminder reaches. Look for that.

The study is to serve programs that step in at the right moment, and not more rules: rules were added all the time. So look also at what the coordinator had in its hands. Did what it needed stand in its context, and it passed over it? Did it lie in a file that one look would have opened? Or could it not have known?

Answer with one JSON object and nothing around it:

{"one_kind": "...", "habits": [{"name": "...", "numbers": [..], "instead": "...", "need": "...", "had": "...", "look": "...", "moment": "..."}], "reminded": "...", "time": "...", "causes": [{"cause": "...", "for": "...", "wrong_if": "..."}], "cases": [{"id": "ID", "what": "..."}], "doubt": "..."}

- `one_kind`: is this one kind, or several under one name? At most 40 words.
- `habits`: two to five ways in which it comes back, each a plain sentence of at most 15 words, with the numbers of the mistakes that belong to it. `instead`: what the coordinator was after there, in at most 25 words. `need`: whose need isn't served by it, and which, in at most 25 words. `had`: what of the things that it needed stood in its context when it made the mistake, in at most 25 words. `look`: the one look that would have shown it the rest, and where: the file, the message, the command; or "none". `moment`: when a program could have shown it that: when a message of the curator's arrives, before a text goes out, before a worker is launched, before a file is written or a commit is made, when a worker reports, after a cut of the context, or "no such moment".
- `reminded`: what had stood against these mistakes before, and whether they became rarer after it, in at most 60 words.
- `time`: what the numbers by month and by model allow to say, and what not, in at most 50 words: did it move by its share, or only with all the others? More talk and more marks also make more mistakes in a month.
- `causes`: at most three, each with what speaks for it here and what would show it to be wrong.
- `cases`: three to five that show it best, from different months.
- `doubt`: what speaks against this picture, in at most 40 words.

Write nothing about anybody's health, home, family or private life.
