import marimo

__generated_with = "0.23.16"
app = marimo.App(width="medium")


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Chapter 2 Exercise
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Number 7

    Tackle a regression task of your choice by following the process you learned in this chapter. For example, you can try tackling the Vehicle dataset, where the goal is to predict the selling price of a used car, based on its age, the number of kilometers it has driven, its make and model, and more. Another good dataset to try is the Bike Sharing dataset: the objective is to predict the number of bikes rented within a period of time (column cnt), based on the day of the week, the time, and the weather conditions.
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
    # Math
    import math

    # Matrix and Dataframes
    import numpy as np
    import pandas as pd

    # Data Visualization
    import seaborn as sns
    import matplotlib.pyplot as plt
    from pandas.plotting import scatter_matrix

    # File Management
    import os
    import tarfile
    import urllib.request
    from pathlib import Path
    import kagglehub

    # Preprocessing
    from sklearn.impute import SimpleImputer
    from sklearn.preprocessing import StandardScaler
    from sklearn.preprocessing import OneHotEncoder
    from sklearn.preprocessing import FunctionTransformer

    ## Train Test Split
    from sklearn.model_selection import train_test_split

    ## Cluster Similarity
    from sklearn.cluster import KMeans
    from sklearn.metrics.pairwise import rbf_kernel
    from sklearn.neighbors import KNeighborsRegressor

    ## Custom Function
    from sklearn.utils.validation import check_array
    from sklearn.utils.validation import check_is_fitted
    from sklearn.utils.validation import validate_data
    from sklearn.utils.estimator_checks import check_estimator

    ## Custom Transformer
    from sklearn.base import clone
    from sklearn.base import BaseEstimator
    from sklearn.base import TransformerMixin
    from sklearn.base import MetaEstimatorMixin

    ## Pipeline
    from sklearn.pipeline import Pipeline
    from sklearn.pipeline import make_pipeline
    from sklearn.compose import ColumnTransformer
    from sklearn.compose import make_column_selector

    # Modeling
    ## Models
    from sklearn.svm import SVR
    from xgboost import XGBRegressor
    from sklearn.ensemble import RandomForestRegressor

    ## Pipeline
    from sklearn.compose import TransformedTargetRegressor

    ## Cross Validation
    from sklearn.model_selection import cross_val_score

    ## Hyperparameter Tuning
    from scipy.stats import randint, expon, loguniform

    from sklearn.model_selection import GridSearchCV
    from sklearn.model_selection import RandomizedSearchCV

    from sklearn.experimental import enable_halving_search_cv
    from sklearn.model_selection import HalvingGridSearchCV
    from sklearn.model_selection import HalvingRandomSearchCV

    ## Feature Selection
    from sklearn.feature_selection import SelectFromModel

    # Evaluation
    import shap
    from sklearn.metrics import r2_score
    from sklearn.metrics import mean_absolute_error
    from sklearn.metrics import mean_squared_error
    from sklearn.metrics import root_mean_squared_error

    # Deployment
    import joblib as jb

    # Config
    ## Pipeline
    from sklearn import set_config
    set_config(transform_output="pandas")

    ## Warnings
    import warnings
    warnings.filterwarnings("ignore", category=UserWarning, module="sklearn.preprocessing._encoders")
    return (
        BaseEstimator,
        ColumnTransformer,
        FunctionTransformer,
        GridSearchCV,
        OneHotEncoder,
        Path,
        Pipeline,
        RandomForestRegressor,
        SimpleImputer,
        StandardScaler,
        TransformedTargetRegressor,
        TransformerMixin,
        XGBRegressor,
        check_is_fitted,
        jb,
        kagglehub,
        make_column_selector,
        make_pipeline,
        math,
        mean_absolute_error,
        mean_squared_error,
        np,
        os,
        pd,
        plt,
        r2_score,
        root_mean_squared_error,
        scatter_matrix,
        shap,
        sns,
        train_test_split,
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Load Dataset
    """)
    return


@app.cell
def _(Path, kagglehub, os):
    dataset_folder = Path("datasets/nehalbirla/vehicle-dataset-from-cardekho/versions/4")
    if not dataset_folder.exists():
        os.environ["KAGGLEHUB_CACHE"] = os.getcwd()
        path = kagglehub.dataset_download("nehalbirla/vehicle-dataset-from-cardekho")
    return (dataset_folder,)


@app.cell
def _(dataset_folder, pd):
    cars_full = pd.read_csv(dataset_folder / "Car details v3.csv")
    cars_full = cars_full.dropna()
    return (cars_full,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### EDA
    """)
    return


