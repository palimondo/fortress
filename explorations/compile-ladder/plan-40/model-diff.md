<!-- The model lines that climb batch 40's plan finds the checker's sites need, each as a diff for the curator with its cause and why no repair of the checker, the library or a vocabulary clears it (P-87; the planner's brief, item 1). No rung builds any of them. Sites counted on 5591d372a1 by F-58's command, in the planner's probe (plan-40/probes/recheck/notes.md, section 4). -->

# The model's own types under the checker: the lines that need the curator

The three programs' sites on `5591d372a1`, with probe B's library prototype in place (`plan-40/probes/recheck/notes.md`, section 4): C4 41 (`FlatArrays` 31, `FlatData` 2, `MicroGptFlat` 8), the Fable C5 0 and one checker crash (draft D-1), the APL program 52 (`FlatArrays2` 41, `FlatData2` 2, `AplMg` 4, `AplMgSyntax.fsi` 2, `MicroGptApl` 3). Each count is a floor (F-58): the checker reports nothing in a function after its first refused call. `coordinator/CLIMB-BATCH-40.md`, rung M, plans the repair of each site that the checker, the library or a vocabulary can clear; what stays is below.

Which files hold model lines: P-87 names the vocabularies, `FlatArrays.fss` (C4), `FlatArrays2.fss` (the APL program) and `run-c5/fable/lib/` (C5), and the skill names the programs, `MicroGptFlat.fss`, `MicroGptApl.fss` and `run-c5/fable/src/MicroGpt.fss`. The loaders `FlatData` and `FlatData2`, which neither names, are read here as the programs' own files, so their lines are shown as diffs and not built; `AplMg`, the APL program's operators, is read as its vocabulary, and the grammar `AplMgSyntax`, its notation, as model text.

## 1. Lines that need the curator whichever way fork M1 goes

### `FlatData.parseRow` (C4) and `FlatData2.parseRow` (the APL program)

- **Sites.** `explorations/run-c4/src/FlatData.fss:63:11` and `:97:70`; `explorations/apl/mg/FlatData2.fss:66:11` and `:100:70`: 'Could not check call to function parseRow - [\nat s\](String, Vector[\RR64,s\], ZZ32)->ZZ32 is not applicable to an argument of type (String, Array[\RR64,ZZ32\], ZZ32).'
- **Cause.** The loader's own `parseRow` asks a sized `Vector[\RR64,s\]`, and its callers pass the unsized arrays that the vocabulary's `zeros` answers (`zeros(n: ZZ32): Array[\RR64,ZZ32\]`, `FlatArrays.fsi:10`). The body never reads `s`. Walk runs it, since the array is a `Vector` at run time.
- **Why no other repair clears it.** The refused callee is the loader's own declaration, which neither the library nor a vocabulary declares; `zeros` cannot answer a sized type for a size known only at run time without decision D's sized signatures (P-87); the checker is right to refuse an `Array[\RR64,ZZ32\]` where a `Vector` is asked.
- **The diff,** one line in each file (the same text at `FlatData.fss:45` and `FlatData2.fss:48`):

      -parseRow[\nat s\](line: String, out: Vector[\RR64,s\], off: ZZ32): ZZ32 = do
      +parseRow(line: String, out: Array[\RR64,ZZ32\], off: ZZ32): ZZ32 = do

  The static-hyperparameters probe made the same repair in its copy (`plan-39/probes/static-hyperparameters/REPORT.md`, section 3, "the four repairs": "`parseRow` takes an unsized array").
- **What it changes for microGPT.** No value: the body is unchanged, and walk passes the same array. C4's and the APL program's loaders pass the checker at these sites.

## 2. Lines that need the curator only under fork M1's other way

Under fork M1's default (`CLIMB-BATCH-40.md`, section 3), rung M gives the vocabularies declarations at the unsized types that the models' arrays have, P-87's "the vocabulary is repaired around it", and no model line below changes. Under its other way, decision D's sized types, each site below needs the model lines that decision D writes, and they wait for decision D, after microGPT compiles (P-87). The sites the checker reports now:

| site | message's head | cause |
|---|---|---|
| `MicroGptFlat.fss:22:72`, `:26:26`, `:29:86`; `MicroGptApl.fss:41:68`, `:45:22`, `:48:86` | 'Could not check call to operator DOT' at `(Array[\RR64,ZZ32\], Array[\RR64,ZZ32\])` | `rmsn`, `rmsn_b` and `sm_b` take unsized vectors; the library declares `DOT` on `Vector` only |
| `MicroGptFlat.fss:40:92` | 'Could not check call to function view' at `(Array[\RR64,ZZ32\], ZZ32, ZZ32, ZZ32)` | the model's `view(p, i)` passes its unsized `p` to the vocabulary's sized `view[\nat s\]` |
| `MicroGptFlat.fss:52:9`, `:52:28` | 'Could not check call to function gather' at `(Array[\RR64,(ZZ32, ZZ32)\], Array[\ZZ32,ZZ32\])` | the weights' views and the keys are unsized; `gather` asks a `Matrix` and a `Vector` |
| `MicroGptFlat.fss:72:10`, `:72:21` | 'Could not check call to operator juxtaposition' at `(RR64, Array[\RR64,ZZ32\])` | Adam's `beta1 m`: the library's scalar product is at `Vector` and `Matrix` |
| `AplMgSyntax.fsi:1:36`, `:1:2` (the expansion) | 'Could not check call to function outerLt' at `(Array[\ZZ32,ZZ32\], Array[\ZZ32,ZZ32\])`; 'Could not determine all parameter types of function expression.' | the grammar's expansion passes the model's unsized keys to `AplMg`'s sized `outerLt` |

Decision D's form of these lines, for C4, is the static-hyperparameters probe's whole diff, `plan-39/probes/static-hyperparameters/c4s/MicroGptStatic.diff` (its report's section 5 lists each model line: 17, 22 to 29, 35 to 50, 52 to 66, 70, 71, 80 to 92), with `FlatDataS.diff` and `FlatArraysS.diff` beside it; `reviews/decision-d-diff.md` is the older form, stale against today's library (F-58). The APL program has no such diff yet. Behind these sites the checker reports nothing in `step` (F-58's floor), so the full list under either way is known only as the sites above clear.

## 3. The vocabulary changes that the record shows as diffs

Not model lines, shown by PLAN item 61's default ("that batch's record shows it as a diff"): the index bound in the two vocabularies, `[\I\]` to `[\I extends Index\]` at each generic declaration over an array's index, in `explorations/run-c4/src/FlatArrays.fsi:15-21` and its component, `explorations/apl/mg/FlatArrays2.fsi` and `AplMg.fsi`, as rung M writes them; for example

      -opr ×[\I\](a: Array[\RR64,I\], b: Array[\RR64,I\]): Array[\RR64,I\]
      +opr ×[\I extends Index\](a: Array[\RR64,I\], b: Array[\RR64,I\]): Array[\RR64,I\]

Rung M's report lists each vocabulary line that it changes, before and after, for the curator's sight (its points to report).
