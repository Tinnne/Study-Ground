# Commit Message Guidelines (Conventional Commits)

To keep this monorepo's history clean, organized, and easy to read, we follow the **Conventional Commits** specification. This makes it incredibly easy to track what changes were made, why, and which project was affected at a single glance.

---

## Format

Every commit message must follow this structure:

```text
<type>(<scope>): <short description in imperative mood>
```

- **`type`**: The category of change (e.g., feature, bug fix, formatting, etc.).
- **`scope`** *(optional)*: The specific subproject or folder affected.
- **`description`**: A concise explanation of the change written in the **imperative mood**.

---

## Commit Types

Use one of the following prefixes for your commit types:

| Type | Description | Example |
| :--- | :--- | :--- |
| **`feat`** | A new feature or project script | `feat(streamlit): add interactive sidebar` |
| **`fix`** | A bug fix (restoring expected behavior) | `fix(svd): resolve index out of bounds error` |
| **`docs`** | Changes to documentation only | `docs(readme): update folder tree overview` |
| **`style`** | Code formatting only (Ruff format, whitespace, etc.) | `style(oop): auto-format python files with ruff` |
| **`refactor`** | Code changes that neither fix a bug nor add a feature | `refactor(leetcode): simplify loops in two_sum` |
| **`chore`** | Maintenance tasks (configs, requirements, gitignores) | `chore(pre-commit): update ruff and nbstripout versions` |
| **`test`** | Adding or correcting tests | `test(mypkg): add unit tests for outlier cleaner` |

---

## Monorepo Scopes

While the scope is optional, using it helps clarify which specific study directory was modified. Recommended scopes for this repository:

- `math` or `svd`
- `ml` or `polars` / `streamlit`
- `leetcode` or `oop`
- `genai` or `openrouter`
- `viz` or `d3`
- `pre-commit` or `readme` / `gitignore`

---

## The Golden Rule: The Imperative Mood

Always write the description as a command (the imperative mood).

> 💡 **A good rule of thumb:** Complete this sentence: *"If applied, this commit will... **[your commit message]**."*

* **YES:** `feat(streamlit): add file uploader` *(If applied, this commit will add file uploader)*
* **NO:** `feat(streamlit): added file uploader` *(past tense)*
* **NO:** `feat(streamlit): adding file uploader` *(present continuous)*

---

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
3. **Commit your changes (only if checks pass!):**
   ```bash
   git commit -m "type(scope): description"
   ```
4. **Push to GitHub:**
   ```bash
   git push
   ```