@app.cell
def _(cars_full):
    cars_full
    return


@app.cell
def _(cars_full):
    cars_full.info()
    return


@app.cell
def _(cars_full):
    cars_full.describe()
    return


@app.cell
def _(cars_full, np, pd, train_test_split):
    cars_full["selling_price_cat"] = pd.cut(cars_full["selling_price"],
                                       bins=[0., 1_000_000, 2_000_000, 4_000_000, np.inf],
                                       labels=[1, 2, 3, 4])
    strat_train_set, strat_test_set = train_test_split(cars_full, test_size=0.2,
                                                       stratify=cars_full['selling_price_cat'],
                                                       random_state=42)
    return strat_test_set, strat_train_set


@app.cell
def _(plt):
    plt.rc('font', size=14)
    plt.rc('axes', labelsize=14, titlesize=14)
    plt.rc('legend', fontsize=14)
    plt.rc('xtick', labelsize=10)
    plt.rc('ytick', labelsize=10)
    return


@app.cell
def _(np, pd):
    def clean_torque_plot(torque):
        text = torque.str.replace(",", "")
        temp_df = text.str.extract(r"(\d+\.?\d*)\D*(\d+\.?\d*)?\-?(\d+\.?\d*)?")
        temp_df.columns = ["torque", "rpm_low", "rpm_high"]
        for col in temp_df.columns:
            temp_df[col] = pd.to_numeric(temp_df[col], errors='coerce')
        clean_torque = temp_df["torque"]
        clean_torque = np.where(torque.str.contains("kg", case=False), clean_torque*9.8, clean_torque)
        clean_torque = clean_torque.round(2)
        final_rpm = np.where(temp_df["rpm_high"].isna(), temp_df["rpm_low"], (temp_df["rpm_low"]+temp_df["rpm_high"])/2)
        return pd.DataFrame({
            "a": clean_torque,
            "b": final_rpm
        })

    return (clean_torque_plot,)


@app.cell
def _(clean_torque_plot, np, strat_train_set):
    cars_plot = strat_train_set.copy().reset_index(drop=True)

    cars_plot["brand"] = cars_plot["name"].str.split().str[0]

    cars_plot["age"] = 2020-cars_plot["year"]

    cars_plot["mileage"] = cars_plot["mileage"].str.extract(r"(\d+\.?\d*)").astype(float)
    cars_plot["engine"] = cars_plot["engine"].str.extract(r"(\d+)").astype(float)
    cars_plot["max_power"] = cars_plot["max_power"].str.extract(r"(\d+\.?\d*)").astype(float)

    cars_plot["km_per_year"] = cars_plot["km_driven"]/np.where(cars_plot["age"]==0, 1, cars_plot["age"])

    cars_plot[["torque", "rpm"]] = clean_torque_plot(cars_plot["torque"])
    cars_plot
    return (cars_plot,)


@app.cell
def _(cars_plot, plt):
    cars_plot.hist(bins=25, figsize=(12, 12))
    plt.tight_layout()
    plt.show()
    return


@app.cell
def _(cars_plot, plt, sns):
    corr_matrix = cars_plot.corr(numeric_only=True)
    plt.figure(figsize=(12, 10))
    sns.heatmap(corr_matrix, cmap="coolwarm", annot=True, linewidth=.5)
    plt.show()
    return


@app.cell
def _(cars_plot, plt, scatter_matrix):
    attributes_num = cars_plot.select_dtypes(include='number').columns
    scatter_matrix(cars_plot[attributes_num], figsize=(12,12))
    plt.tight_layout()
    plt.show()
    return


