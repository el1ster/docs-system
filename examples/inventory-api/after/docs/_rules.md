---
id: rules
title: Documentation system rules
type: rules
summary: Rules of the documentation system of inventory-api - language, profile, layout, tags, staleness, rules for AI assistants, required documents.
status: active
quality: unrated
tags: [docs]
links: [index]
updated: 2026-11-27
---

# Documentation system rules

> TL;DR: How the documentation of inventory-api is organised and what an AI assistant must do with it. Based on the [docs-system plugin](https://github.com/el1ster/docs-system), standard version 0.3.0. Look documents up through [[index]].

## Language
English.

## Profile
`lite`.

## Layout

| Role | Path |
|---|---|
| Rules file | `docs/_rules.md` |
| Index | `docs/_index.md` |
| Audit folder | `docs/_audit/` |
| Archive folder | `docs/archive/` |
| Architecture | `docs/architecture/` |
| Decisions | `docs/decisions/` |
| Reference | `docs/api.md` (stays here: a docs-site `slug` and links from README and the setup guide depend on the path) |
| Guides | `docs/guides/`; exception: `docs/setup.md` stays in the docs root (CI `.github/workflows/docs.yml` runs `test -f docs/setup.md`) |
| Ideas | `docs/ideas/` |

## Tags
Allowed tags: `docs`, `audit`, `architecture`, `decisions`, `guides`, `ideas`, `reference`.
`docs/api.md` keeps its foreign front matter keys (`title`, `sidebar_position`, `slug`, `tags: [reference]`) untouched; no foreign key conflicts with a system field in meaning, so no mapping is needed. Its `tags` therefore carry no `api` area tag until the owner decides to change the foreign key.

## Staleness
90 days, with active code change (a commit touching the `covers` paths after `updated`).

## AI rules
1. Looking for a document: open the index (`docs/_index.md`), pick by row (id, type, status, quality, gist), then read the file's header and TL;DR (first ~15 lines). Open the whole file only if needed.
2. Creating a document: take the template for its type, fill the header (id, title, type, summary, status: draft, quality: unrated, tags, updated), add at least one link of the form `[[id]]` and a row in the index.
3. Changing a document: update updated when the body changes, and status if it changes; if the substance changes, update summary and the index, and set quality back to unrated.
4. Do not delete documents. Set outdated ones to archived and move them to the archive folder (`docs/archive/`).
5. Add a new tag to this file's tag vocabulary first.
6. Allowed status values: draft, active, done, stable, stale, superseded, archived. Allowed quality values: unrated, strong, adequate, weak, rewrite. Do not invent your own.

## Required docs
Profile `lite`:

| Document | Path |
|---|---|
| README | `README.md` |
| Documentation index | `docs/_index.md` |
| Rules file | `docs/_rules.md` |
| Vision | none (planned in stage 3 of the restructuring plan) |
| Architecture | `docs/architecture/overview.md` |
| CHANGELOG | `CHANGELOG.md` |
| AI assistant pointer | `AGENTS.md` |
