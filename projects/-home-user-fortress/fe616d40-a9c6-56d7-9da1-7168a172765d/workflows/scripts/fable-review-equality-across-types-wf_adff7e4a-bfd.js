export const meta = {
  name: 'fable-review-equality-across-types',
  description: 'One Fable 5.1 read of the study on = between two numbers that no type can hold',
  phases: [{ title: 'Review' }],
}
phase('Review')
// Fable 5.1
const r = await agent(`You review one study in the Fortress revival repository, /home/user/fortress. Load the \`fortress-repo\` skill first, and the parts that the reading needs; read \`references/revival-changes.md\` whole.

The study: \`explorations/reviews/equality-across-types-2026-12-23.md\`, with three programs in the folder beside it. Its question: what does \`=\` answer between two numbers where no number type can hold both, such as the \`ZZ64\` 3 and the \`RR64\` 3.0, or a \`ZZ\` and an \`RR32\`? Today the library's general \`=\` answers \`false\`, with no error, on both paths. Three answers are possible: refuse the program (it then writes \`n.asRR64 = x\`), compare by exact value (a finished patch, \`explorations/perf-probes/generic-equals/patches/8-equals-by-value.patch\`), or leave \`false\`.

What is settled and not in question: P-165, P-74, P-173 and P-168 of \`explorations/coordinator/POSITIONS.md\`: \`=\` works like \`+\`, each type's own plus conversion; a conversion that can lose precision is written out; a numeral takes the type of the value beside it; \`SEQV\` is strict equivalence. The curator, who directs the revival, has said of this corner that he doesn't know, and that the default stands once a worker has studied it and you have reviewed it. So your review decides what he need not.

Test the study against its sources, not against its own words: the team's code and commits that it cites (\`git show\`), the specification's text, the library as it stands. In particular:
1. Do the team's texts and commits say what the study reads in them? Which way does the team's later word point, and how strongly?
2. Does the recommended answer follow from the settled decisions, or does it bend one? What do generic code, containers, \`case\`, \`assert\`, sets and maps then do, and is anything there made worse than today?
3. What is the strongest case for the answer that the study does not recommend? Is it stronger than the study allows?
4. The next batch starts tonight and takes only repairs whose answer and whose way are known and tried. The refusal is not ready: walk's loader does not end on its form, and it was never run as bytecode. So: should the patch by exact value go in now as a step on the way, or does the corner stay as it is until the refusal is built? Weigh what a program would see change twice.

You may run small programs on both paths with the finished build in /home/user/fortress-base43b, read only, with private caches in your scratch space, one process at a time at \`nice -n 19\`: the machine is shared. No build, no suite, no edit of the study.

Write the review with Bash, in a heredoc with a quoted delimiter, to \`explorations/reviews/equality-across-types-2026-12-23/fable-review.md\`, two pages at most: the answer first, then what you found wrong or missing in the study, then what decides between the answers. Commit that one file by its path on \`main\` (footer lines: "Co-Authored-By: Claude <noreply@anthropic.com>" and "Claude-Session: https://claude.ai/code/session_01AmiXNpJxQ6TBwec4vJZHDB"; no model name in the commit) and push it in a call of its own: \`git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable\`. The checkout is shared: touch nothing else in it.

Your final message: the answer to each of the four points, in a few lines.`, { label: 'fable-equality', phase: 'Review', model: 'claude-fable-5-1' })
return r