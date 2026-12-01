import marimo

__generated_with = "0.23.16"
app = marimo.App()


@app.cell
def _(mo):
    mo.md(r"""
    # Chapter 2 Exercise
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Libraries
    """)
    return


@app.cell
def _():
    # Matrix and Dataframes
    import numpy as np
    import pandas as pd

    # File Management
    import tarfile
    import urllib.request
    from pathlib import Path

    # Preprocessing
    ## Train Test Split
    from sklearn.model_selection import train_test_split

    ## Numerical Data
    from sklearn.impute import SimpleImputer
    from sklearn.preprocessing import FunctionTransformer
    from sklearn.preprocessing import StandardScaler

    ## Categorical Data
    from sklearn.preprocessing import OneHotEncoder

    ## Cluster Similarity
    from sklearn.cluster import KMeans
    from sklearn.metrics.pairwise import rbf_kernel
    from sklearn.neighbors import KNeighborsRegressor

    ## Custom Function
    from sklearn.utils.validation import check_is_fitted
    from sklearn.utils.validation import validate_data
    from sklearn.utils.estimator_checks import check_estimator

    ## Custom Transformer
    from sklearn.base import BaseEstimator
    from sklearn.base import TransformerMixin
    from sklearn.base import MetaEstimatorMixin
    from sklearn.base import clone

    ## Pipeline
    from sklearn.pipeline import Pipeline
    from sklearn.pipeline import make_pipeline
    from sklearn.compose import ColumnTransformer
    from sklearn.compose import make_column_selector

    # Modeling
    ## Models
    from sklearn.svm import SVR

    ## Cross Validation
    from sklearn.model_selection import cross_val_score

    ## Hyperparameter Tuning
    from scipy.stats import randint, expon, loguniform

    from sklearn.model_selection import GridSearchCV
    from sklearn.model_selection import RandomizedSearchCV

    ## Feature Selection
    from sklearn.feature_selection import SelectFromModel
    from sklearn.ensemble import RandomForestRegressor

    # Evaluation
    from sklearn.metrics import root_mean_squared_error

    return (
        BaseEstimator,
        ColumnTransformer,
        FunctionTransformer,
        GridSearchCV,
        KMeans,
        KNeighborsRegressor,
        MetaEstimatorMixin,
        OneHotEncoder,
        Path,
        Pipeline,
        RandomForestRegressor,
        RandomizedSearchCV,
        SVR,
        SelectFromModel,
        SimpleImputer,
        StandardScaler,
        TransformerMixin,
        check_estimator,
        check_is_fitted,
        clone,
        cross_val_score,
        expon,
        loguniform,
        make_column_selector,
        make_pipeline,
        np,
        pd,
        randint,
        rbf_kernel,
        root_mean_squared_error,
        tarfile,
        train_test_split,
        urllib,
        validate_data,
    )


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
    # housing_full = load_housing_data()[:5000]
    housing_full
    return (housing_full,)


@app.cell
def _(mo):
    mo.md(r"""
    ## Train Test Set
    """)
    return


@app.cell
def _(housing_full, np, pd, train_test_split):
    housing_full["income_cat"] = pd.cut(
        housing_full["median_income"],
        bins=[0.0, 1.5, 3.0, 4.5, 6.0, np.inf],
        labels=[1, 2, 3, 4, 5],
    )
    strat_train_set, strat_test_set = train_test_split(
        housing_full,
        test_size=0.2,
        stratify=housing_full["income_cat"],
        random_state=42,
    )
    return strat_test_set, strat_train_set


@app.cell
def _(strat_test_set, strat_train_set):
    housing = strat_train_set.drop("median_house_value", axis=1)
    housing_labels = strat_train_set["median_house_value"].copy()
    housing_test = strat_test_set.drop("median_house_value", axis=1)
    housing_labels_test = strat_test_set["median_house_value"].copy()
    return housing, housing_labels, housing_labels_test, housing_test


@app.cell
def _(mo):
    mo.md(r"""
    ## Preprocessing Pipeline
    """)
    return


