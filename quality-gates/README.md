# Local gate commands

Run from the framework root. In an initialized app prefix script paths with `.production-grade-ai/`. Use a trusted Python 3.11+ interpreter. Commands use only the standard library and local Git where needed.

```sh
python3 scripts/pga.py inspect /path/to/app
python3 scripts/pga.py scan /path/to/app
python3 scripts/pga.py measure /path/to/measurements.json
revision=$(git -C /path/to/app rev-parse HEAD)
mkdir -p .local-reports
python3 scripts/pga.py new --revision "$revision" > .local-reports/report.json
python3 scripts/pga.py evidence .local-reports/tests.txt --revision "$revision"
python3 scripts/pga.py check .local-reports/report.json --revision "$revision"
```

Use a clean immutable candidate. Create a fresh report per revision and save the actual sanitized test log before using the evidence command. Record the expected revision from the release system, outside the submitted report. Keep each nonempty evidence file in the report directory. Up to 10 MB per file is accepted. Use a reviewed summary referencing an access-controlled larger artifact when needed.

1. Inspect the project. Set every scope value to true or false based on observed features. A web interface uses web. Sign-in or permission boundaries use identity. Artifacts use packaged. Static type checks use typed. External libraries use dependencies. Persistence uses stateful. Runtime services use service. Transactions involving money use payments.
2. Read each criterion in `gates.json`. Add a short note for every result. For verified checks set status to PASS and merge the file, sha256 and revision fields from the evidence command into that result. Record FAIL when a check failed. For an excluded conditional gate use NOT APPLICABLE with a reason. A null scope or missing evidence remains NOT VERIFIED.
3. Evaluate. Exit 0 means the provided evidence passes the structural checks. Exit 1 blocks release. Exit 2 means invalid input or execution failure. All nonzero statuses block automation. An always-applicable gate cannot be excluded. A changed evidence file, symlink or mismatched revision cannot pass.
4. Review the underlying evidence and record your decision. Scope is a reviewer assertion. Protect evidence and gate configuration against edits by the candidate. Use an approved checkout of the framework in sensitive CI. This local tool provides no signing service.

The scanner checks working files known to Git for a few key formats and committed .env files. It prints paths only. Untracked files, history, external artifacts and obfuscated values need a dedicated reviewed scanner. The budget command accepts a JSON object with numeric values using keys from `budgets.json`. Missing default metrics remain NOT VERIFIED. For a different application profile use an approved, version-controlled copy of the budget file and explain exclusions. Never substitute zeros for missing measurements.

## Running a reviewed project check

The optional command runner accepts lint, types, tests or build and a direct argument vector. It never selects commands from manifests. Review dependencies, hooks and the exact command first. Use a trusted, clean local Git checkout and a separate evidence directory. For example, for a reviewed npm test script use the command below.

```sh
python3 scripts/run_check.py ../my-project tests .local-reports/tests.json -- npm test
```

The process runs with your current permissions and environment. Use an isolated environment with no production credentials. Terminal output remains visible. The artifact records the candidate revision, exit status, elapsed time and final worktree check without copying command arguments or output. Give each execution a fresh filename. A failed command or dirty checkout blocks the result. Timeouts and launch errors return NOT VERIFIED.

Inspect what actually ran and the complete logs. Only after confirming coverage, add your note to the printed result and place it under the matching gate in the report. Preserve the command kind. A zero exit alone cannot substantiate test coverage. Keep a sanitized log or CI link with your review. The report evaluator checks command artifacts against their gate and revision.
