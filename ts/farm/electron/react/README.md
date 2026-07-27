# Electron + React

A modern Electron template with React for building cross-platform desktop applications.

Scaffolded with [Anesis](https://anesis-dev.vercel.app). Everything below describes *this* project; the Anesis-specific parts are at the bottom.

## Getting started

```bash
bun install
bun run dev
```

## Commands

| Command             | What it does |
|---------------------|---|
| `bun run dev`       | Start the development server |
| `bun run build`     | Build for production |
| `bun run clean`     | Remove build output |
| `bun run lint`      | Lint the source |
| `bun run typecheck` | Type-check without emitting |
| `bun run farm`      | Run the Farm CLI |

## Documentation

- [Electron](https://www.electronjs.org/docs/latest)
- [React](https://react.dev)
- [Farm](https://www.farmfe.org/docs/quick-start)

## Extending this project with Anesis

Addons are reversible, versioned changesets: each one applies a set of steps and records how to undo them.

```bash
anesis status                 # what this project already has
anesis search                 # browse the registry
anesis use <addon> install    # apply an addon
anesis undo <addon>           # revert it
```

Addons that apply to this template:

- **`tailwind`** — Tailwind CSS v4, wired into this template's build tool
- **`react-router`** — React Router v7, mounted at the app root
- **`tanstack-query`** — TanStack Query with its provider at the app root
- **`zustand`** — Zustand with a worked example store
- **`prettier`** — Prettier with shared config and `format` scripts
- **`docker-compose`** — docker-compose.yml with postgres, redis, mongo, and more on demand

Inspect one before applying it — `run` steps execute shell commands from the registry:

```bash
anesis addon info <addon>              # the full manifest, step by step
anesis use <addon> install --dry-run   # print the plan, change nothing
```

## Recreating this project

```bash
anesis new my-app electron-react-farm
```

Template source: [`ts/farm/electron/react`](https://github.com/anesis-dev/templates/tree/main/ts/farm/electron/react)

## License

Apache-2.0 — see [LICENSE](../../../../LICENSE) at the repository root. The license covers this template's contents, not what you build from it.
