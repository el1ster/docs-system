# AI rules and visibility check

## «AI rules» block (goes into the rules file, default `docs/_rules.md`)

Paths in the block are taken from the «Layout» section of the same file. When creating it, replace each "(path in the Layout section)" hint with the project's real path and substitute the project's real paths and translate the text into the project language; if that language is not English, translate the heading too and add the key to it: `## Правила для нейросети (AI rules)`. An example `[[id]]` link in the block text is always in backticks, so the link check does not count it as broken.

```
## AI rules
1. Looking for a document: open the index (path in the Layout section), pick by row (id, type, status, quality, gist), then read the file's header and TL;DR (first ~15 lines). Open the whole file only if needed.
2. Creating a document: take the template for its type, fill the header (id, title, type, summary, status: draft, quality: unrated, tags, updated), add at least one link of the form `[[id]]` and a row in the index.
3. Changing a document: update updated when the body changes, and status if it changes; if the substance changes, update summary and the index, and set quality back to unrated.
4. Do not delete documents. Set outdated ones to archived and move them to the archive folder (path in the Layout section).
5. Add a new tag to this file's tag vocabulary first.
6. Allowed status values: draft, active, done, stable, stale, superseded, archived. Allowed quality values: unrated, strong, adequate, weak, rewrite. Do not invent your own.
```

## Pointer for AI assistant rules files

Rules must not be copied: copies drift apart. Only a short pointer is added to the AI assistant's rules file (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, etc.). Substitute the real path to the project's rules file (default `docs/_rules.md`) and write it in the project language:

```
## Documentation
Before answering questions about this project's design, decisions or status, or before changing its behavior, read <path to rules file> and look things up through the index named in its Layout section. After changing behavior, update the affected documents.
```

If the layout is non-standard (a different docs root instead of `docs/`), a pointer with the path is mandatory: skills find the rules file by it.

Put the pointer in the file that the specific AI assistant reads:

| AI assistant | File |
|---|---|
| Claude Code | `CLAUDE.md` (may contain `@AGENTS.md`) |
| Codex and most agents | `AGENTS.md` |
| Gemini CLI / Antigravity | `GEMINI.md` |
| Cursor | `.cursor/rules/*.mdc` or `AGENTS.md` |

**One AI assistant:** the pointer goes in its file. **Several:** the pointer goes only in `AGENTS.md`, and `CLAUDE.md` and `GEMINI.md` contain the single line `@AGENTS.md` (Claude Code and Gemini CLI pull the file in by such a line). If the needed file does not exist, create it with just that line (for one assistant: the file of the assistant the user named, or of the assistant doing the setup if none was named, i.e. `CLAUDE.md` in Claude Code and `AGENTS.md` otherwise); if it exists, append without changing what is there. For a tool that does not support `@` import, write the plain phrase "Rules: see AGENTS.md" instead of the line.

A file created only for the pointer will be nearly empty. Tell the user so: they will add the project description to it themselves.

Keep the rules file short: only what cannot be derived from code.

## Visibility check

The protocol lives in the `verify` skill (`skills/verify/SKILL.md`): tests in temporary pointer-free copies with realistic tasks, evidence from the tool log, and a decision on whether a pointer is needed. This file defines only the pointer and the AI rules block above.
