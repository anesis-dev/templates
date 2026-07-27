# Axum

A minimal base template for starting a backend API with Rust, Axum, Tokio, and basic CORS setup.

Scaffolded with [Anesis](https://anesis-dev.vercel.app). Everything below describes *this* project; the Anesis-specific parts are at the bottom.

## Getting started

```bash
cargo build
cargo run
```

## Commands

| Command                 | What it does |
|-------------------------|---|
| `cargo run`             | Start the server |
| `cargo build --release` | Build for production |
| `cargo test`            | Run the test suite |
| `cargo clippy`          | Lint the source |
| `cargo fmt`             | Format the source |

## Documentation

- [Axum](https://docs.rs/axum)
- [Cargo](https://doc.rust-lang.org/cargo/)

## Extending this project with Anesis

Addons are reversible, versioned changesets: each one applies a set of steps and records how to undo them.

```bash
anesis status                 # what this project already has
anesis search                 # browse the registry
anesis use <addon> install    # apply an addon
anesis undo <addon>           # revert it
```

Addons that apply to this template:

- **`axum-error`** — A shared `AppError` with an `IntoResponse` impl
- **`axum-tracing`** — `RUST_LOG`-driven tracing plus a request `TraceLayer`
- **`axum-sqlx`** — A SQLx PostgreSQL pool on `AppState`, migrations at startup
- **`docker-compose`** — docker-compose.yml with postgres, redis, mongo, and more on demand

Inspect one before applying it — `run` steps execute shell commands from the registry:

```bash
anesis addon info <addon>              # the full manifest, step by step
anesis use <addon> install --dry-run   # print the plan, change nothing
```

## Recreating this project

```bash
anesis new my-app axum
```

Template source: [`rust/axum`](https://github.com/anesis-dev/templates/tree/main/rust/axum)

## License

Apache-2.0 — see [LICENSE](../../LICENSE) at the repository root. The license covers this template's contents, not what you build from it.
