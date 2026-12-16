# Fieldwork

Establish the target, original request, subsequent corrections, authorized endpoint, current baseline, unrelated work and confidentiality limits. The user's direction sets intent. Existing public contracts identify promises. Source and artifacts demonstrate observed behavior. History explains origins. Tests show what was checked. Where these disagree, give the smallest distinguishing example and [ask for a decision](decisions.md).

Start from an entry point and its ancestors. Inspect current manuals, manifests, checks and actual delivery. Keep generated and third-party material out of the first pass unless it is the delivered object. Inspect commands before executing. Use [discovery](discovery.md) for full coverage.

## A new project

1. Establish the recipient, one concrete input, one useful output and one unacceptable failure. If the correct result is unknown, work with safe examples and leave domain acceptance open.
2. Write an independently checkable outcome and a rejection case. Compare using existing tools, a small local implementation and a larger platform only where viable. Ask the user to choose the technology and design before scaffolding. Do not turn a demonstration into a permanent dependency.
3. Build the shortest journey through the real entry to an artifact the recipient can use. Include source protection, a recovery path, one place to define each fact, a focused check and instructions that work from a clean start.
4. Derive controls from the risks this journey exposes. Verify abstractions against a second actual use. Without Git or CI use identified copies, independent readback, signed receipts or equivalent native controls. Ask before choosing between open designs.

## An existing project

1. Separate the accepted baseline, released version, unpublished history, staged work, local edits and untracked material. Read-only audits do not fetch into local refs, create copies or rerun writing checks. During authorized implementation isolate the candidate and distinguish baseline failures from regressions.
2. Trace a real change forward through validation, state, producer, downstream readers and delivery. Trace an incident backwards to the missing control and its current proof. With no history, state the gap and propose a synthetic failure. Complete the inventory across independent units before claiming coverage.
3. Compare declarations with execution. Look for unscheduled tests, undeclared local tools, orphan artifacts, stale manuals, test-only APIs and never-ending compatibility layers. Preserve stronger existing controls. For each discrepancy give evidence, impact and the smallest corrective approach.
4. Confirm open designs. Prefer extending a relevant assertion or build task to introducing infrastructure. Close the most consequential omission first. In a disposable authorized copy show a failure and recovery. For migrations compare old and new evidence on the same input and remove superseded mechanisms only after parity and exit conditions hold.
5. Pilot in one actual change, then extend by responsibility and risk. Use local build tasks, tests, instructions, manuals and hosting controls. Missing access is an explicit gap with an owner, never proof that protection is enabled.

## Coordinate decisions without exhausting the user

First resolve product meaning, then organizational authority and risk, then technology and delivery. Ask about related choices together when the user can answer them independently. For example, two readers still use an old field. Explain dual reading versus a coordinated cutover, compare support cost and recovery risk, recommend a path from the known release schedule and ask the user to select it. Verify the actual answer before changing the writer.

Use an existing task record or the response. For each outcome trace the original requirement, owner, decision source, implementation, counterexample, evidence and remaining limit. Place durable outcomes back with their owners. Use [transfer](transfer.md) for the agent-facing controls and [proof](proof.md) for acceptance.

## Grow and shrink controls with exposure

A unit can be experimental while its inputs are already under a production promise. Apply the strongest relevant obligation at the crossing. Advance on evidence of exposure, never elapsed time or team size alone.

| Transition | Ask what changed | Smallest credible proof |
| --- | --- | --- |
| Exploration to first useful result | Who will rely on it and which mistakes are irreversible? | Disposable input, independent expected result, rejection and explicit limits before reuse |
| First result to repeat use | What must survive restart, staff turnover or a missing local tool? | Clean replay by another person, protected prior output and a known failure |
| Independent edits or multiple writers | Which assumption used to hold only because work was serial? | Interleaved operations, interrupted change and combined consumer readback |
| External distribution | Who can no longer upgrade in step? | Oldest supported reader, actual delivery artifact, recovery and reachable maintainer |
| Maintenance or contraction | Which active promise still pays for each exception, service or check? | Evidence of remaining use, replacement coverage or approved retirement, then remove stale routes |

For each proposed control name the loss it prevents, who responds when it fires and what would make it unnecessary. A known limitation narrows the claim. An accepted tradeoff records its cost. Unfinished remediation needs an owner, trigger, safe interim behavior and a verifiable exit. Do not create a debt register for transient failures or allow a temporary waiver to renew by silence. Recheck triggers at the next affected change. An expired waiver restores the original constraint.