@app.cell
def _(cars_plot, math, plt):
    attributes_obj = cars_plot.select_dtypes(include=object)
    attributes_obj = [c for c in attributes_obj if cars_plot[c].nunique()<30]
    num_cols = len(attributes_obj)
    fig, axes = plt.subplots(math.ceil(num_cols/3), 3, figsize=(12, math.ceil(num_cols/3)*4))
    axes = axes.flatten()

    for i, col in enumerate(attributes_obj):
        cars_plot[col].value_counts().plot(kind="bar", ax=axes[i])
    plt.tight_layout()
    plt.show()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Train Test Split
    """)
    return


@app.cell
def _(strat_test_set, strat_train_set):
    cars = strat_train_set.drop("selling_price", axis=1)
    cars_labels = strat_train_set["selling_price"].copy()
    cars_test = strat_test_set.drop("selling_price", axis=1)
    cars_labels_test = strat_test_set["selling_price"].copy()
    return cars, cars_labels, cars_labels_test, cars_test


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Feature Engineering
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Age Pipeline
    """)
    return


@app.cell
def _(FunctionTransformer, make_pipeline):
    def age(X):
        return 2020-X

    def age_name(function_transformer, feature_names_in):
        return ["age"]

    age_pipeline = make_pipeline(
        FunctionTransformer(age, feature_names_out=age_name)
    )
    return (age_pipeline,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Brand Pipeline
    """)
    return


@app.cell
def _(
    BaseEstimator,
    FunctionTransformer,
    Pipeline,
    TransformerMixin,
    check_is_fitted,
    pd,
):
    # Brand Extractor
    def brand(X):
        X = X.iloc[:, 0]
        return X.str.split().str[0]

    def brand_name(function_transformer, feature_names_in):
        return ["brand"]

    # Brand Grouper
    class RareBrandGrouper(BaseEstimator, TransformerMixin):
        def __init__(self, threshold=0.05):
            self.threshold = threshold
            self.rare_brands_ = None

        def fit(self, X, y=None):
            series = pd.Series(X.iloc[:, 0]) if hasattr(X, "iloc") else pd.Series(X[:, 0])
            brand_counts = series.value_counts(normalize=True)
            self.rare_brands_ = brand_counts[brand_counts < self.threshold].index
            return self

        def transform(self, X):
            check_is_fitted(self, attributes=["rare_brands_"])
            series = pd.Series(X.iloc[:, 0]) if hasattr(X, "iloc") else pd.Series(X[:, 0])
            series = series.replace(self.rare_brands_, "Other")
            return series.to_numpy().reshape(-1, 1)

        def get_feature_names_out(self, feature_names_in=None):
            return ["brand"]

    brand_pipeline = Pipeline([
        ("extract_brand", FunctionTransformer(brand, feature_names_out=brand_name)),
        ("group_rare_brand", RareBrandGrouper(threshold=0.05))
    ])
    return (brand_pipeline,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Units Remover
    """)
    return


@app.cell
def _(FunctionTransformer, make_pipeline, pd):
    def remove_units(X):
        X = X.iloc[:, 0]
        X = X.str.replace(",", "")
        X = X.str.extract(r"(\d+\.?\d*)")
        return pd.to_numeric(X.iloc[:, 0], errors="coerce").to_numpy().reshape(-1, 1)

    remove_units_pipeline = make_pipeline(
        FunctionTransformer(remove_units, feature_names_out="one-to-one")
    )
    return (remove_units_pipeline,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Torque Pipeline
    """)
    return


@app.cell
def _(FunctionTransformer, make_pipeline, np, pd):
    def clean_torque(X):
        X = X.iloc[:, 0]
        text = X.str.replace(",", "")
        temp_df = text.str.extract(r"(\d+\.?\d*)\D*(\d+\.?\d*)?\-?(\d+\.?\d*)?")
        temp_df.columns = ["torque", "rpm_low", "rpm_high"]
        for col in temp_df.columns:
            temp_df[col] = pd.to_numeric(temp_df[col], errors='coerce')
        clean_torque = temp_df["torque"]
        clean_torque = np.where(X.str.contains("kg", case=False), clean_torque*9.8, clean_torque).round(2)
        final_rpm = np.where(temp_df["rpm_high"].isna(), temp_df["rpm_low"], (temp_df["rpm_low"]+temp_df["rpm_high"])/2)
        result = pd.DataFrame({
            "a": clean_torque,
            "b": final_rpm
        })
        return result.to_numpy()

    def clean_torque_name(function_transformer, feature_names_in):
        return ["torque", "rpm"]

    clean_torque_pipeline = make_pipeline(
        FunctionTransformer(clean_torque, feature_names_out=clean_torque_name)
    )
    return (clean_torque_pipeline,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Km Driven per year
    """)
    return


