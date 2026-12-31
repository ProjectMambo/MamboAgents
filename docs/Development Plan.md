---
title: Development plan
description: Guidance for the MamboAgents template package.
order: 15
---

# Development plan

## Current state and target outcome

The template preview provides a complete manual path from a public checkout to private role instructions and a scoped worker handoff. It provides no installer or live access guarantee. The target user is an Orca owner who wants repeatable delegation with clear boundaries.

## Stage 0: Public boundary

Define package ownership, MIT licensing and an exact file allowlist before adding content. Keep runtime state and account selection outside the checkout. Exit gate: inspect every file and outgoing Git object; no private state or unapproved source material is present.

## Stage 1: Manual setup and task path

Provide workspace, lead, worker and task templates with sequential implementation and independent review. Author canonical guides, register the scoped exporter and mount the project hub. Exit gate: a reader can copy templates privately, identify the accountable lead, set the authorized route, verify a handoff and return real output. Missing access stops the task instead of triggering fallback.

## Stage 2: Review and publication

Run public checks, documentation gates and human privacy review on the frozen revision. Resolve blockers before authorized publication. Exit gate: reviewed revision and generated docs agree, remote state is rechecked and publication succeeds without history replacement. Until then, publication and live integration acceptance remain pending.

## Validation and risks

The script self-test verifies recognized private-pattern detection; the repository check inspects the allowlist, staging and Git object content. MamboDocs checks documentation shape and links. Human review checks semantics and arbitrary sensitive prose. Static checks cannot establish bot isolation, account routing or connector authentication; those require authorized non-sensitive runtime acceptance tests.

## Milestones and deferrals

The first milestone is a reviewed template preview. Automation, installers, dashboards, extra dependencies and provider fallback are deferred until a concrete user need justifies them. Orca version drift, accidental private copies and canonical export collateral are the main maintenance risks. Keep commands version-matched and inspect each export before committing.
