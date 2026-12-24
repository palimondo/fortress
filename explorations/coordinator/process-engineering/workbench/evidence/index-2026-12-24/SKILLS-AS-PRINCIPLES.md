# The skills as principles: goal and workflow (coordinator's draft, 2026-12-24, 19:1x UTC; nothing of it has his yes yet)

**His asks.** Today, 19:07 UTC: "How about we try to design a workflow that would rewrite skills to a principle form and then try testing it? But I need you first to demonstrate you understand the goal. Also load the skill writing skill and design proper workflow around its best practices." Earlier, by ID for workbench.py: 9b6335e5 (12-19 09:56, spaghetti code against "stating the principle that allows you to expand in the context and weigh the situation in the given context"), ac255df2 (12-19 10:34, "a minimal instruction set that nudges the model from the pre-training habits, gives it context that is local for this project, and only gently steers"; his trigger: a model that passes Opus 5.5 as the workhorse, which 5.6 is), 7117da46 (11-24, "no longer a principle but a list of do this, do that"), 9b67a38f (12-24 06:50, the redesign to principles with "a limited comparison study"). Review-queue item 704; `reviews/process-map-2026-12-19.md`, "The intent to shrink the skills to principles".

**The goal, my reading.** The model that reads a skill decides a case that nobody foresaw as he would. So a skill holds what is local to this project and where his judgement differs from the model's habits: each rule as a principle, its purpose and the moment at which it applies. No triggers with exemptions, no rule on which rule wins. Facts of the tree stay facts. And the process that turns principles back into cases (each flag of a cold read becomes a clause) has to change, or the skills grow again: 45 % from 11-02 to 12-19 with the rule against it in the skill.

**The workflow, on skill-creator's practices.**
1. Cases first: real moments from the conversation, as the agent had them before it, with what he said or did afterwards as the key. Good moments too, not only faults. He sees a few before anything runs. A part of them is held back from the writer.
2. Three versions on the same cases at the same time: today's skill (a snapshot), the rewrite, no skill. What the model does well without a skill needs no rule.
3. The writer sorts each sentence (a fact, a principle, a case of a principle, a habit that the model has) and writes the part anew from the purposes.
4. Fresh agents answer; a judge compares two answers without knowing whose they are; somebody reads what the agents did, not only what they answered. Each case more than once.
5. A failure is met by a sharper principle, never by the case. Then the held-back cases, once.
6. He judges the pairs on a page, on the phone: the moment, answer A and B. His comments go back in.
7. The cases stay as the check for every later change of a skill, and the briefs of the skill writer and the cold reader change with it.

**Room, measured 19:17 UTC:** eight agents in each workflow, 24 in three side by side, no visible memory.

**Pilot:** `coordinator`, `references/delegating.md` (19K characters): the most trigger-and-exemption text, many faults on record, and what comes out can be seen: whom the agent sends, and the brief that it writes. Reckoned, not measured: 20 cases, three versions, twice each, about 7M tokens with writer and judges, 2 % of the week. A rewrite of a whole part lands only at his yes. The run over whole skills goes to Fable first (standing order).

**Ground from the three studies on the annotations, 24 December, 21:20 UTC** (`studies-trial/{mistakes,agreements,way-of-working}/answer.md`, judged in run wf_bc3eeff0-c53):
- For 10 of 12 kinds of mistakes a rule or his word stood already from the first or second day: another rule doesn't help. That speaks for principles and against more clauses.
- 400 judged cases with IDs, times and what went before: the test cases of step 1 can be taken from them, the good moments still have to be found (the study had none).
- Agreements are lost where the coordinator writes a second text from the chat (brief, plan, position, skill line): the reason drops out, the instance stays, a remark becomes a rule. A writer of principles must start from his messages, not from the coordinator's text.
- The table of which sentence of the coordinator's sets off which move of his: a candidate for the part on talking with him, as principles.