@app.cell
def _(FunctionTransformer, make_pipeline):
    def km_per_year(X):
        km_driven = X.iloc[:, 0]
        year = X.iloc[:, 1]
        calculated_age = 2020-year
        calculated_age = calculated_age.fillna(1).replace(0, 1)
        return km_driven/calculated_age

    def km_per_year_name(function_transformer, feature_names_in):
        return ["km_per_year"]

    km_per_year_pipeline = make_pipeline(
        FunctionTransformer(km_per_year, feature_names_out=km_per_year_name)
    )
    return (km_per_year_pipeline,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Pipeline
    """)
    return


@app.cell
def _(
    ColumnTransformer,
    age_pipeline,
    brand_pipeline,
    clean_torque_pipeline,
    km_per_year_pipeline,
    remove_units_pipeline,
):
    feature_engineering = ColumnTransformer([
        # Passthroughs & Drops
        ("km_driven", "passthrough", ["km_driven"]),
        ("drop_col", "drop", ["selling_price_cat"]),

        # Simple Transformations
        ("age", age_pipeline, ["year"]),
        ("mileage", remove_units_pipeline, ["mileage"]),
        ("engine", remove_units_pipeline, ["engine"]),
        ("max_power", remove_units_pipeline, ["max_power"]),

        # Multi-Column or Complex Pipelines
        ("brand", brand_pipeline, ["name"]),
        ("km_per_year", km_per_year_pipeline, ["km_driven", "year"]),
        ("torque", clean_torque_pipeline, ["torque"]),
    ], remainder="passthrough", verbose_feature_names_out=False)
    return (feature_engineering,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Data Preprocessing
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
        StandardScaler()
    )

    cat_pipeline = make_pipeline(
        SimpleImputer(strategy="most_frequent"),
        OneHotEncoder(handle_unknown="ignore", drop="first", sparse_output=False)
    )

    num_pipeline = make_pipeline(
        SimpleImputer(strategy="median"),
        StandardScaler()
    )
    return cat_pipeline, log_pipeline, num_pipeline


@app.cell
def _(
    ColumnTransformer,
    cat_pipeline,
    log_pipeline,
    make_column_selector,
    num_pipeline,
):
    preprocessing = ColumnTransformer([
        ("log", log_pipeline, ["age", "km_driven", "km_per_year", "torque", "rpm"]),
        ("cat", cat_pipeline, make_column_selector(dtype_include=object)),
    ], remainder=num_pipeline, verbose_feature_names_out=False)
    return (preprocessing,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Modeling
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Random Forest Regressor
    """)
    return


@app.cell
def _(
    Pipeline,
    RandomForestRegressor,
    TransformedTargetRegressor,
    cars,
    cars_labels,
    cars_labels_test,
    cars_test,
    feature_engineering,
    mean_absolute_error,
    mean_squared_error,
    np,
    plt,
    preprocessing,
    r2_score,
    root_mean_squared_error,
):
    RF = RandomForestRegressor()
    RF_pipeline = Pipeline([
        ("feature_engineering", feature_engineering),
        ("preprocessing", preprocessing),
        ("rf", RF)
    ])

    RF_model = TransformedTargetRegressor(
        regressor=RF_pipeline,
        func=np.log1p,
        inverse_func=np.expm1
    )

    RF_model.fit(cars, cars_labels)
    RF_pred = RF_model.predict(cars_test)

    plt.scatter(cars_labels_test, RF_pred)
    _min_val = min(cars_labels_test.min(), RF_pred.min())
    _max_val = max(cars_labels_test.max(), RF_pred.max())
    plt.plot([_min_val, _max_val], [_min_val, _max_val], color="red", linestyle="--")
    plt.show()

    RF_r2 = r2_score(cars_labels_test, RF_pred)
    RF_mae = mean_absolute_error(cars_labels_test, RF_pred)
    RF_mse = mean_squared_error(cars_labels_test, RF_pred)
    RF_rmse = root_mean_squared_error(cars_labels_test, RF_pred)
    print(f"r2: {RF_r2:,.4f}\nMAE: {RF_mae:,.0f}\nMSE: {RF_mse:,.0f}\nRMSE: {RF_rmse:,.0f}")
    return (RF_model,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### XGBoost Regressor
    """)
    return


@app.cell
def _(
    Pipeline,
    TransformedTargetRegressor,
    XGBRegressor,
    cars,
    cars_labels,
    cars_labels_test,
    cars_test,
    feature_engineering,
    mean_absolute_error,
    mean_squared_error,
    np,
    plt,
    preprocessing,
    r2_score,
    root_mean_squared_error,
):
    XGB = XGBRegressor()
    XGB_pipeline = Pipeline([
        ("feature_engineering", feature_engineering),
        ("preprocessing", preprocessing),
        ("xgb", XGB)
    ])

    XGB_model = TransformedTargetRegressor(
        regressor=XGB_pipeline,
        func=np.log1p,
        inverse_func=np.expm1,

    )
    XGB_model.fit(cars, cars_labels)
    XGB_pred = XGB_model.predict(cars_test)

    plt.scatter(cars_labels_test, XGB_pred)
    _min_val = min(cars_labels_test.min(), XGB_pred.min())
    _max_val = max(cars_labels_test.max(), XGB_pred.max())
    plt.plot([_min_val, _max_val], [_min_val, _max_val], color="red", linestyle="--")
    plt.show()

    XGB_r2 = r2_score(cars_labels_test, XGB_pred)
    XGB_mae = mean_absolute_error(cars_labels_test, XGB_pred)
    XGB_mse = mean_squared_error(cars_labels_test, XGB_pred)
    XGB_rmse = root_mean_squared_error(cars_labels_test, XGB_pred)
    print(f"r2: {XGB_r2:,.4f}\nMAE: {XGB_mae:,.0f}\nMSE: {XGB_mse:,.0f}\nRMSE: {XGB_rmse:,.0f}")
    return (XGB_model,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Hyperparameter Tuning
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Random Forest Regressor
    """)
    return