@app.cell
def _(BaseEstimator, KMeans, TransformerMixin, rbf_kernel):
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

    cluster_simil = ClusterSimilarity(n_clusters=10, gamma=1.0, random_state=42)

    cat_pipeline = make_pipeline(
        SimpleImputer(strategy="most_frequent"), OneHotEncoder(handle_unknown="ignore")
    )

    num_pipeline = make_pipeline(SimpleImputer(strategy="median"), StandardScaler())

    preprocessing = ColumnTransformer(
        [
            ("bedroom_ratio", ratio_pipeline(), ["total_bedrooms", "total_rooms"]),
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
            ("geo", cluster_simil, ["latitude", "longitude"]),
            ("cat", cat_pipeline, make_column_selector(dtype_include=object)),
        ],
        remainder=num_pipeline,
    )
    preprocessing
    return (preprocessing,)


@app.cell
def _(mo):
    mo.md(r"""
    ## Number 1
    Try a support vector machine regressor (sklearn.svm.SVR) with various1. hyperparameters, such as kernel=\"linear\" (with various values for the C hyperparameter) or kernel=\"rbf\" (with various values for the C and gamma hyperparameters). Note that support vector machines don’t scale well to large datasets, so you should probably train your model on just the first 5,000 instances of the training set and use only 3-fold cross-validation, or else it will take hours. Don’t worry about what the hyperparameters mean for now; these are explained in the online chapter on SVMs at https://homl.info/. How does the best SVR predictor perform?
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ### SVM Regressor Model
    """)
    return


@app.cell
def _(Pipeline, SVR, preprocessing):
    SVR_pipeline = Pipeline([("preprocessing", preprocessing), ("svr", SVR())])
    SVR_pipeline
    return (SVR_pipeline,)


@app.cell
def _(mo):
    mo.md(r"""
    ### Grid Search
    """)
    return


@app.cell
def _():
    param_grid = [
        {
            "svr__kernel": ["linear"],
            "svr__C": [10.0, 30.0, 100.0, 300.0, 1000.0, 3000.0, 10000.0, 30000.0],
        },
        {
            "svr__kernel": ["rbf"],
            "svr__C": [10.0, 30.0, 100.0, 300.0, 1000.0, 3000.0, 10000.0, 30000.0],
            "svr__gamma": [0.5, 1, 2, 4],
        },
    ]
    return (param_grid,)


@app.cell
def _(GridSearchCV, SVR_pipeline, housing, housing_labels, param_grid):
    grid_search = GridSearchCV(
        SVR_pipeline, param_grid, cv=3, scoring="neg_root_mean_squared_error", verbose=2
    )
    # grid_search = HalvingGridSearchCV(SVR_pipeline, param_grid, cv=3, scoring="neg_root_mean_squared_error", verbose=2)
    grid_search.fit(housing.iloc[:5000], housing_labels[:5000])
    return (grid_search,)


@app.cell
def _(grid_search, housing_labels_test, housing_test, root_mean_squared_error):
    grid_svr_model = grid_search.best_estimator_
    grid_svr_pred = grid_svr_model.predict(housing_test)
    grid_svr_rmse = root_mean_squared_error(housing_labels_test, grid_svr_pred)
    print(f"Best Parameters: {grid_search.best_params_}")
    print(f"RMSE: {round(grid_svr_rmse, -2)}")
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Number 2

    Try replacing the GridSearchCV with a RandomizedSearchCV.
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ### Randomized Search
    """)
    return


@app.cell
def _(expon, randint):
    param_distribs = {
        "svr__kernel": ["linear", "rbf"],
        # 'preprocessing__geo__n_clusters': randint(low=1, high=20),
        "svr__C": randint(low=20, high=200_000),
        "svr__gamma": expon(scale=1.0),
    }
    return (param_distribs,)


@app.cell
def _(
    RandomizedSearchCV,
    SVR_pipeline,
    housing,
    housing_labels,
    param_distribs,
):
    rand_search = RandomizedSearchCV(
        SVR_pipeline,
        param_distribs,
        n_iter=50,
        cv=3,
        scoring="neg_root_mean_squared_error",
        random_state=42,
        verbose=2,
    )
    rand_search.fit(housing.iloc[:5000], housing_labels.iloc[:5000])
    return (rand_search,)


@app.cell
def _(housing_labels_test, housing_test, rand_search, root_mean_squared_error):
    rand_svr_model = rand_search.best_estimator_
    rand_svr_pred = rand_svr_model.predict(housing_test)
    rand_svr_rmse = root_mean_squared_error(housing_labels_test, rand_svr_pred)
    print(f"Best Parameters: {rand_search.best_params_}")
    print(f"RMSE: {round(rand_svr_rmse, -2)}")
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Number 3

    Try adding a SelectFromModel transformer in the preparation pipeline to select. only the most important attributes.
    """)
    return


