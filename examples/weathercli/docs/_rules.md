---
id: rules
title: Documentation system rules
type: rules
summary: Language, profile, layout, tags, staleness and AI assistant rules of the weathercli documentation system.
status: active
quality: unrated
tags: [docs]
links: [index]
updated: 2026-11-27
---

# Documentation system rules

> TL;DR: Rules of the documentation system for weathercli, built with the [docs-system plugin](https://github.com/el1ster/docs-system), standard version 0.3.0. Map of documents: [[index]].

## Language

English. Header field names and enum values stay in English; titles, summaries and body text are English too.

## Profile

`lite`: README, index, rules file, vision, architecture, CHANGELOG and AI assistant pointers. ADRs, plans, ideas, references and guides are added when there is real material for them.

## Layout

| Role | Path |
|---|---|
| Rules file | `docs/_rules.md` |
| Index | `docs/_index.md` |
| Audit folder | `docs/_audit/` |
| Archive folder | `docs/archive/` |
| Concept layer (vision) | `docs/overview/` |
| Structure layer (architecture) | `docs/architecture/` |
| Operations layer (changelog) | `CHANGELOG.md` |
| AI assistant layer | `CLAUDE.md` |

## Tags

Every file carries at least one area tag. A new tag is added here first.

| Tag | Used for |
|---|---|
| `docs` | Index, rules file, changelog and other service files |
| `overview` | Vision and other concept documents |
| `architecture` | Structure of the code |

## Staleness

90 days. A document with `status: active` older than that is a `stale` candidate when the code it covers changed since (git commits after `updated` touching the paths in its `covers` field). Without `covers` only age counts, and the finding is "needs review".

## AI rules

1. Looking for a document: open the index (`docs/_index.md`), pick by row (id, type, status, quality, gist), then read the file's header and TL;DR (first ~15 lines). Open the whole file only if needed.
2. Creating a document: take the template for its type, fill the header (id, title, type, summary, status: draft, quality: unrated, tags, updated), add at least one link of the form `[[id]]` and a row in the index.
3. Changing a document: update updated when the body changes, and status if it changes; if the substance changes, update summary and the index, and set quality back to unrated.
4. Do not delete documents. Set outdated ones to archived and move them to the archive folder (`docs/archive/`).
5. Add a new tag to this file's tag vocabulary first.
6. Allowed status values: draft, active, done, stable, stale, superseded, archived. Allowed quality values: unrated, strong, adequate, weak, rewrite. Do not invent your own.

## Required docs

| Document | Path |
|---|---|
| README | `README.md` |
| Index | `docs/_index.md` |
| Rules file | `docs/_rules.md` |
| Vision | `docs/overview/vision.md` |
| Architecture | `docs/architecture/overview.md` |
| Changelog | `CHANGELOG.md` |
| AI assistant pointer | `CLAUDE.md` |

Documents with a `<slug>` (ADR, plan, idea, reference, guide) are not required: none yet.
