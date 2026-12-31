# MamboAgents

![Format: Markdown](https://img.shields.io/badge/Format-Markdown-blue?style=flat-square)
![Status: template preview](https://img.shields.io/badge/Status-template_preview-orange?style=flat-square)
[![License: MIT](https://img.shields.io/badge/License-MIT-green?style=flat-square)](LICENSE)

Reusable Orca team instructions and sanitized templates for coordinating scoped personal work. This is a documentation and template package; it contains no running bots or account configuration.

## Motivation

Make task ownership, handoffs, independent review and private data boundaries repeatable without distributing a personal runtime.

## Status

Template preview maintained through Project Mambo. Files are portable text; Orca commands and integrations depend on the installed host version. Live isolation, account routing and connector acceptance require local verification. No installer, automation service or stable runtime API is provided.

## User stories

An owner can start a private control folder, assign one scoped worker through a lead, and pass a public diff to an independent reviewer before authorized publication.

## Getting started

From a checkout, read [the user guide](docs/User%20Guide.md), then copy only the templates into a new private folder outside the checkout. Configure local identities and accounts there. Run `python3 script/check-public.py` to validate the public checkout.

## Dependencies

| Dependency | Purpose and scope | Source and update policy |
| --- | --- | --- |
| Orca | External runtime for locally instantiated teams | Owner-installed host; use its version-matched guides and verify compatibility locally |
| Python 3.10+ and Git | Maintainer checks; standard library only | System tools; update through the host package manager |
| Node.js | Maintainer-only canonical documentation export | Existing notes synchronization tool; no package dependencies here |
| MamboDocs | Sibling repository documentation gate | ProjectMambo/MamboDocs, current local checkout; rerun its gate after standard updates |

## Usage

Adapt [Workspace](https://github.com/ProjectMambo/MamboAgents/blob/main/templates/Workspace.md), [Lead](https://github.com/ProjectMambo/MamboAgents/blob/main/templates/Lead.md), [Worker](https://github.com/ProjectMambo/MamboAgents/blob/main/templates/Worker.md) and [Task](https://github.com/ProjectMambo/MamboAgents/blob/main/templates/Task.md) in private storage. Templates convey conventions; they do not enforce sandboxing or authorize external actions.

## Documentation

- [Project hub](docs/index.md)
- [Development plan](docs/Development%20Plan.md)
- [User guide](docs/User%20Guide.md)
- [Developer guide](docs/Developer%20Guide.md)
- [Published Wiki route](https://projectmambo.org/mamboagents/) (available after the Wiki is published)

## Project structure

`templates/` contains reusable role and task instructions. `docs/` and this README are canonical documentation exports. `script/check-public.py` validates the explicit `PUBLIC-FILES.txt` allowlist and scans Git history. `LICENSE` covers this package.

## Validation

```sh
python3 script/check-public.py --self-test
python3 script/check-public.py
git diff --check
```

Maintainers also run the MamboDocs gate and canonical export checks in [the developer guide](docs/Developer%20Guide.md).

## Development

Author documentation in `notes/Docs/Projects/MamboAgents/`, then use the registered notes export. Use Conventional Commits and independent review before publishing. Check the complete outgoing history and exact file allowlist; ignore rules alone cannot sanitize commits.

## License

[MIT License](LICENSE). No runtime records or third-party course content are distributed.
