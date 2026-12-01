import marimo

__generated_with = "0.24.0"
app = marimo.App()


@app.cell
def _(mo):
    mo.md(r"""
    # California Sensus Data
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Import Libraries
    """)
    return


@app.cell
def _():
    from pathlib import Path
    import pandas as pd
    import tarfile
    import urllib.request

    return Path, pd, tarfile, urllib


@app.cell
def _(mo):
    mo.md(r"""
    ##  Data Loader
    """)
    return


@app.cell
def _(Path, pd, tarfile, urllib):
    def load_housing_data():
        tarball_path = Path("datasets/housing.tgz")
        if not tarball_path.is_file():
            Path("datasets").mkdir(parents=True, exist_ok=True)
            url = "https://github.com/ageron/data/raw/main/housing.tgz"
            urllib.request.urlretrieve(url, tarball_path)
            with tarfile.open(tarball_path) as housing_tarball:
                housing_tarball.extractall(path="datasets", filter="data")
        return pd.read_csv(Path("datasets/housing/housing.csv"))

    housing_full = load_housing_data()
    return (housing_full,)


@app.cell
def _(housing_full):
    housing_full.head()
    return


@app.cell
def _(housing_full):
    housing_full.info()
    return


@app.cell
def _(housing_full):
    housing_full.describe()
    return


@app.cell
def _():
    import matplotlib.pyplot as plt

    plt.rc("font", size=14)
    plt.rc("axes", labelsize=14, titlesize=14)
    plt.rc("legend", fontsize=14)
    plt.rc("xtick", labelsize=10)
    plt.rc("ytick", labelsize=10)
    return (plt,)


@app.cell
def _(housing_full, plt):
    housing_full.hist(bins=10, figsize=(12, 8))
    plt.show()
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Create Test Set
    """)
    return


@app.cell
def _(housing_full, pd):
    import numpy as np

    housing_full["income_cat"] = pd.cut(
        housing_full["median_income"],
        bins=[0.0, 1.5, 3.0, 4.5, 6.0, np.inf],
        labels=[1, 2, 3, 4, 5],
    )
    return (np,)


@app.cell
def _():
    # from sklearn.model_selection import StratifiedShuffleSplit

    # splitter = StratifiedShuffleSplit(n_splits=10, test_size=0.2, random_state=42)
    # strat_splits = []
    # for train_id, test_id in splitter.split(housing_full, housing_full["income_cat"]):
    #     strat_train_set_n = housing_full.iloc[train_id]
    #     strat_test_set_n = housing_full.iloc[test_id]
    #     strat_splits.append([strat_test_set_n, strat_test_set_n])

    # strat_train_set, strat_test_set = strat_splits[0]
    return


@app.cell
def _(housing_full):
    from sklearn.model_selection import train_test_split

    strat_train_set, strat_test_set = train_test_split(
        housing_full,
        test_size=0.2,
        stratify=housing_full["income_cat"],
        random_state=42,
    )
    return strat_test_set, strat_train_set


@app.cell
def _(strat_test_set, strat_train_set):
    for set_ in (strat_train_set, strat_test_set):
        set_.drop("income_cat", axis=1, inplace=True)
    return


@app.cell
def _(strat_train_set):
    housing_temp = strat_train_set.copy()
    return (housing_temp,)


@app.cell
def _(housing_temp, plt):
    housing_temp.plot(
        kind="scatter",
        x="longitude",
        y="latitude",
        grid=True,
        s=housing_temp["population"] / 100,
        label="population",
        c="median_house_value",
        cmap="jet",
        colorbar=True,
        legend=True,
    )
    plt.show()
    return


@app.cell
def _(housing_temp):
    import seaborn as sns

    corr_matrix = housing_temp.corr(numeric_only=True)
    sns.heatmap(corr_matrix, cmap="coolwarm_r")
    return (sns,)


@app.cell
def _(housing_temp, plt):
    from pandas.plotting import scatter_matrix

    attributes = [
        "median_house_value",
        "median_income",
        "total_rooms",
        "housing_median_age",
    ]
    scatter_matrix(housing_temp[attributes])
    plt.show()
    return


@app.cell
def _(housing_temp):
    housing_temp.info()
    return


@app.cell
def _(housing_temp):
    housing_temp["room_per_house"] = housing_temp["total_rooms"] / housing_temp["households"]
    housing_temp["bedroom_ratio"] = housing_temp["total_bedrooms"] / housing_temp["total_rooms"]
    housing_temp["people_per_house"] = housing_temp["population"] / housing_temp["households"]
    return


@app.cell
def _(housing_temp, plt, sns):
    corr_matrix_after_fe = housing_temp.corr(numeric_only=True)
    sns.heatmap(corr_matrix_after_fe, cmap="coolwarm_r")
    plt.show()
    return


@app.cell
def _(strat_test_set):
    strat_test_set
    return


@app.cell
def _(strat_train_set):
    housing = strat_train_set.drop("median_house_value", axis=1)
    housing_labels = strat_train_set[["median_house_value"]].copy()
    return housing, housing_labels


@app.cell
def _(mo):
    mo.md(r"""
    ## Clean Missing Values
    """)
    return


@app.cell
def _():
    from sklearn.impute import SimpleImputer

    imputer = SimpleImputer(strategy="median")
    return SimpleImputer, imputer


@app.cell
def _(housing, imputer, np):
    housing_num = housing.select_dtypes(include=np.number)
    imputer.fit(housing_num)
    return (housing_num,)


@app.cell
def _(imputer):
    imputer.statistics_
    return


@app.cell
def _(housing_num):
    housing_num.median().values
    return


@app.cell
def _(housing_num, imputer):
    X = imputer.transform(housing_num)
    return (X,)


@app.cell
def _(imputer):
    imputer.feature_names_in_
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Drop Outlier
    """)
    return


