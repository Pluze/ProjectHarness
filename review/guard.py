"""Check the reference library as data. Can run from a separate trusted checkout."""
import argparse
import ast
import os
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
# Exact paths authorized for removal in a subsequent change, with review references.
RETIREMENTS = {}
LOCAL_PATH = re.compile(r"/(?:Users|home)/[^/\s]+/|(?<![\w:])[A-Za-z]:[\\/]")
STAMP = re.compile(r"\b\d{8}_\d{6}\b")


# Revisions in examples must be symbolic. Mixed hex avoids ordinary words and counts.
REVISION = re.compile(r"\b(?=[a-f0-9]*[a-f])(?=[a-f0-9]*[0-9])[a-f0-9]{7,64}\b", re.I)
REMOTE = re.compile(r"(?:https?|ssh|git)://|git@[a-z0-9][^\s:]+:", re.I)


def forbidden_letter(char):
    n = ord(char)
    scientific = (913 <= n <= 937 or 945 <= n <= 969 or
                  n in (181, 197, 229, 976, 977, 981, 982, 1008, 1009, 1013)
                  or 8304 <= n <= 8351 or 8448 <= n <= 8527)
    return n > 127 and char.isalpha() and not scientific


def hygiene(text):
    for number, line in enumerate(text.splitlines(), 1):
        if any(map(forbidden_letter, line)):
            yield number, "non-English letter"
        if LOCAL_PATH.search(line):
            yield number, "local path"
        if STAMP.search(line):
            yield number, "timestamp token"
        if REVISION.search(line):
            yield number, "possible revision identifier"
        if REMOTE.search(line):
            yield number, "remote address"


def files(root, clean=False):
    def report_error(error):
        raise error

    for folder, directories, names in os.walk(root, onerror=report_error):
        parent = Path(folder)
        if parent == root:
            directories[:] = [d for d in directories if d != ".git" and (clean or d != "artifacts")]
        if not clean and "__pycache__" in directories:
            directories.remove("__pycache__")
        for name in directories + names:
            path = parent / name
            if path.is_symlink():
                raise ValueError(f"Inspect unexpected symbolic link: {path.relative_to(root)}")
        for name in names:
            if (clean or name != ".DS_Store") and not (parent == root and name == ".git"):
                yield (parent / name).relative_to(root)


def substantive(body):
    for line in body.splitlines():
        text = line.strip().strip(" -*._:")
        if text and not text.startswith("#") and text.casefold() not in {"todo", "tbd", "pending"}:
            return True
    return False


def case_names(root):
    source = root / "review/test_method.py"
    if not source.is_file():
        return set()
    tree = ast.parse(source.read_text(encoding="utf-8"))
    return {f"{group.name}.{case.name}" for group in tree.body if isinstance(group, ast.ClassDef)
            for case in group.body if isinstance(case, ast.FunctionDef) and case.name.startswith("test_")}


def inspect(root, clean=False):
    inventory = set(files(root, clean))
    for rel in sorted(inventory):
        if (rel.parts[0] == "artifacts" or "__pycache__" in rel.parts
                or rel.name == ".DS_Store" or rel.suffix == ".pyc"):
            yield f"{rel}: scratch file in clean delivery"
            continue
        for _, problem in hygiene(rel.as_posix()):
            yield f"{rel}: {problem} in path"
        try:
            body = (root / rel).read_text(encoding="utf-8")
        except UnicodeDecodeError:
            yield f"{rel}: expected UTF-8 text"
            continue
        for line, problem in hygiene(body):
            yield f"{rel}:{line}: {problem}"
        if rel.suffix != ".md":
            continue
        if not substantive(body):
            yield f"{rel}: empty guidance"
        if rel.parts[0] == "domains":
            parts = re.split(r"^\*\*(Investigate|Decide|Implement|Verify)(?: safely| within authorization)?\.\*\*",
                             body, flags=re.M)
            sections = dict(zip(parts[1::2], parts[2::2]))
            for part in ("Investigate", "Decide", "Implement", "Verify"):
                if not substantive(sections.get(part, "")):
                    yield f"{rel}: missing {part} procedure"
    if root.resolve() != ROOT:
        # A moved procedure with identical content still has an owner.
        # Removing an accepted responsibility needs prior independent review.
        accepted = set(files(ROOT))
        if Path("review/test_method.py") in inventory:
            for name in sorted(case_names(ROOT) - case_names(root)):
                if not RETIREMENTS.get(name):
                    yield f"{name}: accepted case missing, review the lost behavior"
        additions = {(root / rel).read_bytes() for rel in inventory - accepted}
        for rel in sorted(accepted - inventory):
            if not RETIREMENTS.get(rel.as_posix()) and (ROOT / rel).read_bytes() not in additions:
                yield f"{rel}: accepted file missing, reconcile its responsibility independently"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("candidate", type=Path, default=ROOT, nargs="?")
    parser.add_argument("--clean", action="store_true", help="Reject scratch files in a fresh delivery")
    args = parser.parse_args()
    problems = list(inspect(args.candidate.resolve(strict=True), clean=args.clean))
    for item in problems:
        print(item)
    sys.exit(bool(problems))
