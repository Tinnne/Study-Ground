import marimo

__generated_with = "0.24.0"
app = marimo.App(
    width="full",
    css_file="/home/tinne/.config/marimo/github-dark-default.css",
)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # 10. Image Clustering

    1. Load the dataset using `sklearn.datasets.fetch_olivetti_faces()` fuction
    2. Split the dataset into train, val, and test using stratified split
    3. Cluster the images using k-means
    4. Visualize the clusters and see if each cluster have similar faces
    """)
    return


@app.cell
def _():
    import marimo as mo

    return (mo,)


@app.cell
def _():
    SEED = 42
    return (SEED,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Load the dataset
    """)
    return


@app.cell
def _():
    from sklearn.datasets import fetch_olivetti_faces

    return (fetch_olivetti_faces,)


@app.cell
def _(fetch_olivetti_faces):
    X, y = fetch_olivetti_faces(return_X_y=True)
    print(X.shape, y.shape)
    return X, y


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Split the dataset into train, test, val
    """)
    return


@app.cell
def _():
    from sklearn.model_selection import train_test_split

    return (train_test_split,)


@app.cell
def _(SEED, X, train_test_split, y):
    Xtr, Xtmp, ytr, ytmp = train_test_split(
        X,
        y,
        test_size=0.4,
        stratify=y,
        random_state=SEED,
    )
    Xte, Xval, yte, yval = train_test_split(
        Xtmp,
        ytmp,
        test_size=0.5,
        stratify=ytmp,
        random_state=SEED,
    )
    print(Xtr.shape, ytr.shape)
    print(Xval.shape, yval.shape)
    print(Xte.shape, yte.shape)
    return Xtr, Xval, ytr, yval


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Train a K-Means Model
    """)
    return


@app.cell
def _():
    from sklearn.metrics import silhouette_score
    from sklearn.cluster import KMeans

    return KMeans, silhouette_score


@app.cell
def _(KMeans, SEED, Xtr, silhouette_score):
    inertia = 1
    for _i in range(1, 21):
        _kmeans = KMeans(n_clusters=_i, n_init=10, max_iter=300, random_state=SEED)
        _kmeans.fit(Xtr)
        if _i == 1:
            change = 0
            silhouette = 0
        else:
            change = (inertia - _kmeans.inertia_) / inertia
            silhouette = silhouette_score(Xtr, _kmeans.labels_)
        inertia = _kmeans.inertia_
        print(f"{_i}: {inertia:.2f} ({change:.2%}), {silhouette:.3f}")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Based on the silhoutte score and inertia, the best cluster number is 7, since it have the lowes silhoutte score. However 5 is also a strong contender since the elbow stops there and it have a pretty good silhouette score.
    """)
    return


@app.cell
def _(KMeans, SEED, Xtr):
    kmeans = KMeans(n_clusters=7, n_init=10, max_iter=300, random_state=SEED)
    kmeans.fit(Xtr)
    kmeans_labels = kmeans.labels_
    return kmeans, kmeans_labels


@app.cell
def _():
    import matplotlib.pyplot as plt

    return (plt,)


@app.cell
def _(Xtr, kmeans_labels, plt):
    fig = plt.figure(figsize=(16, 8))
    outer_grid = fig.add_gridspec(2, 4, wspace=0.25, hspace=0.25)

    for _i in range(8):
        # Create an inner 3x3 grid inside each outer cell
        inner_grid = outer_grid[_i].subgridspec(3, 3, wspace=0.05, hspace=0.05)
        _Xtr_subset = Xtr[kmeans_labels == _i]

        # Add a title to the outer cluster block
        ax_outer = fig.add_subplot(outer_grid[_i])
        ax_outer.set_title(f"Cluster {_i}", fontsize=12, pad=10)
        ax_outer.axis("off")

        # Plot up to 9 faces (safely handles clusters with fewer than 9 samples)
        for _j in range(min(9, len(_Xtr_subset))):
            ax_inner = fig.add_subplot(inner_grid[_j])
            img = _Xtr_subset[_j].reshape((64, 64))
            ax_inner.imshow(img, cmap="gray")
            ax_inner.axis("off")

    plt.show()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Those are the results of the clustering, we can see that the images are similar in brightness, face position, angle, and face features. However it is not the same person.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # 11. Image Classification

    1. Train a classifier to predict which person is represented in each picture, and evaluate it on the validation set.
    2. Use k-means as a dimensionality reduction tool
    3. Retrain the classifier on the reduced set
    4. Search the number of clusters that gives the best performance
    5. What we append the features from the reduced set to the original?
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Train a classifier
    """)
    return


@app.cell
def _():
    from xgboost import XGBClassifier
    from scipy.stats import randint, uniform
    from sklearn.model_selection import RandomizedSearchCV

    return RandomizedSearchCV, XGBClassifier, randint, uniform


@app.cell
def _():
    n_iter = 10
    cv = 3
    return cv, n_iter


