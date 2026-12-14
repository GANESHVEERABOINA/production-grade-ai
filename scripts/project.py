"""Read-only project inventory and bounded, conflict-safe installation."""
import hashlib
import json
import os
from pathlib import Path
import tempfile

ROOT = Path(__file__).resolve().parents[1]
HOME = ".production-grade-ai"
IGNORE = {".git", ".hg", ".svn", "node_modules", "target", "vendor", "dist",
          "build", ".venv", "__pycache__", HOME, ".agents", ".next", ".gradle"}
MARKERS = {"pyproject.toml": "Python", "requirements.txt": "Python", "go.mod": "Go",
           "Cargo.toml": "Rust", "pom.xml": "Java", "build.gradle": "JVM",
           "build.gradle.kts": "JVM", "composer.json": "PHP", "Gemfile": "Ruby",
           "pubspec.yaml": "Flutter/Dart", "Package.swift": "Swift",
           "tsconfig.json": "TypeScript", "index.html": "HTML", "Dockerfile": "Docker"}
KNOWN = {"react", "vue", "next", "svelte", "express", "fastify", "@angular/core",
         "vite", "prisma", "mongoose", "tailwindcss", "typescript", "playwright",
         "@playwright/test", "astro", "nuxt", "react-native", "@nestjs/core"}
LOCKS = {"pnpm-lock.yaml", "yarn.lock", "package-lock.json", "bun.lock", "uv.lock",
         "poetry.lock", "Cargo.lock", "go.sum", "composer.lock", "Gemfile.lock"}


def inventory(root):
    """Inspect manifest names and known keys only. Never run project tools."""
    groups = []
    for folder, dirs, files in os.walk(root):
        here = Path(folder)
        dirs[:] = sorted(d for d in dirs if d not in IGNORE and not d.startswith(".")
                         and not (here / d).is_symlink())
        names = {name for name in files if not (here / name).is_symlink()}
        stack = {MARKERS[n] for n in names & MARKERS.keys()}
        if any(n.endswith((".html", ".htm")) for n in names):
            stack.add("HTML")
        if any(n.endswith((".csproj", ".fsproj", ".sln")) for n in names):
            stack.add(".NET")
        commands = []
        if "package.json" in names:
            stack.add("Node")
            manifest = here / "package.json"
            try:
                if manifest.stat().st_size > 2_000_000:
                    raise ValueError("oversized manifest")
                pkg = json.loads(manifest.read_text(encoding="utf-8"))
                for key in ("dependencies", "devDependencies", "peerDependencies"):
                    stack.update(KNOWN.intersection(pkg.get(key, {}).keys()))
                commands = sorted({"lint", "test", "typecheck", "build", "test:e2e"}
                                  .intersection(pkg.get("scripts", {}).keys()))
            except (ValueError, AttributeError, OSError, RecursionError):
                stack.add("manifest needs manual review")
        if stack or names & LOCKS:
            groups.append({"directory": here.relative_to(root).as_posix(),
                           "stack": sorted(stack), "locks": sorted(names & LOCKS),
                           "script_names": commands})
    return groups


def digest(data):
    return hashlib.sha256(data).hexdigest()


def safe_file(root, name):
    path = Path(name)
    if path.is_absolute() or ".." in path.parts or not path.parts:
        raise ValueError("path must stay in project")
    dest = root
    for part in path.parts:
        dest = dest / part
        if dest.is_symlink():
            raise ValueError(f"refusing symlink: {dest}")
        if dest != root / path and dest.exists() and not dest.is_dir():
            raise ValueError(f"parent is a file: {dest}")
    if dest.exists() and not dest.is_file():
        raise ValueError(f"expected regular file: {dest}")
    return dest


def atomic(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as out:
        out.write(data)
    tmp = Path(out.name)
    try:
        tmp.chmod(path.stat().st_mode & 0o777 if path.exists() else 0o644)
        tmp.replace(path)
    finally:
        tmp.unlink(missing_ok=True)


def sources():
    # Generate destinations from the trusted distribution, never from the target manifest.
    for file in ("VERSION", "AGENTS.md", "DESIGN.md", "ARCHITECTURE.md", "QUALITY.md", "SECURITY.md"):
        yield file
    for directory in ("design-system", "quality-gates", "templates", "docs", "checklists",
                      "scripts", ".agents/skills"):
        for file in sorted((ROOT / directory).rglob("*")):
            if "__pycache__" not in file.parts and file.is_file() and file.suffix in {
                    ".md", ".py", ".css", ".json", ".html", ".mjs", ".yml"}:
                yield file.relative_to(ROOT).as_posix()


def install(root, apply=False):
    if not (ROOT / ".agents/skills").is_dir():
        raise ValueError("initialize from the full framework checkout")
    if root == ROOT or ROOT in root.parents or root in ROOT.parents:
        raise ValueError("use an independent project directory outside the framework")
    state = safe_file(root, f"{HOME}/installation.json")
    prior = json.loads(state.read_bytes()) if state.exists() else {}
    if not isinstance(prior, dict) or not isinstance(prior.get("files", {}), dict) or (
            state.exists() and (set(prior) != {"version", "files"} or not prior["files"])):
        raise ValueError("invalid installation metadata")
    plan, tracked = {}, {}
    for relative in sources():
        target = relative if relative.startswith(".agents/") else f"{HOME}/{relative}"
        path = safe_file(root, target)
        data = safe_file(ROOT, relative).read_bytes()
        tracked[target] = digest(data)
        if path.exists():
            original = path.read_bytes()
            if original == data:
                continue
            if prior.get("files", {}).get(target) != digest(original):
                raise ValueError(f"local change or unmanaged file: {target}")
        plan[path] = data
    agents = safe_file(root, "AGENTS.md")
    content = agents.read_bytes() if agents.exists() else b""
    start = b"<!-- production-grade-ai:begin -->"
    end = b"<!-- production-grade-ai:end -->"
    instruction = (start + b"\nFor every task read .production-grade-ai/AGENTS.md first. "
                   b"Use the relevant .agents/skills, preserve project constraints and "
                   b"report evidence under .production-grade-ai/QUALITY.md.\n" + end)
    if start in content or end in content:
        if content.count(start) != 1 or content.count(end) != 1 or instruction not in content:
            raise ValueError("review changed AGENTS.md integration block")
    else:
        plan[agents] = content + (b"\n\n" if content else b"") + instruction + b"\n"
    record = {"version": (ROOT / "VERSION").read_text().strip(), "files": tracked}
    if record != prior:
        plan[state] = (json.dumps(record, sort_keys=True, indent=2) + "\n").encode()
    if apply:
        for path, data in plan.items():
            atomic(path, data)
    return [path.relative_to(root).as_posix() for path in plan]
