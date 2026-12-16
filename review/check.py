"""Check an optional handoff record without importing or running target code."""
import argparse
from graphlib import TopologicalSorter
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, f"Duplicate key: {key}")
        result[key] = value
    return result


def topics():
    table = (ROOT / "method/map.md").read_text(encoding="utf-8")
    rows = re.findall(r"^\| \[(\d\d) ([^]]+)\]\(\.\./domains/(.+?\.md)\)", table, re.M)
    require(len(rows) == len({key for key, _, _ in rows}) > 0, "Empty or duplicate domain index")
    require({path for _, _, path in rows} == {p.name for p in (ROOT / "domains").glob("*.md")},
            "Domain files and index differ")
    for key, name, path in rows:
        require(path.startswith(key + "-"), f"Wrong domain reference: {name}")
    return {key: name for key, name, _ in rows}


def filled(row, *names):
    require(isinstance(row, dict), "Expected an object")
    for name in names:
        require(isinstance(row.get(name), str) and row[name].strip(), f"Missing {name}")


def template():
    return {"project": "", "unit": "", "limit": "", "candidate": "",
            "domains": {key: {"topic": name, "decision": "", "basis": ""}
                        for key, name in topics().items()},
            "choices": [], "requirements": []}


def dependencies(row, field, known, identity):
    keys = row.get(field, [])
    require(isinstance(keys, list) and all(isinstance(k, str) and k in known for k in keys)
            and len(set(keys)) == len(keys), f"Invalid {field}: {identity}")
    return keys


def review_choices(record):
    rows = record.get("choices")
    require(isinstance(rows, list), "Supply the choices list, empty if none")
    choices = {}
    for row in rows:
        filled(row, "id", "question", "recommendation", "reason", "status")
        key = row["id"].strip()
        require(key not in choices, f"Duplicate choice: {key}")
        options = row.get("options")
        require(isinstance(options, list) and len(options) >= 2, f"Compare alternatives: {key}")
        names = set()
        for option in options:
            filled(option, "name", "benefit", "drawback")
            name = option["name"].strip()
            require(name not in names, f"Duplicate option: {key}")
            names.add(name)
        require(row["recommendation"] in names, f"Unknown recommendation: {key}")
        require(row["status"] in ("open", "chosen", "revoked"), f"Unknown choice status: {key}")
        if row["status"] == "chosen":
            filled(row, "selection", "source", "authority")
            require(row["authority"] in ("user", "delegated", "binding"), f"Unknown authority: {key}")
            scope = row.get("scope")
            filled(scope, "project", "unit", "bounds")
            require(all(scope[k] == record[k] for k in ("project", "unit")), f"Wrong scope: {key}")
            require(row["selection"] in names, f"Unknown selection: {key}")
        else:
            require(not row.get("selection"), f"Unsettled selection: {key}")
        choices[key] = row["status"]
    graph = {row["id"].strip(): dependencies(row, "depends_on", choices, row["id"])
             for row in rows}
    for key in TopologicalSorter(graph).static_order():
        if choices[key] == "chosen":
            require(all(choices[parent] == "chosen" for parent in graph[key]),
                    f"Reopen dependent choice: {key}")
    return choices, graph


def review(record, candidate):
    filled(record, "project", "unit", "limit", "candidate")
    require(candidate.strip() and record["candidate"] == candidate, "Candidate mismatch")
    domains = record.get("domains")
    names = topics()
    require(isinstance(domains, dict) and domains.keys() == names.keys(), "Domain inventory mismatch")
    choices, graph = review_choices(record)
    pending = [k for k, state in choices.items() if state != "chosen"]
    for key, row in domains.items():
        filled(row, "decision", "basis")
        require(row.get("topic") == names[key], f"Changed domain meaning: {key}")
        action = row["decision"]
        require(action in ("keep", "establish", "change", "inapplicable", "pending"),
                f"Unknown disposition: {key}")
        if action != "inapplicable":
            filled(row, "owner", "location")
        if action == "pending":
            filled(row, "question")
            pending.append(key)
    items = record.get("requirements")
    require(isinstance(items, list) and items, "Empty requirements")
    seen = set()
    covered = set()
    referenced = set()
    for row in items:
        filled(row, "id", "outcome", "status", "candidate")
        identity = row["id"].strip()
        require(identity not in seen, f"Duplicate requirement: {identity}")
        seen.add(identity)
        require(row["candidate"] == candidate, f"Stale requirement: {identity}")
        refs = row.get("domains")
        require(isinstance(refs, list) and refs and all(isinstance(k, str) and k in names
                and domains[k]["decision"] != "inapplicable" for k in refs)
                and len(set(refs)) == len(refs), f"Invalid domains: {identity}")
        covered.update(refs)
        needs = dependencies(row, "choices", choices, identity)
        referenced.update(needs)
        if row["status"] == "verified":
            filled(row, "environment")
            if not needs:
                filled(row, "settled_by")
            require(all(choices[k] == "chosen" for k in needs), f"Unresolved choice: {identity}")
            require(all(domains[k]["decision"] != "pending" for k in refs),
                    f"Unresolved domain: {identity}")
            proof = row.get("proof")
            require(isinstance(proof, dict) and proof.keys() == set(refs),
                    f"Missing domain-specific proof: {identity}")
            for fact in proof.values():
                filled(fact, "evidence", "counterexample")
        else:
            require(row["status"] in ("unverified", "failed", "awaiting-signoff"),
                    f"Unknown status: {identity}")
            filled(row, "next")
            pending.append(identity)
    for key in reversed(list(TopologicalSorter(graph).static_order())):
        if key in referenced:
            referenced.update(graph[key])
    require(referenced == choices.keys(), "Unlinked choice")
    for key, row in domains.items():
        if row["decision"] in ("keep", "establish", "change"):
            require(key in covered, f"Unlinked domain: {key}")
    return pending


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("record", type=Path, nargs="?")
    parser.add_argument("--candidate")
    parser.add_argument("--project")
    parser.add_argument("--unit")
    args = parser.parse_args()
    if args.record is None:
        require(all(v is None for v in (args.candidate, args.project, args.unit)), "Supply a record")
        print(json.dumps(template(), indent=2))
        return 0
    require(args.project and args.unit and args.candidate,
            "Independently identify --project, --unit and --candidate")
    record = json.loads(args.record.read_text(encoding="utf-8"), object_pairs_hook=unique)
    filled(record, "project", "unit")
    require(record["project"] == args.project and record["unit"] == args.unit,
            "Target project or unit mismatch")
    pending = review(record, args.candidate)
    if pending:
        print("Pending:", *pending)
        return 1
    print("Record consistent. Verify original requests, user decisions and evidence independently.")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, OSError, TypeError) as exc:
        print(f"Invalid record: {exc}", file=sys.stderr)
        sys.exit(2)
