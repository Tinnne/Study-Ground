import marimo

__generated_with = "0.25.2"
app = marimo.App()


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # 11. SVM Regressor
    Train and fine-tune an SVM regressor on the California housing dataset.
    1. Load the dataset using `sklearn.datasets.fetch_california_housing()`.
    2. Train and fine-tune an SVM regressor
    3. With 20,000 instances, SVMs can be slow, so use less instances for hyperparameter tuning.
    """)
    return


@app.cell
def _():
    from sklearn.model_selection import train_test_split
    from sklearn.datasets import fetch_california_housing

    california = fetch_california_housing(as_frame=True)
    Xtr, Xte, ytr, yte = train_test_split(
        california.data,
        california.target,
        test_size=0.2,
        random_state=42,
    )
    return Xte, Xtr, yte, ytr


@app.cell
def _(Xtr, ytr):
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler
    from sklearn.svm import SVR
    from sklearn.model_selection import cross_val_score

    svm_reg = make_pipeline(StandardScaler(), SVR(cache_size=2000, tol=0.01))
    cross_val_score(svm_reg, Xtr, ytr).mean()
    return (svm_reg,)


@app.cell
def _(svm_reg):
    print(svm_reg.get_params())
    return


@app.cell
def _():
    from scipy.stats import loguniform

    params = [
        {
            "svr__kernel": ["rbf"],
            "svr__C": loguniform(1, 100),
            "svr__gamma": loguniform(0.001, 0.1),
        },
        # {
        #     "svr__kernel": ["poly"],
        #     "svr__C": loguniform(1, 100),
        #     "svr__gamma": loguniform(0.001, 0.1),
        #     "svr__degree": range(2, 6),
        # },
    ]
    return (params,)


@app.cell
def _(Xtr, params, svm_reg, ytr):
    import numpy as np
    from tqdm import tqdm
    from tqdm_joblib import tqdm_joblib
    from sklearn.model_selection import RandomizedSearchCV

    ITER = 200
    CV = 5

    rnd_svm_reg = RandomizedSearchCV(
        svm_reg,
        params,
        n_iter=ITER,
        n_jobs=-1,
        cv=CV,
        random_state=42,
    )

    rng = np.random.RandomState(42)
    idx = rng.choice(len(Xtr), 5000, replace=False)
    with tqdm_joblib(tqdm(desc="Search", total=ITER * CV)):
        rnd_svm_reg.fit(Xtr.iloc[idx], ytr.iloc[idx])
    return (rnd_svm_reg,)


@app.cell
def _(rnd_svm_reg):
    rnd_svm_reg.best_params_
    return


@app.cell
def _(rnd_svm_reg):
    rnd_svm_reg.best_score_
    return


@app.cell
def _(Xtr, rnd_svm_reg, ytr):
    from sklearn.base import clone

    svm_final = clone(rnd_svm_reg.best_estimator_)
    svm_final.fit(Xtr, ytr)
    return (svm_final,)


@app.cell
def _(Xte, svm_final, yte):
    from sklearn.metrics import (
        r2_score,
        root_mean_squared_error,
        mean_absolute_error,
        mean_squared_error,
    )

    rnd_svm_pred = svm_final.predict(Xte)

    print(f"R2: {r2_score(yte, rnd_svm_pred)}")
    print(f"RMSE: {root_mean_squared_error(yte, rnd_svm_pred)}")
    print(f"MSE: {mean_squared_error(yte, rnd_svm_pred)}")
    print(f"MAE: {mean_absolute_error(yte, rnd_svm_pred)}")
    return


if __name__ == "__main__":
    app.run()
