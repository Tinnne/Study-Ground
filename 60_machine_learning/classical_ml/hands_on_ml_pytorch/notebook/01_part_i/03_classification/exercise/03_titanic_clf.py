import marimo

__generated_with = "0.24.0"
app = marimo.App()


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 3. Tackle the Titanic dataset
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Exercise: _Tackle the Titanic dataset. A great place to start is on [Kaggle](https://www.kaggle.com/c/titanic). Alternatively, you can download the data from https://homl.info/titanic.tgz and unzip this tarball like you did for the housing data in Chapter 2. This will give you two CSV files: _train.csv_ and _test.csv_ which you can load using `pandas.read_csv()`. The goal is to train a classifier that can predict the `Survived` column based on the other columns._
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Import Libraries
    """)
    return


@app.cell
def _():
    import math

    import numpy as np
    import pandas as pd

    import tarfile
    import urllib.request
    from pathlib import Path

    import seaborn as sns
    import matplotlib.pyplot as plt
    from pandas.plotting import scatter_matrix

    from sklearn.impute import SimpleImputer
    from sklearn.preprocessing import StandardScaler
    from sklearn.preprocessing import OneHotEncoder
    from sklearn.preprocessing import FunctionTransformer

    from sklearn.base import BaseEstimator
    from sklearn.base import TransformerMixin

    from sklearn.pipeline import Pipeline
    from sklearn.pipeline import make_pipeline
    from sklearn.compose import ColumnTransformer
    from sklearn.compose import make_column_selector

    from sklearn.model_selection import GridSearchCV

    from sklearn import set_config

    set_config(display="diagram")
    set_config(transform_output="pandas")
    return (
        BaseEstimator,
        ColumnTransformer,
        FunctionTransformer,
        GridSearchCV,
        OneHotEncoder,
        Path,
        Pipeline,
        SimpleImputer,
        StandardScaler,
        TransformerMixin,
        make_column_selector,
        make_pipeline,
        math,
        np,
        pd,
        plt,
        scatter_matrix,
        sns,
        tarfile,
        urllib,
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Import Data
    """)
    return


@app.cell
def _(Path, pd, tarfile, urllib):
    def load_titanic_data():
        tarball_path = Path("datasets/titanic.tgz")
        if not tarball_path.is_file():
            Path("datasets").mkdir(parents=True, exist_ok=True)
            url = "https://github.com/ageron/data/raw/main/titanic.tgz"
            urllib.request.urlretrieve(url, tarball_path)
            with tarfile.open(tarball_path) as titanic_tarball:
                titanic_tarball.extractall(path="datasets", filter="data")
        return [
            pd.read_csv(Path("datasets/titanic") / filename)
            for filename in ("train.csv", "test.csv")
        ]

    titanic_full = load_titanic_data()
    return (titanic_full,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## EDA
    """)
    return


@app.cell
def _(titanic_full):
    titanic = titanic_full[0].copy()
    return (titanic,)


@app.cell
def _(titanic):
    titanic
    return


@app.cell
def _(titanic):
    titanic.info()
    return


@app.cell
def _(titanic):
    titanic.describe()
    return


@app.cell
def _(plt, titanic):
    titanic.hist(bins=30, figsize=(10, 9))
    plt.tight_layout()
    plt.show()
    return


@app.cell
def _(plt, sns, titanic):
    corr_matrix = titanic.corr(numeric_only=True)
    plt.figure(figsize=(12, 10))
    sns.heatmap(corr_matrix, cmap="coolwarm", annot=True, linewidth=0.5)
    plt.show()
    return


@app.cell
def _(plt, scatter_matrix, titanic):
    attributes = titanic.select_dtypes(include="number").columns
    scatter_matrix(titanic[attributes], figsize=(12, 12))
    plt.tight_layout()
    plt.show()
    return


@app.cell
def _(math, plt, titanic):
    attributes = titanic.select_dtypes(include=object)
    attributes = [c for c in attributes if titanic[c].nunique() < 30]
    num_cols = len(attributes)
    _fig, axes = plt.subplots(math.ceil(num_cols / 3), 3, figsize=(12, math.ceil(num_cols / 3) * 4))
    axes = axes.flatten()

    for i, col in enumerate(attributes):
        titanic[col].value_counts().plot(kind="bar", ax=axes[i])
    plt.tight_layout()
    plt.show()
    return


@app.cell
def _(titanic):
    titanic["surname"] = titanic["Name"].str.split(",").str[0]
    titanic["title"] = titanic["Name"].str.extract(r",\s*([^\.]*)\.")

    titanic["cabin_code"] = titanic["Cabin"].str.extract(r"([a-zA-Z]*)")
    titanic["cabin_no"] = titanic["Cabin"].str.extract(r"(\d+)").astype(float)

    titanic["ticket_code"] = titanic["Ticket"].str.extract(r"(.*)\s+\d+$")
    titanic["ticket_no"] = titanic["Ticket"].str.extract(r"(\d+)$").astype(float)

    titanic["group_id"] = titanic["surname"] + titanic["Ticket"].str[:-1]

    titanic["group_size"] = titanic.groupby("group_id")["group_id"].transform("count")
    titanic["group_survival_rate"] = titanic.groupby("group_id")["Survived"].transform("mean")

    def group_label(s):
        if s == 1:
            return "Alone"
        elif s <= 4:
            return "Small"
        else:
            return "Large"

    titanic["group_cat"] = titanic["group_size"].apply(group_label)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Train Test Split
    """)
    return


