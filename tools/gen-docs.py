#!/usr/bin/env python3
"""Regenerates every template's README.md and AGENTS.md.

The templates shipped with unmodified upstream boilerplate — a stock NestJS
README with Discord badges, a stock create-next-app page, a seven-line Tauri
"Recommended IDE Setup". None of them mentioned Anesis, said which addons apply,
or explained how to extend the generated project, even though agent-consumability
is a headline feature.

Everything here is derived from `anesis.template.json` plus the template's own
`package.json.tera`, so regenerating after a manifest change keeps the docs
honest. Run it from the repository root:

    python3 tools/gen-docs.py
"""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# Addons that apply to a template, keyed by a technology in its manifest.
#
# `next` is listed separately from `react` rather than inheriting from it: Next
# has its own router, so `react-router` does not belong there.
ADDONS_BY_TECHNOLOGY = {
    "react": [
        ("tailwind", "Tailwind CSS v4, wired into this template's build tool"),
        ("react-router", "React Router v7, mounted at the app root"),
        ("tanstack-query", "TanStack Query with its provider at the app root"),
        ("zustand", "Zustand with a worked example store"),
        ("prettier", "Prettier with shared config and `format` scripts"),
    ],
    "next": [
        ("tailwind", "Tailwind CSS v4 through PostCSS"),
        ("tanstack-query", "TanStack Query behind a `'use client'` Providers component"),
        ("zustand", "Zustand with a worked example store"),
        ("prettier", "Prettier with shared config and `format` scripts"),
    ],
    "nest": [
        ("nest-prisma-v7", "Prisma 7 ORM with a generated client and migrations"),
        ("nest-auth-jwt", "JWT auth with access/refresh tokens"),
        ("nest-validation", "Global validation pipe and DTO plumbing"),
        ("nest-swagger", "OpenAPI docs served from the app"),
        ("nest-health", "A `/health` endpoint for uptime checks"),
        ("nest-docker", "Dockerfile and .dockerignore for the API"),
        ("prettier", "Prettier with shared config and `format` scripts"),
    ],
    "axum": [
        ("axum-error", "A shared `AppError` with an `IntoResponse` impl"),
        ("axum-tracing", "`RUST_LOG`-driven tracing plus a request `TraceLayer`"),
        ("axum-sqlx", "A SQLx PostgreSQL pool on `AppState`, migrations at startup"),
    ],
}
UNIVERSAL_ADDONS = [
    ("docker-compose", "docker-compose.yml with postgres, redis, mongo, and more on demand"),
]

# Documentation worth linking per technology or build tool.
DOC_LINKS = {
    "react": ("React", "https://react.dev"),
    "next": ("Next.js", "https://nextjs.org/docs"),
    "nest": ("NestJS", "https://docs.nestjs.com"),
    "express": ("Express", "https://expressjs.com"),
    "fastify": ("Fastify", "https://fastify.dev/docs/latest/"),
    "axum": ("Axum", "https://docs.rs/axum"),
    "tauri": ("Tauri", "https://tauri.app/start/"),
    "electron": ("Electron", "https://www.electronjs.org/docs/latest"),
    "vite": ("Vite", "https://vite.dev/guide/"),
    "rsbuild": ("Rsbuild", "https://rsbuild.rs"),
    "farm": ("Farm", "https://www.farmfe.org/docs/quick-start"),
    "cargo": ("Cargo", "https://doc.rust-lang.org/cargo/"),
}

SCRIPT_DESCRIPTIONS = {
    "dev": "Start the development server",
    "start": "Start the app",
    "start:dev": "Start with hot reload",
    "start:prod": "Start from the production build",
    "build": "Build for production",
    "preview": "Serve the production build locally",
    "lint": "Lint the source",
    "typecheck": "Type-check without emitting",
    "format": "Format the source",
    "format:check": "Check formatting without writing",
    "test": "Run the test suite",
    "test:watch": "Run tests in watch mode",
    "test:cov": "Run tests with coverage",
    "tauri": "Run the Tauri CLI",
    "farm": "Run the Farm CLI",
    "clean": "Remove build output",
}

# Scripts that are noise in a README table.
SKIP_SCRIPTS = {"start:debug", "test:debug", "dependencies", "transform", "main"}


def read_manifest(directory: Path) -> dict:
    return json.loads((directory / "anesis.template.json").read_text())


