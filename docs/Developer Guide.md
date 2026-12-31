---
title: Developer guide
description: Guidance for the MamboAgents template package.
order: 30
---

# Developer guide

## Architecture and ownership

This package is text templates plus one standard-library validation script. It does not read runtime folders, configure bots, store accounts or send messages. Private instantiated copies belong to the owner. README and `docs/` belong to the canonical documentation exporter; templates and the allowlist belong to this repository.

## Local setup and validation

Use Git and Python 3.10 or later. No install or dependency download is needed. From this checkout run:

```sh
python3 script/check-public.py --self-test
python3 script/check-public.py
git diff --check
```

The checker requires an exact working file allowlist, scans staged files when present, inspects every commit tree reachable from all refs, and checks all locally stored blob, commit and tag objects for known private patterns. It prints only paths and object IDs on failure. New allowlist entries require human review. Pattern matching cannot certify that arbitrary prose is public or that a new secret format is safe; independently inspect every outgoing object and the final diff.

## Canonical documentation

In the Project Mambo maintainer workspace, author `notes/Docs/Projects/MamboAgents/`. The repository is registered in `notes/Scripts/sync_docs.js`; the Wiki site index mounts its canonical index. From the notes root run:

```sh
node Scripts/sync_docs.js --sync MamboAgents MamboWiki
```

This exports the README and replaces the complete docs snapshot. Review every generated modification, including collateral Wiki mounts. Preserve unrelated changes and commit only scoped output. From the Project Mambo root run:

```sh
sh MamboDocs/script/check-repository.sh --strict MamboAgents
```

There is no code build, lockfile, release command or deployment in this package. Node.js and the notes vault are needed only for the maintainer export, not for adapting templates.

## Delivery and privacy

Add files explicitly to `PUBLIC-FILES.txt`. Never copy an existing private workspace wholesale. Exclude real briefs, reports, runtime identifiers, resident records, account files and host-specific configuration. Inspect tracked files and every outgoing historical object, not only HEAD. If history contains private material, stop publication and report privately; do not silently rewrite history.

Use Conventional Commits on a scoped branch after the initial main baseline. Freeze the reviewed revision, correct necessary blockers, rerun gates, then publish only under the owner's exact repository authorization. Recheck the remote before writing. Never force push or overwrite existing work.
