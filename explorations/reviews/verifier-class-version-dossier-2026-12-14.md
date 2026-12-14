<!-- A dossier for the curator's clean-session discussion of the class-file version block (R-1477, F-521): the whole-transcript chronology of the verifier, class-version, stack-map and `invokedynamic` mentions, with his own words; the record's state; his question whether `invokedynamic` is the route to fast multiple dispatch, answered from the record, the standard sources and one scratch probe; the frames fix's scope; and the implications, with the questions that are his. Written on 2026-12-14 by an Opus dossier worker at the coordinator's brief, from `main` at `5b73959515`. Read only: nothing of the tree or the record was changed but this note and its INDEX line. One scratch probe ran outside the tree (section 4.3). Marks: "(inferred)" is this note's reasoning with no run; "(estimate)" is this note's estimate; "(read in source)" was read in code, with no run. Transcript citations: **C0** and **C1** are `projects/-home-user-fortress/bdff267d-67dc-5bb9-b970-8c3dfaa634b6.jsonl.parts/000.jsonl` and `001.jsonl` on the branch `transcripts` (the coordinating session of 2026-08-19 to 2026-09-17); **B** is the worktree `/home/user/fortress-transcripts-blinded` (branch `transcripts-blinded`, 2026-09-08 on), where **B0** and **B1** are `projects/-home-user-fortress/fe616d40-a9c6-56d7-9da1-7168a172765d.jsonl.parts/000.jsonl` and `001.jsonl` (the coordinating session's transcript from 2026-12-06 on); "Lnnnn" is the line of the JSONL file, one record a line; a subagent's file is named by its agent id under the session's `subagents/`. Paths are under `explorations/` unless they start with `ProjectFortress/` or `.claude/`; Java paths without a prefix are under `ProjectFortress/src/com/sun/fortress/`. -->

# The verifier and the class-file version: a dossier (2026-12-14)

## 1. For the curator

**The block, as the record holds it.** Every class file of the compiled path is version 50. Seven of the one library's number classes fail the JVM's type-checking verifier and load only through the fallback that the JVM specification allows at version 50 alone. Raised to 51, `ZZ32` dies with `VerifyError: Bad return type`. The cause is one method: the class writer answers `java/lang/Object` whenever ASM cannot load a class to find a common superclass (`compiler/codegen/ManglingClassWriter.java:38-57`; R-1477, F-521).

**The chronology, in five lines** (section 2).
1. 2026-08-19: the ASM 9 survey finds the `Object` fallback and calls it "load-bearing"; the rung's report says newer class files are "now conventions, not constraints" (C0 L3424).
2. 2026-08-21: the raise is "bundled with the future bytecode-compiler work" (C0 L4220); you ask for the lesson, then write your worry: "I'm getting scared" (C0 L5221). An explainer that evening corrects the mechanism (frames are computed; the `Object` "white lie" is the soft spot, C0 L5371), and no later message of yours answers it.
3. 2026-09-08: you ask again; the answer gives a different, wrong reason ("that pipeline does not maintain the frames", "Execution is unaffected", C1 L2481), which went into `performance-roadmap.md` (A7, "hygiene") and the skill (`compiler.md:101`).
4. 2026-11-20 to 2026-12-13: a roadmap check doubts the "no frames" premise and adds probe M9, never run; the representation design keeps version 50 on purpose and builds on the fallback (`representation-design/02-loader-pass.md:276-279`).
5. 2026-12-14: the Valhalla probe runs the verifier's log and finds the seven classes; R-1477 and F-521 land; you name the worry (B1 L20966).

Deferred at least eight times, never decided: section 2.4.

**Your question, in three lines** (section 4).
- **Partly right.** Dispatch on all arguments is the signature, today's dispatch methods do cost (a 783-byte dispatcher that C2 will not inline, so its results stay boxed: F-302, F-501), `invokedynamic` is the JVM's purpose-built tool for call-site caching (JSR 292; JRuby, Groovy, Nashorn), and it needs version 51, so it waits on the frames fix.
- **But the measured cost sits at calls whose types the stamping or the checker already fixes,** and the design already carries the cheaper route for them, at version 50: static choice at leaf types and the loader's general rule a (`representation-design/01-table-and-codegen.md` §4.4, `02-loader-pass.md` §3.1).
- **And method handles do not need the raise:** a version-50 class holding a `MutableCallSite`'s invoker in a `static final` field loads, verifies, retargets, and C2 inlines the target through it (section 4.3, a probe run here). Only the `invokedynamic` instruction and method-handle constants need 51. "Cannot punt" holds for the performance story as a whole (Valhalla needs 72.65535), not for dispatch.

**The fix, in two lines** (section 5).
- One method serves all 30 class writers, the loader's 12 and the code generator's 18: teach it the hierarchy without loading (the class being written, its component's siblings, other components' jars, the runtime's Java classes, the loader's stamped names), with the oracle `-Xlog:verification` showing no "Fail over" line, test first at version 51.
- About 2 to 4 rungs (estimate), inside the roadmap's own "1 to 4" for stage 6's version work; the main risks are re-entering the loader while it writes, and the representation pass, which is designed to drop frames.

**The questions that are yours** (section 6.3).
1. The coordinator has placed the fix rung in batch B2, before the loader pass's rules (L2a, B4). Left to you: whether the pass then writes frames with the fix's model, or keeps dropping them at version 50 as its design says.
2. Which route makes dispatch fast first: the design's static choice and stamping rule (version 50), method-handle call sites in fields (version 50), or `invokedynamic` (version 51, after the fix).
3. Whether the version rises everywhere at once or only in the classes that need it, and so whether the design's version-50 constraints (no interface default bodies, a pass with no frames) are lifted.

## 2. The chronology, from the transcripts

### 2.1 How the corpus was searched

- Two corpora: the branch `transcripts` (2026-08-19 to 2026-09-17, 178 JSONL files, 296 MB, extracted with `git archive origin/transcripts projects`), and the worktree `/home/user/fortress-transcripts-blinded` (2026-09-08 to today, 7.5 GB).
- A Python reader (section "Commands") read every JSONL line that matched, case-insensitive: verifier, VerifyError, class(-)file version, class version, version 5x, major version, stack map, StackMapTable, COMPUTE_FRAMES, ManglingClassWriter, getCommonSuperClass, invokedynamic, MethodHandle, indy, Valhalla, noverify, Xverify.
- It classed each hit by who wrote it: the curator (a user message of a main session that is not a tool result, a summary or a task notification), the assistant, a tool call, a tool result or a subagent's brief. The curator's hits were then read one by one; many "human" hits in worker sessions were briefs, and were dropped.
- Noise left out: "verifier" for the adversarial verifier agents of the workflows (2026-08-22 on), "version 5x" for page versions, and `VerifyError`s of codegen defects that both verifiers reject (section 3.3).
- Size: 435 hits on the branch, 11,654 in the worktree (every project folder, every session's subagents and workflow agents). The worktree's hits after 2026-09-17 in workers and workflow agents are, apart from those of section 2.2, codegen `VerifyError`s and the roadmap's and design's own text.
- Limit: a tool result was read from the message's content only. A large file read whose text sits only in the record's `toolUseResult` field was not read; those are reads of the record's files, which section 3 cites directly.

### 2.2 The timeline

| when (UTC) | who | what was said or decided | where |
|---|---|---|---|
| 08-19 02:11-02:14 | assistant | First `invokedynamic`: javac at JDK 11 wrote version 55 with `invokedynamic` string concatenation, which ASM 3.1 could not read; fixed by pinning javac's `target` (`fdd4a57c2`). A toolchain trap, not the emitted classes. | C0 L1783, L1841 |
| 08-19 04:59 | survey agent | The ASM 3.1 → 9 survey: `getCommonSuperClass`'s "`catch (Throwable)` → return `java.lang.Object` fallback ... Given Fortress's mangled Oxford-bracket class names, this fallback is load-bearing"; emitted version `V1_6`; "`invokedynamic`/`Handle`: not used — the two would-be `visitInvokeDynamicInsn` overrides are commented out ... ASM 9 would finally make these implementable". | subagent `agent-ac0726f039d9b88e1` L75 (C0's session) |
| 08-19 05:39 | assistant | Rung 7 report: "This rung also **unblocks** (but doesn't change) raising `-source/-target` above 1.8 and emitting classfiles newer than V1_6 — both are now conventions, not constraints". | C0 L3424 |
| 08-21 14:50 | assistant | "Note the emitted-classfile-version raise (V1_6 → modern) is *not* part of that — it needs stack-map frame generation in Fortress's own bytecode emitter, so it stays bundled with the future bytecode-compiler work." | C0 L4220 |
| 08-21 15:19 | **curator** | Quotes that note: "Explain much more, I am not familiar with almost any of this. I need an education lesson." | C0 L4517 |
| 08-21 15:21 | assistant | The lesson, "Class file versions: two different knobs": versions 50 and 51 and the fallback; "Fortress's emitter never learned to compute frames" (wrong: every writer computes them); three reasons it is no flag flip (a `getCommonSuperClass` that "understands Fortress's entire generated type hierarchy", the rewriting stages, all-or-nothing verification); "Is there urgency? Some, on a long fuse." | C0 L4520 |
| 08-21 17:10 | **curator** | His worry (section 2.3). Asks for an explainer of `ManglingClassWriter`. | C0 L5221 |
| 08-21 17:17 | scout agent | "Stack map frames are always computed, never authored"; quotes the team's comment ending "That said, it still feels wrong"; cites the plan's standing line "emitted classfiles stay V1_6 … the V1_6 raise stays bundled with bytecode-compiler work". | C0 L5302 |
| 08-21 17:22 | **curator** | "From now on, just gather my feedback, shot acknowledgment of reception. I need to recover from the wall of text failure mode". | C0 L5339 |
| 08-21 17:32 | assistant | Explainer "The Snowman and the Gear", §1 "First, a correction — the stack-map story": frames are always computed; the soft spot is the `Object` answer; "Under V1_6 rules that white lie is harmless. Under strict verification it might not be. That is why raising the emitted classfile version is bundled with future compiler work". §9: "`invokedynamic` + MethodHandles could replace the hand-rolled lookup/cache convention ... modernization options for goal 4, not rescues we're missing." | C0 L5371 (the page's source), L5398 (its link) |
| 08-21 17:32 | **curator** / record | "Go 25" for javac's target; the emitted version is excluded: "Emitted Fortress classfiles stay V1_6 (bundled with future bytecode-compiler work — needs stack-map frames through the rewriting pipeline)". | C0 L5401; `modernization-plan.md:182-184`, `:206-209` |
| 08-23 19:23 | assistant | On what later JVMs fixed: "`invokedynamic` (Java 7, driven by JRuby ...) plus MethodHandles would make Fortress's multimethod dispatch much more pleasant to emit than the static tables this compiler builds. This is a real 'doable now that wasn't.'" | C0 L14102 |
| 08-23 19:25 | **curator** | On Valhalla and Julia's leaving the JVM: "Say more about both". | C0 L14106 |
| 09-08 20:40 | **curator** | Asks again (section 2.3). | C1 L2456 |
| 09-08 20:41 | assistant | "The emitted classes stay at version 1.6 because of the JVM's bytecode verifier, not because of interpretation ... its classes then pass through a rewriting pipeline ... and that pipeline does not maintain the frames ... Execution is unaffected." The reason is wrong (section 3.2). | C1 L2481 |
| 09-08 21:03-21:56 | assistant | `invokedynamic` "is the modern way to do this with call-site inline caches, and it came too late for them"; `performance-roadmap.md` drafted: A4 "Dynamic dispatch through `invokedynamic`", a Clojure-shaped dispatcher behind a call-site cache; A7 "Raise the emitted classfile version once the load-time rewriting pipeline maintains stack-map frames"; "A7 is hygiene"; its "Corrections" repeat the wrong reason. | C1 L2523, L2551, L2696, L2708; `performance-roadmap.md:44`, `:50`, `:52`, `:104` |
| 09-08 21:46 | **curator** | Whether a .NET port "would be better than Graal and Valhalla"; the answer: "The JVM plus `invokedynamic` today has what the DLR had then". | C1 L2671, L2682 |
| 10-16 | profile agent | The curator profile records "Restates that class-file version 50 skips stack maps because Fortress generates classes at run time" and the 09-08 memory. | `coordinator/curator-profile/evidence.md:354-356`, `:378` |
| 10-24 | worker | A design for cross-component calls rejected because it "would need `invokedynamic` or reflection". | B, subagent `agent-a15be35bbe1e1a653` L501 |
| 11-17 | review | Transaction checks, Way 5: "a `SwitchPoint` behind an `invokedynamic` site. Generated code has no `invokedynamic` today (grep)"; Ways 4 to 6 held. | `reviews/transaction-checks-ways-2026-11-17.md:196-203`; `reviews/speed-roadmap-2026-11-20/evidence/A-record.md:69` |
| 11-20 | roadmap check | "The class loader writes with ASM's `COMPUTE_FRAMES` (`InstantiatingClassloader.java:479`), which contradicts the 'no stack-map frames' premise of stage 6 and `compiler.md:72`; it needs a probe." So stage 6 gets "An open question in the tree" and probe M9; the evidence notes "RM's A3 (static resolution) and A4 (inline caches) were never taken up as decisions". | B, subagent `agent-a2d32fda8af75ba9b` L443; `reviews/speed-roadmap-2026-11-20.md:271`, `:314`; its `evidence/A-record.md:88` |
| 12-08 11:19 | **curator** | On value objects as flat structs: "I don't know whether this depends on Valhalla for support ... I don't want to preclude or make wrong decisions here that make later changes more costly." | B0 L12225 |
| 12-12 | probes | Unboxing slices 3 and H rewrite stamped classes with the frames dropped; "every rewritten class loaded and verified under the type-inferring verifier that class files of version 50 get". | `perf-probes/unboxing-sliceH/REPORT.md:361`; `perf-probes/unboxing-slice3/REPORT.md:79` |
| 12-13 | design | The loader pass "writes with `COMPUTE_MAXS` alone ... and keeps the class at version 50; it uses no construct of version 51 or later: no `invokedynamic`, no interface default or static methods". Document 1 builds "Version 50" into the instance entries. The design review corrects the stated reason, not the choice. | `representation-design/02-loader-pass.md:276-279`; `01-table-and-codegen.md:322`, `:540`; `reviews/representation-design-review-2026-12-13.md:228` |
| 12-14 07:35 | **curator** | "Can you go and research the state of Valhalla? ... whether what we have here is a pipe dream". | B1 L19856 |
| 12-14 07:38-07:59 | Valhalla probe | The verifier's log of `CC64MandelbrotStored`, the seven "Fail over" lines, then `ZZ32` at version 51: `VerifyError`. | B, subagent `agent-aa532ea6457832626` L119 to L575; `reviews/valhalla-state-2026-12-14.md` §5 |
| 12-14 08:00 | assistant | Relays it: "Until that is fixed, *no* class-file version raise is possible — not for Valhalla, not for `invokedynamic`." | B1 L20250 |
| 12-14 08:10 | record | R-1477 and F-521 land (`5456e051c4`). | `fortress-gap-ledger.md:1455`; `coordinator/FACTS.md:63` |
| 12-14 08:32 | **curator** | "This worry was at the back of my head ..." (section 2.3). | B1 L20966 |
| 12-14 08:33 | assistant | A preliminary answer: "you are right in the main ... it needs class-file version 51 ... indy's territory is the residual, genuinely dynamic sites". | B1 L21006 |
| 12-14 08:44 | review | Architecture review: one version constant, 30 writer constructions, "one `getCommonSuperClass` ... R-1477's cause, in one place"; the native wrappers keep their helper's version, 69, and pass the type checker. | `reviews/compiler-architecture-review-2026-12-14.md:177-181`, `:256-265` |
| 12-14 08:47 | record, coordinator | F-525: the native wrappers are version 69, so "R-1477's fix cannot take one version for every class file". The boot note places "the frames fix rung in B2" (the coordinator's determination under his consolidation principle) and, at his word, the Valhalla EA probe before the next batch, E2 with a "one-class frames workaround at most". | `coordinator/FACTS.md:64` (`2114edecbe`); `coordinator/BOOT.md` (`2dec161091`) |

### 2.3 His own words

- 2026-08-21 15:19 (C0 L4517), on the note that bundled the raise with compiler work: "Explain much more, I am not familiar with almost any of this. I need an education lesson. (I know what bytecode is in JVM context, but not much else)".
- 2026-08-21 17:10 (C0 L5221), after the lesson:
  - "From Class file versions, I understood that Fortress compiler emits class file version 50 (V1_6) so that it can omit emitting the stack maps, forcing JVM to use old inference verifier, that proves the type safety of the loaded classes."
  - On "Every rewrite must now preserve or regenerate frame correctness": "Ugh. OK, the impression that I am getting here is that Fortress was breaking ice in an uncharted territory ... I'm definitely out of my depth… how are you? ... I'm getting scared."
  - On the lazily generated classes: "W8, isn't this just because Fortress is implementing generics before they were supported in Java per-se?"
- 2026-09-08 20:40 (C1 L2456), dictated: "why does the bite code emitted from Fortress compiler? Why is it still version one point six? And the reason was the types. It is on one of point six because it needs the interpreted fallback in the JVM. do do I get that right? ... what is checks during the bite code verification? Is it those static types?"
- 2026-12-14 08:32 (B1 L20966): "This worry was at the back of my head since I learned about it early in the Fortress explorations. I kept pushing it away. Seems like it must be confronted now. ... We'll need invokedynamic to optimize dynamic dispatch, since this is Fortress's signature calling card, am I right?), and later improvements, so we cannot punt on this in our performance story anymore."

His 09-08 reading, "it needs the ... fallback in the JVM", was right in substance: R-1477 shows that the classes need the verifier's fallback. The answer that day corrected the word "interpreted" and replaced the mechanism with a wrong one.

### 2.4 What was deferred, each time

1. 08-19, "conventions, not constraints": the raise was called free and left undone (C0 L3424).
2. 08-21 14:50, "stays bundled with the future bytecode-compiler work" (C0 L4220).
3. 08-21 15:21, the lesson: "bundled ... as one future work item"; urgency "on a long fuse" (C0 L4520).
4. 08-21 17:32, the explainer, and the plan's standing line for rung 10 (C0 L5371; `modernization-plan.md:182-184`).
5. 09-08, roadmap A7, ordered last as "hygiene", beside A4, which needs it (`performance-roadmap.md:44-52`). A4 and A3 "were never taken up as decisions" (`reviews/speed-roadmap-2026-11-20/evidence/A-record.md:88`).
6. 11-17, transaction Way 5 (`SwitchPoint` behind `invokedynamic`) held: "Ways 4 to 6 held" (`reviews/speed-roadmap-2026-11-20/evidence/A-record.md:69`, citing the review's section 6).
7. 11-20, stage 6's "open question" and probe M9, proposed and not run (`reviews/speed-roadmap-2026-11-20.md:271`, `:314`).
8. 12-13, the representation design keeps version 50 by design (`representation-design/02-loader-pass.md:276-279`).

The Valhalla review's first question asks for the opposite: a fix rung before any version raise (`reviews/valhalla-state-2026-12-14.md`, "Questions for the curator", 1).

### 2.5 Two wrong turns that the record carried

- **"No frames."** 08-21's lesson said the emitter never computes frames; that evening's scouts and explainer found every writer computes them (C0 L5302, L5371). On 09-08 the reason became "the rewriting pipeline does not maintain the frames" (C1 L2481), and it went into `performance-roadmap.md:104` and the skill: "The emitted classfiles stay at version 1.6, because this rewriting keeps no stack-map frames" (`.claude/skills/fortress-repo/references/compiler.md:101`). The 11-20 roadmap check doubted it; the 12-14 run disproved it (F-521). The coordinator says the skill text is being corrected (B1 L20250).
- **"Execution is unaffected."** True of speed (C1 L2481), and it is why nothing forced the question. It hid that the classes are not valid at any version but 50, which is the block.

## 3. The record today

### 3.1 R-1477 and F-521

- **R-1477** (`fortress-gap-ledger.md:1455`), NEGATIVE-VERIFIED, implementation gap (codegen): "compiled class files carry stack-map frames that record `java/lang/Object` where a join needs a real type: seven of the one library's number classes fail the JVM's type-checking verifier, load only by HotSpot's fallback at class-file version 50, and die with `VerifyError` at version 51". No program fails today.
- **F-521** (`coordinator/FACTS.md:63`): the version is the one constant `JVM_BYTECODE_VERSION` (`runtimeSystem/InstantiatingClassloader.java:78`, `Opcodes.V1_6`); "the class-file version cannot be raised until they are fixed, also for a later step that needs version 51 or above, such as `invokedynamic`". Limits: one program, `CC64MandelbrotStored`, on the one library; its 559 stamped classes passed the type checker; other programs' stamped classes and the compiler's prelude were not logged.
- **R-365** is not this defect. It is a missing cast that both verifiers reject at version 50 today: a function with no declared return type whose body is an `if` of two object types dies with `VerifyError: Bad return type` (`compiler_tests/XXXUnionReturnRungS.test`).

### 3.2 The mechanics (`reviews/valhalla-state-2026-12-14.md` §5)

- Every class measured is 50.0 and carries `StackMapTable` attributes: 894 stamped (232 with tables), 1,575 of `FortressLibrary`'s jar (456), 64 of the program's (5) (§5.1).
- The verifier's log: 1,078 classes verified; 559 stamped, none failed over; "Fail over class verification to old verifier for:" `fortress.FortressLibrary$ZZ`, `$ZZ32`, `$RR64`, `$ZZ64`, `$NN64`, `fortress.FortressBuiltin$NN32`, `$RR32` (§5.2).
- At 51, in a scratch copy of the caches: `VerifyError: Bad return type` at `FortressLibrary$ZZ32.|_|☞0♙()…FZZ32; @22: areturn`, "Type 'java/lang/Object' (current frame, stack[0]) is not assignable to 'com/sun/fortress/compiler/runtimeValues/FZZ32'". The absolute value's two branches push `this` (`ZZ32`) and `prefix -`'s `FZZ32`; their join is `FZZ32`; the frame says `Object` (§5.2).
- **The cause** (read in source): ASM computes frames and asks the writer for the common superclass of two types. ASM's default loads both classes (`asm-9.10.1-sources.jar`, `ClassWriter.java:1056-1084`) and throws for one it cannot load. `FortressClassWriter` catches that and answers `Naming.javaObject` (`compiler/codegen/ManglingClassWriter.java:38-57`), with the team's comment: "This returns java.lang.Object as the CommonSuperClass of anything involving an interface type. Since all Fortress traits correspond to interface types, we ought to be able to do the same. That said, it still feels wrong."
- **Why ZZ32 cannot be loaded there** (inferred from the class names): the class under construction is `fortress/FortressLibrary$ZZ32` itself, which `javap` shows "extends com.sun.fortress.compiler.runtimeValues.FZZ32" (the cached `default_repository/caches-one/bytecode_cache/fortress.FortressLibrary.jar`). ASM's own documentation names this case: the method can be overridden "to take into account the class that is currently being generated by this ClassWriter, which can of course not be loaded since it is under construction" (`ClassWriter.java:1043-1049`).
- **The rule at version 50** (JVMS SE 25 §4.10.1, read on docs.oracle.com today): "If, and only if, a class file's version number equals 50.0, then if the type checking fails, a Java Virtual Machine implementation may choose to attempt to perform verification by type inference". JDK 25 has no switch to turn the fallback off: `java -XX:-FailOverToOldVerifier -version` answers "Unrecognized VM option 'FailOverToOldVerifier'" (run here, JDK 25.0.5.1). So the only oracle at version 50 is the log (`-Xlog:verification=info`, "Fail over" lines).

### 3.3 The other `VerifyError` rows, a different family

`ledger-find:VerifyError` lists ten rows. R-1477 is the only one that version 50 hides. The rows whose own gap is a `VerifyError` at load fail at version 50 today, so the fallback does not save them and both verifiers reject them: R-322, R-365, R-1070 and R-1459 open, R-695 and R-1078 fixed; their causes are a missing cast or a stack shape that the code generator writes. R-724, R-1294 and R-1308 name a `VerifyError` only in a note on a repair or a sibling. R-1070 is the nearest kin: a `typecase` whose arms "leave the trait's interface and R's class, which the verifier merges to `Object`" (its notes). They matter here in one way: the code generator often relies on a join's type without a cast, which is what makes R-1477's `Object` frames fatal at 51 (inferred).

### 3.4 What the roadmaps want from a newer version

- **`performance-roadmap.md` (2026-09-08, a proposal, "not an approved plan"):** A3 static overload resolution (`:42`); A4 `invokedynamic` dispatch with an inline-cached call site and a Clojure-shaped dispatcher behind it (`:44`); A7 the raise, once frames survive the rewriting (`:50`), ordered last as hygiene (`:52`).
- **`reviews/speed-roadmap-2026-11-20.md`:** stage 6 (Valhalla) "would also give generated code `invokedynamic` (TW, Way 5)"; it "Waits on. M9"; size "the class-file version 1 to 4 [rungs], by M9" (`:271`, `:277`, `:282`). M9 was to raise the constant in a scratch tree and run the compiled tests with the verifier (`:314`). The Valhalla probe answered M9's question (`reviews/valhalla-state-2026-12-14.md:380`).
- **`reviews/transaction-checks-ways-2026-11-17.md`, Way 5:** a `SwitchPoint` behind an `invokedynamic` site to drop transaction checks until the first `atomic` (`:196-203`); held.
- **`reviews/valhalla-state-2026-12-14.md` §4.2:** value classes need version 72.65535 (JVMS 28 §4.1, quoted there), with no fallback (item 5), and a newer ASM or the JDK's class-file API (item 6).
- **No decision of the curator** names `invokedynamic` or the version (grep of POSITIONS: neither). FACTS names method handles only in the runtime's own Java classes, where `make` runs through one (F-301, F-513, F-515); those classes are compiled by javac at version 69. It names the version in F-521 and F-525.

### 3.5 What the representation design assumes about version 50

- **The loader pass relies on the fallback by design:** it "writes with `COMPUTE_MAXS` alone ... and keeps the class at version 50; it uses no construct of version 51 or later: no `invokedynamic`, no interface default or static methods; it sets each new local on every path" (`representation-design/02-loader-pass.md:276-279`). The slices it builds on verified that way (`perf-probes/unboxing-sliceH/REPORT.md:361`).
- **Document 1** puts "Version 50" into the entries: "an interface of class-file version 50 has no static methods" (`01-table-and-codegen.md:233`); every implementer carries both entries (`:322`); "A rung that forgets one gets an `AbstractMethodError`" (`:540`). JVMS §4.6 (SE 25): "In a class file whose version number is less than 52.0, each method of an interface must have its ACC_PUBLIC and ACC_ABSTRACT flags set".
- So the design adds classes that need the fallback; it does not remove any. Under P-193 ("No change forecloses the high-performance path"), that is a door narrowed, not closed (inferred): each such class would need frames before it could rise.

## 4. His question: is `invokedynamic` the route to fast multiple dispatch?

### 4.1 What dispatch costs today

- **The shape.** One dispatch method for each overloaded name: an `instanceof` test of each argument's run-time type, arm by arm, from the most specific declaration to the least (`compiler/OverloadSet.java:1168`, `:1495` `generateCall`, `:2324`). A call dispatches over every visible declaration below the one the checker names, across components (F-444).
- **The measured cost is inlining, not the tests.** At `T := RR64` the library's generic `+` and juxtaposition are stamped dispatching functions of 783 and 374 bytes, "an `instanceof` chain over the number types and the array traits that ends in `RR64`'s own operator"; HotSpot inlines a hot callee only up to `FreqInlineSize`, 325 bytes on JDK 25, and C2 refuses both ("failed to inline: callee is too large"), so every result is a box (F-302; F-501; `perf-probes/unboxing-sliceH/REPORT.md:291-294`). Replacing those calls took 7 % and 4 % off C4's and C5's step and about 3 MB of boxes a step (F-501).
- **Inline depth.** The dispatcher, the interface call, the springboard and the static body "are free once inlined, but they spend 4 to 5 of the 16 frames of inline depth" (`perf-probes/helper-calls/REPORT.md:167`; F-302).
- **The dynamic share is small where measured.** In the compiled `bench1h` profile, "closure and trait dispatch is 0.8%" (`perf-probes/kernels/REPORT.md:381-382`). microGPT against the one library has no such profile (not measured).

### 4.2 What `invokedynamic` and method handles buy, by the standard sources

- **The mechanism.** JSR 292 (final release 2011-07-20, Java 7): "Add a new bytecode, invokedynamic, that supports efficient and flexible execution of method invocations in the absence of static type information" (jcp.org, JSR 292 page, read today). A call site is linked once by a bootstrap method; its target is a method handle, which can be a guarded chain (a test of the arguments' classes, the chosen method, a fallback that relinks). For a mutable site, "The dynamic invoker of a mutable call site also delegates each call to the site's current target", and its target "behaves like an ordinary field": another thread "may fail to see a recent update to the target" (`java.lang.invoke.MutableCallSite` API docs, JDK 25, read today). That C2 inlines the current target is shown by the probe of section 4.3, not by the docs.
- **Who used it, and how.**
  - JRuby: "invokedynamic ... greatly improves JRuby's performance"; "We limit how much we use it by default because for some users applications the warmup time ends up being longer than they want" (JRuby wiki, PerformanceTuning, read today).
  - Groovy: indy since 2.0, the default from 4.0; it can still fall back "to classic call-site caching bytecode. This can be useful in cases where call-site caching is faster for specific workloads" (groovy-lang.org/indy.html, read today).
  - Nashorn (JEP 174): its linker binds `invokedynamic` calls, "defining guards to ensure that call sites continues to be the correct, and relinking if something changes"; Dynalink (JEP 276) generalised it (openjdk.org, read today).
  - All three dispatch on the receiver, or on a dynamic language's object model. None is a multiple-dispatch language. For multiple dispatch the same machinery applies: a guard over all arguments' classes (inferred).
- **What it would buy Fortress (inferred):** at a call site whose arguments' static types do not decide the declaration, the site caches the declaration chosen for the classes seen, behind a guard, and C2 inlines that declaration's small body in place of the 783-byte chain. A site that sees many class tuples needs a megamorphic fallback, which is today's dispatch method.
- **What it costs.** Warm-up and bootstrap (the JRuby quote); adapter frames between the site and its target (section 4.3), where F-302 shows inline depth is already short; and version 51 with correct frames.

### 4.3 The probe: what a version-50 class can and cannot do

A scratch Java program (`V50Probe.java`, outside the tree, ASM 9.10.1 from `ProjectFortress/third_party/asm/`, JDK 25.0.5.1) writes a class `Gen` at version 50 or 51 whose `call(II)I` adds two numbers either by `invokedynamic` or by `invokevirtual MethodHandle.invokeExact` on a `static final MethodHandle` field set in `<clinit>` from a Java helper that returns `new MutableCallSite(...).dynamicInvoker()`. Output, with `-Xlog:verification=info`:

    class file major 50, mode indy
    refused: java.lang.ClassFormatError: Class file version does not support constant tag 15 in class file Gen
    class file major 50, mode mh
    call(6,7) = 13
    after retarget, call(6,7) = 42
    [0.112s][info][verification] Verifying class Gen with new format
    class file major 51, mode indy
    call(6,7) = 13

and `-XX:+PrintInlining` of the version-50 `mh` run, C2's compile of `Gen::call`:

    @ 5   java.lang.invoke.LambdaForm$MH/...::invokeExact_MT (24 bytes)   force inline by annotation
      ...  java.lang.invoke.MutableCallSite::getTarget (5 bytes)   accessor
      @ 54   java.lang.invoke.LambdaForm$DMH/...::invokeStatic (19 bytes)   force inline by annotation
        @ 15   V50Probe::mul (4 bytes)   inline (hot)

- **`invokedynamic` needs 51.** Tag 15 is `CONSTANT_MethodHandle`; JVMS SE 25 Table 4.4-B gives `CONSTANT_MethodHandle`, `CONSTANT_MethodType` and `CONSTANT_InvokeDynamic` first in class-file format 51.0, and §4.4: "each entry in the constant_pool table must have a tag that was first defined in version v or earlier".
- **Method handles do not.** A version-50 class calls a method handle held in a field, passes the type checker ("new format", no fall-over), follows a retarget, and C2 inlines the current target. What it loses against `invokedynamic`: lazy per-site linking by a bootstrap (each site needs its field and a `<clinit>` entry), and the `ldc` of method-handle constants.
- **The depth cost.** The target sits about three frames below `Gen::call` (the invoker, the lambda form, the direct handle) where a direct call is one: the same holds for `invokedynamic`'s adapters (inferred). Whether those frames count against `MaxInlineLevel` (15 on JDK 25, `-XX:+PrintFlagsFinal`) was not measured.
- **Limits.** One trivial site; no timing; no Fortress class. The result is a property of JDK 25, not of the tree.

### 4.4 The routes, side by side

| route | what it removes | where it reaches | class-file version | in the design? |
|---|---|---|---|---|
| R1 static choice at leaf types | the dispatch call, where every argument's static type is a leaf (numbers, objects) | code written at concrete types | 50 | yes: `01-table-and-codegen.md` §4.4, rung C3 |
| R2 rule a, general form | the 783- and 374-byte chains in stamped generic code, where the stamping fixes leaf types | the library's generic code at `T := RR64`, `CC64`, a program's own types | 50 | yes: `02-loader-pass.md` §3.1, after C3; general form not measured |
| R3 a small dispatch method: the likely arm first, the rest out of line | the size refusal, so the arm inlines | the residual dynamic sites | 50 | no (not in the record) |
| R4 call sites in `static final` method-handle fields | per-site caching, the chosen body inlined | the residual dynamic sites | 50 (section 4.3) | no |
| R5 `invokedynamic` with guarded inline caches | per-site caching, lazy linking, relinking | the residual dynamic sites | 51, and right frames | proposal only (`performance-roadmap.md:44`; never decided) |

R1 and R2 cover the measured cost of section 4.1. R3 to R5 cover only calls whose arguments' static types are traits or open parameters, which the stamping does not fix. Their share is measured once, as "closure and trait dispatch", 0.8 % of the `bench1h` profile, not on microGPT (inferred from section 4.1 and the design).

### 4.5 The answer

**Partly right.**

- **Right:** dispatch on all arguments is Fortress's signature; it costs today; `invokedynamic` is the JVM's own machinery for caching it at the call site; it needs version 51, so it waits on the frames fix. And the story as a whole cannot punt: Valhalla's value classes need 72.65535 with no fallback (`reviews/valhalla-state-2026-12-14.md` §4.2), and interface default and static methods need 52, which document 1 works around today.
- **Not right, as stated:**
  - The measured dispatch cost is at calls whose types are fixed at compile or stamping time. There the cheaper route needs no new instruction: choose the declaration statically. The design already carries it, R1 and R2.
  - Method-handle call sites, R4, run at version 50.
  - `invokedynamic`'s place is the residual: calls dynamic at run time. Its size in microGPT is not measured.
- **So the order the sources suggest** (inferred, a proposal for the discussion, not a decision): R1 and R2 first, as planned; measure what dynamic dispatch remains; then R3, R4 or R5 for it. R5 needs the frames fix; so do Valhalla and default methods. That makes the fix needed, but not first for dispatch.

## 5. What the fix needs

### 5.1 One fix point, every writer

- `FortressClassWriter.getCommonSuperClass` (`compiler/codegen/ManglingClassWriter.java:33-57`) serves every `ManglingClassWriter`, and `CodeGenClassWriter` extends it (`compiler/codegen/CodeGenClassWriter.java:35`). So the loader's stamped classes and the compiler's written classes share it: 30 writer constructions (`reviews/compiler-architecture-review-2026-12-14.md:256-265`).
- **The loader's 12** (all `COMPUTE_MAXS|COMPUTE_FRAMES`, `runtimeSystem/InstantiatingClassloader.java`): `readAndExpandGenericThing` (`:479`), `instantiateClosure` (`:585`), `instantiateArrow` (`:1040`), `instantiateWrappedArrow` (`:1117`), `instantiateAbstractArrow` (`:1258`), `instantiateArrowRTTI` (`:1643`), `instantiateAnyTuple` (`:1758`), `instantiateAnyConcreteTuple` (`:1793`), `instantiateTupleRTTI` (`:1902`), `instantiateUnion` (`:1977`), `instantiateTuple` (`:2121`), `instantiateConcreteTuple` (`:2153`).
- **The code generator's 18** (`COMPUTE_FRAMES`): 16 in `compiler/codegen/CodeGen.java` (from `:490`, the root writer per component jar, then nested writers that share its jar through `parent`, `CodeGenClassWriter.java:63-67`), `compiler/OverloadSet.java:2407`, `compiler/nativeInterface/FortressTransformer.java:43`.
- **Outside it:** walk's `interpreter/env/ClosureMaker.java:102` and `compiler/environments/TopLevelEnvGen.java:131`, each at `V1_5`; the dead optimizer's `compiler/asmbytecodeoptimizer/ByteCodeVisitor.java:68`; the native wrappers, which keep their helper's version 69 and already pass the type checker (`reviews/compiler-architecture-review-2026-12-14.md:177-181`).
- The version is the one constant `JVM_BYTECODE_VERSION`, read 12 times in the loader and 13 in `CodeGen.java` (grep).

### 5.2 What a right answer needs

ASM's default (`ClassWriter.java:1056-1084`) needs, for each of the two names, whether it is an interface and its chain of superclasses; it answers `java/lang/Object` when either is an interface, which the type checker accepts: "The verifier allows any class or interface type to be widened to any interface type" (JVMS SE 25 §4.10.1.2). So the writer needs a model of the hierarchy that loads nothing (inferred):

1. **The class under construction:** its own `visit` call gives its superclass and access (`CodeGenClassWriter.visit` already keeps the name and access, `CodeGenClassWriter.java:81-86`). For the seven measured classes this alone should answer `FZZ32` and its kin, since each extends its payload class directly (`javap` of the cached jar, section 3.2) (inferred, no run).
2. **Sibling classes of the same component:** ASM computes a method's frames in `visitMaxs`, when the method ends (`MethodWriter.java:1546-1560`, `computeAllFrames`), so before later classes of the component are visited (inferred). So a registry on the root writer, filled ahead from the code generator's own rule for each class's superclass, or a callback into it.
3. **Other components' classes:** the headers in their `bytecode_cache` jars, read with `ClassReader`, never loaded.
4. **The runtime's Java classes and the JDK's:** `Class.forName` on the system loader, as ASM does now; they are on the class path.
5. **Stamped and synthesised names** (with `⟦⟧`): the loader knows a stamped class's superclass from its template's, by the same substitution it writes (`runtimeSystem/Instantiater.java:48-61`, its `visit` maps `superName`), and the synthesised arrow, tuple and union classes by fixed rules in `InstantiatingClassloader`. Loading one through the loader while it writes would re-enter it, which the design forbids for the pass (`representation-design/02-loader-pass.md` §2.2).
6. **An unknown name:** today `Object`, silently. A strict mode that throws in tests would find each gap (inferred).

**A second way, beside it:** a `checkcast` at the join's use, where the code generator knows the static type. It is local to each construct (`if`, `case`, `typecase`, `and`, `or`, `try`, a loop's locals), and it is the cast whose absence R-365's notes report ("where the joined `Object` is returned without a cast was not located"); it does not reach the loader's rewrites. The model fixes the frames everywhere; the casts fix what a model cannot name, such as a union's class (inferred).

### 5.3 Tests

- **Test first:** a test that loads `fortress.FortressLibrary$ZZ32` at version 51 and fails today (the Valhalla review's question 1(a)).
- **The suite-wide oracle, without a raise:** each compiled test and both stress programs under `-Xlog:verification=info:file=F`, with no "Fail over" line in F (the command of `reviews/valhalla-state-2026-12-14.md`, "Commands"). It covers the prelude and other programs' stamped classes, which F-521's limits leave unlogged.
- **Then the raise,** per class or global (section 5.5), with the suites.

### 5.4 Risks

- **Unseen failures.** One program was logged (F-521's limits). The oracle above sizes them before any estimate holds.
- **Re-entering the loader** while it writes a class (point 5 above).
- **A model that is wrong is worse than `Object` today:** at 50 a wrong frame falls back silently; at 51 it is a `VerifyError`. So the model needs the suite-wide oracle.
- **The representation pass** is designed to drop frames (section 3.5). At 51 or above it must compute them with the same model.
- **Other rules above 50** (read in JVMS, not run): "If the class file version number is 51.0 or above, then instances of instructions using the jsr, jsr_w, or ret opcodes must not appear in the code array" (§4.9.1); the code generator writes none (grep). From 52, interface methods may have bodies (§4.6), which document 1's workaround does not need but may later use.
- **The two copies of the run-time classes** that the loader and the system loader hold (`representation-design/02-loader-pass.md` §5): a registry must not depend on statics that both share.

### 5.5 A raise can be per class (inferred)

The JVMS rules are per class file, and the compiled path already mixes versions: the native wrappers are version 69 beside version-50 classes (`reviews/compiler-architecture-review-2026-12-14.md:177-181`). F-525 records it: "R-1477's fix cannot take one version for every class file". So only a class that holds `invokedynamic`, a default method or a value class must rise, and only it must have right frames. Making the version per class is a small change (estimate), since the constant is read in two files.

### 5.6 Size (estimate)

- 1 rung: the code generator's model (points 1 to 4), the test at 51 for the seven classes, the oracle on the compiled suites.
- 1 rung: the loader's names (point 5), the oracle on the stress programs and the quick checks.
- 0.5 to 1 rung: the raise, per class or global, with the suites.
- 0 to 1 rung: what the oracle finds.
- **2 to 4 rungs in all.** The roadmap's own figure for stage 6's version work is "1 to 4" (`reviews/speed-roadmap-2026-11-20.md:282`). The Valhalla review recommended "a rung of its own before any version raise".

## 6. Implications for the discussion

### 6.1 What stays blocked until the fix

| blocked | why | pointer |
|---|---|---|
| any class-file version raise | seven classes fail at 51 | R-1477, F-521 |
| `invokedynamic` in generated code: RM A4, and TW Way 5 as written | needs 51 (JVMS Table 4.4-B) | `performance-roadmap.md:44`; `reviews/transaction-checks-ways-2026-11-17.md:196` |
| method-handle constants (`ldc`), condy (55) | needs 51 and 55 | JVMS Table 4.4-B |
| interface default and static methods | needs 52 | JVMS §4.6; `representation-design/01-table-and-codegen.md:322`, `:540` |
| Valhalla value classes (stage 6, E3) | needs 72.65535, no fallback | `reviews/valhalla-state-2026-12-14.md` §4.2, §8 |
| the representation pass at a version above 50 | it drops frames by design | `representation-design/02-loader-pass.md:276-279` |

**Not blocked:** R1, R2, R3 and R4 of section 4.4; TW Way 5 through a `SwitchPoint`'s guarded handle held in a field, as R4 holds its site (inferred, not run); the Valhalla probe's E0 to E2, which keep the seven classes at 50 (`reviews/valhalla-state-2026-12-14.md` §8); method handles in the runtime's own Java classes, already used (F-515).

### 6.2 What the fix unblocks, in order (inferred)

1. The oracle, then the model: every class valid at the type checker, at version 50 still.
2. The version made per class: no class changes version yet.
3. Then, each on its own measured case: `invokedynamic` sites for the residual dynamic dispatch (R5) or transaction checks (Way 5); default methods in place of document 1's double entries; the Valhalla branch (stage 6, E3).

### 6.3 The questions he decides

1. **The fix's reach.** The coordinator placed the frames fix rung in batch B2 (boot note, `2dec161091`): the batch of L1, the loader's hook with its verification check, and before the pass's rules, L2a in B4 and L3a in B5 (`representation-design/00-rungs.md:25`, `:30`, `:33`, `:71`). Ways for the pass: (a) it writes frames with the fix's model, so every class it rewrites can rise later; (b) it keeps `COMPUTE_MAXS` and version 50, as designed (`02-loader-pass.md:276-279`), and a stamped class that must rise later is redone then; (c) the fix waits for stage 6 and the pass stays as designed. Evidence: sections 3.5, 5.4; the Valhalla review recommended a rung before any raise. Whether B2 stands is the coordinator's unless it touches a decision of his.
2. **How dispatch gets fast.** Ways: R1 and R2 as planned, then measure the residual; or `invokedynamic` as a goal of its own, as RM A4 proposed. Evidence: section 4. This also settles whether `performance-roadmap.md`'s A4 stays in the story.
3. **Whether the raise is global or per class.** Ways: per class, only where a class needs 51 or more; or global, which makes every class's frames load-bearing at once. Evidence: section 5.5. With it: whether document 1's version-50 constraints are lifted when the fix lands.

## Defects

- **None new.** The scratch probe (section 4.3) shows a property of JDK 25, not of the tree.
- R-1477 is the defect this note is about; its row stands as written.
- Read in the code, no run shows it as a defect: `FortressClassWriter.getCommonSuperClass` answers `Object` for every unloadable class, not only for interfaces, as its comment assumes (`compiler/codegen/ManglingClassWriter.java:38-57`). This is R-1477's cause, not a second gap.

## Sentences of the specification made false

None. Nothing was changed.

## Decisions

- **The second corpus.** The brief named the blinded worktree, which starts on 2026-09-08. His early worry is in August, on the branch `transcripts`, so I searched both. The alternative, the worktree alone, would have missed every message of his before 09-08.
- **A scratch probe beside the sources.** The brief asked for an answer "from sources". The question turned on what a version-50 class can do with method handles, which no source in the record says, so I ran one small Java program outside the tree (section 4.3). The alternative was to state it unverified.
- **Classing transcript hits by author.** Many "user" messages are task notifications, summaries or workers' briefs. I counted as his only the main-session messages that are none of these, and read each.
- **"Partly right", not "right in the main".** The coordinator's preliminary answer (B1 L21006) said "right in the main". The evidence in section 4 (R1, R2 at version 50; R4 at version 50) supports "partly". No decision of the curator covers the wording.

## Points to report

The brief's five items, all reached:
1. the chronology, with his words (section 2);
2. the record's state, the roadmaps' wants and the design's assumptions (section 3);
3. his question, answered from sources and one probe (section 4);
4. the fix's scope, risks and size, marked as estimates (section 5);
5. the implications and his questions (section 6).

## For FACTS

1. **A class file of version 50 cannot hold an `invokedynamic` instruction, but it can call a `MutableCallSite`'s invoker held in a `static final MethodHandle` field through `invokeExact`; it then passes the type-checking verifier, follows a retarget, and C2 inlines the current target.**
   - Limits: JDK 25.0.5.1; one trivial site written with ASM 9.10.1; no timing; no Fortress class; whether the adapter frames count against `MaxInlineLevel` not measured. A property of the JVM, not of the tree: the record may keep it in this note only.
   - The choice a later worker would get wrong: taking method handles, not just `invokedynamic`, as blocked by R-1477.
   - Evidence: the run of section 4.3 (`ClassFormatError: Class file version does not support constant tag 15` at 50; the inlining tree); JVMS SE 25 Table 4.4-B.
   - Detail: this note, section 4.3.
2. **JDK 25 has no option to turn the version-50 verifier fallback off.** `java -XX:-FailOverToOldVerifier -version` answers "Unrecognized VM option". So the oracle for R-1477 is the verification log's "Fail over" lines. Evidence: the command, run here. Detail: section 3.2. It belongs beside F-521's evidence, if kept.

## Commands

- **Read the coordinating session's August transcripts without a checkout:** `git archive origin/transcripts projects | tar -x -C DIR` (296 MB). The blinded worktree starts on 2026-09-08 and does not hold them.
- **Search transcripts by author:** a Python reader over every `*.jsonl` (parts included) that prefilters each line with a bytes regex, parses the match, and classes each text block as the curator's (a main session's `user` text, not `isMeta`, not a summary, not under `subagents/`), the assistant's, a tool call, a tool result or other; it writes timestamp, class, file, line, terms and a snippet as TSV. The blinded corpus took about 22 minutes of one core. Task notifications and workers' briefs still class as "user" text and must be read.
- **Print a transcript's records by line:** a reader that prints, for lines A to B, each record's time, type and its text, tool call or tool result, cut to N characters.
- **Write a test class at a chosen version:** ASM's `ClassWriter` with `visit(version, …)` and `MethodHandles.lookup().defineClass(bytes)`, run with `-Xlog:verification=info` (section 4.3).

## Rules for the skills

- `.claude/skills/fortress-repo/references/compiler.md:101` still gives the wrong reason ("this rewriting keeps no stack-map frames"); the Valhalla review proposed the text, and the coordinator says it is being corrected (B1 L20250).
- For transcript research: the August explorations are only on the branch `transcripts`; the blinded worktree starts on 2026-09-08 (the `cloud-container` skill's `references/container-loss.md`, "Reading another session's transcript", names both branches but not their date ranges).
- For transcript research: a "user" record in a main session is not always the curator: task notifications, compaction summaries and Stop-hook feedback are user records too.

## Questions for the curator

These are decisions not taken; the reader of this note brings them. They are section 6.3's.

1. **The fix's reach into the representation pass:** (a) the pass writes frames with the model; (b) it keeps version 50 as designed; (c) the fix waits for stage 6. The coordinator has placed the fix rung in B2. Evidence: sections 3.5, 5.
2. **How dispatch gets fast:** the design's static choice and stamping rule first, then the residual measured; or `invokedynamic` as a goal of its own. Evidence: section 4.
3. **A global or a per-class raise,** and with it whether document 1's version-50 constraints are lifted. Evidence: section 5.5.

## Sources

- Transcripts: branch `transcripts`, C0 and C1 and the subagents named in section 2.2; worktree `/home/user/fortress-transcripts-blinded`, B1 and the subagents named there.
- The record: R-1477, R-365, R-1070 and the rows of section 3.3; F-301, F-302, F-444, F-501, F-513, F-515, F-521, F-525; P-193; `coordinator/BOOT.md` at `2dec161091`; `representation-design/00-rungs.md`; `reviews/valhalla-state-2026-12-14.md`; `reviews/speed-roadmap-2026-11-20.md` and `evidence/A-record.md`; `performance-roadmap.md`; `reviews/transaction-checks-ways-2026-11-17.md`; `representation-design/01-table-and-codegen.md`, `02-loader-pass.md`; `reviews/representation-design-review-2026-12-13.md`; `reviews/compiler-architecture-review-2026-12-14.md`; `perf-probes/unboxing-sliceH/REPORT.md`, `unboxing-slice3/REPORT.md`, `helper-calls/REPORT.md`, `kernels/REPORT.md`; `modernization-plan.md`; `coordinator/curator-profile/evidence.md`.
- The tree: `compiler/codegen/ManglingClassWriter.java`, `CodeGenClassWriter.java`, `CodeGen.java`; `compiler/OverloadSet.java`; `runtimeSystem/InstantiatingClassloader.java`; `ProjectFortress/third_party/asm/asm-9.10.1-sources.jar`, `org/objectweb/asm/ClassWriter.java:1043-1084`, `MethodWriter.java:1546-1560`.
- JVMS, Java SE 25 edition, chapter 4: §4.4 and Table 4.4-B, §4.6, §4.9.1, §4.10, §4.10.1, §4.10.1.2 (https://docs.oracle.com/javase/specs/jvms/se25/html/jvms-4.html, read 2026-12-14).
- JSR 292, "Supporting Dynamically Typed Languages on the Java Platform" (https://jcp.org/en/jsr/detail?id=292).
- JEP 174, Nashorn (https://openjdk.org/jeps/174); JEP 276, Dynamic Linking of Language-Defined Object Models (https://openjdk.org/jeps/276).
- Groovy, "Invoke dynamic support" (https://groovy-lang.org/indy.html).
- JRuby wiki, "PerformanceTuning" (https://github.com/jruby/jruby/wiki/PerformanceTuning, read as its raw page).
- `java.lang.invoke.MutableCallSite`, JDK 25 API docs (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/invoke/MutableCallSite.html).
