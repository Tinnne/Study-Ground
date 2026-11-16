# Study Ground 🧠

My central monorepo for learning across machine learning engineering, data analysis, data engineering, and data science: courses, books, exercises, and the code I write along the way.

Start with [`00_meta/README.md`](00_meta/README.md) for the role map and layout, then see the [learning roadmap](00_meta/learning_roadmap.md), [conventions](00_meta/conventions.md), and [commit guide](00_meta/commits.md).

## Top-level

```
Study-Ground/
├── 00_meta                       # Role map, roadmap, resources, conventions, commit guide
├── 10_programming                # Python (courses, clean code, library experiments) and SQL practice
├── 20_math_and_stats             # Math and statistics studied and applied in code
├── 30_algo_and_ds                # Algorithms, data structures, and problem-solving practice
├── 40_data_analysis              # Exploratory analysis and analytical thinking
├── 50_data_engineering           # Warehousing, modeling, and pipelines
├── 60_machine_learning           # Classical ML, deep learning, and modern AI courses
├── 70_experimentation_and_causal # A/B testing, design of experiments, causal inference
├── 80_mlops_and_cloud            # Deploying, tracking, and operating ML on cloud platforms
├── 90_visualization_and_bi       # Data visualization, dashboards, and BI tooling
├── LICENSE                       # Repo license
├── README.md                     # Repo overview and structure
├── ruff.toml                     # Shared lint and format config
└── Study-Ground.code-workspace   # VS Code workspace settings
```

Folders are organized by skill, not by job role. The role map in `00_meta` shows which folders matter for MLE, DE, DA, and DS.

## How each project is organized

Every project separates material that is **not mine** from material that is **mine**:

```
<project>/
├── README.md        # source link, status, key takeaways
├── reference/       # upstream material (course repos, book files), kept as downloaded
├── notebooks/       # my notebooks: exercises, experiments, solutions
├── src/             # my reusable code, when the project has any
├── pyproject.toml   # project dependencies
└── uv.lock
```

Not every project has every folder. A project only gets one once there is something to put in it. Book-note projects use numbered chapter folders instead, the full layouts are in [conventions](00_meta/conventions.md).