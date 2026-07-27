# Nest + Fastify

A modern NestJS template with Fastify for building scalable backend applications using TypeScript.

Scaffolded with [Anesis](https://anesis-dev.vercel.app). Everything below describes *this* project; the Anesis-specific parts are at the bottom.

## Getting started

```bash
bun install
```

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

## Documentation

- [NestJS](https://docs.nestjs.com)
- [Fastify](https://fastify.dev/docs/latest/)

## Extending this project with Anesis

Addons are reversible, versioned changesets: each one applies a set of steps and records how to undo them.

```bash
anesis status                 # what this project already has
anesis search                 # browse the registry
anesis use <addon> install    # apply an addon
anesis undo <addon>           # revert it
```

Addons that apply to this template:

- **`nest-prisma-v7`** — Prisma 7 ORM with a generated client and migrations
- **`nest-auth-jwt`** — JWT auth with access/refresh tokens
- **`nest-validation`** — Global validation pipe and DTO plumbing
- **`nest-swagger`** — OpenAPI docs served from the app
- **`nest-health`** — A `/health` endpoint for uptime checks
- **`nest-docker`** — Dockerfile and .dockerignore for the API
- **`prettier`** — Prettier with shared config and `format` scripts
- **`docker-compose`** — docker-compose.yml with postgres, redis, mongo, and more on demand

Inspect one before applying it — `run` steps execute shell commands from the registry:

```bash
anesis addon info <addon>              # the full manifest, step by step
anesis use <addon> install --dry-run   # print the plan, change nothing
```

## Recreating this project

```bash
anesis new my-app nest-fastify
```

Template source: [`ts/nest/fastify`](https://github.com/anesis-dev/templates/tree/main/ts/nest/fastify)

## License

Apache-2.0 — see [LICENSE](../../../LICENSE) at the repository root. The license covers this template's contents, not what you build from it.
