"""Local-only entry point for production-grade-ai. Python 3.11+."""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

# Keep initialized client checkouts clean even without a Python gitignore.
sys.dont_write_bytecode = True
from project import ROOT, digest, install, inventory, safe_file

GATES = json.loads((ROOT / "quality-gates/gates.json").read_text())
STATES = ("PASS", "FAIL", "NOT APPLICABLE", "NOT VERIFIED")
SCOPE = sorted({g["applies"] for g in GATES} - {"always"})


def initial(revision):
    return {"revision": revision, "scope": {key: None for key in SCOPE},
            "results": {g["id"]: {"status": "NOT VERIFIED", "note": ""} for g in GATES}}


def proof(base, item, key):
    filename = item.get("file")
    if not isinstance(filename, str) or not filename:
        return False
    file = safe_file(base, filename)
    if not file.is_file() or not 0 < file.stat().st_size <= 10_000_000:
        return False
    data = file.read_bytes()
    if digest(data) != item.get("sha256"):
        return False
    if item.get("kind") == "command":
        log = json.loads(data, object_pairs_hook=unique_keys)
        return (isinstance(log, dict) and log.get("gate") == key
                and log.get("status") == "PASS" and log.get("exit_code") == 0
                and log.get("clean_candidate") is True and log.get("revision") == item["revision"])
    return item.get("kind", "manual") == "manual"


def evaluate(data, base, revision):
    if not isinstance(data, dict) or data.get("revision") != revision or not revision.strip():
        raise ValueError("missing or stale revision")
    scope, rows = data.get("scope"), data.get("results")
    if not isinstance(scope, dict) or set(scope) != set(SCOPE):
        raise ValueError("scope must match the current gate catalog")
    if any(value is not None and type(value) is not bool for value in scope.values()):
        raise ValueError("scope fields must be true, false or null")
    if not isinstance(rows, dict) or set(rows) - {g["id"] for g in GATES}:
        raise ValueError("unknown gate or malformed results")
    output = {}
    for gate in GATES:
        key = gate["id"]
        row = rows.get(key, {})
        if not isinstance(row, dict) or row.get("status", "NOT VERIFIED") not in STATES:
            raise ValueError("invalid result for " + key)
        status = row.get("status", "NOT VERIFIED")
        note = row.get("note")
        applicable = scope.get(gate["applies"], True)
        if status == "FAIL":
            pass  # A reported failure always blocks release.
        elif not isinstance(note, str) or not note.strip() or applicable is None:
            status = "NOT VERIFIED"
        elif status == "NOT APPLICABLE":
            if applicable is not False:
                status = "NOT VERIFIED"
        elif status == "PASS":
            if row.get("revision") != revision or not proof(base, row, key):
                status = "NOT VERIFIED"
        output[key] = status
    return output


def measure(values):
    budgets = json.loads((ROOT / "quality-gates/budgets.json").read_text())
    if not isinstance(values, dict) or set(values) - budgets.keys():
        raise ValueError("unknown measurement")
    status = {}
    for metric, maximum in budgets.items():
        value = values.get(metric)
        if value is None:
            status[metric] = "NOT VERIFIED"
        elif type(value) not in (float, int) or not (0 <= value < float("inf")):
            raise ValueError("expected finite nonnegative " + metric)
        else:
            status[metric] = "PASS" if value <= maximum else "FAIL"
    return status


def scan(root):
    """Small local check of tracked files. Print paths, never matching text."""
    signatures = [
        re.compile(rb"-----BEGIN (?:[A-Z0-9]+ )*PRIVATE KEY-----"),
        re.compile(rb"(?:gh[pousr]_|github_pat_|sk_live_)[A-Za-z0-9_]{20,}"),
        re.compile(rb"AKIA[A-Z0-9]{16}"),
    ]
    names = subprocess.check_output(["git", "-C", str(root), "ls-files", "-z"],
                                    timeout=30).decode().split("\0")
    if not any(names):
        raise ValueError("no tracked files")
    findings, skipped = [], []
    for name in filter(None, names):
        p = safe_file(root, name)
        if not p.exists() or p.stat().st_size > 10_000_000:
            skipped.append(name)
            continue
        data = p.read_bytes()
        if p.name == ".env" or any(pattern.search(data) for pattern in signatures):
            findings.append(name)
    return {"status": "FAIL" if findings else "NOT VERIFIED" if skipped else "PASS",
            "findings": findings, "unread": skipped}


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate key in report")
        result[key] = value
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    for action in ("inspect", "init", "scan"):
        cmd = sub.add_parser(action)
        cmd.add_argument("project", type=Path)
        if action == "init":
            cmd.add_argument("--apply", action="store_true", help="write the displayed installation plan")
    for action in ("new", "check", "measure", "evidence"):
        cmd = sub.add_parser(action)
        if action != "new":
            cmd.add_argument("file", type=Path)
        if action != "measure":
            cmd.add_argument("--revision", required=True)
    args = parser.parse_args()
    code = 0
    if args.action in ("inspect", "init", "scan"):
        target = args.project.resolve(strict=True)
        if not target.is_dir():
            raise ValueError("target must be an existing directory")
        if args.action == "inspect":
            result = inventory(target)
        elif args.action == "init":
            result = {"applied": args.apply, "changes": install(target, args.apply)}
        else:
            result = scan(target)
            code = int(result["status"] != "PASS")
    elif args.action == "new":
        result = initial(args.revision)
    elif args.action == "evidence":
        if args.file.is_symlink() or not args.file.is_file() or not 0 < args.file.stat().st_size <= 10_000_000:
            raise ValueError("expected nonempty, regular evidence file up to 10 MB")
        result = {"file": args.file.name, "sha256": digest(args.file.read_bytes()), "revision": args.revision}
    else:
        data = json.loads(args.file.read_text(encoding="utf-8"), object_pairs_hook=unique_keys)
        result = (evaluate(data, args.file.resolve().parent, args.revision)
                  if args.action == "check" else measure(data))
        code = int(any(status in ("FAIL", "NOT VERIFIED") for status in result.values()))
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return code


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, OSError, subprocess.SubprocessError, RecursionError) as error:
        print("NOT VERIFIED —", error, file=sys.stderr)
        sys.exit(2)
