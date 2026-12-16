# 03 Ownership, technology and simplification

**Investigate.** Trace each fact to its writer, readers, rule owner and failure owner. Search beyond direct calls through configuration, discovery, registries, plugins, saved inputs, scheduled jobs, examples, external integrations and maintenance tools. A text search alone cannot establish dead code.

**Decide.** Ask the user about open design choices, including private designs. Distinguish routine use of a settled pattern from choosing a new pattern. In particular, a request to refactor does not decide composition versus public inheritance, a new state model, language, database, service, background queue or a combined product entry. Compare with keeping the simplest working design. Show maintenance, compatibility, deployment and reversal costs.

Product owners retain policies, thresholds, wording, result schemas, workflow order and failure meaning. Shared code owns stable mechanics. Consider local logic, a focused extension, private reuse and then public exposure. Require actual independent consumers or a platform consistency need, a stable contract and independent proof for a new public surface. Allow similar code when changes should remain independent. Share safe commit mechanics when repeated failures prove the need, while leaving business validity with each producer.

**Implement.** Use visible fixed dependencies. Restrict dynamic dispatch to owned boundaries with closed inputs. Use native visibility, manifests, build graphs and isolation to enforce directions and private access. Reconcile actual calls and packages with declarations. Keep narrow static guards for explicit prohibitions. A reviewer still owns semantic judgments.

Separate product consumers from tests and examples that sustain each other. Migrate actual users and remove obsolete relays, duplicate state, fixtures and instructions together. Keep compatibility only for a named consumer or saved-data promise with an owner and exit. Avoid relocating complexity.

**Verify.** In an authorized disposable synthetic copy try an illegal dependency, private call or undiscovered unit. Require a specific failure and verify surviving consumers through public entries. A line budget, file count or naming match cannot establish design quality.

## Challenge the proposed layer

Sketch the smallest working alternative without the proposed manager, registry, adapter or base class. Walk one ordinary edit, one divergent product request and one failure through both designs. Count places that must change together, facts a new maintainer or agent must load, new runtime and deployment requirements, compatibility combinations and who must coordinate rollback. Include implementation time, recurring support, operating budget and the cost of leaving the current design alone. Label estimates and uncertainties.

If removing a layer leaves the same checks, the same safe outcome and fewer decisions, recommend removal. If it restores several unsafe implementations of the same operation, recommend keeping the narrow protection. Show the tradeoffs to the user. Names, duplication percentages and anticipated future clients cannot decide either case.
