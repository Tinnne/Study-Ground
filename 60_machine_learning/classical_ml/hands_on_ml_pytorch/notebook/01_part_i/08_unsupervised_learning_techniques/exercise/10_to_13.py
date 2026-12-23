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
def _(SEED, X, y):
    from sklearn.model_selection import train_test_split

    Xtr, Xtmp, ytr, ytmp = train_test_split(X, y, test_size=0.4, stratify=y, random_state=SEED)
    Xte, Xval, yte, yval = train_test_split(
        Xtmp, ytmp, test_size=0.5, stratify=ytmp, random_state=SEED
    )
    print(Xtr.shape, ytr.shape)
    print(Xval.shape, yval.shape)
    print(Xte.shape, yte.shape)
    return (Xtr,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Train a K-Means Model
    """)
    return


@app.cell
def _(SEED, Xtr):
    from sklearn.metrics import silhouette_score
    from sklearn.cluster import KMeans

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
    return (KMeans,)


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
    return (kmeans_labels,)


@app.cell
def _(Xtr, kmeans_labels):
    import matplotlib.pyplot as plt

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

    """)
    return


if __name__ == "__main__":
    app.run()
