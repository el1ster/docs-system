# Document header

Every file of the system starts with a YAML header. The AI assistant reads the header and TL;DR, and the rest only if needed.

```yaml
---
id: arch-overview            # permanent, unique, does not change on rename
title: Architecture overview
type: architecture           # see the list of types in standard.md
summary: What parts the system consists of and how they are connected.   # up to 200 characters
status: active               # lifecycle
quality: adequate            # quality
tags: [architecture, core]
links: [vision, adr-0003-storage]   # ids of related files
updated: 2026-10-27
review_by: 2027-01-27        # optional
covers: [src/storage/]       # optional: code paths this document describes
---
```

`id`: lowercase Latin letters, digits and hyphen, unique in the project. A type prefix is desirable (`adr-0003-storage`, `plan-launch`, `ref-cli`) but not required. Any header value containing `: ` (a `title`, a `summary`) is quoted, for example `title: "ADR-0001: …"`.

Required fields: `id`, `title`, `type`, `summary`, `status`, `quality`, `tags`, `updated`. Optional: `links`, `review_by`, `covers` (code paths the document describes; used by the staleness rule in `standard.md` §5). For `adr`, `supersedes` / `superseded_by` are added. For plans (`type: note`) `approved_stages` is added (see `templates.md`, `note`).

A file that already has front matter from a site generator or another tool keeps its foreign keys; the system fields are added next to them. When a foreign `title` differs from the level-1 heading, keep both: the H1 = `title` rule applies to files the system creates. When a foreign key has the name of a system field but another meaning or an invalid value (`status: accepted`, `type: post`, `date`), keep the foreign key untouched, do not write the system field, and record the mapping in the plan and in the rules file; the index shows the foreign value in the matching column.

**Initial status of an existing file that gets a header:** `active` if the audit found it accurate and current, `stale` if it is probably outdated, otherwise `draft`; a document replaced by another is `superseded` or `archived`. New files created by `init` are `draft`. **`updated` of an existing file:** the date of its last change in git (`git log -1`), or the file's modification date outside git.

## status (lifecycle)

| Value | Meaning |
|---|---|
| `draft` | Draft, content not confirmed |
| `active` | Current, in work or in use |
| `done` | Completed (plan, implemented idea). Kept as history |
| `stable` | Approved, changes rarely |
| `stale` | Possibly outdated, needs review |
| `superseded` | Replaced by another document (set `superseded_by`) |
| `archived` | In the archive folder (default `docs/archive/`), history only |

Allowed transitions:

| From | To |
|---|---|
| `draft` | `active` |
| `active` | `stable`, `stale`, `done`, `superseded` |
| `stable` | `stale`, `superseded` |
| `stale` | `active`, `superseded`, `archived` |
| `done` | `archived` |
| any status | `archived` |

Plans and ideas normally end in `done`. A replaced ADR goes `active` or `stable` → `superseded`.

## quality (quality)

| Value | Meaning |
|---|---|
| `unrated` | Not rated |
| `strong` | Complete, accurate, follows the template, usable as a model |
| `adequate` | Fit for use, minor gaps |
| `weak` | Exists but incomplete, inaccurate or breaks the template: queue for rework |
| `rewrite` | Easier to rewrite than to fix |

Rating criteria are in `quality-rubric.md`. The rating is set by the audit or the author, who records the reason for `weak` and `rewrite` in the audit folder. The rating is a snapshot: see `standard.md` §5 for what happens after later edits.

## tags

- Lowercase, Latin, hyphenated, 1–5 per file.
- The tag vocabulary is kept in the rules file («Tags» section): a new tag is added there first.
- At least one area tag is required (for example `core`, `api`, `ops`); a work-type tag is optional (`idea`, `risk`, `todo`).

## Links

- In text: `[[id]]` or `[[id|label]]`; they are resolved by the AI assistant (id → file via the index and headers). Obsidian and GitHub do not resolve them unless the file name equals the id; the index therefore also carries ordinary relative links.
- In the `links` header field: the main relations, so the AI assistant can follow them without reading the body.
- A broken link (id not found) is a violation; the audit records it.

## TL;DR after the header

```
# Heading

> TL;DR: one to three lines, what this is and when to open it.
```