@app.cell
def _():
    RF_param_grid = [{
        'regressor__feature_engineering__brand__group_rare_brand__threshold': [0.0, 0.02, 0.05, 0.1, 1]
    }]
    return (RF_param_grid,)


@app.cell
def _(GridSearchCV, RF_model, RF_param_grid, cars, cars_labels, cars_test):
    RF_grid_search = GridSearchCV(RF_model, RF_param_grid, cv=5, scoring='neg_root_mean_squared_error', verbose=1)
    RF_grid_search.fit(cars, cars_labels)
    RF_GS_pred = RF_grid_search.predict(cars_test)
    print(f"Best Parameters: {RF_grid_search.best_params_}")
    return RF_GS_pred, RF_grid_search


@app.cell
def _(
    RF_GS_pred,
    RF_grid_search,
    cars_labels_test,
    mean_absolute_error,
    mean_squared_error,
    pd,
    plt,
    r2_score,
    root_mean_squared_error,
):
    # Plots
    _fig, _axes = plt.subplots(1, 3, figsize=(18, 5))

    # --- PLOT 1: Actual vs Predicted ---
    _axes[0].scatter(cars_labels_test, RF_GS_pred, alpha=0.3)
    _min_val = min(cars_labels_test.min(), RF_GS_pred.min())
    _max_val = max(cars_labels_test.max(), RF_GS_pred.max())
    _axes[0].plot([_min_val, _max_val], [_min_val, _max_val], color="red", linestyle="--")
    _axes[0].set_title("Actual vs Predicted")
    _axes[0].set_xlabel("Actual")
    _axes[0].set_ylabel("Predicted")

    # --- PLOT 2: Residual Analysis ---
    _residuals = cars_labels_test - RF_GS_pred
    _axes[1].scatter(RF_GS_pred, _residuals, alpha=0.3)
    _axes[1].axhline(0, color='red', linestyle='--')
    _axes[1].set_title("Residual Analysis")
    _axes[1].set_xlabel("Predicted Price")
    _axes[1].set_ylabel("Residual (Error)")

    # --- PLOT 3: Distribution of Errors ---
    _axes[2].hist(_residuals, bins=50)
    _axes[2].set_title("Distribution of Errors")

    plt.tight_layout()
    plt.show()

    # Metrics
    RF_GS_r2 = r2_score(cars_labels_test, RF_GS_pred)
    RF_GS_mae = mean_absolute_error(cars_labels_test, RF_GS_pred)
    RF_GS_mse = mean_squared_error(cars_labels_test, RF_GS_pred)
    RF_GS_rmse = root_mean_squared_error(cars_labels_test, RF_GS_pred)
    print(f"r2: {RF_GS_r2:,.4f}\nMAE: {RF_GS_mae:,.0f}\nMSE: {RF_GS_mse:,.0f}\nRMSE: {RF_GS_rmse:,.0f}")

    # Model Consistency
    _cv_results = pd.DataFrame(RF_grid_search.cv_results_)
    _best_index = RF_grid_search.best_index_
    _fold_scores = _cv_results.loc[_best_index, ['split0_test_score', 'split1_test_score', 'split2_test_score', 'split3_test_score', 'split4_test_score']]
    print(f"Standard Deviation across folds:{_fold_scores.std():,.2f}")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### XGBoost Regressor
    """)
    return


@app.cell
def _():
    XGB_param_grid = [{
        # 'regressor__xgb__subsample': [0.8],
        # 'regressor__xgb__colsample_bytree': [0.8],
        # 'regressor__xgb__gamma': [0, 0.1],
        # 'regressor__xgb__learning_rate': [0.01, 0.03, 0.1],
        # 'regressor__xgb__max_depth': [4, 6, 8],
        # 'regressor__xgb__min_child_weight': [1, 4, 16],
        # 'regressor__xgb__n_estimators': [400, 1600],
        'regressor__feature_engineering__brand__group_rare_brand__threshold': [0.0, 0.02, 0.05, 0.1, 1]
    }]
    return (XGB_param_grid,)


@app.cell
def _(GridSearchCV, XGB_model, XGB_param_grid, cars, cars_labels, cars_test):
    # Model Training
    XGB_grid_search = GridSearchCV(XGB_model, XGB_param_grid, cv=5, scoring='neg_root_mean_squared_error', verbose=1)
    XGB_grid_search.fit(cars, cars_labels)
    XGB_GS_pred = XGB_grid_search.predict(cars_test)
    print(f"Best Parameters: {XGB_grid_search.best_params_}")
    return XGB_GS_pred, XGB_grid_search


@app.cell
def _(
    XGB_GS_pred,
    XGB_grid_search,
    cars_labels_test,
    mean_absolute_error,
    mean_squared_error,
    pd,
    plt,
    r2_score,
    root_mean_squared_error,
):
    # Plots
    _fig, _axes = plt.subplots(1, 3, figsize=(18, 5))

    # --- PLOT 1: Actual vs Predicted ---
    _axes[0].scatter(cars_labels_test, XGB_GS_pred, alpha=0.3)
    _min_val = min(cars_labels_test.min(), XGB_GS_pred.min())
    _max_val = max(cars_labels_test.max(), XGB_GS_pred.max())
    _axes[0].plot([_min_val, _max_val], [_min_val, _max_val], color="red", linestyle="--")
    _axes[0].set_title("Actual vs Predicted")
    _axes[0].set_xlabel("Actual")
    _axes[0].set_ylabel("Predicted")

    # --- PLOT 2: Residual Analysis ---
    _residuals = cars_labels_test - XGB_GS_pred
    _axes[1].scatter(XGB_GS_pred, _residuals, alpha=0.3)
    _axes[1].axhline(0, color='red', linestyle='--')
    _axes[1].set_title("Residual Analysis")
    _axes[1].set_xlabel("Predicted Price")
    _axes[1].set_ylabel("Residual (Error)")

    # --- PLOT 3: Distribution of Errors ---
    _axes[2].hist(_residuals, bins=50)
    _axes[2].set_title("Distribution of Errors")

    plt.tight_layout()
    plt.show()

    # Metrics
    XGB_GS_r2 = r2_score(cars_labels_test, XGB_GS_pred)
    XGB_GS_mae = mean_absolute_error(cars_labels_test, XGB_GS_pred)
    XGB_GS_mse = mean_squared_error(cars_labels_test, XGB_GS_pred)
    XGB_GS_rmse = root_mean_squared_error(cars_labels_test, XGB_GS_pred)
    print(f"r2: {XGB_GS_r2:,.4f}\nMAE: {XGB_GS_mae:,.0f}\nMSE: {XGB_GS_mse:,.0f}\nRMSE: {XGB_GS_rmse:,.0f}")

    # Model Consistency
    _cv_results = pd.DataFrame(XGB_grid_search.cv_results_)
    _best_index = XGB_grid_search.best_index_
    _fold_scores = _cv_results.loc[_best_index, ['split0_test_score', 'split1_test_score', 'split2_test_score', 'split3_test_score', 'split4_test_score']]
    print(f"Standard Deviation across folds:{_fold_scores.std():,.2f}")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## SHAP Evaluation
    """)
    return


