# production-grade-ai

A reusable engineering workflow for AI coding agents. Initialize a project once. Its root instructions route future tasks to 13 focused skills, implementation standards and 23 evidence-based release checks. The core runs offline with Python 3.11+ and no third-party packages.

[Verification report](VERIFICATION.md) · [Browser evidence](VERIFICATION.md#browser-evidence) · [CI runs](https://github.com/GANESHVEERABOINA/production-grade-ai/actions)

## Install into a project

Start with a clean branch. Inspect the source and pin an approved version. Use sibling directories so the target stays independent of the framework checkout.

```sh
git clone https://github.com/GANESHVEERABOINA/production-grade-ai.git
cd production-grade-ai
python3 scripts/pga.py inspect ../my-project
python3 scripts/pga.py init ../my-project
python3 scripts/pga.py init ../my-project --apply
git -C ../my-project status --short
```

Replace `../my-project` with an existing application directory. Inspection reads manifest names and selected keys without executing project commands. Review the dry run before applying. Commit the resulting instructions, skills and framework directory in the client project after review.

| Installed location | Purpose |
|---|---|
| `AGENTS.md` | Preserves the original instructions and appends a single managed discovery block |
| `.agents/skills/*/SKILL.md` | Local skill discovery, activation, implementation, verification and acceptance criteria |
| `.production-grade-ai/` | Version, master instructions, policies, tokens, templates, gate definitions, local scripts and managed file hashes |

The initializer leaves application logic, dependencies, infrastructure and CI untouched. Existing conflicting files, edited managed files and symlink destinations stop the preflight. Write operations use per-file atomic replacement. Keep an independent Git checkpoint for interruption recovery. Never run installation concurrently with other writers. Only initialize a trusted checkout after reviewing existing project instructions and metadata.

Agents that honor AGENTS.md should pick up the workflow on the next session opened at the project root. Native discovery of .agents/skills varies by host. For other agents, point their project instruction setting to AGENTS.md once. Framework installation alone cannot enforce an agent's behavior. Use independent review and CI gates where assurance is required.

## Start using it

- Try the [working reading-list example](examples/reading-list/README.md) in a disposable folder. It includes an accessible filter, theme selector and a Playwright journey.
- For a new task use a brief request such as “Add a date filter to the existing orders page and preserve it across reloads.” The [master instructions](AGENTS.md) cover discovery through evidence and handover.
- Review the [gate commands](quality-gates/README.md). Generate a report for the exact candidate. Run the host application's verified checks, review their evidence and evaluate the report. A missing check blocks a release recommendation.
- Keep project-specific design overrides and policies outside the managed directory. Re-run the dry run from a reviewed new checkout to upgrade. Review local conflicts and retired files manually. To uninstall, revert the isolated installation commit after checking for subsequent edits. Preserve all pre-existing project instructions.

## Handbook

| Area | Resources |
|---|---|
| Product and design | [Brief](templates/brief.md), [design foundations](DESIGN.md), [tokens](design-system/tokens.css), [components](design-system/components.md), [page patterns](design-system/pages.md), [application types](docs/application-patterns.md) |
| Engineering | [Architecture](ARCHITECTURE.md), [security](SECURITY.md), [operations](docs/operations.md), [decision](templates/decision.md), [API](templates/api.md), [migration](templates/migration.md) |
| Verification | [Quality policy](QUALITY.md), [gate catalog](quality-gates/gates.json), [test plan](templates/test-plan.md), [code review](checklists/review.md), [readiness](checklists/readiness.md), [report](templates/report.md) |
| Maintenance | [Upstream review](docs/references.md), [framework CI](.github/workflows/verify.yml), [tests](tests/test_framework.py) |

## Verify this repository

```sh
python3 -m compileall -q scripts tests
python3 -m unittest discover -s tests -v
python3 scripts/pga.py scan .
git diff --check
```

The [reviewed command runner](scripts/run_check.py) can record an explicit test, build, type or lint command against a clean client commit. Keep the evidence outside the checkout. See the [command guide](quality-gates/README.md).

The optional browser example requires a separately reviewed Playwright installation and compatible browser binaries. Its accessibility scan requires a local axe-core script. Framework checks do not establish the readiness of any application using this repository.

To extend the framework, add a skill and its activation rule, document scope and acceptance, update the catalog and distribution tests, and verify installation in a disposable target. Version changes in VERSION and review the installation diff before upgrading client projects.
