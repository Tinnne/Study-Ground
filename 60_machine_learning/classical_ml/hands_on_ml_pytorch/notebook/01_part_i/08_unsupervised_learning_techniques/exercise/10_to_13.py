import marimo

__generated_with = "0.25.2"
app = marimo.App()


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
    from sklearn.cluster import KMeans
    from sklearn.metrics import silhouette_score

    return KMeans, silhouette_score


@app.cell
def _(KMeans, SEED, Xtr, silhouette_score):
    inertia = 1
    for _i in range(1, 50):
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
    from scipy.stats import randint, uniform
    from sklearn.model_selection import RandomizedSearchCV
    from xgboost import XGBClassifier

    return RandomizedSearchCV, XGBClassifier, randint, uniform


@app.cell
def _():
    n_iter = 20
    cv = 5
    return cv, n_iter


@app.cell
def _(
    RandomizedSearchCV,
    SEED,
    XGBClassifier,
    Xtr,
    Xval,
    cv,
    n_iter,
    randint,
    uniform,
    ytr,
    yval,
):
    xgb = XGBClassifier(
        tree_method="hist",
        device="gpu",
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

    # 0.7625
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Use K-Means for dimensionality reduction
    """)
    return


@app.cell
def _(Xtr, Xval, kmeans):
    Xtr_reduced_kmeans = kmeans.transform(Xtr)
    Xval_reduced_kmeans = kmeans.transform(Xval)
    print(Xtr.shape, Xtr_reduced_kmeans.shape)
    return Xtr_reduced_kmeans, Xval_reduced_kmeans


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Retrain the classifier on the reduced set
    """)
    return


@app.cell
def _(SEED, XGBClassifier, Xtr_reduced_kmeans, Xval_reduced_kmeans, ytr, yval):
    xgb_reduced_kmeans = XGBClassifier(tree_method="hist", device="cuda", random_state=SEED)
    xgb_reduced_kmeans.fit(Xtr_reduced_kmeans, ytr)

    xgb_reduced_kmeans.set_params(device="cpu")
    xgb_reduced_kmeans.score(Xval_reduced_kmeans, yval)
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
def _():
    import marimo as mo

    return (mo,)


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

    # 0.8125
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
    from sklearn.pipeline import make_union
    from sklearn.preprocessing import FunctionTransformer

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
    n_iter,
    randint,
    uniform,
    ytr,
    yval,
):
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

    # 0.75
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Finally we append the kmeans clusters into the original training set. It reproduces a better performance than the one that is only using the kmeans cluster. However we can see that its performance is still behind the finetuned xgboost. There are actually serveral cases where I find this algorithm leading to a better performance (with cv=5, n_iter=20). Which means that the randomized grid search probably do not enough iteration to find the best parameter for this case.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # 12. GMM on Images

    1. Train a GMM on the olivatti faces dataset. Use PCA to reduce the training time while preserving 99% of the variance.
    2. Use the model to generate new faces using the `sample()` method, and visualize the results
    3. Modify some images (rotate, flip, darken) and see if the model can detect the anomalies using `score_samples`
    """)
    return


@app.cell
def _():
    from sklearn.decomposition import PCA
    from sklearn.mixture import GaussianMixture
    from sklearn.model_selection import GridSearchCV

    return GaussianMixture, GridSearchCV, PCA


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Train a GMM model on the olivetti faces.
    """)
    return


@app.cell
def _(GaussianMixture, GridSearchCV, PCA, SEED, Xtr, make_pipeline):
    gmm_pipe = make_pipeline(
        PCA(random_state=SEED, n_components=0.99),
        GaussianMixture(
            n_init=10,
            max_iter=500,
            reg_covar=1e-4,
            random_state=SEED,
        ),
    )

    _param_grid = {
        "gaussianmixture__n_components": range(1, 10),
        "gaussianmixture__covariance_type": ["full", "tied", "diag"],
    }

    gmm_grid = GridSearchCV(
        gmm_pipe,
        _param_grid,
        n_jobs=-1,
        verbose=3,
    )
    gmm_grid.fit(Xtr)

    gmm_grid.best_params_
    return (gmm_grid,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Use the model to generate new faces
    """)
    return


@app.cell
def _():
    import numpy as np

    return (np,)


@app.cell
def _(gmm_grid, np, plt):
    best_gmm = gmm_grid.best_estimator_
    best_gmm_pca = best_gmm.named_steps["pca"]
    best_gmm_gmm = best_gmm.named_steps["gaussianmixture"]

    gmm_gen, gmm_gen_cluster = best_gmm_gmm.sample(n_samples=10)
    gmm_gen_inverse = np.clip(best_gmm_pca.inverse_transform(gmm_gen))

    _fig, _axes = plt.subplots(2, 5, figsize=(10, 4))
    for _ax, _img, _cluster in zip(_axes.flat, gmm_gen_inverse, gmm_gen_cluster):
        _ax.imshow(_img.reshape(64, 64), cmap="gray")
        _ax.set_title(f"Cluster {_cluster}")
        _ax.axis("off")

    plt.tight_layout()
    plt.show()
    return (best_gmm,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Now it has generated several images, we can see that it is not so good, its like a mix of multiple person's faces. This is because the dataset consist the photo of 40 peoples, while there are only 5 clusters.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Modify some images and see if the model is able to detect it

    We will take a small sample and then add rotation, flip, and darken on the images
    """)
    return


