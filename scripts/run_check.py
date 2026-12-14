"""Run one explicitly supplied local check. Never auto-execute a discovered script."""
import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import subprocess
import sys
import time

# Keep initialized client checkouts clean even without a Python gitignore.
sys.dont_write_bytecode = True
from project import digest

CHECKS = ("lint", "types", "tests", "build")


def candidate(directory):
    def git(*args):
        return subprocess.check_output(
            ["git", "-C", str(directory), *args], timeout=30, text=True
        ).strip()

    if git("status", "--porcelain", "--untracked-files=normal"):
        raise ValueError("use a clean candidate checkout")
    return git("rev-parse", "--verify", "HEAD"), Path(git("rev-parse", "--show-toplevel"))


def run(project, gate, output, command, timeout):
    if not command or gate not in CHECKS or timeout <= 0:
        raise ValueError("supply a gate, timeout and reviewed executable with its arguments")
    revision, root = candidate(project)
    if output.exists() or output.is_symlink() or output.is_relative_to(root):
        raise ValueError("use a new artifact path outside the checkout")
    if not output.parent.is_dir():
        raise ValueError("create the artifact directory first")
    start = time.monotonic()
    # Output remains on the operator's terminal. Do not collect arguments, output or environment.
    result = subprocess.run(command, shell=False, cwd=project, timeout=timeout)
    stable = False
    try:
        stable = candidate(project) == (revision, root)
    except ValueError:
        pass
    state = "FAIL" if result.returncode else "PASS" if stable else "NOT VERIFIED"
    record = {
        "gate": gate,
        "status": state,
        "revision": revision,
        "finished_utc": datetime.now(timezone.utc).isoformat(),
        "exit_code": result.returncode,
        "duration_seconds": round(time.monotonic() - start, 3),
        "clean_candidate": stable,
    }
    data = (json.dumps(record, indent=2) + "\n").encode()
    with output.open("xb") as handle:
        handle.write(data)
    return {"file": output.name, "sha256": digest(data), "revision": revision,
            "status": state, "kind": "command", "note": ""}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--timeout", type=int, default=600)
    parser.add_argument("project", type=Path)
    parser.add_argument("gate", choices=CHECKS)
    parser.add_argument("output", type=Path)
    parser.add_argument("command", nargs=argparse.REMAINDER)
    args = parser.parse_args()
    try:
        row = run(args.project.resolve(strict=True), args.gate,
                  args.output.parent.resolve() / args.output.name, args.command, args.timeout)
    except (OSError, ValueError, subprocess.SubprocessError) as error:
        print("NOT VERIFIED —", error if isinstance(error, ValueError) else type(error).__name__,
              file=sys.stderr)
        return 2
    print(json.dumps(row, indent=2))
    return int(row["status"] != "PASS")


if __name__ == "__main__":
    sys.exit(main())
