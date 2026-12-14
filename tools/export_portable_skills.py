"""Generate self-contained, review-only skill drafts without changing installation."""
import argparse
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
GUIDANCE = {
    "backend-engineering": "Document endpoint inputs, outputs, error codes and permissions. Define a retry policy with idempotency keys where writes may repeat. Set bounded deadlines and pagination. Test with disposable services; do not expose credentials.",
    "code-review": "Check the diff against requirements, then trace callers, data ownership, error handling and regression risk. Report findings in severity order with locations, evidence and a suggested test. Do not approve unverified claims.",
    "database-engineering": "Record affected tables, constraints, indexes, transaction isolation and old/new schema compatibility. Separate additive changes from destructive cleanup. Test on disposable data and document rollback and restore evidence.",
    "design-system": "Inventory typography, spacing, colors and semantic component states. Define shared tokens and variants before modifying consumers. Check contrast, focus, zoom, responsive layouts and asset licensing.",
    "devops-engineering": "Record artifact version, environment, configuration ownership, health checks and rollback triggers. Validate on isolated infrastructure. Require operator approval before production changes and redact credentials.",
    "frontend-engineering": "Identify the existing router, state owners and API boundaries. Specify loading, empty, error and success states. Check keyboard access, responsive behavior, stale requests and safe form recovery.",
    "performance-engineering": "Choose a representative workload and record metric units, percentile, sample count, device and network. Compare matching before/after measurements against explicit budgets; report missing evidence.",
    "product-planning": "Record actor, goal, trigger, constraints and exclusions. Break journeys into testable increments. For each increment define success, failure, permissions and a recovery path.",
    "production-readiness": "Record exact revision and environment. List applicable checks for build, tests, security, accessibility, performance and operations. Mark each pass, fail, not applicable with justification, or not verified. Require evidence, rollback and ownership; missing mandatory evidence blocks approval.",
    "qa-automation": "Create a matrix of requirement, risk, test layer, scenario, expected outcome and evidence. Use isolated fixtures and stable locators. Include permission failures, boundary inputs, retries and regressions.",
    "security-engineering": "Inventory assets, roles and trust boundaries. Verify server-side authorization, input validation, credential handling, session expiry and dependency risks with authorized disposable accounts. Record unresolved risks without exposing secrets.",
    "system-architecture": "Document component responsibilities, data ownership, trust boundaries and dependency direction. Compare alternatives against reliability, cost and rollback. Record the chosen approach and compatibility constraints.",
    "ui-ux-design": "Identify the primary user task, hierarchy and navigation. Specify narrow and wide layouts and loading, empty, error and success states. Test keyboard focus, accessible names, zoom and recovery from failure.",
}


def render(name, text):
    pattern = r" Open `[^`]+` relative to the framework root, which is `\.production-grade-ai/` in installed projects\."
    text, count = re.subn(pattern, "", text)
    if count != 1 or not text.startswith(f"---\nname: {name}\n"):
        raise ValueError(f"Unexpected skill structure: {name}")
    return text.rstrip() + "\n\n## Standalone guidance\n\n" + GUIDANCE[name] + (
        "\n\nUse existing project instructions and available local tools. "
        "If a required check cannot run, report it as not verified. "
        "This lightweight draft does not include the full framework, automated gate checker or installer.\n"
    )


def export(root, output):
    skills = root / ".agents" / "skills"
    actual = {p.parent.name for p in skills.glob("*/SKILL.md")}
    if actual != set(GUIDANCE):
        raise ValueError("Skill catalog changed; review standalone guidance first")
    if output.exists() or output.is_symlink():
        raise ValueError("Output directory must not exist")
    if root.resolve() == output.resolve() or root.resolve() in output.resolve().parents:
        raise ValueError("Use an output directory outside the framework")
    rendered = {name: render(name, (skills / name / "SKILL.md").read_text(encoding="utf-8"))
                for name in sorted(actual)}
    output.mkdir(parents=True, exist_ok=False)
    for name, text in rendered.items():
        folder = output / name
        folder.mkdir()
        (folder / "SKILL.md").write_text(text, encoding="utf-8")
    return sorted(rendered)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    for skill in export(ROOT, args.output):
        print(skill)