@app.cell
def _(
    Pipeline,
    RandomForestRegressor,
    SVR,
    SelectFromModel,
    preprocessing,
    rand_search,
):
    selector_SVR_pipeline = Pipeline(
        [
            ("preprocessing", preprocessing),
            (
                "selector",
                SelectFromModel(RandomForestRegressor(random_state=42), threshold=0.005),
            ),
            ("svr", SVR()),
        ]
    )
    best_params = rand_search.best_params_
    selector_SVR_pipeline.set_params(**best_params)
    selector_SVR_pipeline
    return (selector_SVR_pipeline,)


@app.cell
def _(housing, housing_labels, selector_SVR_pipeline):
    selector_SVR_pipeline.fit(housing, housing_labels)
    return


@app.cell
def _(
    housing_labels_test,
    housing_test,
    root_mean_squared_error,
    selector_SVR_pipeline,
):
    selector_svr_pred = selector_SVR_pipeline.predict(housing_test)
    selector_svr_rmse = root_mean_squared_error(housing_labels_test, selector_svr_pred)
    print(f"RMSE: {round(selector_svr_rmse, -2)}")
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Number 4

    Try creating a custom transformer that trains a k-nearest neighbors regressor (sklearn.neighbors.KNeighborsRegressor) in its fit() method, and outputs the model’s predictions in its transform() method. The KNN regressor should use only the latitude and longitude as input and predict the median income. Next, add this new transformer to the preprocessing pipeline. This will add a feature representing the smoothed median income over the nearby districts.
    """)
    return


@app.cell
def _(BaseEstimator, MetaEstimatorMixin, TransformerMixin, clone, pd):
    class FeatureFromRegressor(BaseEstimator, TransformerMixin, MetaEstimatorMixin):
        def __init__(self, regressor, target_features):
            self.regressor = regressor
            self.target_features = target_features

        def fit(self, X, y=None):
            if hasattr(X, "columns"):
                self.feature_names_in_ = list(X.columns)
                X_df = X
            else:
                X_df = pd.DataFrame(X)

            self.input_features_ = [c for c in X_df.columns if c not in self.target_features]
            self.regressor_ = clone(self.regressor)
            self.regressor_.fit(X_df[self.input_features_], X_df[self.target_features])
            return self

        def transform(self, X):
            columns = X.columns if hasattr(X, "columns") else None
            X_df = pd.DataFrame(X, columns=columns)
            preds = self.regressor_.predict(X_df[self.input_features_])
            if preds.ndim == 1:
                preds = preds.reshape(-1, 1)
            extra_columns = [f"pred_{t}" for t in self.target_features]
            preds_df = pd.DataFrame(preds, columns=extra_columns, index=X_df.index)
            return pd.concat([X_df, preds_df], axis=1)

        def get_feature_names_out(self, names=None):
            extra_columns = [f"pred_{t}" for t in self.target_features]
            return self.feature_names_in_ + extra_columns

    return (FeatureFromRegressor,)


@app.cell
def _(FeatureFromRegressor, KNeighborsRegressor):
    knn_reg = KNeighborsRegressor(n_neighbors=3, weights="distance")
    knn_transformer = FeatureFromRegressor(knn_reg, ["median_income"])
    return (knn_transformer,)


@app.cell
def _(ColumnTransformer, clone, knn_transformer, preprocessing):
    transformers = [
        (name, clone(transformer), columns)
        for name, transformer, columns in preprocessing.transformers
    ]
    geo_index = [name for name, _, _ in transformers].index("geo")
    transformers[geo_index] = (
        "geo",
        knn_transformer,
        ["latitude", "longitude", "median_income"],
    )
    new_geo_preprocessing = ColumnTransformer(transformers)
    new_geo_preprocessing
    return (new_geo_preprocessing,)


@app.cell
def _(Pipeline, SVR, new_geo_preprocessing, rand_search):
    new_geo_pipeline = Pipeline(
        [
            ("preprocessing", new_geo_preprocessing),
            (
                "svr",
                SVR(
                    C=rand_search.best_params_["svr__C"],
                    gamma=rand_search.best_params_["svr__gamma"],
                    kernel=rand_search.best_params_["svr__kernel"],
                ),
            ),
        ]
    )
    new_geo_pipeline
    return (new_geo_pipeline,)


@app.cell
def _(cross_val_score, housing, housing_labels, new_geo_pipeline, pd):
    new_pipe_rmses = -cross_val_score(
        new_geo_pipeline,
        housing.iloc[:5000],
        housing_labels.iloc[:5000],
        scoring="neg_root_mean_squared_error",
        cv=3,
    )
    pd.Series(new_pipe_rmses).describe()
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Number 5

    Automatically explore some preparation options using RandomizedSearchCV
    """)
    return


