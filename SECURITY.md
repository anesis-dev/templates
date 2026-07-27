# Security Policy

This repository holds the project templates the Anesis CLI scaffolds from.

## Reporting a problem

**Do not open a public issue.** Use GitHub's private vulnerability reporting:
[Security → Report a vulnerability](https://github.com/anesis-dev/templates/security/advisories/new).

## What is in scope

- A template that writes files outside the generated project directory. (The CLI
  normalises and refuses escaping paths, so this would be a CLI bug too — report
  it against [anesis-cli](https://github.com/anesis-dev/anesis-cli).)
- A template that ships a credential, a token, or a backdoored dependency.
- A template whose `anesis.template.json` claims to be something it is not.

## What is not

- **Vulnerable dependencies in a scaffolded project.** Templates pin a starting
  point, not a maintained dependency tree; run `npm audit` / `cargo audit` on
  your own project and update it. Report the vulnerability to the dependency's
  own maintainers.
- Nothing in a template executes during scaffolding. Running the generated
  project afterwards runs its dependencies and scripts — the same as cloning any
  starter repository.

## Related

- CLI, including the addon `run`-step trust model:
  [anesis-cli/SECURITY.md](https://github.com/anesis-dev/anesis-cli/blob/main/SECURITY.md)
- Registry API: [anesis-server](https://github.com/anesis-dev/anesis-server/blob/main/SECURITY.md)
