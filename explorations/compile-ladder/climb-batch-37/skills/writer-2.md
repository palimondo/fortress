I fixed 11 of the cold read's 16 flags in one commit, `ab40bfb7c`. I left the other 5. Four would teach a way around an open defect, and one asks something the record does not settle. The lint script found no hits, and nothing is pushed.

## What a worker would have done wrong, and what the text now says

- **The parser directories (`build-and-caches.md`).**
  - **Before:** the term's definition said how a run deletes the directory, and the removal paragraph said it again, beside the story of the full disk.
  - **Now:** the term says only where the directory is made. One sentence, just before the instruction to remove the directories, says that a run deletes its own when it exits, but a JVM killed with SIGKILL leaves it.
- **The code generator's crash (`compiler.md`, "What the compiled path cannot compile yet").**
  - **Before:** "an element of an arrow" was not defined. A worker could not tell whether an arrow's parameter types or its result type counted.
  - **Now:** the sentence names "a tuple's element type, or an arrow's parameter or result type", with the ledger's example `Holder[\((String, ZZ32), ZZ32)\]`. I checked it against `CodeGen.java`.
- **The wrapper generator (`compiler.md`, "Natives").**
  - **Before:** a Java programmer could read "private" as "not public", and give a protected method a type with no Fortress counterpart. That fails the whole import.
  - **Now:** only a method declared `private` is skipped, and package-private and protected methods are wrapped. The code tests `ACC_PRIVATE` only (`FortressMethodAdapter.java:262`).
- **Value parameters (`library.md`).**
  - **Before:** the only definition of "value parameter" went with a trap that I deleted in the first task.
  - **Now:** it is defined where `library.md` first uses it: the parameters of an object's constructor, as `z` in `object Np(z: ZZ32)`, which are also its fields.
- **The export check (`library.md`).**
  - **Before:** `hidden` and `settable` were not defined. "Its place" could be read as a place in the program.
  - **Now:** `hidden` is "the modifier that gives it no getter", and `settable` is "the modifier that gives it a setter". The meanings come from the specification (`traits.tex`). "Its place" is now "its position in the parameter list".
- **The `CastError` of an empty `SUM` (`library.md` and `revival-changes.md`, R-436).**
  - **Before:** "written or declared" could describe the group, not the static argument. `library.md`'s "a declared type" could mean any declared type, a field's too.
  - **Now:** both say "where the static argument, written or declared, is not a number type". `library.md` says "that declared type", which points to the types walk reads, named in the sentence before.
- **The strided subscript (`revival-changes.md`, "Implementation limits").**
  - **Before:** the bold sentence stated walk's wrong behaviour. The part's opening says that each bold sentence states the rule of the tree.
  - **Now:** the bold sentence gives the specification's rule: `[:b:c]` counts from the left end, so `"abcdef"[:3:2]` is `"ac"`. Walk's departure follows with its row: it gives `"bd"`, with no error (R-609).
- **Layout (`compiler.md`).** The blank line before "The checker's gaps" is back.

`revival-changes.md` is now 48 bytes shorter. But the R-436 bullet alone grew by about 12 characters, so this rewrite breaks the rule that a rewrite is never longer than the text it replaces. I found no shorter wording that reads only one way.

## Flags that I left, and why

- **Which stops of a worker's run send SIGKILL (`build-and-caches.md`).** The record does not say which ones do: the Bash tool's time limit, an interrupt, or a stop of the session. The removal instruction still covers every case.
- **The form to write for R-1070's `typecase` with `self` in one arm (`revival-changes.md`).** That would teach a workaround, and P-180 says a defect is fixed, not taught.
- **The form to write for R-1094's narrower return type (`revival-changes.md`).** Also a workaround.
- **Writing the left end under walk, as `s[0:3:2]`, for R-609 (`revival-changes.md`).** Also a workaround.
- **Where a test of a parse error goes (`tests-writing.md`).** This is how to test around R-1160, a harness defect.

## Decisions not taken

- **`filtered` is still not defined** at `revival-changes.md:128` or `library.md:25`. A definition would add length to a bullet that is already longer than before. The choices:
  - leave it (taken);
  - add "one with a filter, as `SUM[\G\][j <- 0#n, j > 2] f(j)`".

## For the coordinator

- Defects that the cold read wanted worked around. Their fixes need planning, and no sentence was added for them:
  - R-1070;
  - R-1094;
  - R-609;
  - R-1158, which the cold read asked for a form to write instead;
  - R-1160.
- `cloud-container/references/machine.md:14` still says the parser folders are files "that the work never deletes". A run now deletes its own unless it is killed with SIGKILL.
---
session d1542a59-3590-46bf-a2b1-4b60c4242946 turns 26 cache writes 26123 reads 2409116 output 11179 labels {'ephemeral_1h_input_tokens': 26091, 'ephemeral_5m_input_tokens': 0}
