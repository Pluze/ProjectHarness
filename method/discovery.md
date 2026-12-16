# Recover requirements nobody mentioned

Use for initial adoption, a large audit or unexplained drift. Start with one complete journey to learn the vocabulary. Then account for the entire population before claiming coverage. Keep the inventory in the target's existing system or the audit response. Do not create a parallel registry.

## Read gates backwards

For each supported delivery channel, start at the action that accepts, rejects or distributes a result. Trace each required status, exit condition, build dependency, script and configuration back to the files or records it inspects. Include failure branches, warning thresholds, suppression rules, allowed skips, exception lists and excluded paths. Inspect the latest actual results and who can change the policy. Search for checks defined but never called. Record unavailable evidence as unknown.

| Source | What to recover |
| --- | --- |
| Root through leaf instructions, documentation and templates | Scope, precedence, durable policy, accepted terminology and completion criteria |
| Static checkers, linters, tests and their negative cases | Real prohibited inputs, severity, waivers, exact boundaries, failure behavior |
| Build graph, manifests, locks, generators and installers | Actual entry points, implicit dependencies, version identity and files entering delivery |
| Hosted configuration, job conditions and receipts | Required checks, identities, overrides, administrative enforcement, skipped targets, evidence actually consumed |
| Released outputs, archives, downstream readers and support records | Public promises absent from current source, old formats, recovery and unavailable consumers |
| Historical reversals, incident fixes and removed checks | Why controls were introduced or retired, what superseded them and which risk remains |

For each control distinguish written intent, implemented mechanism, scheduled invocation, effective enforcement and observed outcome. Record the owning location and a smallest violation. For example, an English-only checker excluding generated output will miss a separate repository placed inside an excluded directory. Inspect the child repository's own gate. A green parent run says nothing about that child.

## Reconcile inventories

Determine an independent source for each population. Compare stable identities and version combinations, not totals. For software, list actual entry points, supported products, discovered units, owners, scheduled verification, executed evidence and shipped artifacts. For offline organizations use participating sites, approved forms, submitted batches, signed receipts and distributed editions.

- Compute missing, unexpected and duplicate members in both directions for every transition. Distinguish intentionally internal units, explicitly withheld targets, orphaned files and inaccessible projects. Resolve aliases and renames by consumer identity. Never silently remove an unknown member from the denominator.
- Inspect both accepted and proposed graphs. Include string dispatch, generated registrations, optional packages, build targets, private extensions, scheduled jobs and old readers. Keep confidential identities in the authorized environment. Request only the minimum compatible evidence from an inaccessible owner.
- Enumerate every supported unit, applicable gate, exception, authority, release combination and independent owner. Sample expensive investigations only within a demonstrated equivalence class. Include a typical path, an outlier and the riskiest failure. Expand on any discrepancy. Each distinct promised outcome still needs evidence.
- Report the denominator and its source, confirmed matches, discrepancies, approved exclusions, unknowns, owner and next verification. If any denominator is unknown, limit the claim. A sample proves only its scope.

## Find the policy behind the policy

Look for a failure followed by a guard, a later workaround, then a simplification or retirement. Compare the old and new observable obligations. A removed size limit may have served a temporary migration. A removed test may instead reveal an unowned promise. Trace the current evidence before deciding. Treat a surviving historical mechanism as a question until its present consumer and cost are clear.

Ask the user about genuine conflicts and open [design choices](decisions.md). Do not ask users to rediscover facts available in their project. Apply the strongest applicable accepted control until a different policy is authorized.

## Work across short sessions

When the inventory exceeds the context budget, partition by real ownership and shared contracts. Keep a compact cursor in the authorized task record or handoff. Include baseline, reviewed identities, unresolved differences, source locations and the next unchecked unit. Reconcile the union against the independent inventory and revisit cross-unit edges. On restart re-read governing scopes and changed sources. A summary can route work but cannot substitute for the original decision or execution evidence.

## Sibling search after a finding

1. Describe the causal condition without the affected unit's name. For example, a progress summary counts attempts as completions. Search for other summaries, selectors, retries and approval paths that trust the same assumption, including independently written versions.
2. Derive the population from actual entries and consumers. Compare with the checking population. For change selection try an earlier change followed by a trivial one, deletion alone, both ends of a move, a shared dependency and a newly unclassified input. Verify which old and new owners would run. Inspect the mechanism that chooses the baseline.
3. For each group give a concrete affected path, a similar but safe path and the distinguishing fact. Identify unknowns separately. Follow the defect into instructions, examples and incentives. A rule that requires the faulty behavior needs user reconsideration.
4. Fix the common cause where it is truly shared. Keep independent policies local. Preserve the safe case, prove the original failure and one independent sibling and account for every remaining exposed owner. Report findings beyond authorized scope without changing them. Stop expanding when the shared condition ends.
