# AGENTS.md

You are working in a Nest + Fastify project: TypeScript, NestJS, Fastify.
A modern NestJS template with Fastify for building scalable backend applications using TypeScript.

Write code that matches the conventions already in this repository. Prefer the smallest change that works.

## Commands

| Command              | What it does |
|----------------------|---|
| `bun run build`      | Build for production |
| `bun run format`     | Format the source |
| `bun run start`      | Start the app |
| `bun run start:dev`  | Start with hot reload |
| `bun run start:prod` | Start from the production build |
| `bun run lint`       | Lint the source |
| `bun run test`       | Run the test suite |
| `bun run test:watch` | Run tests in watch mode |
| `bun run test:cov`   | Run tests with coverage |

## Reference

- NestJS: https://docs.nestjs.com
- Fastify: https://fastify.dev/docs/latest/

## Anesis

This project was scaffolded by Anesis and can be extended with addons rather than by hand-writing boilerplate. `anesis.json` records the template; `anesis.lock` records every applied addon and how to undo it.

```bash
anesis status --json          # machine-readable project state
anesis search --json          # machine-readable registry search
anesis addon info <id> --json # an addon's full manifest
```

Addons that apply here:

- `nest-prisma-v7` — Prisma 7 ORM with a generated client and migrations
- `nest-auth-jwt` — JWT auth with access/refresh tokens
- `nest-validation` — Global validation pipe and DTO plumbing
- `nest-swagger` — OpenAPI docs served from the app
- `nest-health` — A `/health` endpoint for uptime checks
- `nest-docker` — Dockerfile and .dockerignore for the API
- `prettier` — Prettier with shared config and `format` scripts
- `docker-compose` — docker-compose.yml with postgres, redis, mongo, and more on demand

Before applying anything, check the plan and say what it will do:

```bash
anesis use <addon> install --dry-run
```

An addon's `run` steps execute arbitrary shell commands from a remote registry. They are refused non-interactively unless `--allow-run` is passed. **Do not pass `--allow-run` without asking the user first.**