def read_scripts(directory: Path) -> list[str]:
    """Script names from `package.json.tera`, in declaration order.

    The file is Tera, not JSON, so it cannot simply be parsed. This walks braces
    to find where the `scripts` object ends — a plain regex ran past it into
    `dependencies` and listed every dependency as a runnable script.
    """
    manifest = directory / "package.json.tera"
    if not manifest.exists():
        return []

    raw = manifest.read_text()
    start = raw.find('"scripts"')
    if start == -1:
        return []
    brace = raw.find("{", start)
    if brace == -1:
        return []

    depth = 0
    end = brace
    for index in range(brace, len(raw)):
        if raw[index] == "{":
            depth += 1
        elif raw[index] == "}":
            depth -= 1
            if depth == 0:
                end = index
                break

    body = raw[brace + 1 : end]
    names = re.findall(r'"([a-zA-Z:_.-]+)"\s*:', body)
    seen = set()
    ordered = []
    for name in names:
        if name in SKIP_SCRIPTS or name in seen:
            continue
        seen.add(name)
        ordered.append(name)
    return ordered


def package_manager(manifest: dict) -> str:
    return "cargo" if "rust" in manifest.get("languages", []) else "bun"


def run_prefix(manifest: dict) -> str:
    return "cargo" if package_manager(manifest) == "cargo" else "bun run"


def applicable_addons(manifest: dict) -> list[tuple[str, str]]:
    addons: list[tuple[str, str]] = []
    for technology in manifest.get("technologies", []):
        addons.extend(ADDONS_BY_TECHNOLOGY.get(technology, []))
    addons.extend(UNIVERSAL_ADDONS)
    # Deduplicate, keeping order.
    seen = set()
    unique = []
    for addon in addons:
        if addon[0] in seen:
            continue
        seen.add(addon[0])
        unique.append(addon)
    return unique


def doc_links(manifest: dict) -> list[tuple[str, str]]:
    keys = list(manifest.get("technologies", []))
    build_tool = manifest.get("buildTool")
    if build_tool:
        keys.append(build_tool)
    links = []
    seen = set()
    for key in keys:
        entry = DOC_LINKS.get(key)
        if entry and entry[0] not in seen:
            seen.add(entry[0])
            links.append(entry)
    return links


def commands_table(manifest: dict, scripts: list[str]) -> str:
    if package_manager(manifest) == "cargo":
        rows = [
            ("cargo run", "Start the server"),
            ("cargo build --release", "Build for production"),
            ("cargo test", "Run the test suite"),
            ("cargo clippy", "Lint the source"),
            ("cargo fmt", "Format the source"),
        ]
    else:
        prefix = run_prefix(manifest)
        rows = [
            (f"{prefix} {name}", SCRIPT_DESCRIPTIONS.get(name, f"Run the `{name}` script"))
            for name in scripts
        ]
    if not rows:
        return ""
    width = max(len(f"`{command}`") for command, _ in rows)
    lines = [f"| {'Command'.ljust(width)} | What it does |", f"|{'-' * (width + 2)}|---|"]
    lines += [f"| {f'`{command}`'.ljust(width)} | {description} |" for command, description in rows]
    return "\n".join(lines)