@app.cell
def _(
    RandomizedSearchCV,
    expon,
    housing,
    housing_labels,
    loguniform,
    new_geo_pipeline,
):
    param_distribs = {
        "preprocessing__geo__regressor__n_neighbors": range(1, 30),
        "preprocessing__geo__regressor__weights": ["distance", "uniform"],
        "svr__C": loguniform(20, 200_000),
        "svr__gamma": expon(scale=1.0),
    }

    new_geo_rnd_search = RandomizedSearchCV(
        new_geo_pipeline,
        param_distribs,
        n_iter=50,
        cv=3,
        scoring="neg_root_mean_squared_error",
        random_state=42,
        verbose=2,
    )
    new_geo_rnd_search.fit(housing.iloc[:5000], housing_labels.iloc[:5000])
    return new_geo_rnd_search, param_distribs


@app.cell
def _(
    housing_labels_test,
    housing_test,
    new_geo_rnd_search,
    root_mean_squared_error,
):
    new_geo_pred = new_geo_rnd_search.predict(housing_test)
    new_geo_rmse = root_mean_squared_error(housing_labels_test, new_geo_pred)
    print(f"RMSE: {round(new_geo_rmse, -2)}")
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Number 6

    Try to implement the StandardScalerClone class again from scratch, then add support for the inverse_transform() method: executing scaler. inverse_transform(scaler.fit_transform(X)) should return an array very close to X. Then add support for feature names: set feature_names_in_ in the fit() method if the input is a DataFrame. This attribute should be a NumPy array of column names. Lastly, implement the get_feature_names_out() method: it should have one optional input_features=None argument. If passed, the method should check that its length matches n_features_in_, and it should match feature_names_in_ if it is defined; then input_features should be returned. If input_features is None, then the method should either return feature_names_in_ if it is defined or np.array([\"x0\", \"x1\", ...]) with length n_features_in_ otherwise.
    """)
    return


@app.cell
def _(BaseEstimator, TransformerMixin, check_is_fitted, np, validate_data):
    class StandardScalerClone(TransformerMixin, BaseEstimator):
        def __init__(self, with_mean=True):
            self.with_mean = with_mean

        def fit(self, X, y=None):
            X = validate_data(self, X, ensure_2d=True, reset=False)
            self.n_features_in_ = X.shape[1]
            if self.with_mean:
                self.mean_ = np.mean(X, axis=0)
            self.scale_ = np.std(X, axis=0, ddof=0)
            self.scale_[self.scale_ == 0] = 1
            return self

        def transform(self, X):
            check_is_fitted(self)
            X = validate_data(self, X, ensure_2d=True, reset=False)
            if self.with_mean:
                X = X - self.mean_
            return X / self.scale_

        def inverse_transform(self, X):
            check_is_fitted(self)
            X = validate_data(self, X, ensure_2d=True, reset=False)
            return X * self.scale_ + self.mean_

        def get_feature_names_out(self, input_features=None):
            if input_features is None:
                return getattr(
                    self,
                    "feature_names_in_",
                    [f"x{i}" for i in range(self.n_features_in_)],
                )
            else:
                if len(input_features) != self.n_features_in_:
                    raise ValueError("Invalid number of features")
            if hasattr(self, "feature_names_in_") and not np.all(
                self.feature_names_in_ == input_features
            ):
                raise ValueError("input_features ≠ feature_names_in_")
            return input_features

    return (StandardScalerClone,)


@app.cell
def _(StandardScalerClone, check_estimator):
    check_estimator(StandardScalerClone())
    return


if __name__ == "__main__":
    app.run()