@app.cell
def _(np):
    rng = np.random.default_rng(seed=42)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Rotate the images
    """)
    return


@app.cell
def _(Xtr, np, plt):
    _imgs = Xtr.reshape(-1, 64, 64)

    Xtr_rotate = np.concatenate(
        [
            np.rot90(_imgs, k=1, axes=(1, 2)),
            np.rot90(_imgs, k=2, axes=(1, 2)),
            np.rot90(_imgs, k=3, axes=(1, 2)),
        ],
        axis=0,
    ).reshape(-1, 4096)

    _fig, _axes = plt.subplots(1, 3, figsize=(9, 3))
    for _ax, _img in zip(_axes.flat, Xtr_rotate[[0, 10, 20]]):
        _ax.imshow(_img.reshape(64, 64), cmap="gray")
        _ax.axis("off")

    plt.tight_layout()
    plt.show()
    return (Xtr_rotate,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Flip the images
    """)
    return


@app.cell
def _(Xtr, np, plt):
    _imgs = Xtr.reshape(-1, 64, 64)

    Xtr_flip = np.concatenate(
        [
            np.flip(_imgs, axis=1),  # Vertical flip (image axis 0)
            np.flip(_imgs, axis=2),  # Horizontal flip (image axis 1)
            np.flip(_imgs, axis=(1, 2)),  # Both axes flipped
        ],
        axis=0,
    ).reshape(-1, 4096)

    _fig, _axes = plt.subplots(1, 3, figsize=(9, 3))
    for _ax, _img in zip(_axes.flat, Xtr_flip[[0, 10, 20]]):
        _ax.imshow(_img.reshape(64, 64), cmap="gray")
        _ax.axis("off")

    plt.tight_layout()
    plt.show()
    return (Xtr_flip,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Darken the images
    """)
    return


@app.cell
def _(Xtr, np, plt):
    _imgs = Xtr.reshape(-1, 64, 64)

    Xtr_darken = np.concatenate(
        [
            _imgs * 0.8,
            _imgs * 0.6,
            _imgs * 0.4,
            _imgs * 0.2,
        ],
        axis=0,
    ).reshape(-1, 4096)

    _fig, _axes = plt.subplots(1, 4, figsize=(12, 3))
    for _ax, _img in zip(_axes.flat, Xtr_darken[[0, 10, 20, 30]]):
        _ax.imshow(_img.reshape(64, 64), cmap="gray", vmin=0, vmax=1)
        _ax.axis("off")

    plt.tight_layout()
    plt.show()
    return (Xtr_darken,)


@app.cell
def _(Xtr, Xtr_darken, Xtr_flip, Xtr_rotate, best_gmm):
    print(f"Original Dataset: {-best_gmm.score_samples(Xtr).mean()}")
    print(f"Rotated Dataset: {-best_gmm.score_samples(Xtr_rotate).mean()}")
    print(f"Flipped Dataset: {-best_gmm.score_samples(Xtr_flip).mean()}")
    print(f"Darken Dataset: {-best_gmm.score_samples(Xtr_darken).mean()}")
    return


@app.cell
def _(Xtr, Xtr_darken, Xtr_flip, Xtr_rotate, best_gmm, np):
    # Use negative log-likelihood so HIGHER = MORE ANOMALOUS (standard for sklearn metrics)
    scores_orig = -best_gmm.score_samples(Xtr)
    scores_rot = -best_gmm.score_samples(Xtr_rotate)
    scores_flip = -best_gmm.score_samples(Xtr_flip)
    scores_flip1 = -best_gmm.score_samples(Xtr_flip[0:240])
    scores_flip2 = -best_gmm.score_samples(Xtr_flip[240:480])
    scores_flip12 = -best_gmm.score_samples(Xtr_flip[480:])
    scores_dark = -best_gmm.score_samples(Xtr_darken)
    scores_dark80 = -best_gmm.score_samples(Xtr_darken[:240])
    scores_dark60 = -best_gmm.score_samples(Xtr_darken[240:480])
    scores_dark40 = -best_gmm.score_samples(Xtr_darken[480:720])
    scores_dark20 = -best_gmm.score_samples(Xtr_darken[720:])

    _low_cut, _high_cut = np.percentile(scores_orig, [2.5, 97.5])

    _list = [
        ("Original", scores_orig),
        ("Rotated", scores_rot),
        ("Flipped", scores_flip),
        ("Flipped1", scores_flip1),
        ("Flipped2", scores_flip2),
        ("Flipped12", scores_flip12),
        ("Darkened", scores_dark),
        ("Darkened80", scores_dark80),
        ("Darkened60", scores_dark60),
        ("Darkened40", scores_dark40),
        ("Darkened20", scores_dark20),
    ]

    for _name, _s in _list:
        _flagged = (_s < _low_cut) | (_s > _high_cut)
        print(f"{_name:15}: {_flagged.mean():5.1%} flagged (avg score: {_s.mean():6.2f})")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Now we use a threshold to flag the modified dataset as anomalies. Its performance on each modifications is different. On the rotated dataset, it works really well, i'd assume since it contains an image that is pretty different. Now on flipped images, we can see that it works really well on images that are flipped vertically, however it does not on horizontal flipped images. Since human faces are roughly symmetrical, the horizontal flip does not produce an image that has a large difference from the original dataset, hence its bad performance. Finally on the darked image, it performs badly most of the time, flagging only 12% on average. We can see that its best performance is on the 60% brightness where it has the most density difference, while other brightness have a pretty similar density. It is an interesting fact that after the density increases on 100->80->60, it decreases from 60->40->20. Because GMM creates a center around each cluster with its mean, the brightness of 40% and 20% mirrors the posisition of 80% and 100% on the gaussian distribution which results in them having a pretty similar samples_score.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # 13. Anomaly Detection with PCA

    1. Reduce the Olivetti faces with PCA (n_components=0.99)
    2. Compute the reconstruction error for each image
    3. Take the modified images and look at the reconstruction error
    4. Compare the reconstructed image to the original image
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Reduce the dimensionality with PCA
    """)
    return