@app.cell
def _(X):
    from sklearn.ensemble import IsolationForest

    isolation_forest = IsolationForest(random_state=42)
    outlier_pred = isolation_forest.fit_predict(X)
    return


@app.cell
def _():
    # housing = housing.iloc[outlier_pred==1]
    # housing_labels = housing_labels.iloc[outlier_pred==1]
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Handling Text and Categorical Attributes
    """)
    return


@app.cell
def _(housing):
    housing_cat = housing[["ocean_proximity"]]
    housing_cat.head()
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Data Scaling
    """)
    return


@app.cell
def _():
    # MinMaxScaler

    # from sklearn.preprocessing import MinMaxScaler

    # min_max_scaler = MinMaxScaler(feature_range=(-1,1))
    # housing_num_min_max_scaled = min_max_scaler.fit_transform(housing_num)
    return


@app.cell
def _():
    # Standard Scaler

    # from sklearn.preprocessing import StandardScaler

    # std_scaler = StandardScaler(feature_range=(-1,1))
    # housing_num_std_scaled = std_scaler.fit_transform(housing_num)
    return


@app.cell
def _(housing, housing_labels):
    from sklearn.preprocessing import StandardScaler
    from sklearn.linear_model import LinearRegression
    from sklearn.compose import TransformedTargetRegressor

    some_new_data = housing[["median_income"]].iloc[:5]

    model = TransformedTargetRegressor(LinearRegression(), transformer=StandardScaler())
    model.fit(housing[["median_income"]], housing_labels)
    predictions = model.predict(some_new_data)
    predictions
    return LinearRegression, StandardScaler


@app.cell
def _(mo):
    mo.md(r"""
    ## Custom Transformers
    """)
    return


@app.cell
def _(housing, np):
    from sklearn.preprocessing import FunctionTransformer

    log_transformer = FunctionTransformer(np.log, inverse_func=np.exp)
    log_pop = log_transformer.transform(housing[["population"]])
    return (FunctionTransformer,)


@app.cell
def _():
    from sklearn.base import BaseEstimator, TransformerMixin
    from sklearn.utils.validation import check_array, check_is_fitted

    class StandardScalerClone(BaseEstimator, TransformerMixin):
        def __init__(self, with_mean=True):
            self.with_mean = with_mean

        def fit(self, X, y=None):
            X = check_array(X)
            self.mean_ = X.mean(axis=0)
            self.scale_ = X.std(axis=0)
            self.n_features_in_ = X.shape[1]
            return self

        def transform(self, X):
            check_is_fitted(self)
            X = check_array(X)
            assert self.n_features_in_ == X.shape[1]
            if self.with_mean:
                X = X - self.mean_
            return X / self.scale_

    return BaseEstimator, TransformerMixin


