# AGENTS.md

You are working in a Electron + React project: TypeScript, Electron, React, Farm.
A modern Electron template with React for building cross-platform desktop applications.

Write code that matches the conventions already in this repository. Prefer the smallest change that works.

## Commands

| Command             | What it does |
|---------------------|---|
| `bun run dev`       | Start the development server |
| `bun run build`     | Build for production |
| `bun run clean`     | Remove build output |
| `bun run lint`      | Lint the source |
| `bun run typecheck` | Type-check without emitting |
| `bun run farm`      | Run the Farm CLI |

## Reference

- Electron: https://www.electronjs.org/docs/latest
- React: https://react.dev
- Farm: https://www.farmfe.org/docs/quick-start

## Anesis

This project was scaffolded by Anesis and can be extended with addons rather than by hand-writing boilerplate. `anesis.json` records the template; `anesis.lock` records every applied addon and how to undo it.

```bash
anesis status --json          # machine-readable project state
anesis search --json          # machine-readable registry search
anesis addon info <id> --json # an addon's full manifest
```

Addons that apply here:

- `tailwind` — Tailwind CSS v4, wired into this template's build tool
- `react-router` — React Router v7, mounted at the app root
- `tanstack-query` — TanStack Query with its provider at the app root
- `zustand` — Zustand with a worked example store
- `prettier` — Prettier with shared config and `format` scripts
- `docker-compose` — docker-compose.yml with postgres, redis, mongo, and more on demand

Before applying anything, check the plan and say what it will do:

```bash
anesis use <addon> install --dry-run
```

An addon's `run` steps execute arbitrary shell commands from a remote registry. They are refused non-interactively unless `--allow-run` is passed. **Do not pass `--allow-run` without asking the user first.**