@app.cell
def _(Pipeline, XGB_grid_search, cars_test, shap):
    _my_pipeline = XGB_grid_search.best_estimator_.regressor_
    _preprocessor_pipeline = Pipeline(_my_pipeline.steps[:-1])
    _X_test_transformed = _preprocessor_pipeline.transform(cars_test)
    _XGB_model = _my_pipeline.named_steps['xgb']

    _explainer = shap.Explainer(_XGB_model, _X_test_transformed)
    _shap_values = _explainer(_X_test_transformed)

    shap.summary_plot(_shap_values, _X_test_transformed)
    return


@app.cell
def _(Pipeline, RF_grid_search, cars_test, shap):
    _my_pipeline = RF_grid_search.best_estimator_.regressor_
    _preprocessor_pipeline = Pipeline(_my_pipeline.steps[:-1])
    _X_test_transformed = _preprocessor_pipeline.transform(cars_test)
    _RF_model = _my_pipeline.named_steps['rf']

    _explainer = shap.Explainer(_RF_model, _X_test_transformed)
    _shap_values = _explainer(_X_test_transformed)

    shap.summary_plot(_shap_values, _X_test_transformed)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Saving the Model
    """)
    return


@app.cell
def _(XGB_grid_search, jb):
    final_model = XGB_grid_search.best_estimator_
    jb.dump(final_model, "my_vehicle_model.pkl")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Testing the Model
    """)
    return


