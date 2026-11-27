# Document templates

Fill the header per `frontmatter.md`. Below is only the body. A new file gets `status: draft`, `quality: unrated`.

`[[id]]` and `[[adr-…]]` in templates are placeholders for links. In the finished file substitute real ids or remove the brackets in the heading («Used in»); a literal `[[id]]` must not remain in the text.

Templates are given in English. For a project in another language, translate the section headings; keep order and meaning (rules in `standard.md` §6).

## vision
```
# Vision
> TL;DR: …
## Why the project exists
## For whom
## What counts as success
## What makes it special
```

## scope
```
# Scope
> TL;DR: …
## Goals
## Non-goals
## Anti-goals (what counts as failure even if it technically works)
```

## glossary
```
# Glossary
> TL;DR: …
| Term | Meaning | Used in ([[id]]) |
```

## architecture
```
# Architecture
> TL;DR: …
## Parts and their roles
## Connections and data flows
## Boundaries and constraints
## Related decisions ([[adr-…]])
```

## adr
```
# ADR-NNNN: decision in one line
> TL;DR: …
## Status  (proposed | accepted | superseded)
## Context
## Decision
## Consequences
## Rejected alternatives and why
```
The status in the body is the fate of the decision. `status` in the header is the document lifecycle. They are independent: a new ADR may be `status: draft` and «proposed» in the body.

## roadmap
```
# Roadmap
> TL;DR: …
| Stage | Goal | Status | Plan ([[id]]) |
```

## plan
```
# Plan: name
> TL;DR: …
## Goal and done criterion
## Steps (checkboxes)
## Risks
## Related ([[id]])
```

## idea
```
# Idea: name
> TL;DR: …
## Essence
## Why
## Open questions
## What will decide the idea's fate
```
A list of small ideas may live in one `idea` file (one section per idea); do not split it into stub files.

## reference
```
# Reference: name
> TL;DR: …
(facts only: tables, signatures, values. No explanations or instructions)
```

## howto
```
# How to: do X
> TL;DR: …
## When to use
## Steps (numbered)
## How to verify the result
## If it did not work
```

## tutorial
```
# Tutorial: topic
> TL;DR: …
## What you will have at the end
## Steps with a check after each
```

## runbook
```
# Runbook: failure X
> TL;DR: …
## Symptoms
## Diagnosis (in order)
## Fix
## Escalation (to whom and when)
```

## changelog
```
# Changelog
> TL;DR: …
## [Unreleased]
### Added
```
Keep a Changelog format: sections `Added`, `Changed`, `Fixed`, `Removed`, `Security` under versions or `Unreleased`. Do not create empty subsections, add them as entries appear. A version known only from a manifest may get a bare `## [x.y.z]` section with a `TODO`.

## note (audit report, plan, verify result, maintain report)
```
# <Audit report | Plan | Verify result | Maintain report>: date
> TL;DR: …
## Summary
## Findings or actions (table)
## Risks and open questions
## Next step
```
Header: `type: note`, `status: draft`; a plan also has `approved_stages: []` (stage numbers 1–3 that the user approved). Audit and maintain reports hold the per-file table; a plan holds the action table from the `plan` skill (`restructure` adds a "done" column or an execution log); a verify result holds both queries, the opened-files lists and the decision.

## contributing
```
# How to work on the project
> TL;DR: …
## Environment
## Code and commit rules
## Change process
## Documentation rules → [[rules]]
```

## index (docs/_index.md)
```
# Documentation index
> TL;DR: map of documents. Start here, open a file in full only when necessary.
## <Section>
| id | Title | type | status | quality | Summary |
```
Rows are assembled from headers. Section order: «Root» first, then the folder sections in the order of the layout in `standard.md` §3, «Service» last. Rules:
- In the `id` column write `[[id]]`, so the index provides incoming links. The `Title` column is a relative link to the file, so the index is clickable on GitHub.
- A file directly in the docs root (not in a folder) goes into the section of its layer (Guides, Reference, …). Non-Markdown documents appear as plain rows (`| — | [name](path) | — | — | — | summary |`) in the section of the folder they live in.
- Sections: by folder, plus «Root» (CHANGELOG, CONTRIBUTING) and «Service» (rules, audit reports). The index does not list itself.
- A README without a header sits in «Root» as a plain row `| — | [README](../README.md) | — | — | — | summary |`, without `[[id]]` and without type/status/quality.
- New rows are added at the end of their section; the order of existing rows does not change.
- Do not write an empty folder section; a section appears with its first file.
- Size: if the index would exceed ~300 lines, the root index becomes a map of folder indexes (`<folder>/_index.md`, same table format, `type: index`) and the rows move into them.

## rules (docs/_rules.md)
```
# Documentation system rules
> TL;DR: …
## Language
## Profile
## Layout
| Role | Path |
| Rules file | … |
| Index | … |
| Audit folder | … |
| Archive folder | … |
(then one row "standard layer → project folder" for each other layer that exists in the project, even at standard paths)
## Tags
## Staleness
## AI rules
## Required docs
```
In a project in another language the headings are translated and the English key stays in parentheses (`standard.md` §6); in an English project the heading equals the key.
- «Language»: the project's document language.
- «Profile»: `lite` or `full` (`standard.md` §2).
- «Layout»: the four anchor roles are mandatory, even if the paths are standard. Other layers that exist in the project are listed, one row each.
- «Tags»: vocabulary of allowed tags. The starting vocabulary is the tags actually used in the created files. The area tag comes from the layer (`overview`, `architecture`, `decisions`, …) or from a project module; for the index, rules file, changelog and other service files `docs`.
- «Staleness»: default 90 days with active code change.
- «AI rules»: the block from `agent-pointer.md` with paths substituted.
- «Required docs»: the documents of the project's profile (`standard.md` §2) with real paths; mark documents not yet created as «none». Documents that belong only to the other profile are not listed.
- In the TL;DR or first paragraph: a link to the plugin (https://github.com/el1ster/docs-system) and the standard version (stated at the top of `standard.md`).
