# Three reproducible counterexamples

Only run these in a new, authorized, disposable directory with synthetic data. Never run them in a real checkout, index or data directory. The commands demonstrate observations with Git and Python. Keep the observations when adapting to another tool.

## A correct working file can hide a broken candidate

In an empty scratch directory run the following without a remote or a commit.

```sh
git init -q
printf '2\n' > total
git add total
printf '1\n' > total
python3 -c 'from pathlib import Path; assert Path("total").read_text().strip() == "1"'
git show :total
```

The working assertion succeeds. The staged content remains 2. For this simple example without external dependencies, export filters or submodules, inspect the actual candidate.

```sh
tree=$(git write-tree)
mkdir candidate
git archive "$tree" | tar -x -C candidate
(cd candidate && python3 -c 'from pathlib import Path; assert Path("total").read_text().strip() == "1"')
```

The last assertion should fail. Do not stage unrelated changes to get a pass. In this synthetic exercise only, intentionally stage the corrected total, extract the new tree into a different empty directory and repeat. The candidate identity should change.

## Zero cases can exit successfully

```sh
python3 -c 'import unittest as u; r=u.TextTestRunner().run(u.TestSuite()); print(r.testsRun, r.wasSuccessful())'
```

Observe 0 and True. Compare independently expected identities with actual results. A minimum count cannot reveal a different case replacing an important one.

## A required check can disappear from both plan and execution

```text
Accepted   (import, local) (restore, isolated)
Planned    (import, local)
Passed     (import, local)
```

Candidate-only comparison succeeds. Derive requirements from accepted obligations plus approved changes through a trusted checker or independent review. Reject the missing restore case and a substitute local case. Also reject a duplicate even when it appears in all three lists. Confirm any retirement with evidence of the product decision, user migration and changed support terms.

The library exercises small versions of these failures. Actual discovery, execution and protection remain target-specific.
