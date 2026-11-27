# Document quality rating

Rate each document on six criteria from 0 to 2. The sum gives the total (0–12).

| Criterion | 0 | 1 | 2 |
|---|---|---|---|
| **Header and structure** | No header | Header incomplete or template broken | Header and template fully followed |
| **Completeness** | Stub or empty | Key parts present, gaps noticeable | Covers its topic fully |
| **Accuracy and currency** | A statement the reader would act on contradicts the code or reality (wrong command, path, port, endpoint) | Wording outdated, or not checked | Checked against code or facts, date fresh |
| **Clarity** | Incomprehensible without the author | Understandable with effort, a lot of filler | Short, unambiguous, examples where needed |
| **Connectedness** | No links, orphan | Has links, but incomplete or broken | Incoming and outgoing links, all working |
| **One type, one size** | Mixed types or over 500 lines | Minor mixing or 300–500 lines | Clean type, up to 300 lines |

## Converting the sum to `quality`

| Sum | quality |
|---|---|
| 11–12 | `strong` |
| 8–10 | `adequate` |
| 4–7 | `weak` |
| 0–3 | `rewrite` |

If «Accuracy» is 0, the maximum is `weak`, regardless of the sum.

## Rating rules

- Check accuracy against code or facts, not by impression. If it cannot be checked, give 1 and say so in the report.
- For each `weak` and `rewrite`, write one line with the reason and what exactly to fix.
- An empty template from `init` is not rated: `quality: unrated`.
- Non-Markdown documents (`.rst`, `.txt`, `.docx`, `.pdf`) are outside the header system too: give the «Header and structure» criterion 2 (not applicable) and rate the other five criteria normally. A Markdown file that merely lacks a header (including `CHANGELOG.md`) gets 0.
- Files exempt from link rules (roots, archived files, audit notes; `standard.md` §4) get 2 for «Connectedness».
- README and AI assistant files are outside the header system (`standard.md` §4): a missing header is not penalized. For the «Header and structure» criterion give 2 if the README links to the index, otherwise 1. Count the «Connectedness» criterion for them by outgoing links.

## Project summary

The audit report contains:
- distribution of `quality` and `status` (table);
- list of `weak`/`rewrite` in descending importance (importance: types `vision`, `architecture`, `adr`, `rules` rank above the rest);
- missing documents of the required set;
- structural violations: files without a header, broken links, orphans, duplicates, mixed types, files over 300 lines.
