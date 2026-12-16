# Optional review and maintenance

Use the target's own records. A short task can be reviewed in the response. This library never requires installing a tool, adding a decision file or changing a target's workflow. The optional checker runs locally with Python 3.10+ standard library. It reads a supplied record without calling the target, Git or a network.

## Reviewing a long handoff

Run `python3 -B review/check.py` from the library root to print the blank record. Only retain a copy when authorized, in a private workspace. Use one per independent unit. Obtain the project, unit and candidate identities independently from the target and its delivery snapshot. Never copy expected identities out of the record being checked. A single snapshot can contain several units. Do not place secrets or raw sensitive inputs in a record.

- Fill project, unit, limit and candidate. Reconcile original requests, corrections, approved exclusions and current authority before entering results.
- For each domain give decision and basis. Use keep, establish, change, inapplicable or pending. Cite facts or the decision source. Add owner and location for applicable domains, question for pending ones. Use the highest unresolved risk for mixed outcomes or split the unit.
- Use choices for open, chosen or revoked alternatives encountered during the work. Enter the actual user selection, applicable scope and source only after checking the answer. If the user supplies another solution, include its tradeoffs as another option. Deferral counts as an option when it is the only feasible alternative. A recommendation, unverified quote or prior answer to another project is insufficient.
- Link requirements to applicable domains and choices. Each verified claim needs an environment and proof for each referenced domain. Unverified, failed and awaiting-signoff claims need a next action. All rows must describe the current candidate. Split unrelated results. For a verified claim without choices, cite the already settled rule or routine instruction in settled_by. Never invent a choice to fill the record.

Example choice object before the user answers

```json
{
  "id":"D1", "question":"Which recovery store should we use?", "status":"open",
  "options":[
    {"name":"file","benefit":"No new dependency","drawback":"Rewrite the snapshot"},
    {"name":"database","benefit":"Selective updates","drawback":"Migration overhead"}
  ],
  "recommendation":"file", "reason":"One writer and small snapshots"
}
```

While D1 is open the dependent requirement can use this form.

```json
{"id":"R1","candidate":"batch-7","outcome":"Recover a draft","domains":["05"],"choices":["D1"],"status":"unverified","next":"Wait for the editor to select a store"}
```

After checking the answer, set status to chosen and add selection, source, authority and scope to D1. For example, use `"selection":"database", "source":"Editor decision D1", "authority":"user", "scope":{"project":"Pilot","unit":"Editor","bounds":"one writer"}`. Authority is user, binding for a controlling rule, or delegated for a specifically delegated selection. For a delegated selection, cite its original grant and describe the applicable category, actor, limits and duration in scope.bounds. Recheck later amendments independently. A row is evidence of one use and cannot grant authority to future agents.

A choice can name prerequisites with `"depends_on":["D1"]`. Link the final choice to its requirement. A loop or a chosen descendant of an unresolved decision is invalid. On revocation remove the active selection, reopen affected descendants and mark their claims unverified. Keep the original decision history in its existing location. Reconcile external dependencies at the source before claiming local authority. The tool only compares declared relationships within one record.

A verified requirement might then read as follows.

```json
{"id":"R1","candidate":"batch-7","outcome":"Recover a draft","domains":["05"],"choices":["D1"],"status":"verified","environment":"offline reader","proof":{"05":{"evidence":"R1 readback of previous draft","counterexample":"Interrupted replacement left the previous draft readable"}}}
```

Run `python3 -B review/check.py RECORD.json --project PROJECT --unit UNIT --candidate ACTUAL_ID`. Exit 2 means invalid, 1 means open items, 0 means structural consistency only. The tool cannot discover omitted original requirements, authenticate an answer, verify a proof or authorize a release. Go back to actual sources per [acceptance](../method/proof.md).

## Maintain the library

Run `python3 -B review/test_method.py` in the root of a Git checkout or clean export. The suite requires Git for disposable fixtures. It checks text hygiene, references, method structure, record rejection and counterexamples. It rejects empty or skipped suites. Run [independent trials](trials.md) separately. Local structure cannot prove semantic completeness.

In a review, evaluate the candidate using the accepted version of the hygiene and method checks as well as its own tests. The pull request workflow runs the base revision of review/guard.py against the proposed files, then replays accepted cases against the proposed implementation before running the proposed suite. Reproduce the replay with `python3 -I -B accepted/review/test_method.py --candidate candidate` from the parent of two clean checkouts. Unlike the data-only guard, this executes candidate code. Use disposable unprivileged jobs with no secrets. It protects against accidental test deletion and cannot defend against an implementation intentionally deceiving the test process.

The base guard flags missing accepted files except unchanged moves. It also compares the accepted suite's class and test method names to detect disappearing cases. For intentional retirement first land an independently reviewed change to the accepted policy identifying the obsolete control and its replacement. In that earlier change add the exact obsolete path or Class.test_name and approval reference to RETIREMENTS in review/guard.py and transfer affected accepted cases to the successor. Remove the entry in the deletion change. The base guards that change, so a candidate cannot grant itself an exception. Review compatibility changes to the optional record and accepted fixtures in the same order. Do not create dummy files to satisfy a check. Protect the workflow itself on the host. This comparison does not detect every weakened assertion inside an existing file. Compare all changed authorities and removed behavioral cases against the accepted tree. Reconcile the reason, replacement evidence and owner approval for any reduction. Validate hosted permissions and required statuses independently.

The first publication uses a reviewed initial push. There is no accepted baseline yet. Pull requests depend on an existing base with the accepted guard and suite. A missing base check must stay visible. The library has no live release authority over target projects.

## Text checks

Before running tests in a fresh checkout or export, run `python3 -I -B review/guard.py --clean`. This rejects delivered scratch files even if their paths would normally be ignored. In a working directory the default guard reads UTF-8 files, excluding root Git metadata, ignored root artifacts, Python caches and Finder metadata. It flags local machine paths, timestamp tokens and non-English alphabetic characters with limited exceptions for scientific Greek, angstrom, superscript, subscript and letterlike symbols. Character filtering cannot identify non-English prose written with ASCII or distinguish Greek prose from notation. Review actual language and examples as well. The guard detects headings or common placeholders without content. Domain sections must contain investigation, decision, implementation and verification guidance. A structural pass does not establish the quality of those instructions.

## Anonymous method review

Keep evaluation inputs, source provenance and real decision records outside the library. Use symbolic revisions in examples. The guard flags remote addresses and possible revision identifiers (7 to 64 mixed hexadecimal letters and digits) in paths and text. Review false positives by replacing incidental identifiers with meaningful descriptions. The guard cannot infer which words identify a real organization, product or internal convention. Independently inspect names, examples, diagrams, tool output and combinations of details. Avoid embedding a list of excluded project names in the test itself.

Ask a reviewer to derive the lesson without knowing its origin. Each example should explain the initial benefit, the assumption that stopped holding, the observable loss, an alternative, a case for retaining the existing mechanism and a way to tell the outcomes apart. Keep the actual target's authority separate from the library's own text and maintenance policies.