@app.cell
def _(cars_test, jb):
    imported_model = jb.load("my_vehicle_model.pkl")
    imported_model_pred = imported_model.predict(cars_test)
    return (imported_model_pred,)


@app.cell
def _(
    XGB_grid_search,
    cars_labels_test,
    imported_model_pred,
    mean_absolute_error,
    mean_squared_error,
    pd,
    plt,
    r2_score,
    root_mean_squared_error,
):
    # Plots
    _fig, _axes = plt.subplots(1, 3, figsize=(18, 5))

    # --- PLOT 1: Actual vs Predicted ---
    _axes[0].scatter(cars_labels_test, imported_model_pred, alpha=0.3)
    _min_val = min(cars_labels_test.min(), imported_model_pred.min())
    _max_val = max(cars_labels_test.max(), imported_model_pred.max())
    _axes[0].plot([_min_val, _max_val], [_min_val, _max_val], color="red", linestyle="--")
    _axes[0].set_title("Actual vs Predicted")
    _axes[0].set_xlabel("Actual")
    _axes[0].set_ylabel("Predicted")

    # --- PLOT 2: Residual Analysis ---
    residuals = cars_labels_test - imported_model_pred
    _axes[1].scatter(imported_model_pred, residuals, alpha=0.3)
    _axes[1].axhline(0, color='red', linestyle='--')
    _axes[1].set_title("Residual Analysis")
    _axes[1].set_xlabel("Predicted Price")
    _axes[1].set_ylabel("Residual (Error)")

    # --- PLOT 3: Distribution of Errors ---
    _axes[2].hist(residuals, bins=50)
    _axes[2].set_title("Distribution of Errors")

    plt.tight_layout()
    plt.show()

    # Metrics
    imported_model_r2 = r2_score(cars_labels_test, imported_model_pred)
    imported_model_mae = mean_absolute_error(cars_labels_test, imported_model_pred)
    imported_model_mse = mean_squared_error(cars_labels_test, imported_model_pred)
    imported_model_rmse = root_mean_squared_error(cars_labels_test, imported_model_pred)
    print(f"r2: {imported_model_r2:,.4f}\nMAE: {imported_model_mae:,.0f}\nMSE: {imported_model_mse:,.0f}\nRMSE: {imported_model_rmse:,.0f}")

    # Model Consistency
    cv_results = pd.DataFrame(XGB_grid_search.cv_results_)
    best_index = XGB_grid_search.best_index_
    fold_scores = cv_results.loc[best_index, ['split0_test_score', 'split1_test_score', 'split2_test_score', 'split3_test_score', 'split4_test_score']]
    print(f"Standard Deviation across folds:{fold_scores.std():,.2f}")
    return


if __name__ == "__main__":
    app.run()
