# Review and resume

## Route the change

Identify what changed before picking a skill or sending work back:

- **The user changes the intended behavior.** Restate the previous decision, the new decision, and what must stay the same. Confirm only ambiguous consequences. Use `egm-brainstorm` if the replacement direction is still exploratory, not if the user has already decided. Record the confirmed change at its authoritative source. The planner uses `architect` when interfaces, ownership, or design need revision. If downstream impact is uncertain, use `blast-radius` to trace consumers and affected cases and check the consequential assumption through real code when authorized.
- **The intent did not change, but the handoff was misread.** Compare the interpretation with the original decision and agreed terminology. If the document supports more than one consequential reading, use `egm-comprehension` to cold-read the version the next actor would receive. Do not supply the intended answer. Have the document owner clarify that source. Keep the existing requirements and expected results.
- **Execution disproves a technical assumption.** Use `how` to trace the actual entry, caller, and state owner when the path is unclear. Find an observation that distinguishes the assumed behavior from the actual one. If two fixes based on the same premise fail the same gate, apply `principle-attack-the-premise` before trying another. Return a disproven design assumption to the planner, with the counterexample and the dependent work it affects.
- **The implementation is wrong, but the plan still holds.** Use `principle-fix-root-causes` to find the first wrong behavior. Return it to the implementer with the accepted expectation and the smallest reproduction. Recheck the failed case and the behavior the correction could affect. Do not reopen product or architecture decisions just to repair a bug.

Record the delta in the current handoff or review record: changed decision or evidence, what stays valid, affected slices and checks, and the next action and owner. Link a superseded artifact to its replacement when authorized. Keep historical artifacts as evidence, not current instructions. Do not make a parallel spec, repeat the whole review, or ask the user to relay findings an assigned actor can resolve.

When evidence disproves a design assumption, the planner records which operations must pause and the specific observation or decision that lets them resume. Use the existing handoff or review record. The receiver checks that condition before restarting dependent work. A revised draft alone does not unblock it. Obtain the project's required same-version agreement and authorization for the revised work. The originating reviewer still closes any blocking finding.

## Review exact artifacts

Review specification compliance and project standards against original requirements, the accepted design, complete candidate, and raw observations.

Each blocking finding identifies its reviewer, phase, originating review, local ID, artifact version, source or counterexample, impact, and observable closure condition.

- Code that contradicts clear requirements returns to the implementer.
- Missing responsibility, contradictory contracts, public interface changes, or repeated failures of one premise return to the planner.
- Preferences, new features, and unrelated hardening remain advisory unless they break accepted delivery.

Obtain each required actor's actual verdict on the same sources, design, candidate, cases, and observations. Preserve reasoning and provenance. A new applicable REVISE withdraws the old agreement even while its provenance is pending. Pending evidence grants neither a positive vote nor finding closure.

Record execution evidence, review verdicts, and authorization separately. Bind a verdict to its version and the scope it actually covers. Carry forward an explicitly scoped slice verdict only if the sources, assumptions, interfaces, candidate, and required observations it depended on remain valid. Do not split an earlier whole-candidate verdict into slice approvals after the fact.

If the project requires a verdict on the revised whole candidate, obtain it against that version. Review the change and affected dependencies, and cite still-valid evidence for unaffected work. Do not rerun unaffected checks merely to obtain a new verdict. Verify separately that the next operation is authorized.

The actual reviewer closes a finding against current artifacts by naming its original reference, prescribed recheck, and closure evidence. Expected answers change only from authoritative requirements.

Treat a missing link as unverified. Record a violation only when original evidence establishes it. Mechanical eligibility permits original-source assessment; it is not semantic approval.

## Bound corrections

When asked to advance the work, continue after a blocking `REVISE` if the finding can be resolved within the agreed scope and existing authorization. Send it to the responsible owner for correction, then return the revised artifact to the originating reviewer for recheck. Repeat within the same task until the required actors agree on the same version or a stop condition applies. For a review-only request, report the verdict without starting a correction.

Pause only dependent work if a product decision or new authorization is needed. State what would let that work resume.

Use a review or retry budget only where the project defines one. When tracking rounds, count multiple reviewers on one submission as one round. Do not reset the count after splitting the work, returning it to the planner, or changing sessions.

Stop resubmitting if the revision repeats a disproven premise or adds no material change or evidence. Diagnose the premise and record what would let work resume. Try again only with a different remedy or new evidence that can change the verdict, a concrete recheck, and a stop condition within applicable authority and budget. Otherwise preserve the blocked claims and recovery conditions.

Use the project's failure classification where defined. Treat incomplete calls, permission denials, ambiguous role responses, and integrity failures as separate reasons to pause the actions that depend on them. Preserve the planner's resume condition alongside those reasons. An unresolved design dispute involving a required actor blocks dependent checks.

## Resume and deliver

Rebuild evidence and operation admission from original captures and current files. Read coordinator notes as explanations, not authority to advance.

Keep source, design, candidate, case, observation and runtime versions; owner; findings; consumed attempts; and next observation. Preserve historical results with their original bindings.

Changes invalidate affected reviews. Reuse execution only when the exact executed bytes, environment, invocation meaning, input and expected observations remain valid. A prose-only design change reopens review but does not justify repeating an unchanged failed execution.

Recognize timely completed work from recorded completion evidence. Later read time does not invalidate that work. Expired budgets still stop new operations. Creation time alone proves no completion.

Deliver through the normal entry with actual results and limitations. Distinguish completed, failed, blocked, and unverified work. Installation, commit, publication, and deployment each follow project authorization.