@app.cell
def _(
    RandomizedSearchCV,
    SEED,
    XGBClassifier,
    Xtr,
    Xval,
    cv,
    mo,
    n_iter,
    randint,
    uniform,
    ytr,
    yval,
):
    with mo.persistent_cache(name="xgb_grid"):
        xgb = XGBClassifier(
            tree_method="hist",
            device="cuda",
            n_jobs=1,
            eval_metric="mlogloss",
            random_state=SEED,
        )

        _param_grid = {
            "n_estimators": randint(100, 1000),
            "max_depth": randint(3, 10),
            "learning_rate": uniform(0.01, 0.2),
            "subsample": uniform(0.6, 0.4),
            "colsample_bytree": uniform(0.6, 0.4),
        }

        xgb_grid = RandomizedSearchCV(
            xgb,
            _param_grid,
            n_iter=n_iter,
            cv=cv,
            n_jobs=1,
            verbose=3,
            error_score="raise",
            random_state=SEED,
        )
        xgb_grid.fit(Xtr, ytr)
    xgb_grid.score(Xval, yval)
    # 0.8625
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Use K-Means for dimensionality reduction
    """)
    return


@app.cell
def _(Xtr, Xval, kmeans):
    Xtr_reduced = kmeans.transform(Xtr)
    Xval_reduced = kmeans.transform(Xval)
    print(Xtr.shape, Xtr_reduced.shape)
    return Xtr_reduced, Xval_reduced


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Retrain the classifier on the reduced set
    """)
    return


@app.cell
def _(SEED, XGBClassifier, Xtr_reduced, Xval_reduced, ytr, yval):
    xgb_reduced = XGBClassifier(tree_method="hist", device="cuda", random_state=SEED)
    xgb_reduced.fit(Xtr_reduced, ytr)

    xgb_reduced.set_params(device="cpu")
    xgb_reduced.score(Xval_reduced, yval)
    # 0.5
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    It turns out that the dimensionality reduction cuts the performance a lot, however it does give a huge time cut on the training time.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Find the number of clusters that gives the best performance
    """)
    return


@app.cell
def _():
    from sklearn.pipeline import make_pipeline

    return (make_pipeline,)


@app.cell
def _(
    KMeans,
    RandomizedSearchCV,
    SEED,
    XGBClassifier,
    Xtr,
    Xval,
    cv,
    make_pipeline,
    mo,
    n_iter,
    randint,
    uniform,
    ytr,
    yval,
):
    with mo.persistent_cache(name="xgb_red_grid"):
        xgb_red_pipe = make_pipeline(
            KMeans(
                n_init=10,
                random_state=SEED,
            ),
            XGBClassifier(
                # tree_method="hist",
                # device="cuda",
                eval_metric="mlogloss",
                random_state=SEED,
                n_jobs=1,
            ),
        )

        _param_grid = {
            "kmeans__n_clusters": randint(1, 160),
            "xgbclassifier__n_estimators": randint(100, 1000),
            "xgbclassifier__max_depth": randint(3, 10),
            "xgbclassifier__learning_rate": uniform(0.01, 0.2),
            "xgbclassifier__subsample": uniform(0.6, 0.4),
            "xgbclassifier__colsample_bytree": uniform(0.6, 0.4),
        }

        xgb_red_grid = RandomizedSearchCV(
            xgb_red_pipe,
            _param_grid,
            n_iter=n_iter,
            cv=cv,
            n_jobs=-1,
            verbose=3,
            error_score="raise",
            random_state=SEED,
        )
        xgb_red_grid.fit(Xtr, ytr)
    xgb_red_grid.score(Xval, yval)
    # 0.7875
    return (xgb_red_grid,)


@app.cell
def _(xgb_red_grid):
    xgb_red_grid.best_params_
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    After some finetuning, we the best parameters for xgboost with dimensionality reduction with k-means. However Its performance is not better than the fine tuned xgboost.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Append the reduced set to the original
    """)
    return


@app.cell
def _():
    from sklearn.preprocessing import FunctionTransformer
    from sklearn.pipeline import make_union

    return FunctionTransformer, make_union


@app.cell
def _(
    FunctionTransformer,
    KMeans,
    RandomizedSearchCV,
    SEED,
    XGBClassifier,
    Xtr,
    Xval,
    cv,
    make_pipeline,
    make_union,
    mo,
    n_iter,
    randint,
    uniform,
    ytr,
    yval,
):
    with mo.persistent_cache(name="xgb_merge_grid"):
        merge_feature = make_union(
            FunctionTransformer(),  # replaces "passthrough"
            KMeans(
                n_init=10,
                random_state=SEED,
            ),
        )

        xgb_merge_pipe = make_pipeline(
            merge_feature,
            XGBClassifier(
                tree_method="hist",
                device="cuda",
                eval_metric="mlogloss",
                n_jobs=1,
                random_state=SEED,
            ),
        )

        _param_grid = {
            "featureunion__kmeans__n_clusters": randint(1, 160),
            "xgbclassifier__n_estimators": randint(100, 1000),
            "xgbclassifier__max_depth": randint(3, 10),
            "xgbclassifier__learning_rate": uniform(0.01, 0.2),
            "xgbclassifier__subsample": uniform(0.6, 0.4),
            "xgbclassifier__colsample_bytree": uniform(0.6, 0.4),
        }

        xgb_merge_grid = RandomizedSearchCV(
            xgb_merge_pipe,
            _param_grid,
            n_iter=n_iter,
            cv=cv,
            n_jobs=1,
            verbose=3,
            error_score="raise",
            random_state=SEED,
        )
        xgb_merge_grid.fit(Xtr, ytr)
    xgb_merge_grid.score(Xval, yval)
    # 0.8375
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Finally we append the kmeans clusters into the original training set. It reproduces a better performance than the one that is only using the kmeans cluster. However we can see that its performance is still behind the finetuned xgboost. There are actually serveral cases where I find this algorithm leading to a better performance (with cv=5, n_iter=20). Which means that the randomized grid search probably do not enough iteration to find the best parameter for this case.
    """)
    return


if __name__ == "__main__":
    app.run()
