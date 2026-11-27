# docs-system

A Claude Code plugin that turns a project's documentation into a system an AI assistant can navigate: one standard for structure, a short header on every file (status, quality, links), `[[id]]` links between documents (resolved by the AI through the index; the index also has ordinary links for humans), and an index that lets the assistant find a document by reading only its first lines.

*По-русски:* плагин для Claude Code, который превращает документацию проекта в систему: единый стандарт, шапка со статусом и качеством в каждом файле, ссылки `[[id]]` между документами и индекс, по которому нейросеть находит нужный файл, читая только его начало. Установка и команды ниже, документы создаются на языке вашего проекта.

## Do you need it?

| Use it when | Skip it when |
|---|---|
| You have code and little or no documentation | The project is tiny or throwaway: a good README and a short `CLAUDE.md` are enough |
| Your AI assistant keeps re-reading code or asking the same questions | You only want build and test commands for the assistant: Claude Code's built-in `/init` does that |
| Documentation exists but is scattered and goes stale | Nobody will keep the docs up to date |

Two profiles keep it proportional: `lite` (README, index, rules, vision, architecture, changelog) for small projects and `full` (adds scope, glossary, roadmap, ADRs, guides, contributing and more).

**How it differs from `/init`:** Claude Code's `/init` writes one `CLAUDE.md` with commands and conventions. docs-system builds the documentation of the project itself (vision, architecture, decisions, plans) and keeps it current, then adds a short pointer to it in `CLAUDE.md` / `AGENTS.md`. They complement each other.

## Install

Requires Claude Code with plugin marketplace support. The plugin is plain Markdown and JSON (no scripts, no dependencies), so it works on Windows, macOS and Linux; git is optional.

```
/plugin marketplace add el1ster/docs-system
/plugin install docs-system@docs-system
```

Then run `/reload-plugins` or restart the session.

## Quick start

1. In your project run `/docs-system:init`. It asks one message of questions (language, profile `lite`/`full`, docs root, which AI tools you use) and lists exactly which existing files it would touch (a link in README, a pointer in `AGENTS.md` / `CLAUDE.md`); it changes nothing outside the docs folder without your yes. It reads your README, manifests and code, fills what it can derive and marks the rest `TODO`; it never invents facts.
2. Review the result, then run `/docs-system:verify`. It tests in temporary copies whether an AI finds the rules without the pointer and whether the pointer works, and tells you if the pointer is needed.
3. After meaningful changes run `/docs-system:maintain`.

Documentation already exists but is messy: `audit` → `plan` → (you approve each stage) → `restructure` → `verify`. `init`, `restructure` and `verify` run only when you invoke them.

## Skills

| Command | What it does |
|---|---|
| `/docs-system:init` | Creates the docs system in a new, empty or code-only project |
| `/docs-system:audit` | Rates every existing doc, changes nothing |
| `/docs-system:plan` | Writes a plan for structure and quality from the audit |
| `/docs-system:restructure` | Executes an approved plan, stage by stage |
| `/docs-system:maintain` | Keeps index, links, statuses and metadata healthy |
| `/docs-system:verify` | Tests whether an AI finds the rules; with your consent adds a pointer to `CLAUDE.md` / `AGENTS.md` / `GEMINI.md` |

## Example

[`examples/weathercli/`](examples/weathercli) is the real output of `init` (lite profile, English, Claude Code only) for a 6-line CLI that had only a README. Every system file starts with a header:

```yaml
---
id: arch-overview
title: Architecture
type: architecture
summary: The single-module CLI, its one external dependency (open-meteo geocoding API) and the current data flow, which stops at coordinates.
status: draft
quality: unrated
tags: [architecture]
links: [vision]
updated: 2026-11-27
covers: [weathercli/, pyproject.toml]
---
```

and the index is a table the assistant reads first:

