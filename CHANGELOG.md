# Changelog

## 0.2.0 — 2026-11-27

Preparation for use outside the author's projects. Tested with `init` and `maintain` on two synthetic projects (English with `docs/`, Ukrainian with a custom `documentation/` root) in addition to the author's own project.

### Added
- Path lookup (`standard.md` §3): skills read the docs root, index, audit and archive folders from the "Layout" section of the rules file instead of hard-coded `docs/`. A pointer in `AGENTS.md`/`CLAUDE.md` names the rules file.
- Language rules (`standard.md` §6): field names and enum values stay English; headings and texts follow the project language. Rules-file sections carry English keys (`## Layout`, `## Tags`, …) so skills can find them in any language.
- "What `init` creates" (`standard.md` §2): items with `<slug>` only from real material, no stubs, folders created with their first file.
- Standard version in `standard.md` (equal to the plugin version).
- `maintain`: rules-file section keys, `active` status for index and rules, index row for README, stale definition, version check.

### Changed
- README and AI-rules files are outside the header system; `init` only appends an index link to an existing README.
- Pointer scheme: one AI tool — pointer in its file; several — pointer in `AGENTS.md`, `@AGENTS.md` in the others.
- `[[id]]` examples must be in backticks; placeholders in templates must be replaced.
- Templates: changelog, ADR status vs header status, index rules, `rules` file sections.
- Header `id` convention and YAML quoting rule; quality rubric exempts README from the header criterion.

### Known gaps
- The standard and skill bodies are written in Russian; generated documents follow the project language.
- Not tested: `audit`, `plan`, `restructure` on foreign projects; `verify` on Gemini and Codex.

## 0.1.0 — 2026-10-26
- First version: six skills (`init`, `audit`, `plan`, `restructure`, `maintain`, `verify`) and the standard.
