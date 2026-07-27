# Next.js

A modern fullstack Next.js template, ready for scalable web applications.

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
| `bun run start`     | Start the app |
| `bun run lint`      | Lint the source |
| `bun run typecheck` | Type-check without emitting |

## Documentation

- [Next.js](https://nextjs.org/docs)

## Extending this project with Anesis

Addons are reversible, versioned changesets: each one applies a set of steps and records how to undo them.

```bash
anesis status                 # what this project already has
anesis search                 # browse the registry
anesis use <addon> install    # apply an addon
anesis undo <addon>           # revert it
```

Addons that apply to this template:

- **`tailwind`** — Tailwind CSS v4 through PostCSS
- **`tanstack-query`** — TanStack Query behind a `'use client'` Providers component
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
anesis new my-app next
```

Template source: [`ts/next`](https://github.com/anesis-dev/templates/tree/main/ts/next)

## License

Apache-2.0 — see [LICENSE](../../LICENSE) at the repository root. The license covers this template's contents, not what you build from it.
