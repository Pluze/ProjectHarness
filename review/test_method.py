"""Method-library checks. Run from a clean candidate with python3 -B review/test_method.py."""
from unittest.mock import patch
from copy import deepcopy
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

# Execute these cases against the selected implementation in a disposable checkout.
# This runs candidate code and must never run with privileged credentials.
if len(sys.argv) == 3 and sys.argv[1] == "--candidate":
    candidate = Path(sys.argv[2]).resolve(strict=True)
    sys.path.insert(0, str(candidate / "review"))
elif len(sys.argv) == 1:
    candidate = Path(__file__).resolve().parents[1]
    sys.path.insert(0, str(candidate / "review"))
else:
    sys.exit("Usage: test_method.py [--candidate DIRECTORY]")

import check
import guard

for module in (check, guard):
    if Path(module.__file__).resolve().parent != candidate / "review":
        sys.exit("Wrong implementation under test")


class Library(unittest.TestCase):
    def test_follow_entrypoints(self):
        root = check.ROOT
        pages = {p.resolve() for area in ("method", "domains", "review", "examples")
                 for p in (root / area).rglob("*.md")}
        pending = [root / "README.md", root / "AGENTS.md"]
        seen = set()
        while pending:
            page = pending.pop().resolve()
            if page in seen:
                continue
            seen.add(page)
            body = page.read_text(encoding="utf-8")
            self.assertTrue(body.strip(), page)
            for link in re.findall(r"\]\(([^)]+)\)", body):
                if "://" in link or link.startswith("#"):
                    continue
                target = (page.parent / link.split("#")[0]).resolve()
                self.assertTrue(target.is_relative_to(root) and target.is_file(), target)
                if target.suffix == ".md":
                    pending.append(target)
        self.assertFalse(pages - seen)

    def test_domain_inventory_and_hygiene(self):
        names = check.topics()
        self.assertEqual(len(set(names.values())), len(names))
        self.assertEqual(list(guard.inspect(check.ROOT)), [])

    def test_missing_method_body(self):
        read = Path.read_text

        def altered(path, *args, **kwargs):
            if path.name == "08-gates.md":
                return "**Investigate.** Read.\n**Decide.** Ask.\n**Implement.** Act.\n**Verify.** TBD"
            if path.name == "decisions.md" and path.parent.name == "method":
                return "# User decisions\n\nTODO"
            return read(path, *args, **kwargs)

        with patch.object(Path, "read_text", altered):
            problems = list(guard.inspect(check.ROOT))
        self.assertTrue(any("08-gates.md" in p and "Verify" in p for p in problems))
        self.assertTrue(any("method/decisions.md" in p for p in problems))

    def test_character_policy(self):
        for n in (0x4e00, 0xe9, 0x41f):
            self.assertEqual(list(guard.hygiene(chr(n))), [(1, "non-English letter")])
        for n in (0x3bc, 0xb5, 0xc5, 0x212b, 0x2192):
            self.assertEqual(list(guard.hygiene(chr(n))), [])
        for sample in ("/" + "Users/" + "sample/a", "C" + ":/local",
                       "20000101" + "_123456"):
            self.assertTrue(list(guard.hygiene(sample)))

    def test_anonymous_examples(self):
        for value in ("ab" + "1" * 6, "F" * 39 + "2", "c3" * 32):
            self.assertIn((1, "possible revision identifier"), list(guard.hygiene(value)))
        for value in ("https" + "://example.invalid/unit", "git" + "@example.invalid:unit"):
            self.assertIn((1, "remote address"), list(guard.hygiene(value)))
        for value in ("tree-A", "12345678", "feedface", "0.125"):
            self.assertFalse(list(guard.hygiene(value)))
        with scratch() as temp:
            root = Path(temp)
            (root / ("a1" * 4 + ".md")).write_text("Example", encoding="utf-8")
            self.assertTrue(any("identifier in path" in p for p in guard.inspect(root)))

    def test_clean_delivery_has_no_scratch_exceptions(self):
        with scratch() as temp:
            root = Path(temp)
            for rel in ("artifacts/notes.md", "review/__pycache__/data", ".DS_Store", "old.pyc"):
                file = root / rel
                file.parent.mkdir(parents=True, exist_ok=True)
                file.write_bytes(b"hidden")
            problems = list(guard.inspect(root, clean=True))
            self.assertEqual(sum("scratch file in clean delivery" in p for p in problems), 4)

    def test_accepted_guard_detects_removal(self):
        with scratch() as temp, patch.dict(guard.RETIREMENTS, {}, clear=True):
            problems = list(guard.inspect(Path(temp)))
            self.assertTrue(any("method/decisions.md" in p for p in problems))
            with patch.dict(guard.RETIREMENTS, {"method/decisions.md": "Reviewed consolidation"}):
                remaining = list(guard.inspect(Path(temp)))
            self.assertFalse(any("method/decisions.md" in p for p in remaining))
            self.assertTrue(any("method/proof.md" in p for p in remaining))

    def test_missing_accepted_case(self):
        with scratch() as temp:
            root = Path(temp)
            (root / "review").mkdir()
            (root / "review/test_method.py").write_text("class Example: pass", encoding="utf-8")
            self.assertTrue(any("accepted case missing" in p for p in guard.inspect(root)))


