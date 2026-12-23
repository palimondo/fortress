// A manifest for workflow-scenarios.js alone: four small rungs that between them take every way through the batch
// script that hangs on the manifest. No batch runs it. The checker puts it in the place of the script's own block, so
// that the scenarios do not depend on how many rungs the next batch has.
const BATCH = '0'
const BATCH_RECORD = 'explorations/coordinator/CLIMB-BATCH-1.md'
const BRIEFING_LISTS = 'explorations/compile-ladder/plan-43/manifest/lists43.py'

const FA_ENTRY = { id: 'FA', slug: 'rung-fixture-plain', path: '/home/user/fortress-fixture-plain', branch: 'wip/rung-fixture-plain', expectedMinutes: 90, phase: '1',
    writesState: false, testIsStage: false, gateJoins: [], expectedMoves: [],
    title: 'A plain rung', blurb: 'the rung with nothing special.', section: "**Wrong today.** FA is a plain rung.\n\n**Points to report.** A value that walk prints.",
    pointsToReport: ['A value that walk prints.', 'A second kind of change.'], briefing: ['ledger:1', 'ledger:2'], reasons: ['Why the first.', 'Why the second.'], checks: ['ledger:1'] }
const FB_ENTRY = { id: 'FB', slug: 'rung-fixture-stage', path: '/home/user/fortress-fixture-stage', branch: 'wip/rung-fixture-stage', expectedMinutes: 120, phase: '1',
    writesState: false, testIsStage: true, gateJoins: [], expectedMoves: ['tests/FixtureLeaves.fss (one): the fixture says so'],
    title: 'A rung whose test is the count', blurb: 'its test is a stage of the gate.', section: '**Wrong today.** FB has no program that shows it.',
    pointsToReport: ['A row of the count that rose.'], briefing: ['ledger:3'], reasons: ['Why the third.'], checks: ['ledger:3'] }
const FC_ENTRY = { id: 'FC', slug: 'rung-fixture-state', path: '/home/user/fortress-fixture-state', branch: 'wip/rung-fixture-state', expectedMinutes: 60, phase: '1',
    writesState: true, testIsStage: false, gateJoins: ["testSpecData"], expectedMoves: [],
    title: 'A rung that writes shared state', blurb: 'it brings the examples of the specification into the gate.', section: '**Wrong today.** FC writes a field.',
    pointsToReport: ['A race that is gone.'], briefing: ['ledger:4'], reasons: ['Why the fourth.'], checks: ['ledger:4'] }
const FD_ENTRY = { id: 'FD', slug: 'rung-fixture-tied', path: '/home/user/fortress-fixture-tied', branch: 'wip/rung-fixture-tied', expectedMinutes: 30, phase: '1',
    writesState: false, testIsStage: false, gateJoins: [], expectedMoves: [], landsOnlyWith: ["FA"], finishedPatch: true,
    title: 'A rung that lands only with the first', blurb: 'tied to FA.', section: '**Wrong today.** FD needs FA. Its patches: explorations/fixture/1-tests.patch, explorations/fixture/2-code.patch, out of the probe explorations/fixture/REPORT.md.\n\n**Checks left.** The count.',
    pointsToReport: ['A sentence of the specification.'], briefing: ['ledger:5'], reasons: ['Why the fifth.'], checks: ['ledger:5'] }

const RUNGS = [FA_ENTRY, FB_ENTRY, FC_ENTRY, FD_ENTRY]
const BATCH_INTRO = 'This run is the fixture of the scenario checker: four rungs that no batch has.'
