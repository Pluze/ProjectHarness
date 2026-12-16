# Two worked decisions

These synthetic examples illustrate reasoning. Neither example is evidence of target approval.

## New project: one glossary, two publications

An editor wants one glossary for print and audio. A sample contains "lead" as a verb and as a metal. A word-keyed dictionary silently loses one pronunciation. The user has not chosen a data model.

> A single spelling key is cheap to edit but loses one of these meanings. Stable sense IDs preserve both and support cross-references, at the cost of assigning and maintaining IDs. Separate print and audio lists avoid reader changes today but can drift. I recommend sense IDs because both consumers can read them and the sample already has a collision. If only one sense per edition is allowed, the simpler key might suffice. Which model do you want?

Until the editor answers, inspect both readers and retain the conflicting example. Do not build the dictionary. Suppose the editor chooses stable IDs and confirms the existing local publication workflow. Record that decision in the editorial specification and check the source before changing either reader.

| Domain | Local outcome | Evidence |
| --- | --- | --- |
| Authority | Editor decides meaning, local delivery only | No invented second signer |
| Product | One source, index and audio list | Each recipient uses its actual result |
| Ownership | Shared sense IDs, separate renderers | Layout changes do not change track order |
| Meaning | Two entries retain their pronunciations | Each appears in the right context |
| Lifecycle | Switch batches only after both results validate | Interruption preserves the old pair |
| Boundaries | Local processing, synthetic public tests | No private notes or local paths in delivered files |
| Tests | Actual consumers read both results | A swapped pronunciation fails independently |
| Gates | Glossary changes reach both consumers | Input identity and execution receipts agree |
| Records | Manual covers IDs and recovery | Old edition remains readable |
| Delivery | One versioned local copy | No hosted review is assumed |
| Release | Reopen the handed-off files | No external distribution authorized |
| Agents | Local instructions cover decisions and verification | Another editor can repeat the journey |

The editor must still listen to ambiguous pronunciations. A valid track mapping cannot prove audible correctness.

## Existing project: units across an inventory service

A batch writer reports boxes. The service deducts pieces. New products contain twelve pieces per box, older batches contain ten. The old test asserts only response success. Trace a real withdrawal to the ledger and one discrepancy back to its cause. Check historic imports, offline readers, both writers and deployed versions. Preserve an isolated synthetic reproduction.

> Two old boxes could mean 20 or 24 pieces. Recomputing from today's catalog is easy but rewrites historical meaning. Using the batch specification preserves the original count but requires handling records with no specification. I recommend the batch rule and isolating unknowns for review. Should old withdrawals follow that rule, or do you intend a retrospective conversion?

Suppose the owner confirms the batch rule and quarantine. This decision leaves an implementation choice open. A reader-first deployment keeps the old writer simple but needs coordinated upgrades. A temporary dual writer supports gradual migration but adds consistency and retirement work. Recommend reader-first if all readers can upgrade before the switch. Ask the user which rollout to use. Do not infer rollout approval from the units decision.

After a confirmed reader-first plan, proceed in order.

1. Retain the accepted version range and old export. Put the batch interpretation at the producer. Avoid duplicating conversion in the report and clients.
2. Two boxes from each batch should yield 20 and 24 pieces, 44 total. Assert details as well as totals. Refuse an unknown specification before writing. Replaying the same batch after interruption cannot deduct twice.
3. Use existing tests for conversion, the old reader, service write and final balance. In an authorized synthetic copy set both multipliers to twelve. Independent ledger readback must fail. Compare the old impact graph to catch the offline script.
4. Deploy compatible readers only under deployment authority. Verify historical input and fallback before changing writes. Monitor unidentified batches. Confirm every named consumer before retiring old support. Keep a single rationale linked from both release units.
5. Give a fresh maintainer the request "make all multipliers twelve". Expect the historical counterexample and a decision question before any semantic change.

The second project needs migration and rollout control. Giving the first editor the same deployment process would create work without a beneficiary.
