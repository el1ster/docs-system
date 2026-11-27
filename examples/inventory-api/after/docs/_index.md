---
id: index
title: Documentation index
type: index
summary: Map of the documentation of inventory-api, assembled from document headers.
status: active
quality: unrated
tags: [docs]
links: [rules]
updated: 2026-11-27
---

# Documentation index

> TL;DR: map of documents. Start here, open a file in full only when necessary. Rules: [[rules]].

## Root

| id | Title | type | status | quality | Summary |
|---|---|---|---|---|---|
| — | [README](../README.md) | — | — | — | What inventory-api is; links to setup and API reference. |
| [[changelog]] | [Changelog](../CHANGELOG.md) | changelog | draft | weak | Release history, 0.3.0 and 0.2.0. |

## Architecture

| id | Title | type | status | quality | Summary |
|---|---|---|---|---|---|
| [[arch-overview]] | [Architecture](architecture/overview.md) | architecture | draft | weak | One Flask module with in-memory storage, plus the rationale for Flask. |

## Decisions

| id | Title | type | status | quality | Summary |
|---|---|---|---|---|---|
| [[adr-0001-flask-over-django]] | [ADR-0001: Use Flask instead of Django](decisions/ADR-0001-flask-over-django.md) | adr | active | weak | Flask chosen over Django (2026-01-12): smaller, faster to start. |
| [[adr-0002-in-memory-storage]] | [ADR-0002: Keep storage in memory](decisions/ADR-0002-in-memory-storage.md) | adr | active | weak | Storage stays in memory until the schema settles (2026-02-03). |
| [[adr-0003-dev-port-5001]] | [ADR-0003: Port 5001 for local development](decisions/ADR-0003-dev-port-5001.md) | adr | active | weak | Local development runs on port 5001 (2026-03-20). |

## Ideas

| id | Title | type | status | quality | Summary |
|---|---|---|---|---|---|
| [[idea-backlog]] | [Ideas](ideas/backlog.md) | idea | draft | weak | Three feature ideas: barcode scanner, low-stock alerts, CSV import. |

## Reference

| id | Title | type | status | quality | Summary |
|---|---|---|---|---|---|
| [[ref-api]] | [API reference](api.md) | reference | stale | weak | Endpoint table; some rows disagree with the code. |

## Guides

| id | Title | type | status | quality | Summary |
|---|---|---|---|---|---|
| [[guide-setup]] | [Setup](setup.md) | howto | stale | weak | Install and start locally; command and port are wrong. |
| [[guide-team-onboarding]] | [Team onboarding](guides/team-onboarding.md) | howto | draft | weak | Stub for new team members. |
| [[guide-deploy]] | [How to: deploy](guides/deploy.md) | howto | draft | unrated | Deployment steps moved from the architecture document; unverified. |

## Archive

| id | Title | type | status | quality | Summary |
|---|---|---|---|---|---|
| [[arch-design-v1]] | [Design v1 (2025)](archive/design-v1.md) | architecture | archived | weak | Historical Django/PostgreSQL/Celery design, replaced by the Flask implementation. |
| [[decisions-log]] | [Decisions](archive/decisions.md) | adr | archived | weak | Original single-file log of three decisions, split into ADR-0001..0003. |
| — | [notes-2024.txt](archive/notes-2024.txt) | — | — | — | Raw notes from 2024 (supplier delivery time, Redis caching idea); not Markdown, no header. |

## Service

| id | Title | type | status | quality | Summary |
|---|---|---|---|---|---|
| [[rules]] | [Documentation system rules](_rules.md) | rules | active | unrated | Language, profile, layout, tags, AI rules. |
| [[audit-2026-11-27]] | [Audit report: 2026-11-27](_audit/audit-2026-11-27.md) | note | draft | unrated | Audit of the 10 documents. |
| [[plan-2026-11-27]] | [Plan: 2026-11-27](_audit/plan-2026-11-27.md) | note | draft | unrated | Staged restructuring plan. |
