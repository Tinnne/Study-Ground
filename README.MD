# Study Ground 🧠

My central monorepo for tracking machine learning models, programming paradigms, and data pipelines.

## Top-level

```
Study-Ground/
├── 01_python_foundations     # Core Python, clean code, and tooling/library experiments
├── 02_math                   # Math concepts studied and applied in code
├── 03_algo_and_ds            # Algorithms, data structures, and problem-solving practice
├── 04_data_engineering       # Databases, warehousing, modeling, and pipelines
├── 05_machine_learning       # Classical ML, deep learning, and modern AI courses
├── 06_mlops_and_cloud        # Deploying, tracking, and operating ML on cloud platforms
├── 07_visualization_and_bi   # Data visualization, dashboards, and BI tooling
├── COMMITS.MD                # Commit message conventions
├── LICENSE                   # Repo license
├── README.MD                 # Repo overview and structure
├── ruff.toml                 # Shared lint and format config
└── Study-Ground.code-workspace  # VS Code workspace settings
```
## How each project is organized

Every project separates material that is **not mine** from material that is **mine**:

```
<project>/
├── README.md        # source link, status, key takeaways
├── reference/       # upstream material (course repos, book files). Never edited.
├── notebooks/       # my python notebooks: exercises, experiments, solutions
├── pyproject.toml   # project dependencies
└── uv.lock
```

Not every project has every folder. A project only gets it once there is something to put in them.