@app.cell
def _(titanic_full):
    titanic = titanic_full[0].drop(["Survived"], axis=1)
    titanic_labels = titanic_full[0]["Survived"].copy()
    titanic_test = titanic_full[1]
    return titanic, titanic_labels, titanic_test


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Feature Engineering
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### To-do List:
    #### Missing Values
    - Fillout missing age based on class and sex
    - Fillout embarked with median
    - input fare by class, parch, and sibsp
    - tidy up the cabin data with similar characteristics

    #### feature engineering
    - convert fare, age, into bins
    - group family size

    (to do in the future)
    """)
    return


@app.cell
def _(ColumnTransformer, FunctionTransformer, pd):
    def extract_titles(X):
        X = X.copy()
        res = pd.DataFrame(index=X.index)
        res["surname"] = X.iloc[:, 0].str.split(",").str[0]
        res["title"] = X.iloc[:, 0].str.extract(r",\s*([^\.]*)\.")
        return res

    def get_title_names(tf, names_in):
        return ["surname", "title"]

    def extract_cabin(X):
        X = X.copy()
        res = pd.DataFrame(index=X.index)
        res["cabin_code"] = X.iloc[:, 0].str.extract(r"([a-zA-Z])")
        res["cabin_no"] = X.iloc[:, 0].str.extract(r"(\d+)").astype(float)
        return res

    def get_cabin_names(tf, names_in):
        return ["cabin_code", "cabin_no"]

    def extract_ticket(X):
        X = X.copy()
        res = pd.DataFrame(index=X.index)
        res["ticket_code"] = X.iloc[:, 0].str.extract(r"(.*)\s+\d+$")
        res["ticket_no"] = X.iloc[:, 0].str.extract(r"(\d+)$").astype(float)
        return res

    def get_ticket_names(tf, names_in):
        return ["ticket_code", "ticket_no"]

    # Step 1 Transformer
    step1_fe = ColumnTransformer(
        [
            ("ticket", "passthrough", ["Ticket"]),
            (
                "name_branch",
                FunctionTransformer(extract_titles, feature_names_out=get_title_names),
                ["Name"],
            ),
            (
                "cabin_branch",
                FunctionTransformer(extract_cabin, feature_names_out=get_cabin_names),
                ["Cabin"],
            ),
            (
                "ticket_branch",
                FunctionTransformer(extract_ticket, feature_names_out=get_ticket_names),
                ["Ticket"],
            ),
        ],
        remainder="passthrough",
        verbose_feature_names_out=False,
    )
    return (step1_fe,)


@app.cell
def _(FunctionTransformer):
    def make_group_id(X):
        X = X.copy()
        X["group_id"] = X["surname"].astype(str) + X["Ticket"].astype(str).str[:-1]
        return X

    step2_fe = FunctionTransformer(make_group_id)
    return (step2_fe,)


@app.cell
def _(BaseEstimator, TransformerMixin):
    class GroupStatsTransformer(BaseEstimator, TransformerMixin):
        def fit(self, X, y=None):
            temp_df = X.copy()
            temp_df["Survived"] = y

            self.group_size_ = X.groupby("group_id").size()
            self.group_survival_rate_ = temp_df.groupby("group_id")["Survived"]
            return self

        def transform(self, X):
            X = X.copy()
            X["group_size"] = X["group_id"].map(self.group_size_).fillna(1)
            X["group_survival_rate"] = X["group_id"].map(self.group_size_).fillna(0.5)

            def group_label(s):
                if s == 1:
                    return "Alone"
                elif s <= 4:
                    return "Small"
                else:
                    return "Large"

            X["group_cat"] = X["group_size"].apply(group_label)
            return X

    return (GroupStatsTransformer,)


@app.cell
def _(GroupStatsTransformer, Pipeline, step1_fe, step2_fe):
    feature_engineering = Pipeline(
        [
            ("extraction", step1_fe),
            ("group_id", step2_fe),
            ("group_stats", GroupStatsTransformer()),
        ]
    )
    return (feature_engineering,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Preprocessing
    """)
    return


