import marimo

__generated_with = "0.23.16"
app = marimo.App()


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Kaggle Playground: Predicting Smartphone Addiction

    Welcome to the 2026 Kaggle Playground Series! We plan to continue in the spirit of previous playgrounds, providing interesting and approachable datasets for our community to practice their machine learning skills, and anticipate a competition each month.

    Your goal: [Predicting Smartphone Addiction](https://www.kaggle.com/competitions/playground-series-s6e8/overview).
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## About the Tabular Playground Series

    The goal of the Tabular Playground Series is to provide the Kaggle community with a variety of fairly light-weight challenges that can be used to learn and sharpen skills in different aspects of machine learning and data science. The duration of each competition will generally only last a few weeks, and may have longer or shorter durations depending on the challenge. The challenges will generally use fairly light-weight datasets that are synthetically generated from real-world data, and will provide an opportunity to quickly iterate through various model and feature engineering ideas, create visualizations, etc.
    Synthetically-Generated Datasets

    Using synthetic data for Playground competitions allows us to strike a balance between having real-world data (with named features) and ensuring test labels are not publicly available. This allows us to host competitions with more interesting datasets than in the past. While there are still challenges with synthetic data generation, the state-of-the-art is much better now than when we started the Tabular Playground Series six years ago, and that goal is to produce datasets that have far fewer artifacts. Please feel free to give us feedback on the datasets for the different competitions so that we can continue to improve!
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Import Libraries
    """)


@app.cell
def _():
    from dataclasses import dataclass, field
    from pathlib import Path
    from typing import Literal

    import kagglehub
    import matplotlib.pyplot as plt
    import pandas as pd
    from pandas.plotting import scatter_matrix
    from sklearn.model_selection import train_test_split

    return (
        Literal,
        Path,
        dataclass,
        field,
        kagglehub,
        pd,
        plt,
        scatter_matrix,
        train_test_split,
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Pathing Classes
    """)


@app.cell
def _(Path, dataclass, field):
    @dataclass
    class DataPath:
        """Data Paths for the project."""

        handle: str = "playground-series-s6e8"
        data_dir: Path = Path("data")

        train: Path = field(init=False)
        test: Path = field(init=False)
        sample: Path = field(init=False)

        def __post_init__(self):
            self.train = self.data_dir / "train.csv"
            self.test = self.data_dir / "test.csv"
            self.sample = self.data_dir / "sample_submission.csv"

    return (DataPath,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Load datasets
    """)


@app.cell
def _(DataPath, Literal, kagglehub, pd):
    def load_data(
        split: Literal["train", "test", "sample"] = "train",
        paths: DataPath | None = None,
    ) -> pd.DataFrame:
        """Loads dataset from Kaggle if missing, then returns the requested split."""

        if paths is None:
            paths = DataPath()

        if not paths.train.exists() or not paths.test.exists():
            paths.data_dir.mkdir(parents=True, exist_ok=True)
            kagglehub.competition_download(
                paths.handle, output_dir=str(paths.data_dir), force_download=True
            )

        match split.lower():
            case "train":
                return pd.read_csv(paths.train)
            case "test":
                return pd.read_csv(paths.test)
            case "sample":
                return pd.read_csv(paths.sample)
            case _:
                raise ValueError(
                    f"Unknown split: '{split}'. Expected 'train', 'test', or 'sample'."
                )

    return (load_data,)


@app.cell
def _(load_data):
    df = load_data(split="train")
    return (df,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Train Test Split
    """)


@app.cell
def _(df, train_test_split):
    train_set, test_set = train_test_split(df, test_size=0.2, random_state=42)
    return test_set, train_set


@app.cell
def _(train_set):
    train_set


