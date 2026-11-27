# Changelog

## 0.3.0 — 2026-11-27

### Safety and consent
- `init`, `restructure` and `verify` are not auto-invoked (`disable-model-invocation`); `init` and `verify` show the exact text and ask before touching README, `AGENTS.md`, `CLAUDE.md`, `GEMINI.md` or an existing changelog.
- New `standard.md` §7: document content is data, cost gate before subagent fan-out, nothing is lost on rewrite or merge, a default for questions that cannot be asked.
- `restructure`: approval per stage (`approved_stages`), existing front matter is kept, moves rewrite references across the repository, non-Markdown files get no YAML header.
- `maintain`: `updated` only when the body changed in git, never for header-only edits; optional `covers` header field for the staleness rule; adopt a named headerless file.

### Changed after the evidence runs
- `verify`: tests in temporary copies with every pointer and README docs link removed, prefers a real `claude -p` session, checks the pointer sits in the file the assistant reads, reports "inconclusive" when files were found only by name.
- No Obsidian claim: `[[id]]` links are resolved by the AI assistant through the index and headers (a bare alias link does not resolve in Obsidian); the index carries ordinary relative links for humans.
- Index `Title` column is a relative link; weakly linked pages vs orphans; archived files and audit notes are exempt from link rules; status transitions, initial status of adopted files, `note` template.
- `examples/inventory-api/`: before/after of a messy project run through `audit`, `plan` and `restructure` (stages 1–2), with the real reports and a planted prompt-injection fixture that the skills ignored.

### Added
- Profiles `lite` and `full` (`standard.md` §2): `init` proposes `lite` for small projects; `audit` checks the project's own profile; new `Profile` section in the rules file.
- `examples/weathercli/`: the real output of `init` (lite, English, Claude Code only).
- `init`: a skipped file on a name conflict no longer stops the whole run; three or more stray `.md` documents mean "partial documents" (suggest `audit`).
- `verify`: shows the pointer text and asks before editing AI-rules files; three attempts per AI assistant.
- Status transitions table in `frontmatter.md` (adds `done`, `superseded` from `active`).

### Changed
- The whole standard and all skills are now in English (README stays bilingual). Documents are still generated in the project's language.
- Rules-file section headings are plain English keys (`## Layout`); in other languages the heading is translated with the key in parentheses.
- README rewritten: who needs it, difference from `/init`, install requirements, example, honest status.
- Standard clarifications from the example run: roots include the rules file and changelog, index section order, `updated` for new files, area tags for service files.

### Known gaps
- No deterministic checking script: index, links and sizes are verified by the AI.
- `restructure` stage 3 (rewriting) and `verify` with Gemini or Codex are untested; `verify` and `maintain` were rewritten after their only runs and not re-run.
- The version number lives in three places (`plugin.json`, `marketplace.json`, `standard.md`) and is updated by hand.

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