def render_readme(directory: Path, manifest: dict, scripts: list[str]) -> str:
    metadata = manifest["metadata"]
    name = manifest["name"]
    display = metadata["displayName"]
    relative = directory.relative_to(ROOT)
    license_path = "/".join([".."] * len(relative.parts) + ["LICENSE"])
    pm = package_manager(manifest)
    install = "cargo build" if pm == "cargo" else "bun install"

    parts = [
        f"# {display}",
        "",
        metadata["description"],
        "",
        "Scaffolded with [Anesis](https://anesis-dev.vercel.app). "
        "Everything below describes *this* project; the Anesis-specific parts are "
        "at the bottom.",
        "",
        "## Getting started",
        "",
        "```bash",
        install,
    ]
    if pm != "cargo" and "dev" in scripts:
        parts.append(f"{run_prefix(manifest)} dev")
    elif pm == "cargo":
        parts.append("cargo run")
    parts += ["```", ""]

    table = commands_table(manifest, scripts)
    if table:
        parts += ["## Commands", "", table, ""]

    links = doc_links(manifest)
    if links:
        parts += ["## Documentation", ""]
        parts += [f"- [{label}]({url})" for label, url in links]
        parts.append("")

    addons = applicable_addons(manifest)
    parts += [
        "## Extending this project with Anesis",
        "",
        "Addons are reversible, versioned changesets: each one applies a set of "
        "steps and records how to undo them.",
        "",
        "```bash",
        "anesis status                 # what this project already has",
        "anesis search                 # browse the registry",
        "anesis use <addon> install    # apply an addon",
        "anesis undo <addon>           # revert it",
        "```",
        "",
    ]

    if addons:
        parts += ["Addons that apply to this template:", ""]
        parts += [f"- **`{addon}`** — {description}" for addon, description in addons]
        parts += [
            "",
            "Inspect one before applying it — `run` steps execute shell commands "
            "from the registry:",
            "",
            "```bash",
            "anesis addon info <addon>              # the full manifest, step by step",
            "anesis use <addon> install --dry-run   # print the plan, change nothing",
            "```",
            "",
        ]

    parts += [
        "## Recreating this project",
        "",
        "```bash",
        f"anesis new my-app {name}",
        "```",
        "",
        f"Template source: [`{relative}`]"
        f"(https://github.com/anesis-dev/templates/tree/main/{relative})",
        "",
        "## License",
        "",
        f"Apache-2.0 — see [LICENSE]({license_path}) at the repository root. The "
        "license covers this template's contents, not what you build from it.",
        "",
    ]
    return "\n".join(parts)


def render_agents(manifest: dict, scripts: list[str]) -> str:
    metadata = manifest["metadata"]
    technologies = ", ".join(
        DOC_LINKS.get(t, (t.title(),))[0] for t in manifest.get("technologies", [])
    )
    languages = ", ".join(
        {"typescript": "TypeScript", "javascript": "JavaScript", "rust": "Rust"}.get(l, l)
        for l in manifest.get("languages", [])
    )
    build_tool = manifest.get("buildTool", "")
    build_label = DOC_LINKS.get(build_tool, (build_tool.title() if build_tool else "",))[0]

    seen_labels = {label.strip() for label in technologies.split(",") if label.strip()}
    if build_label in seen_labels:
        build_label = ""
    stack = ", ".join(x for x in [languages, technologies, build_label] if x)

    parts = [
        "# AGENTS.md",
        "",
        f"You are working in a {metadata['displayName']} project: {stack}.",
        f"{metadata['description']}",
        "",
        "Write code that matches the conventions already in this repository. Prefer "
        "the smallest change that works.",
        "",
    ]

    table = commands_table(manifest, scripts)
    if table:
        parts += ["## Commands", "", table, ""]

    links = doc_links(manifest)
    if links:
        parts += ["## Reference", ""]
        parts += [f"- {label}: {url}" for label, url in links]
        parts.append("")

    addons = applicable_addons(manifest)
    parts += [
        "## Anesis",
        "",
        "This project was scaffolded by Anesis and can be extended with addons "
        "rather than by hand-writing boilerplate. `anesis.json` records the "
        "template; `anesis.lock` records every applied addon and how to undo it.",
        "",
        "```bash",
        "anesis status --json          # machine-readable project state",
        "anesis search --json          # machine-readable registry search",
        "anesis addon info <id> --json # an addon's full manifest",
        "```",
        "",
    ]

    if addons:
        parts += ["Addons that apply here:", ""]
        parts += [f"- `{addon}` — {description}" for addon, description in addons]
        parts.append("")

    parts += [
        "Before applying anything, check the plan and say what it will do:",
        "",
        "```bash",
        "anesis use <addon> install --dry-run",
        "```",
        "",
        "An addon's `run` steps execute arbitrary shell commands from a remote "
        "registry. They are refused non-interactively unless `--allow-run` is "
        "passed. **Do not pass `--allow-run` without asking the user first.**",
        "",
    ]
    return "\n".join(parts)


def main() -> None:
    directories = sorted(
        p.parent for p in ROOT.rglob("anesis.template.json") if "node_modules" not in p.parts
    )
    for directory in directories:
        manifest = read_manifest(directory)
        scripts = read_scripts(directory)
        (directory / "README.md").write_text(render_readme(directory, manifest, scripts))
        (directory / "AGENTS.md").write_text(render_agents(manifest, scripts))
        print(f"wrote {directory.relative_to(ROOT)}/README.md + AGENTS.md")

    print(f"\n{len(directories)} template(s) documented")


if __name__ == "__main__":
    main()
