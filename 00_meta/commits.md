# Commit Message Guidelines (Conventional Commits)

To keep this monorepo's history clean, organized, and easy to read, we follow the **Conventional Commits** specification. This makes it easy to track what changed, why, and which project was affected at a glance.

## Format

Every commit message must follow this structure:

```text
<type>(<area>-<project>): <short description in imperative mood>
```

- **`type`**: The category of change (study progress, correction, notes, formatting, etc.).
- **`area-project`** *(scope)*: The skill area, then the project inside it, joined by a hyphen.
- **`description`**: A concise explanation of the change, written in the **imperative mood**.

Keep the whole first line under 72 characters, start the description in lowercase, and do not end it with a period.

## Scope

The scope has two levels: a short **area code** for the top-level skill folder, and a short **project alias** for the resource folder inside it.

### Area codes

| Folder | Area code |
| :--- | :--- |
| `00_meta` | `meta` |
| `10_programming` | `prog` |
| `20_math_and_stats` | `math` |
| `30_algo_and_ds` | `algo` |
| `40_data_analysis` | `da` |
| `50_data_engineering` | `de` |
| `60_machine_learning` | `ml` |
| `70_experimentation_and_causal` | `exp` |
| `80_mlops_and_cloud` | `mlops` |
| `90_visualization_and_bi` | `viz` |
| Root files, or the whole repo | `repo` |

### Project aliases

| Folder | Scope |
| :--- | :--- |
| `10_programming/python/30_days_of_python` | `prog-py30` |
| `10_programming/python/exploring_libraries` | `prog-libs` |
| `10_programming/python/python_clean_code` | `prog-cleancode` |
| `10_programming/sql/leetcode` | `prog-sql` |
| `10_programming/shell_and_git/the_missing_semester_of_your_cs_education` | `prog-miss` |
| `20_math_and_stats/mathematics_for_machine_learning` | `math-mml` |
| `20_math_and_stats/svd_image_compression` | `math-svd` |
| `20_math_and_stats/think_stats` | `math-tst` |
| `30_algo_and_ds/hash_table_with_tdd` | `algo-hashtable` |
| `30_algo_and_ds/leetcode` | `algo-leetcode` |
| `50_data_engineering/warehousing/the_data_warehouse_toolkit` | `de-dwtk` |
| `60_machine_learning/classical_ml/hands_on_ml_pytorch` | `ml-homlp` |
| `60_machine_learning/deep_learning/fastai_practical_deep_learning` | `ml-fastai` |
| `60_machine_learning/nlp_and_llm/huggingface_course` | `ml-hf` |
| `70_experimentation_and_causal/design_of_experiments/design_and_analysis_of_experiment` | `exp-dae` |
| `80_mlops_and_cloud/devops/90_days_of_devops` | `mlops-devops` |
| `80_mlops_and_cloud/ml_platforms/azure_databricks_mlops_mlflow` | `mlops-azure` |
| `90_visualization_and_bi/d3_js` | `viz-d3` |
| `90_visualization_and_bi/power_bi_rest_api` | `viz-pbi` |

### Rules

- **One resource or project:** use `area-project`, for example `feat(ml-homlp): complete chapter 5`.
- **A whole skill area:** use the area code alone, for example `docs(de): add area readme`.
- **Meta or repo-wide files:** use `meta` or `repo`, with no project part.
- **Aliases:** lowercase, no underscores, short. When you create a new resource folder, add its row to the table above in the same commit.
- Leave the scope out when a commit spans several unrelated projects (and consider splitting it).

Filter the history by area with `git log --oneline --grep='(ml-'`, or by path with `git log -- 60_machine_learning/`.

## Study Progress Commits

Most commits in this repo record finished study work. Use `feat` and name the unit you finished:

| Unit | Commit |
| :--- | :--- |
| Chapter | `feat(ml-homlp): complete chapter 5` |
| Part of a chapter | `feat(ml-homlp): complete chapter 5 part 2` |
| Exercise (`5-3` means chapter 5, exercise 3) | `feat(ml-homlp): complete chapter 5 exercise 5-3` |
| Lesson (courses) | `feat(ml-fastai): complete lesson 4` |
| Problem (four-digit LeetCode number) | `feat(prog-sql): solve 0175 combine two tables` |
| Unfinished work | `feat(ml-homlp): add chapter 6 notebook, unfinished` |

Rules:

- Use `complete` for finished chapters, parts, exercises, and lessons, `solve` for problems, and `add` for anything unfinished. Never write `chapter 5 done`; it is not a command.
- Commit at the smallest unit you naturally finish: a whole chapter when it is short, a part when it is long, an exercise when it stands alone.
- The notes, notebook, and exercises for one unit go in the same commit.
- Tick the README progress checklist in the same commit that finishes the unit, so the checklist and history never drift apart.

## Commit Types

Use one of the following prefixes:

| Type | Description | Example |
| :--- | :--- | :--- |
| **`feat`** | Finished study work or new code: a chapter, part, exercise, lesson, problem, or project script | `feat(ml-homlp): complete chapter 5` |
| **`fix`** | Correcting earlier work: a wrong answer, a bug, a broken notebook | `fix(ml-homlp): correct chapter 4 exercise 4-2` |
| **`docs`** | READMEs, roadmap, resources, and edits to notes that are already committed | `docs(de-dwtk): fix typos in chapter 3 notes` |
| **`style`** | Formatting only (Ruff format, whitespace, etc.) | `style(prog-cleancode): auto-format python files with ruff` |
| **`refactor`** | Cleaning up or reorganizing earlier work, including moving and renaming files | `refactor(repo): rename 20_math to 20_math_and_stats` |
| **`chore`** | Maintenance: configs, dependencies, gitignores, new folders, upstream `reference/` material | `chore(repo): update ruff and nbstripout versions` |
| **`test`** | Adding or correcting tests | `test(algo-hashtable): add tests for load factor` |

## The Golden Rule: The Imperative Mood

Always write the description as a command.

> 💡 **A good rule of thumb:** Complete this sentence: *"If applied, this commit will... **[your commit message]**."*

* **YES:** `feat(ml-homlp): complete chapter 5` *(If applied, this commit will complete chapter 5)*
* **NO:** `feat(ml-homlp): chapter 5 done` *(not a command)*
* **NO:** `feat(ml-homlp): completed chapter 5` *(past tense)*
* **NO:** `feat(ml-homlp): completing chapter 5` *(present continuous)*

## Quick Workflow Cheat Sheet

When you are ready to save your work, run these commands from the root directory:

1. **Stage your changes:**
   ```bash
   git add .
   ```
2. **Run pre-commit checks locally:**
   ```bash
   pre-commit run --all-files
   ```
   If the hooks reformat files, run `git add .` again before committing.
3. **Commit your changes (only if checks pass!):**
   ```bash
   git commit -m "type(area-project): description"
   ```
4. **Push to GitHub:**
   ```bash
   git push
   ```

Renaming in the file explorer is fine: Git detects renames by comparing file content, so `git add .` records them the same way `git mv` would. What matters is keeping a rename and a content change in separate commits, so Git can still recognize the file. For case-only renames (`README.MD` to `README.md`), use `git mv`, because Git often misses them on macOS and Windows.
