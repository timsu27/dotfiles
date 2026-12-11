---
name: planner-led-workflow
description: Choose the next step for an unclear idea, a design or ownership handoff, or a change that makes prior work uncertain. Use when planning a material change, checking a handoff, or resuming after a changed decision, disputed assumption, or session change.
---

# Planner-led workflow

Read the applicable project workflow and current artifacts. Use the project's roles, authoritative sources, permissions, evidence rules, and delivery gates where defined.

The coordinator routes work. The planner owns architecture and design revisions. The implementer writes code within the accepted design. Reviewers judge exact artifacts against original requirements. The execution binding records observations and derives evidence and operation admission separately.

## Use the direct path for clear work

If the outcome, owner, authorization, and next check are known and no handoff or design decision is needed, proceed directly. Fix a local failure without reopening a plan when its cause is known and the accepted design and expected behavior still hold. Skip a new plan, stage recap, and handoff. Honor every applicable project gate.

## Enter at the current stage

Read the authoritative requirements and decisions, the accepted plan, and any current candidate or review evidence that exists. Use original captures, not a previous summary, to decide what is complete. Tell the user where work stands, what is already settled, and the next step. Do not repeat a stage whose inputs and outcome still hold. An exploratory, planning, review, or resume request does not itself authorize implementation.

## When direction changes or evidence is in doubt

If a decision changes or an observation puts the current handoff or design in doubt, read [Route the change](references/review-resume.md#route-the-change) before planning or editing again. Distinguish a changed product decision, a misread handoff, a false technical assumption, and an implementation defect. Pause only the work that depends on the disputed decision or evidence. State what changed, what still holds, and who owns the next action. Do not reopen unaffected work or request routine approval again.

Changing sessions does not invalidate accepted decisions or evidence. Rebuild the current state using [the resume rules](references/review-resume.md#resume-and-deliver).

## Choose the next step

Choose the method that answers the current unresolved question. State why it fits, what it should return, and when to stop. Use the named skill or agent when available and permitted. For optional work, use the same method with available roles if the named helper is unavailable. Report a missing required review instead of substituting self-review.

| Situation | Skill or agent | Outcome and stopping point |
| --- | --- | --- |
| The user, problem, or success condition is unclear | Restate the working intent and ask the consequential product question. Offer the `egm-brainstorm` skill if the user wants a full exploration. | A confirmed concept brief or an explicit open decision. Do not produce a coding plan. |
| The concept is agreed and the user wants a formal design document | Offer the `egm-draft` skill. Pass the confirmed brief explicitly to the responsible author. | A design draft grounded in those decisions. Use an existing adequate spec instead of drafting a second one. |
| The handoff admits readings that change behavior, scope, or acceptance | Use the `egm-comprehension` subagent for a cold read. | An independent restatement based only on the handed-off material. Compare it with confirmed intent and return any substantive mismatch to the document owner. |
| The feature split or scope might miss the overall outcome or add unnecessary work | Use the `egm-zoom-out` subagent. | A concrete counterexample, scope concern, or reuse opportunity for the planning owner, not a second roadmap. |
| A material design decision, handoff, or project gate requires an implementation plan, and no valid plan exists | Use `architect` or the project's chosen planning method. | A versioned design grounded in actual entry points, owners, data flow, and tests. Keep the overall ownership map but detail only the next verifiable slice. |
| A plan is ready for review and its interface or ownership is materially uncertain | Use the `egm-design` subagent. | Findings on the disputed boundary against that exact plan. Include them in the existing review. |
| A plan is ready for review and sequencing, rollout, or acceptance has a concrete risk | Use the `egm-implementation-readiness` subagent. | A missing prerequisite or a counterexample to the acceptance check, or confirmation that the check covers the risk. Include the result in the existing review. |

At a stage or owner transition, [prepare and receive the handoff](references/handoff.md#prepare-and-receive-a-handoff). Start with the existing artifact and settle material differences before expanding it. Separate confirmed requirements from proposals; record newly confirmed domain meaning in the canonical glossary when authorized. A new term does not authorize new behavior. Full EGM skills are opt-in; named EGM agents above are targeted inputs to the current step.

**When plan review is required.** Review an existing plan rather than replanning by default. Check the exact version against the original sources, a normal path, and a counterexample. Follow the [coding handoff](references/handoff.md#coding-handoff) and the [correction rules](references/review-resume.md#bound-corrections). Obtain required same-version agreement and authorization before implementation dispatch or the first code or test edit. Do not add a second approval round for an optional specialist review.

**Implement, verify, or deliver.** Resume at the first incomplete authorized step of an accepted handoff. Follow the [implementation guidance](references/handoff.md#implement-and-verify-the-slice) to choose a checkable slice and the skills it needs. For review and delivery, follow [review and resume rules](references/review-resume.md); bind verdicts to the current design, candidate, cases, and observations. Deliver only claims supported by evidence.

## Failures and progress

Use the project's evidence and authorization rules if defined. Without a project workflow or execution binding, continue authorized source inspection and diagnosis. The absence of those rules does not block implementation, verification, or any other next action if it is authorized and all applicable prerequisites are met. Name the missing permission, evidence, or required verdict and pause only the action that depends on it. Do not invent an approver, assume permission, or waive an applicable gate. Coordinator notes explain progress but cannot create evidence or close another actor's finding.

On failure, preserve concurrent reasons and the next required observation. Apply the project's failure classification and remaining budget where defined. Stop denied actions. An authorized equivalent must perform the same operation within its grant.

Use optional helpers only when exposed and permitted. Otherwise perform the required behavior with available tools and assigned roles, and state the actual method.

Resolve engineering choices from sources and evidence. Ask the user only for unresolved product intent or new authority. Existing authorization requires no routine phase approval.