def fixture():
    record = check.template()
    record.update(project="Pilot", unit="Editor", limit="local", candidate="tree-A")
    for key, row in record["domains"].items():
        row.update(decision="keep", basis="Owner manual", owner="Editor", location="Guide")
        record["requirements"].append(dict(
            id="R" + key, outcome="Read output " + key, status="verified", domains=[key],
            candidate="tree-A", settled_by="Editor manual", environment="local", proof={key: dict(
                evidence="Receipt " + key, counterexample="Duplicate input refused")}))
    return record


def example():
    text = (check.ROOT / "review/README.md").read_text(encoding="utf-8")
    decision, waiting, verified = [json.loads(block) for block in re.findall(
        r"```json\n(.*?)\n```", text, re.S)]
    record = fixture()
    record["choices"] = [decision]
    for row in (waiting, verified):
        row["candidate"] = record["candidate"]
    # Replace the synthetic lifecycle claim with the actual manual example.
    record["requirements"] = [row for row in record["requirements"] if row["domains"] != ["05"]]
    record["requirements"].append(waiting)
    return record, verified


class Handoff(unittest.TestCase):
    def test_user_selection_is_independent_of_recommendation(self):
        record, verified = example()
        choice = record["choices"][0]
        self.assertEqual(check.review(record, "tree-A"), ["D1", "R1"])
        record["requirements"][-1] = verified
        for status in ("open", "revoked"):
            choice["status"] = status
            with self.assertRaises(ValueError):
                check.review(record, "tree-A")
        choice.update(status="chosen", selection="database", authority="user",
                      scope=dict(project="Pilot", unit="Editor", bounds="one writer"))
        with self.assertRaises(ValueError):
            check.review(record, "tree-A")
        choice["source"] = "Editor decision D1"
        self.assertEqual(check.review(record, "tree-A"), [])

    def test_scope_and_authority(self):
        record, verified = example()
        record["requirements"][-1] = verified
        choice = record["choices"][0]
        choice.update(status="chosen", selection="file", source="Answer D1", authority="user",
                      scope=dict(project="Pilot", unit="Editor", bounds="one writer"))
        self.assertEqual(check.review(record, "tree-A"), [])
        for field in ("project", "unit"):
            with patch.dict(choice["scope"], {field: "Other"}), self.assertRaises(ValueError):
                check.review(record, "tree-A")
        with patch.dict(choice, authority="inferred"), self.assertRaises(ValueError):
            check.review(record, "tree-A")

    def test_settled_work_needs_a_source(self):
        record = fixture()
        for domain in record["domains"].values():
            domain["decision"] = "establish"
        del record["requirements"][0]["settled_by"]
        with self.assertRaises(ValueError):
            check.review(record, "tree-A")

    def test_reopen_derived_choices(self):
        record, verified = example()
        waiting = record["requirements"][-1]
        record["requirements"][-1] = verified
        leaf = record["choices"][0]
        leaf.update(status="chosen", selection="file", source="Answer D1", authority="user",
                    scope=dict(project="Pilot", unit="Editor", bounds="one writer"))
        middle, root = deepcopy(leaf), deepcopy(leaf)
        middle.update(id="D2", depends_on=["D3"])
        root.update(id="D3")
        leaf["depends_on"] = ["D2"]
        record["choices"].extend([middle, root])
        self.assertEqual(check.review(record, "tree-A"), [])
        for invalid in (["unknown"], ["D3"], ["D1"], ["D1", "D1"]):
            with patch.dict(root, depends_on=invalid), self.assertRaises(ValueError):
                check.review(record, "tree-A")
        for row in (root, middle):
            row["status"] = "revoked"
            del row["selection"]
            with self.assertRaises(ValueError):
                check.review(record, "tree-A")
        leaf["status"] = "open"
        del leaf["selection"]
        record["requirements"][-1] = waiting
        self.assertEqual(check.review(record, "tree-A"), ["D1", "D2", "D3", "R1"])

    def test_choice_requires_real_comparison(self):
        for field in ("benefit", "drawback"):
            record, _ = example()
            del record["choices"][0]["options"][0][field]
            with self.assertRaises(ValueError):
                check.review(record, "tree-A")
        for field in ("recommendation", "question", "reason"):
            record, _ = example()
            del record["choices"][0][field]
            with self.assertRaises(ValueError):
                check.review(record, "tree-A")

    def test_one_proof_cannot_cover_unrelated_domains(self):
        record = fixture()
        record["requirements"] = record["requirements"][:1]
        record["requirements"][0]["domains"] = list(record["domains"])
        with self.assertRaises(ValueError):
            check.review(record, "tree-A")

    def test_cli_status(self):
        with scratch() as temp:
            path = Path(temp) / "report.json"
            record = fixture()
            for status, code in [("verified", 0), ("awaiting-signoff", 1), ("failed", 1), ("unknown", 2)]:
                record["requirements"][0].update(status=status, next="Editor review")
                path.write_text(json.dumps(record), encoding="utf-8")
                result = subprocess.run([sys.executable, "-B", check.__file__, str(path),
                                         "--project", "Pilot", "--unit", "Editor",
                                         "--candidate", "tree-A"], capture_output=True)
                self.assertEqual(result.returncode, code, result.stderr)

    def test_reject_other_target_with_same_candidate(self):
        with scratch() as temp:
            path = Path(temp) / "report.json"
            path.write_text(json.dumps(fixture()), encoding="utf-8")
            for args in ([], ["--project", "Other", "--unit", "Editor"],
                         ["--project", "Pilot", "--unit", "Other"]):
                result = subprocess.run([sys.executable, "-B", check.__file__, str(path),
                                         "--candidate", "tree-A", *args], capture_output=True)
                self.assertEqual(result.returncode, 2, result.stdout)

    def test_candidate_drift(self):
        record = fixture()
        with self.assertRaises(ValueError):
            check.review(record, "tree-B")
        record["candidate"] = "tree-B"
        with self.assertRaises(ValueError):
            check.review(record, "tree-B")

    def test_missing_coverage(self):
        for part in ("domains", "requirements"):
            record = fixture()
            if part == "domains":
                record[part].popitem()
            else:
                record[part].pop()
            with self.assertRaises(ValueError):
                check.review(record, "tree-A")

    def test_duplicate_or_missing_claims(self):
        with self.assertRaises(ValueError):
            json.loads('{"a":1,"a":2}', object_pairs_hook=check.unique)
        record = fixture()
        record["requirements"] *= 2
        with self.assertRaises(ValueError):
            check.review(record, "tree-A")
        record["requirements"] = []
        with self.assertRaises(ValueError):
            check.review(record, "tree-A")

    def test_pending_decision_cannot_be_verified(self):
        record = fixture()
        key = next(iter(record["domains"]))
        record["domains"][key].update(decision="pending", question="Which rounding rule?")
        with self.assertRaises(ValueError):
            check.review(record, "tree-A")
        record["requirements"][0].update(status="unverified", next="Await choice")
        self.assertEqual(check.review(record, "tree-A"), [key, "R" + key])