@app.cell
def _(BaseEstimator, TransformerMixin):
    from sklearn.cluster import KMeans
    from sklearn.metrics.pairwise import rbf_kernel

    class ClusterSimilarity(BaseEstimator, TransformerMixin):
        def __init__(self, n_clusters=10, gamma=1.0, random_state=None):
            self.n_clusters = n_clusters
            self.gamma = gamma
            self.random_state = random_state

        def fit(self, X, y=None, sample_weight=None):
            self.kmeans_ = KMeans(self.n_clusters, random_state=self.random_state)
            self.kmeans_.fit(X, sample_weight=sample_weight)
            return self

        def transform(self, X):
            return rbf_kernel(X, self.kmeans_.cluster_centers_, gamma=self.gamma)

        def get_feature_names_out(self, names=None):
            return [f"Cluster {i} similarity" for i in range(self.n_clusters)]

    return (ClusterSimilarity,)


@app.cell
def _(ClusterSimilarity, housing):
    cluster_simil = ClusterSimilarity(n_clusters=10, gamma=1.0, random_state=42)
    similarities = cluster_simil.fit_transform(housing[["latitude", "longitude"]])
    similarities[:5].round(2)
    return cluster_simil, similarities


@app.cell
def _(cluster_simil, housing, plt, similarities):
    housing_renamed = housing.rename(
        columns={
            "latitude": "Latitude",
            "longitude": "Longitude",
            "population": "Population",
            "median_house_value": "Median house value (ᴜsᴅ)",
        }
    )
    housing_renamed["Max cluster similarity"] = similarities.max(axis=1)

    housing_renamed.plot(
        kind="scatter",
        x="Longitude",
        y="Latitude",
        grid=True,
        s=housing_renamed["Population"] / 100,
        label="Population",
        c="Max cluster similarity",
        cmap="jet",
        colorbar=True,
        legend=True,
        sharex=False,
        figsize=(10, 7),
    )
    plt.plot(
        cluster_simil.kmeans_.cluster_centers_[:, 1],
        cluster_simil.kmeans_.cluster_centers_[:, 0],
        linestyle="",
        color="Black",
        marker="X",
        markersize=10,
        label="Cluster Centers",
    )
    plt.legend(loc="upper right")
    plt.show()
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Transformation Pipeline
    """)
    return


@app.cell
def _(SimpleImputer, StandardScaler):
    from sklearn.pipeline import Pipeline

    num_pipeline = Pipeline(
        [
            ("impute", SimpleImputer(strategy="median")),
            ("standardize", StandardScaler()),
        ]
    )
    num_pipeline
    return Pipeline, num_pipeline


@app.cell
def _(SimpleImputer, StandardScaler):
    from sklearn.pipeline import make_pipeline

    num_pipeline_mp = make_pipeline(SimpleImputer(strategy="median"), StandardScaler())
    num_pipeline_mp
    return (make_pipeline,)


@app.cell
def _(housing_num, num_pipeline):
    housing_num_prepared = num_pipeline.fit_transform(housing_num)
    housing_num_prepared
    return (housing_num_prepared,)


@app.cell
def _(housing_num, housing_num_prepared, num_pipeline, pd):
    df_housing_name_prepared = pd.DataFrame(
        housing_num_prepared,
        columns=num_pipeline.get_feature_names_out(),
        index=housing_num.index,
    )
    df_housing_name_prepared
    return


@app.cell
def _(SimpleImputer, make_pipeline, num_pipeline):
    from sklearn.compose import ColumnTransformer
    from sklearn.preprocessing import OneHotEncoder

    num_attribs = [
        "longitude",
        "latitude",
        "housing_median_age",
        "total_rooms",
        "total_bedrooms",
        "population",
        "households",
        "median_income",
    ]
    cat_attribs = ["ocean_proximity"]

    cat_pipeline = make_pipeline(
        SimpleImputer(strategy="most_frequent"), OneHotEncoder(handle_unknown="ignore")
    )

    preprocessing = ColumnTransformer(
        [("num", num_pipeline, num_attribs), ("cat", cat_pipeline, cat_attribs)]
    )
    preprocessing
    return ColumnTransformer, OneHotEncoder, cat_pipeline, preprocessing


@app.cell
def _(cat_pipeline, np, num_pipeline):
    from sklearn.compose import make_column_selector, make_column_transformer

    preprocessing_make_col = make_column_transformer(
        (num_pipeline, make_column_selector(dtype_include=np.number)),
        (cat_pipeline, make_column_selector(dtype_include=object)),
    )
    preprocessing_make_col
    return (make_column_selector,)


@app.cell
def _(housing, preprocessing):
    housing_prepared = preprocessing.fit_transform(housing)
    return (housing_prepared,)


@app.cell
def _(housing, housing_prepared, pd, preprocessing):
    # extra code – shows that we can get a DataFrame out if we want
    housing_prepared_fr = pd.DataFrame(
        housing_prepared,
        columns=preprocessing.get_feature_names_out(),
        index=housing.index,
    )
    housing_prepared_fr.head(2)
    return


@app.cell
def _(
    ClusterSimilarity,
    ColumnTransformer,
    FunctionTransformer,
    OneHotEncoder,
    SimpleImputer,
    StandardScaler,
    make_column_selector,
    make_pipeline,
    np,
):
    def column_ratio(X):
        return X[:, [0]] / X[:, [1]]

    def ratio_name(function_transformer, feature_names_in):
        return ["ratio"]

    def ratio_pipeline():
        return make_pipeline(
            SimpleImputer(strategy="median"),
            FunctionTransformer(column_ratio, feature_names_out=ratio_name),
            StandardScaler(),
        )

    log_pipeline = make_pipeline(
        SimpleImputer(strategy="median"),
        FunctionTransformer(np.log, feature_names_out="one-to-one"),
        StandardScaler(),
    )

    cluster_simil_pipe = ClusterSimilarity(n_clusters=10, gamma=1.0, random_state=42)
    cat_pipeline_final = make_pipeline(
        SimpleImputer(strategy="most_frequent"), OneHotEncoder(handle_unknown="ignore")
    )
    default_num_pipeline = make_pipeline(SimpleImputer(strategy="median"), StandardScaler())

    preprocessing_full = ColumnTransformer(
        [
            ("bedrooms", ratio_pipeline(), ["total_bedrooms", "total_rooms"]),
            ("rooms_per_house", ratio_pipeline(), ["total_rooms", "households"]),
            ("people_per_house", ratio_pipeline(), ["population", "households"]),
            (
                "log",
                log_pipeline,
                [
                    "total_bedrooms",
                    "total_rooms",
                    "population",
                    "households",
                    "median_income",
                ],
            ),
            ("geo", cluster_simil_pipe, ["latitude", "longitude"]),
            ("cat", cat_pipeline_final, make_column_selector(dtype_include=object)),
        ],
        remainder=default_num_pipeline,
    )
    preprocessing_full
    return (preprocessing_full,)


@app.cell
def _(housing, preprocessing_full):
    housing_prepared_full = preprocessing_full.fit_transform(housing)
    housing_prepared_full.shape
    return


@app.cell
def _(preprocessing_full):
    preprocessing_full.get_feature_names_out()
    return


@app.cell
def _(mo):
    mo.md(r"""
    # Select and Train a Model
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Linear Regression
    """)
    return


@app.cell
def _(
    LinearRegression,
    housing,
    housing_labels,
    make_pipeline,
    preprocessing_full,
):
    # from sklearn.linear_model import LinearRegression

    lin_reg = make_pipeline(preprocessing_full, LinearRegression())
    lin_reg.fit(housing, housing_labels)
    return (lin_reg,)


@app.cell
def _(housing, lin_reg):
    housing_predictions = lin_reg.predict(housing)
    housing_predictions[:5].round(-2)
    return (housing_predictions,)


@app.cell
def _(housing_labels):
    housing_labels.iloc[:5].values
    return


@app.cell
def _(housing_labels, housing_predictions):
    from sklearn.metrics import root_mean_squared_error

    lin_rmse = root_mean_squared_error(housing_labels, housing_predictions)
    lin_rmse
    return (root_mean_squared_error,)


@app.cell
def _(mo):
    mo.md(r"""
    ## Decision Tree Regressor
    """)
    return


@app.cell
def _(housing, housing_labels, make_pipeline, preprocessing):
    from sklearn.tree import DecisionTreeRegressor

    tree_reg = make_pipeline(preprocessing, DecisionTreeRegressor(random_state=42))
    tree_reg.fit(housing, housing_labels)
    return (tree_reg,)


@app.cell
def _(housing, housing_labels, root_mean_squared_error, tree_reg):
    tree_housing_predictions = tree_reg.predict(housing)
    tree_rmse = root_mean_squared_error(housing_labels, tree_housing_predictions)
    tree_rmse
    return


@app.cell
def _(housing, housing_labels, tree_reg):
    from sklearn.model_selection import cross_val_score

    tree_rmses = -cross_val_score(
        tree_reg, housing, housing_labels, scoring="neg_root_mean_squared_error", cv=10
    )
    return cross_val_score, tree_rmses


@app.cell
def _(tree_rmses):
    tree_rmses
    return


@app.cell
def _(pd, tree_rmses):
    pd.Series(tree_rmses).describe()
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Random Forest Regressor
    """)
    return


