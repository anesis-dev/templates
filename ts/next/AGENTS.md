# AGENTS.md

You are working in a Next.js project: TypeScript, Next.js.
A modern fullstack Next.js template, ready for scalable web applications.

Write code that matches the conventions already in this repository. Prefer the smallest change that works.

## Commands

| Command             | What it does |
|---------------------|---|
| `bun run dev`       | Start the development server |
| `bun run build`     | Build for production |
| `bun run start`     | Start the app |
| `bun run lint`      | Lint the source |
| `bun run typecheck` | Type-check without emitting |

## Reference

- Next.js: https://nextjs.org/docs

## Anesis

This project was scaffolded by Anesis and can be extended with addons rather than by hand-writing boilerplate. `anesis.json` records the template; `anesis.lock` records every applied addon and how to undo it.

```bash
anesis status --json          # machine-readable project state
anesis search --json          # machine-readable registry search
anesis addon info <id> --json # an addon's full manifest
```

Addons that apply here:

- `tailwind` — Tailwind CSS v4 through PostCSS
- `tanstack-query` — TanStack Query behind a `'use client'` Providers component
- `zustand` — Zustand with a worked example store
- `prettier` — Prettier with shared config and `format` scripts
- `docker-compose` — docker-compose.yml with postgres, redis, mongo, and more on demand

Before applying anything, check the plan and say what it will do:

```bash
anesis use <addon> install --dry-run
```

An addon's `run` steps execute arbitrary shell commands from a remote registry. They are refused non-interactively unless `--allow-run` is passed. **Do not pass `--allow-run` without asking the user first.**
