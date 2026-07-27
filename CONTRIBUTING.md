# Contributing a template

A template is a directory of files that Anesis renders into a new project. This
repository holds all of them.

## Before you start

Open an issue first if you want to add a template. The registry is deliberately
curated; a template that duplicates an existing one under a different build tool
needs a reason.

Security problems: see [SECURITY.md](SECURITY.md), and do not open a public
issue.

## Layout

Templates live at `<language>/<build-tool>/<framework>/[variant]`, e.g.
`ts/vite/react/default`. Each directory contains:

| File | Required | Purpose |
|---|---|---|
| `anesis.template.json` | yes | The manifest — validated against the published schema |
| `README.md` | yes | Generated; see below |
| `AGENTS.md` | yes | Generated; see below |
| `package.json.tera` / `Cargo.toml.tera` | usually | Manifest with `{{ project_name }}` templated |
| everything else | — | Copied as-is, or rendered if it ends in `.tera` |

A `.tera` suffix is stripped on output and the file is rendered as a
[Tera](https://keats.github.io/tera/) template. `{{ project_name }}` and its
`_kebab` / `_snake` / `_pascal` / `_camel` variants are always available.

## Injection markers

Addons extend a scaffolded project by injecting into marked positions. A
template that wants to be extensible must place them, e.g. in a NestJS app:

```ts
import { Module } from '@nestjs/common';
// anesis:top-imports

@Module({
	imports: [
		// anesis:module-imports
	],
})
export class AppModule {}
```

Without markers, addons that inject into that file fail with `if_not_found:
error`. `rust/axum` currently has none, which is why no addon applies to it.

## Never commit a lockfile

`package.json.tera` renders the project name at scaffold time, so a committed
`package-lock.json` / `Cargo.lock` pins a name and a dependency set that no
longer match what the user gets. `.gitignore` blocks them.

## READMEs and AGENTS.md are generated

Do not hand-edit them. They are derived from the manifest and the template's own
scripts:

```bash
python3 tools/gen-docs.py
```

Run it after any manifest change and commit the result. If a template needs
wording the generator cannot produce, change the generator.

## Before opening a PR

```bash
# From a checkout that also has ../addons and ../stacks alongside:
registry-lint . ../addons ../stacks
```

CI additionally scaffolds *every* template and builds the result — that is the
check that actually proves a template works.

## Versioning

`version` and `repository.release` must match. Bumping a template means bumping
both and tagging the repository at the same version.

## License

Contributions are licensed under Apache-2.0, per [LICENSE](LICENSE).
