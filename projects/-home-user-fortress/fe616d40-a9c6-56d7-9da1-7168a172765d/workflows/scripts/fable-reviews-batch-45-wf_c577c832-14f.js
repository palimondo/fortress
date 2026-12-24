export const meta = {
  name: 'fable-reviews-batch-45',
  description: "Fable reads the plan of climb batch 45 in the curator's place, before the launch",
  phases: [{ title: 'Review', detail: 'one Fable 5.1 worker' }],
}
phase('Review')
// claude-fable-5-1 is Fable 5.1; the Agent tool can start only 5.2
return await agent(`Review the record of climb batch 45 before its launch. The curator of the Fortress revival gave a standing go for tonight's batch "after proper planning", and will not read the record: you read it in the curator's place. Nobody answers during the night, so what is wrong in a section costs a worker's hours.

Load the skill fortress-repo first. The record: /home/user/fortress-plan45/explorations/coordinator/CLIMB-BATCH-45.md, on the branch wip/plan-45 in that worktree; the generator and the lists beside it, explorations/compile-ladder/plan-45/manifest/. Its section 4 holds each rung's brief word for word. What it draws on is named at its end. The landed code is main (8e093244db holds all of it that matters here).

What the curator said, today and in the last days, that bears on it: "Make sure you don't waste the probe's work included." "Everything broken needs to be repaired." The clean-up comes before the unboxing; pieces with a known design only, and none that a worker must invent during the run; a rung of plain repairs may fill a lane.

Judge with the code and the specification in front of you, not from the record's own words:
- For each rung: is what it calls wrong really wrong, and is what it calls right settled by the text that it cites? Would the way that it names work at that place? Is a step larger than it says, or does it need a design? Look hardest at V, U, T, X and Q, whose steps were read and not tried.
- Do two rungs change one method or one behaviour after all?
- Does a refusal of Q or X hit the library, the team's tests or demos, or microGPT? A search answers much of that.
- Does a step act against a decision of the curator in POSITIONS (facts-extract.sh prints an entry), or take a decision that is the curator's? The record lists six that it took: is one missing, or one put wrongly?
- Is work of the probe session done twice, or left lying though it is ready?
- What will most likely turn the gate red, and what would prevent it for little?

Correct the record in place where the evidence settles it, in the record's own plain words, and leave each other finding as a finding. Run the three manifest commands of its section 2 again after your edits. Write your review to explorations/coordinator/evidence/climb-batch-45-fable-review.md in that worktree (no INDEX line), sorted by what each finding needs: corrected; to be decided by the coordinator before the launch; the curator's. Commit both by their paths and push wip/plan-45. Build nothing and run no suite: other work shares the machine.

Your final message, at most 3,500 characters: can it start as it stands now; what you changed; what the coordinator must decide; what is truly the curator's, each in two plain sentences.`, { label: 'Fable 5.1 on the plan of climb batch 45', phase: 'Review', model: 'claude-fable-5-1', effort: 'high' })