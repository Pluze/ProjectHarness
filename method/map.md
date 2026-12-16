# Domain map

On first adoption and full audits, account for every domain and every distinct unit. Mark keep, establish, change, inapplicable or pending with evidence and rationale. Missing information is unknown. A user decision in one unit does not settle another. Read applicable details only. For a bounded review, give the inspected population, sample and omissions. Do not imply full adoption from a single deep investigation. For ordinary tasks use the routes below and report relevant findings without a twelve-row checklist.

| Domain | Investigate when | Acceptance question |
| --- | --- | --- |
| [01 Authority](../domains/01-authority.md) | Always | Who can change what and where does this task stop? |
| [02 Product](../domains/02-product.md) | Always | What useful outcome is promised and what was omitted? |
| [03 Ownership](../domains/03-ownership.md) | Always | Who writes the fact, consumes it and pays for complexity? |
| [04 Meaning](../domains/04-meaning.md) | Rules, data or displays | Would the same input still lead to the intended decision? |
| [05 Lifecycle](../domains/05-lifecycle.md) | State, UI, jobs or performance | Can stale work overwrite a fresh result or damage a source? |
| [06 Boundaries](../domains/06-boundaries.md) | Always | What environments, content and data flows are allowed? |
| [07 Tests](../domains/07-tests.md) | Always | What real user loss would make this proof fail? |
| [08 Gates](../domains/08-gates.md) | Always | Which candidate ran every required check? |
| [09 Records](../domains/09-records.md) | Readers, versions or migrations | Where do current promises, history and temporary work belong? |
| [10 Delivery](../domains/10-delivery.md) | Shared work or version control | Was the reviewed result accepted and unrelated work preserved? |
| [11 Release](../domains/11-release.md) | Distribution, operation or retirement | What did recipients get and how can they recover? |
| [12 Agents](../domains/12-agents.md) | Always | Can the next agent detect an omission and consult the right person? |

## Routine routes

- Review a change through 01, 02, 07, 08 and its risk domains. Report loss, incorrect meaning and authority first. Give location, trigger, impact, evidence and verification. State unexamined areas even with no findings.
- Build through 02 and 03, adding 04 to 06 as applicable. A narrow correction does not justify replatforming.
- Simplify or migrate through 03 and 09, checking 04, 07 and 08. Diagnose performance from 05 before proposing a change.
- Reproduce failures through 08, then 07 and the owner. In read-only mode inspect existing results. With execution authority run existing checks unless an actual gap justifies authoring.
- Deliver through 01 and 10, using 08, 09 and 11 for evidence and recovery. Governance changes also use 12 and independent review.

For multiple units use [transfer](transfer.md). Record the producer artifact, each consumer's actual version, evidence and fallback combination. Reopen only affected decisions. At every route follow [user selection](decisions.md) for open choices.

For a shared abstraction, new channel, waiver or repeated workaround use [engineering judgment](judgment.md) even on a narrow route. For repeated failures use [discovery](discovery.md) and the recovery sequence in [proof](proof.md). Keep the investigation proportional to the affected promise.