def scratch():
    directory = check.ROOT / "artifacts"
    directory.mkdir(exist_ok=True)
    return tempfile.TemporaryDirectory(dir=directory)


def complete(required, planned, passed):
    views = [list(view) for view in (required, planned, passed)]
    return bool(views[0]) and all(len(view) == len(set(view)) and set(view) == set(views[0])
                                  for view in views)


class Counterexamples(unittest.TestCase):
    def test_green_process_can_have_no_evidence(self):
        result = unittest.TestResult()
        unittest.TestSuite().run(result)
        self.assertTrue(result.wasSuccessful())
        self.assertFalse(complete([], [], []))

    def test_candidate_cannot_define_its_own_coverage(self):
        expected = [("import", "local"), ("restore", "isolated")]
        local = expected[:1]
        self.assertTrue(complete(expected, expected, reversed(expected)))
        self.assertFalse(complete(local * 2, local * 2, local * 2))
        for incomplete in (local, local * 2, local + [("restore", "local")]):
            self.assertFalse(complete(expected, incomplete, incomplete))
            self.assertFalse(complete(expected, expected, incomplete))

    def test_index_and_worktree_are_distinct(self):
        with scratch() as temp:
            def git(*args):
                return subprocess.check_output(["git", *args], cwd=temp)

            git("init", "-q")
            path = Path(temp) / "total"
            path.write_bytes(b"2\n")
            git("add", "total")
            path.write_bytes(b"1\n")
            tree = git("write-tree").decode().strip()
            self.assertEqual(path.read_bytes(), b"1\n")
            self.assertNotEqual(git("show", tree + ":total"), path.read_bytes())
            git("add", "total")
            new = git("write-tree").decode().strip()
            self.assertNotEqual(tree, new)
            self.assertEqual(git("show", new + ":total"), b"1\n")


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromModule(sys.modules[__name__])
    planned = suite.countTestCases()
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    sys.exit(0 if planned and result.testsRun == planned and result.wasSuccessful()
             and not result.skipped and not result.expectedFailures else 1)