@app.cell
def _(
    cross_val_score,
    housing,
    housing_labels,
    make_pipeline,
    np,
    pd,
    preprocessing_full,
):
    from sklearn.ensemble import RandomForestRegressor

    forest_reg = make_pipeline(preprocessing_full, RandomForestRegressor(random_state=42))
    forest_rmses = -cross_val_score(
        forest_reg,
        housing,
        np.ravel(housing_labels),
        scoring="neg_root_mean_squared_error",
        cv=10,
    )
    pd.Series(forest_rmses).describe()
    return (RandomForestRegressor,)


@app.cell
def _(mo):
    mo.md(r"""
    # Model Fine Tuning
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Grid Search
    """)
    return


@app.cell
def _(
    Pipeline,
    RandomForestRegressor,
    housing,
    housing_labels,
    np,
    preprocessing_full,
):
    from sklearn.model_selection import GridSearchCV

    full_pipeline = Pipeline(
        [
            ("preprocessing", preprocessing_full),
            ("random_forest", RandomForestRegressor(random_state=42)),
        ]
    )

    param_grid = [
        {
            "preprocessing__geo__n_clusters": [5, 8, 10],
            "random_forest__max_features": [4, 6, 8],
        },
        {
            "preprocessing__geo__n_clusters": [10, 15],
            "random_forest__max_features": [6, 8, 10],
        },
    ]

    grid_search = GridSearchCV(
        full_pipeline, param_grid, cv=3, scoring="neg_root_mean_squared_error"
    )
    grid_search.fit(housing, np.ravel(housing_labels))
    return full_pipeline, grid_search