@app.cell
def _(PCA, SEED, Xtr):
    pca = PCA(n_components=0.99, random_state=SEED)

    Xtr_reduced_pca = pca.fit_transform(Xtr)
    Xtr_reduced_pca
    return (pca,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Compute the reconstruction error
    """)
    return


@app.cell
def _(np):
    def reconstruct(model, data):
        return model.inverse_transform(model.transform(data))

    def reconstruction_error(model, data):
        recons = reconstruct(model, data)
        return np.mean((data - recons) ** 2, axis=1)

    return reconstruct, reconstruction_error


@app.cell
def _(Xtr, pca, reconstruction_error):
    reconstruction_error(pca, Xtr).mean()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Look the Reconstruction Error on the Modified Images
    """)
    return


@app.cell
def _(Xtr, Xtr_darken, Xtr_flip, Xtr_rotate, np, pca, reconstruction_error):
    error_orig = reconstruction_error(pca, Xtr)
    error_rot = reconstruction_error(pca, Xtr_rotate)
    error_flip = reconstruction_error(pca, Xtr_flip)
    error_flip1 = reconstruction_error(pca, Xtr_flip[0:240])
    error_flip2 = reconstruction_error(pca, Xtr_flip[240:480])
    error_flip12 = reconstruction_error(pca, Xtr_flip[480:])
    error_dark = reconstruction_error(pca, Xtr_darken)
    error_dark80 = reconstruction_error(pca, Xtr_darken[:240])
    error_dark60 = reconstruction_error(pca, Xtr_darken[240:480])
    error_dark40 = reconstruction_error(pca, Xtr_darken[480:720])
    error_dark20 = reconstruction_error(pca, Xtr_darken[720:])

    # Two-sided threshold (keeps middle 95% of Original images)
    _low_cut, _high_cut = np.percentile(error_orig, [2.5, 97.5])

    _list = [
        ("Original", error_orig),
        ("Rotated", error_rot),
        ("Flipped", error_flip),
        ("Flipped1", error_flip1),
        ("Flipped2", error_flip2),
        ("Flipped12", error_flip12),
        ("Darkened", error_dark),
        ("Darkened80", error_dark80),
        ("Darkened60", error_dark60),
        ("Darkened40", error_dark40),
        ("Darkened20", error_dark20),
    ]

    for _name, _s in _list:
        _flagged = (_s < _low_cut) | (_s > _high_cut)
        print(f"{_name:15}: {_flagged.mean():5.1%} flagged (avg err: {_s.mean():.5f})")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    We can see here that most of the modified dataset have a pretty high recostruction error compared to the original dataset, which can be used to do anomaly detection. We can see that is successfully flagged all of the anomalies on the rotated and flipped dataset. While on the darkened dataset, it does not perform well on 80% and 60% since it is pretty similar to the original dataset, and performs well on the 40% and 20% dataset, with no mirroring(which happened on gmm) issues.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Compare the Reconstructed Image
    """)
    return


@app.cell
def _(Xtr, np, plt):
    _imgs = Xtr.reshape(-1, 64, 64)

    Xtr_darken = np.concatenate(
        [
            _imgs * 0.8,
            _imgs * 0.6,
            _imgs * 0.4,
            _imgs * 0.2,
        ],
        axis=0,
    ).reshape(-1, 4096)

    _fig, _axes = plt.subplots(1, 4, figsize=(12, 3))
    for _ax, _img in zip(_axes.flat, Xtr_darken[[0, 10, 20, 30]]):
        _ax.imshow(_img.reshape(64, 64), cmap="gray", vmin=0, vmax=1)
        _ax.axis("off")

    plt.tight_layout()
    plt.show()
    return (Xtr_darken,)


@app.cell
def _(Xtr_darken, Xtr_flip, Xtr_rotate, pca, plt, reconstruct):
    _fig, _axes = plt.subplots(4, 5, figsize=(10, 8))
    _ax = _axes.flat

    # Original Images (1st and 3rd rows)
    _ax[0].imshow(Xtr_rotate[0].reshape(64, 64), cmap="gray")
    _ax[1].imshow(Xtr_rotate[240].reshape(64, 64), cmap="gray")
    _ax[2].imshow(Xtr_rotate[480].reshape(64, 64), cmap="gray")
    _ax[3].imshow(Xtr_flip[0].reshape(64, 64), cmap="gray")
    _ax[4].imshow(Xtr_flip[240].reshape(64, 64), cmap="gray")
    _ax[10].imshow(Xtr_flip[480].reshape(64, 64), cmap="gray")
    _ax[11].imshow(Xtr_darken[0].reshape(64, 64), cmap="gray", vmin=0, vmax=1)
    _ax[12].imshow(Xtr_darken[240].reshape(64, 64), cmap="gray", vmin=0, vmax=1)
    _ax[13].imshow(Xtr_darken[480].reshape(64, 64), cmap="gray", vmin=0, vmax=1)
    _ax[14].imshow(Xtr_darken[720].reshape(64, 64), cmap="gray", vmin=0, vmax=1)

    # Reconstructed Images (2nd and 4th rows)
    _ax[5].imshow(reconstruct(pca, Xtr_rotate[0:1]).reshape(64, 64), cmap="gray")
    _ax[6].imshow(reconstruct(pca, Xtr_rotate[240:241]).reshape(64, 64), cmap="gray")
    _ax[7].imshow(reconstruct(pca, Xtr_rotate[480:481]).reshape(64, 64), cmap="gray")
    _ax[8].imshow(reconstruct(pca, Xtr_flip[0:1]).reshape(64, 64), cmap="gray")
    _ax[9].imshow(reconstruct(pca, Xtr_flip[240:241]).reshape(64, 64), cmap="gray")
    _ax[15].imshow(reconstruct(pca, Xtr_flip[480:481]).reshape(64, 64), cmap="gray")
    _ax[16].imshow(reconstruct(pca, Xtr_darken[0:1]).reshape(64, 64), cmap="gray", vmin=0, vmax=1)
    _ax[17].imshow(
        reconstruct(pca, Xtr_darken[240:241]).reshape(64, 64), cmap="gray", vmin=0, vmax=1
    )
    _ax[18].imshow(
        reconstruct(pca, Xtr_darken[480:481]).reshape(64, 64), cmap="gray", vmin=0, vmax=1
    )
    _ax[19].imshow(
        reconstruct(pca, Xtr_darken[720:721]).reshape(64, 64), cmap="gray", vmin=0, vmax=1
    )

    plt.tight_layout()
    plt.show()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    From the images above we can see the results of the reconstructed images. As the reconstruction error values shows, the images with a high error are not so recognizebale after the reconstruction is done. And we can see that for the 80% and 60% brightness images the recostruction is also pretty good. One interesting is that the vertically flipped images is also reconstructed pretty well, however the model still successfully tagged them as anomalies.
    """)
    return


if __name__ == "__main__":
    app.run()