@app.cell
def _(
    FunctionTransformer,
    OneHotEncoder,
    SimpleImputer,
    StandardScaler,
    make_pipeline,
    np,
):
    log_pipeline = make_pipeline(
        SimpleImputer(strategy="median"),
        FunctionTransformer(np.log1p, feature_names_out="one-to-one"),
        StandardScaler(),
    )

    cat_pipeline = make_pipeline(
        SimpleImputer(strategy="most_frequent"),
        OneHotEncoder(handle_unknown="ignore", drop="first", sparse_output=False),
    )

    num_pipeline = make_pipeline(SimpleImputer(strategy="median"), StandardScaler())
    return cat_pipeline, log_pipeline, num_pipeline


@app.cell
def _(
    ColumnTransformer,
    Pipeline,
    cat_pipeline,
    log_pipeline,
    make_column_selector,
    num_pipeline,
):
    step1_preprocessing = ColumnTransformer(
        [
            (
                "drop",
                "drop",
                [
                    "Ticket",
                    "surname",
                    "ticket_no",
                    "ticket_code",
                    "PassengerId",
                    "group_id",
                ],
            ),
        ],
        remainder="passthrough",
        verbose_feature_names_out=False,
    )

    step2_preprocessing = ColumnTransformer(
        [
            ("log", log_pipeline, ["Fare"]),
            ("cat", cat_pipeline, make_column_selector(dtype_include=object)),
            ("p_class", cat_pipeline, ["Pclass"]),
        ],
        remainder=num_pipeline,
        verbose_feature_names_out=False,
    )

    preprocessing = Pipeline(
        [("drop", step1_preprocessing), ("encode_and_scale", step2_preprocessing)]
    )
    return (preprocessing,)


@app.cell
def _(Pipeline, feature_engineering, preprocessing):
    full_cleaning = Pipeline(
        [("feature_engineering", feature_engineering), ("preprocessing", preprocessing)]
    )
    return (full_cleaning,)


@app.cell
def _(full_cleaning):
    full_cleaning
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Modelling
    """)
    return


@app.cell
def _():
    from xgboost import XGBClassifier

    xgb = XGBClassifier(device="cuda")
    return (xgb,)


@app.cell
def _(Pipeline, feature_engineering, preprocessing, xgb):
    xgb_pipeline = Pipeline(
        [
            ("feature_engineering", feature_engineering),
            ("preprocessing", preprocessing),
            ("model", xgb),
        ]
    )
    return (xgb_pipeline,)


@app.cell
def _(titanic, titanic_labels, titanic_test, xgb_pipeline):
    xgb_pipeline.fit(titanic, titanic_labels)
    result = xgb_pipeline.predict(titanic_test)
    result
    return (result,)


@app.cell
def _(GridSearchCV, titanic, titanic_labels, xgb_pipeline):
    xgb_params = {
        "model__n_estimators": [100, 200, 300],
        "model__max_depth": [3, 4, 5],
        "model__learning_rate": [0.01, 0.05, 0.1],
    }
    grid_xgb = GridSearchCV(xgb_pipeline, param_grid=xgb_params, cv=3, verbose=2)
    grid_xgb.fit(titanic, titanic_labels)
    return (grid_xgb,)


@app.cell
def _(grid_xgb):
    grid_xgb.best_params_
    return


@app.cell
def _(grid_xgb, titanic_test):
    result = grid_xgb.predict(titanic_test)
    return (result,)


@app.cell
def _(pd, result, titanic_test):
    submission = pd.DataFrame({"PassengerID": titanic_test["PassengerId"], "Survived": result})
    submission
    return (submission,)


@app.cell
def _(submission):
    submission.to_csv("submission.csv", index=False)
    return


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