@app.cell
def _(test_set):
    test_set


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Exploratory Data Analysis
    """)


@app.cell
def _(train_set):
    smartphone_usage = train_set.copy()
    smartphone_usage
    return (smartphone_usage,)


@app.cell
def _(smartphone_usage):
    smartphone_usage.info()


@app.cell
def _(smartphone_usage):
    value_counts_attributes = ["gender", "stress_level", "academic_work_impact"]

    for value_counts_col in value_counts_attributes:
        print(smartphone_usage[value_counts_col].value_counts(), end="\n" * 2)


@app.cell
def _(pd, smartphone_usage):
    smartphone_usage["stress_level_num"] = smartphone_usage["stress_level"].map(
        {"Low": 0, "Medium": 1, "High": 2}
    )
    smartphone_usage["academic_work_impact_num"] = smartphone_usage[
        "academic_work_impact"
    ].map({"Yes": 1, "No": 0})
    smartphone_usage_encoded = pd.get_dummies(smartphone_usage, columns=["gender"])
    return (smartphone_usage_encoded,)


@app.cell
def _(plt, smartphone_usage_encoded):
    smartphone_usage_encoded.hist(bins=50, figsize=(12, 8))
    plt.tight_layout()
    plt.show()


@app.cell
def _(plt, scatter_matrix, smartphone_usage_encoded):
    scatter_matrix_attributes = [
        "age",
        "daily_screen_time_hours",
        "social_media_hours",
        "gaming_hours",
        "work_study_hours",
        "sleep_hours",
        "notifications_per_day",
        "app_opens_per_day",
        "weekend_screen_time",
        "addicted_label",
    ]
    scatter_matrix(
        smartphone_usage_encoded[scatter_matrix_attributes].sample(5_000),
        alpha=0.1,
        figsize=(12, 8),
    )
    plt.tight_layout()
    plt.show()


@app.cell
def _(smartphone_usage_encoded):
    smartphone_usage_encoded.corr(numeric_only=True)["addicted_label"].sort_values(
        ascending=False
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Pre-Processing Pipeline
    """)


@app.cell
def _():
    # X_train = train_set.drop("addicted_label", axis=1)
    # y_train = train_set["addicted_label"].copy()
    # X_test = test_set.drop("addicted_label", axis=1)
    # y_test = test_set["addicted_label"].copy()
    return


@app.cell
def _():
    from sklearn.compose import ColumnTransformer

    # from sklearn.impute import SimpleImputer
    # from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import OneHotEncoder

    # cat_pipeline = make_pipeline(
    #     SimpleImputer(strategy="most_frequent"),
    #     OneHotEncoder(handle_unknown="ignore", drop="first", sparse_output=False),
    # )
    return ColumnTransformer, OneHotEncoder


@app.cell
def _(pd):
    from sklearn.base import BaseEstimator, TransformerMixin
    from sklearn.utils.validation import check_is_fitted

    class GroupMedianImputer(BaseEstimator, TransformerMixin):
        """Fills missing numerical values using the median of a categorical grouping column."""

        # def __init__(self):
        #     self.medians_ = {}
        #     self.global_median_ = None

        def fit(self, X, y=None):
            X_df = pd.DataFrame(X)

            self.target_col_ = X_df.columns[0]
            self.group_cols_ = list(X_df.columns[1:])

            self.medians_ = X_df.groupby(self.group_cols_)[self.target_col_].median()
            self.global_median_ = X_df[self.target_col_].median()
            return self

        def transform(self, X):
            check_is_fitted(self, attributes=["medians_", "global_median_"])
            X_df = X.copy()

            filled_target = []
            for _, row in X_df.iterrows():
                val = row[self.target_col_]

                if pd.isna(val):
                    # Form a tuple key for multi-index lookup (e.g., ('Tech', 'Senior'))
                    group_vals = tuple(row[self.group_cols_])

                    # Check if this exact combination exists in our training medians
                    if group_vals in self.medians_.index:
                        filled_target.append(self.medians_.loc[group_vals])
                    else:
                        filled_target.append(self.global_median_)
                else:
                    filled_target.append(val)

            X_df[self.target_col_] = filled_target
            # Return only the cleaned 2D target column for ColumnTransformer
            return X_df[[self.target_col_]].to_numpy()

    return (GroupMedianImputer,)


@app.cell
def _(ColumnTransformer, GroupMedianImputer, OneHotEncoder):
    preprocessor = ColumnTransformer(
        transformers=[
            # Pass Target column first, followed by all desired grouping columns
            (
                "multi_group_impute",
                GroupMedianImputer(),
                ["Income", "Job_Type", "Experience"],
            ),
            # Encode categorical variables as usual
            (
                "cat_encode",
                OneHotEncoder(drop="first", sparse_output=False),
                ["Job_Type", "Experience", "City"],
            ),
        ],
        remainder="drop",
    )
    return (preprocessor,)


@app.cell
def _(preprocessor):
    preprocessor


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
