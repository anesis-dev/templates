# AGENTS.md

You are working in a Axum project: Rust, Axum, Tokio, Tower-Http, Cargo.
A minimal base template for starting a backend API with Rust, Axum, Tokio, and basic CORS setup.

Write code that matches the conventions already in this repository. Prefer the smallest change that works.

## Commands

| Command                 | What it does |
|-------------------------|---|
| `cargo run`             | Start the server |
| `cargo build --release` | Build for production |
| `cargo test`            | Run the test suite |
| `cargo clippy`          | Lint the source |
| `cargo fmt`             | Format the source |

## Reference

- Axum: https://docs.rs/axum
- Cargo: https://doc.rust-lang.org/cargo/

## Anesis

This project was scaffolded by Anesis and can be extended with addons rather than by hand-writing boilerplate. `anesis.json` records the template; `anesis.lock` records every applied addon and how to undo it.

```bash
anesis status --json          # machine-readable project state
anesis search --json          # machine-readable registry search
anesis addon info <id> --json # an addon's full manifest
```

Addons that apply here:

- `axum-error` — A shared `AppError` with an `IntoResponse` impl
- `axum-tracing` — `RUST_LOG`-driven tracing plus a request `TraceLayer`
- `axum-sqlx` — A SQLx PostgreSQL pool on `AppState`, migrations at startup
- `docker-compose` — docker-compose.yml with postgres, redis, mongo, and more on demand

Before applying anything, check the plan and say what it will do:

```bash
anesis use <addon> install --dry-run
```

An addon's `run` steps execute arbitrary shell commands from a remote registry. They are refused non-interactively unless `--allow-run` is passed. **Do not pass `--allow-run` without asking the user first.**