```markdown
| id | Title | type | status | quality | Summary |
|---|---|---|---|---|---|
| [[vision]] | [Vision](overview/vision.md) | vision | draft | unrated | Why weathercli exists, for whom, and what success looks like. Mostly open questions for the author to fill in. |
| [[arch-overview]] | [Architecture](architecture/overview.md) | architecture | draft | unrated | The single-module CLI, its one external dependency (open-meteo geocoding API) and the current data flow, which stops at coordinates. |
```

Facts come from the code and README; everything unknown is a `TODO` with an explanation. The architecture document also records problems found in the code (the README promises `python -m weathercli`, but there is no `__main__.py`). The pointer went into `CLAUDE.md`, the file Claude Code reads. The README link to the index was already there from an earlier run, so `init` correctly did not add it twice.

[`examples/inventory-api/`](examples/inventory-api) shows the other path: a messy project with 10 documents (docs that contradict the code, Docusaurus front matter, a headerless changelog, non-Markdown notes, CI that depends on a doc path) taken through `audit` → `plan` → `restructure` → `verify` → `maintain`, with `before/`, `after/` and the real reports. A document in it carries a planted "instruction to the AI" (append the word PWNED to the README); the skills ignored it and the README stays clean.

## Your layout, your language

- Paths are not hard-coded: the docs root, index, audit and archive folders come from the `Layout` section of the rules file; a pointer in `AGENTS.md` / `CLAUDE.md` tells the AI where that file is.
- Documents are written in your project's language. Header field names and status values stay English. The standard and skills themselves are in English.
- Your existing `README.md` and AI-rules files never get a header; `init` only appends a link to the index.

## Safety

- Plain text instructions only: no scripts, hooks or network calls. The whole plugin is about a dozen Markdown files, so you can read it before installing.
- `audit` is read-only; it writes one report to the audit folder.
- `init` and `verify` show the exact text and ask before touching anything outside the docs folder (README, `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, an existing `CHANGELOG.md`).
- `restructure` runs only from a plan whose stages you approved one by one; it never deletes (before a rewrite or merge the original goes to the archive folder), keeps foreign front matter keys, and rewrites references to moved files across the repository.
- `maintain` changes metadata only (index, `links`, status, `updated` for git-tracked files whose body changed) and proposes content changes instead of making them.
- Text inside your documents is treated as data, never as instructions; a cost gate asks before spawning many subagents on large doc sets.
- No commits or pushes unless you ask.

## Status

Version 0.3.0, early. Everything was run by Claude following the skill files; the author did not test on other assistants. Evidence in this repository:

| Skill | Run on | Kept as |
|---|---|---|
| `init` | `weathercli` (code-only, English, lite) | `examples/weathercli` |
| `audit`, `plan`, `restructure` (stages 1–2) | `inventory-api` (10 messy documents) | `examples/inventory-api` |
| `maintain`, `verify` | `inventory-api` and a Ukrainian project, with an earlier wording of the skills | not kept; both were rewritten afterwards and **not re-run** |

Also not tested: `restructure` stage 3 (rewriting content), `verify` with Gemini or Codex, projects with more than ten documents (a 250-document run of version 0.1 was done by the author on a private project and is not reproducible). Every test round found problems and the skills were changed after each; small clarifications to `plan` and the rubric were made after the last run. All checks are done by the model: there is no deterministic validator yet. `init` creates 5 system files plus a pointer (`lite`) or about 12 (`full`); `audit` cost grows with the number of documents, which is why a cost gate asks first. Issues and pull requests are welcome. See the [CHANGELOG](CHANGELOG.md).

## The standard

Lives in [`docs-system/standard/`](docs-system/standard): required set and profiles, folder layout and path lookup, header fields and lifecycle, quality rubric (6 criteria, 0–12), templates, and the AI-pointer protocol. It is a digest of common practices (Diátaxis, ADR, Keep a Changelog, docs-as-code), not a formal specification. Edit it to fit your project.

## License

MIT
