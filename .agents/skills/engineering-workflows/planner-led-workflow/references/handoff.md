# Workflow handoffs

## Prepare and receive a handoff

Use the current issue, brief, spec, plan, or work record. Do not require a new file or copy the discussion. Pass the smallest set of sources the next actor needs:

- **Current source and version.** Link the authoritative decision, artifact, or evidence. Mark draft or superseded sources as such.
- **What carries forward.** State the observable outcome, what must stay unchanged, and only the rejected options or reasons that would change the next actor's choices. Separate confirmed decisions from open questions.
- **Next action.** Name the responsible role, the expected output, and the condition that makes it ready. Identify any remaining authority or prerequisites.

Before elaborating a design or starting the next slice, the receiving actor restates the expected outcome, a consequential constraint, and a behavior or example that would distinguish a correct result from a wrong one. If these match the source, proceed within existing authorization without asking for routine confirmation.

If a mismatch survives a source check, pause only the dependent work. For an ambiguous handoff, give `egm-comprehension` the same material the receiver would get, without the originating conversation or intended answer. Compare its restatement independently with the authoritative decision. Have the owner repair the source. Ask the user only if the remaining disagreement requires a product choice or new authority. For a real decision change, [route the change](review-resume.md#route-the-change) and pass the delta and affected checks instead of the whole history.

## Coding handoff

Read before implementation dispatch or the first code or test edit.

The planner supplies a versioned design. Review original requirements as well as the draft. Each required actor records an independently authored decision on the same design.

Include:

- **Outcome and sources.** User entry, operation, observable result, preserved behavior, authoritative source versions, and confirmed glossary changes.
- **Architecture and interfaces.** Actual paths, modules, dependencies, state owners, class and function signatures, callers, inputs, outputs, errors, and completion semantics.
- **Models and examples.** Complete inputs and outputs, domain correspondence, invariants, ordering, units, missing values, and failure state.
- **Ownership and sequence.** Assign the source boundary, transformation, final output, consumers, integration, and independent verification. Shared definitions have one editor. Naming an entry function does not assign every responsibility.
- **Fixed cases and execution.** The planner derives expected answers from requirements. Identify cases, normal and failure inputs, expected exit and output observations, prerequisites, supported normal entry, and authorized evidence capture.
- **Allowed choices and returns.** Identify equivalent private implementation choices. Product behavior, public interfaces, models, responsibilities, and expected-result changes return to the planner.

Use ordinary project constructs. Combine tightly coupled work when that reduces handoffs without hiding ownership or acceptance. Tests need not precede code.

Preserve drafts and repairs. A repair identifies the source promise, missing responsibility, owner, observable behavior, and closure condition. Bind the repair into the accepted handoff before coding.

Verify runtime prerequisites before dependent work claims execution. Distinguish the selected session route from catalog fallback, and configured request settings from observed behavior. Keep runtime-specific fields in the adaptation.

## Implement and verify the slice

Start from the accepted outcome, allowed choices, and expected observations. For dependent slices, use `principle-sequence-verifiable-units` to finish a checkable unit before starting the next. Each unit covers the path needed to prove its behavior, not just a layer or list of files. If the code or runtime contradicts the handoff, stop dependent work and [route the change](review-resume.md#route-the-change).

Select skills for the work in front of you, not as a checklist:

- **Unclear entry point or ownership.** Use `how` to trace the current path and find an existing pattern in working code. Follow the accepted design rather than rearchitecting during implementation.
- **A specific bug with a cheap reproduction, or test-first work explicitly requested.** Use `tdd` within its scope. When using it for a bug, check that the failure reproduces for the intended reason before fixing it, then rerun the smallest check that proves the fix.
- **Adding, changing, or retaining tests.** Apply `principle-test-behavior-not-implementation`. Prefer the smallest set that catches meaningful regressions through public behavior. Drop redundant cases or assertions tied only to private wiring when in scope. Do not weaken an accepted expectation to pass a test.
- **Proving the slice works.** Apply `principle-prove-it-works`. Exercise the normal UI, CLI, or service entry required by the handoff. Capture the actual invocation, result, and candidate via the project's evidence rules. Distinguish synthetic fixtures from live inputs and simulation from the real entry. Report missing access or unrun checks.

At the retrospective, if the user asks to prevent a recurring mistake, use `correct` within the authorized scope. Prefer a structural constraint or a check that catches the past failure over another prompt reminder.
