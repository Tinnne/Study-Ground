# Study Ground 🧠

My central monorepo for tracking machine learning models, programming paradigms, and data pipelines.

## Project Structure

* **`01_theory_and_resources/`**: Courses, tutorials, and general programming textbooks.
* **`02_foundational_math/`**: Linear algebra, calculus, and fundamental math implementations (e.g., SVD image compression).
* **`03_machine_learning/`**: Practical modeling, pipelines, and library play sandboxes (Polars, Streamlit, etc.).
* **`04_databases_and_dsa/`**: Database design, SQL query practice, OOP, and LeetCode.
* **`05_generative_ai/`**: Exploring LLM APIs, agentic frameworks, and prompt engineering.
* **`06_visualization_and_bi/`**: Data communication, D3.js, and Power BI.
* **`07_sandbox_and_automation/`**: Automation scripts and minor pet projects.

## Local Development

This repository uses **`uv`** for modern Python packaging.
Dependencies are kept isolated inside their respective project directories. To run any sub-project:

```bash
cd path/to/project/folder
uv run main.py