@app.cell
def _(grid_search):
    grid_search.best_params_
    return


@app.cell
def _(grid_search, pd):
    cv_res = pd.DataFrame(grid_search.cv_results_)
    cv_res.sort_values(by="mean_test_score", ascending=False, inplace=True)
    cv_res
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Randomized Search
    """)
    return


@app.cell
def _(full_pipeline, housing, housing_labels, np):
    from sklearn.model_selection import RandomizedSearchCV
    from scipy.stats import randint

    param_distribs = {
        "preprocessing__geo__n_clusters": randint(low=3, high=50),
        "random_forest__max_features": randint(low=2, high=20),
    }

    rnd_search = RandomizedSearchCV(
        full_pipeline,
        param_distributions=param_distribs,
        n_iter=10,
        cv=3,
        scoring="neg_root_mean_squared_error",
        random_state=42,
    )
    rnd_search.fit(housing, np.ravel(housing_labels))
    return (rnd_search,)


@app.cell
def _(rnd_search):
    final_model = rnd_search.best_estimator_
    feature_importances = final_model["random_forest"].feature_importances_
    feature_importances.round(2)
    return feature_importances, final_model


@app.cell
def _(feature_importances, final_model):
    sorted(
        zip(feature_importances, final_model["preprocessing"].get_feature_names_out()),
        reverse=True,
    )
    return


@app.cell
def _(final_model, root_mean_squared_error, strat_test_set):
    X_test = strat_test_set.drop("median_house_value", axis=1)
    y_test = strat_test_set["median_house_value"].copy()

    final_predictions = final_model.predict(X_test)
    final_rmse = root_mean_squared_error(y_test, final_predictions)
    print(final_rmse)
    return final_predictions, y_test


@app.cell
def _(final_predictions, np, y_test):
    from scipy import stats

    def rmse(squared_errors):
        return np.sqrt(np.mean(squared_errors))

    confidence = 0.95
    squared_errors = (final_predictions - y_test) ** 2
    boot_result = stats.bootstrap(
        [squared_errors], rmse, confidence_level=confidence, random_state=42
    )
    rmse_lower, rmse_upper = boot_result.confidence_interval
    print(f"{rmse_lower} & {rmse_upper}")
    return


@app.cell
def _(mo):
    mo.md(r"""
    # Launch, Monitor, and Maintain System
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Save the Model
    """)
    return


@app.cell
def _(final_model):
    import joblib

    joblib.dump(final_model, "my_california_housing_model.pkl")
    return (joblib,)


@app.cell
def _(mo):
    mo.md(r"""
    ## Load the Model
    """)
    return


@app.cell
def _(joblib):
    final_model_reloaded = joblib.load("my_california_housing_model.pkl")

    new_data = [...]
    imported_predictions = final_model_reloaded.predict(new_data)
    return


if __name__ == "__main__":
    app.run()
