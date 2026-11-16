# Conventions

Rules that keep the repo consistent as it grows. Commit message rules are in [commits.md](commits.md).

## Folder structure

- Top-level folders are skill areas, numbered in steps of 10 (`10_`, `20_`, ...).
- Inside a skill area, group resources by subtopic once there are three or more (for example `60_machine_learning/classical_ml/`).
- Do not create empty folders ahead of time. A placeholder gets a one-line README so Git tracks it.

## Naming

- snake_case for folders and files: `hash_table_with_tdd`, `01_dom_selection`.
- No spaces, ampersands, or mixed case in names. The only exceptions are `README.md` and `LICENSE`.
- File extensions are lowercase: `README.md`, not `README.MD`.
- Number things that have an order (`01_...`): chapters, exercises, lessons. Use two digits.
- Roman numerals in names stay lowercase: `0511_game_play_analysis_i`.
- LeetCode: one folder per problem, named with the four-digit problem number plus slug (`0175_combine_two_tables/`). The submission goes inside as `sub.sql` or `sub.py`, with a `main.py` or notes alongside if useful.

## Where things go

| Item | Location |
|---|---|
| Book or course notes | Skill folder of the topic it mostly covers |
| Book exercises | Inside that book's folder |
| Capstone from a book | In the book's folder; promote to `99_projects` once it grows well beyond the book |
| Pure theory notes (statistics, linear algebra) | `20_math_and_stats`; other areas link to them |

## Reference material

Upstream material that is not mine (course repos, book files, downloaded PDFs) goes in `reference/` inside the resource folder. Keep it as downloaded: the naming rules, README rules, and formatting checks do not apply to it. My own work sits next to `reference/`, never inside it.

## Inside a resource folder

Not every resource has every folder. Create one when there is something to put in it.

Reading-based resources (books): numbered chapter notes, with images next to the notes that use them.

```
resource_name/
├── README.md
├── 01_chapter_name/
│   ├── 01_chapter_name.md
│   └── images/
├── 02_chapter_name/
└── reference/
```

Course-based resources (exercises and notebooks):

```
resource_name/
├── README.md
├── notebooks/        # my exercises and solutions, numbered to match the lessons
├── reference/
├── pyproject.toml
└── uv.lock
```

Code-based resources (implementations, tools):

```
resource_name/
├── README.md
├── src/
├── notebooks/
├── tests/
├── reference/
├── pyproject.toml
└── uv.lock
```

Use `notebooks/` (plural) everywhere.

## Where READMEs go

- Root and `00_meta`: always.
- Each top-level skill folder: always (scope, contents, `See also`).
- Each resource or project folder: always (source, progress, takeaways). A README inside `reference/` belongs to the upstream project and does not count.
- Mid-level grouping folders, organizing subfolders (`notebooks/`, `src/`, `reference/`), and individual problem folders: skip.
- Placeholder folders: a one-line README, so Git tracks them.

## Resource README template

```markdown
# Title

- Source: author / link
- Status: in progress (ch. X of Y)

## Progress
- [x] Ch 1
- [ ] Ch 2

## Key takeaways
- ...

## See also
- [Related notes](../../path/to/file.md)
```

## Cross-links

Never copy files into two places. Keep the content in its home folder and link to it with a relative path from the file containing the link:

```markdown
## See also
- Stream processing notes: [DDIA ch. 11](../50_data_engineering/systems_and_architecture/ddia/ch11_stream_processing.md)
```

`../` means "go up one folder." If a resource touches several areas, list it under each in the role map in [README.md](README.md), but keep its files in one place.

## Git hygiene

- Generated and local files stay out of Git: `__marimo__/`, logs, local databases (`*.duckdb`), caches, virtual environments, and stray binaries. Add them to `.gitignore`.
- Large or personal data files are ignored or kept in a `data/` folder.
- Never commit credentials, tokens, or real user data.
- Each code project has its own `pyproject.toml` and `uv.lock`. Shared lint and format settings live in the root `ruff.toml`.

## Habits

- Update the progress checklist whenever you finish a chapter; it doubles as the learning log.
- Keep READMEs short. If one is not being maintained, the folder probably does not need it.
- Rename in its own commit, separate from content edits, so Git can follow the history, and fix links afterward. git mv is optional, except for case-only renames (README.MD to README.md).
