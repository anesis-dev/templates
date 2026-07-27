# Anesis templates

The official template registry for [**Anesis**](https://anesis-dev.vercel.app) — a
CLI that scaffolds a project from a remote template and extends it with reusable,
versioned [addons](https://github.com/anesis-dev/addons).

Each directory here is one template: a real, runnable project plus an
`anesis.template.json` manifest describing it.

## Use a template

```bash
npm install -g anesis-cli          # or: cargo install anesis
anesis new my-app react-vite-ts
```

Browse them all at
[anesis-dev.vercel.app/templates](https://anesis-dev.vercel.app/templates), or from
the CLI:

```bash
anesis search react
anesis template info react-vite-ts
```

## Available templates

| Name | Description | Language | Build tool | Path |
| --- | --- | --- | --- | --- |
| `axum` | Axum | rust | cargo | `rust/axum` |
| `electron-react-farm` | Electron + React | typescript | farm | `ts/farm/electron/react` |
| `electron-react-vite` | Electron + React | typescript | vite | `ts/vite/electron/react` |
| `nest-express` | Nest + Express | typescript | nest | `ts/nest/express` |
| `nest-fastify` | Nest + Fastify | typescript | nest | `ts/nest/fastify` |
| `next` | Next.js | typescript | next | `ts/next` |
| `react-compiler-vite-js` | React (Compiler) | javascript | vite | `js/vite/react/compiler` |
| `react-compiler-vite-ts` | React (Compiler) | typescript | vite | `ts/vite/react/compiler` |
| `react-farm` | React | typescript | farm | `ts/farm/react` |
| `react-rsbuild-js` | React | javascript | rsbuild | `js/rsbuild/react` |
| `react-rsbuild-ts` | React | typescript | rsbuild | `ts/rsbuild/react` |
| `react-swc-vite-js` | React (SWC) | javascript | vite | `js/vite/react/swc` |
| `react-swc-vite-ts` | React (SWC) | typescript | vite | `ts/vite/react/swc` |
| `react-vite-js` | React | javascript | vite | `js/vite/react/default` |
| `react-vite-ts` | React | typescript | vite | `ts/vite/react/default` |
| `tauri-react-farm` | Tauri + React | typescript | farm | `ts/farm/tauri/react` |
| `tauri-react-vite` | Tauri + React | typescript | vite | `ts/vite/tauri/react` |

## Repository layout

Templates are grouped by language, then by build tool, then by variant:

```
templates/
├── js/                     # JavaScript templates
│   ├── rsbuild/react/
│   └── vite/react/{default,swc,compiler}/
├── ts/                     # TypeScript templates
│   ├── farm/{react,electron/react,tauri/react}/
│   ├── nest/{express,fastify}/
│   ├── next/
│   ├── rsbuild/react/
│   └── vite/{react/*,electron/react,tauri/react}/
└── rust/
    └── axum/
```

## What a template is

A template is an ordinary project with one extra file, `anesis.template.json`:

```jsonc
{
  "$schema": "https://anesis-server.onrender.com/schema/anesis.template.schema.json",
  "name": "react-vite-ts",
  "version": "0.2.0",
  "anesisVersion": ">=1.0.0",
  "author": { "name": "Maksym Zhuk", "github": "anesis-dev" },
  "repository": {
    "type": "github",
    "url": "https://github.com/anesis-dev/templates/tree/main/ts/vite/react/default",
    "release": "v0.2.0"
  },
  "specialization": "frontend",
  "scope": "web",
  "technologies": ["react"],
  "buildTool": "vite",
  "languages": ["typescript"],
  "type": "base",
  "metadata": {
    "displayName": "React",
    "description": "Standard React template with Vite and TypeScript.",
    "tags": ["react", "vite", "typescript"]
  }
}
```

Files ending in `.tera` are rendered with [Tera](https://keats.github.io/tera/) at
scaffold time — `package.json.tera` becomes `package.json` with the project name
filled in — and the `.tera` suffix is stripped.

## Contributing a template

You do not need write access to this repository. Publish from your own:

```bash
anesis template publish https://github.com/<you>/<repo>/tree/main/<path>
```

To add one here instead, open a pull request with the project plus its
`anesis.template.json`. CI validates every manifest against the published JSON
Schema.

Full guide:
[Creating templates](https://anesis-dev.vercel.app/docs/templates/creating).

## License

The contents of this repository are licensed under the
[Apache License 2.0](./LICENSE) — you may use anything scaffolded from these
templates in commercial projects without restriction.

The Anesis CLI itself is licensed separately, under the
[PolyForm Noncommercial License 1.0.0](https://github.com/anesis-dev/anesis-cli/blob/main/LICENSE.md).
That license covers the tool, not what you build with it.
