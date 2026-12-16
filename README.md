<img src="assets/projectharness.svg" width="44" height="44" alt="">

# ProjectHarness

Hand this library to an agent that has never seen your project. It teaches the agent how to recover existing obligations, explain engineering choices to you, and put checks and working instructions into your project. It works from Markdown alone. It has no required runtime, project template or hosted service.

**You choose the technology and design.** When a choice is open, the agent researches it, shows options with tradeoffs, makes a provisional recommendation and asks you to select one. A recommendation cannot authorize implementation. Decisions stay in your existing system. You may explicitly delegate a single choice or a bounded category and withdraw it later.

## Where to work

Point the agent to this library and the target separately. Give it read access to the method and specify what it may do in the target. For an audit, name the snapshot and the evidence it can inspect. If either is inaccessible, ask for the missing material and report the resulting limits. No installation or copying is necessary.

## Start with a request

> Read ProjectHarness/AGENTS.md. We are starting a project to achieve ____. Identify the smallest useful journey. Bring me the open technology and design choices before implementing them. Stop after local verification.

> Use ProjectHarness to audit this existing project. Trace one real change and one historical failure, reconcile all supported units, and show what current enforcement misses. Read only. Give me the decisions and migration order.

> Apply our confirmed decisions in the target. Preserve effective controls. Demonstrate a failure and recovery, then have a fresh maintainer work from the target alone. Prepare for review before committing.

For routine work, give the agent the entry and access to the target. Let it follow relevant links instead of pasting the entire library. For recurring decisions, specify who can choose what, where, under which limits and until when. Without a clear grant the agent asks first.

## Reading paths

- [Agent entry](AGENTS.md) and [how to ask for a decision](method/decisions.md).
- [Engineering judgment](method/judgment.md) shows how to test whether a once-useful rule still earns its cost.
- [Discovery](method/discovery.md), [fieldwork](method/fieldwork.md) and [domain map](method/map.md) guide initial adoption.
- [Transfer](method/transfer.md) and [proof](method/proof.md) cover implementation, separate release units and independent acceptance.
- [Worked decisions](examples/decisions.md) and [reproducible counterexamples](examples/counterexamples.md) distinguish a plausible plan from effective control.
- [Optional record checks](review/README.md), [blind trials](review/trials.md) and [pilot results](review/evidence.md) cover evaluation and its limits.

Success means a new agent can work from the target alone, find its obligations, consult the user on open choices, detect a bad change and stop at the authorized point. Passing this library's checks cannot establish that outcome for a target.

## License

ProjectHarness is licensed under the [MIT License](LICENSE).
