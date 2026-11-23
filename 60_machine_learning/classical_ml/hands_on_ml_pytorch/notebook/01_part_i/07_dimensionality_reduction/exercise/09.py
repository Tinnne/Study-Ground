import marimo

__generated_with = "0.25.2"
app = marimo.App()


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # 9. PCA on MNIST

    1. Load the MNIST dataset and split it into a training and test set.
    2. Train a random forest classifier on the dataset and time how long it takes, then evaluate the resulting model on the test set.
    3. Next use PCA to reduce the dataset's dimensionality, with an explained variance ratio of 95%.
    4. Train a new random forest classifier on the reduced dataset and see how long it takes. Was training much faster?
    5. Next, evaluate the classifier on the test set. How does it compare to the previous classifier?
    6. Try again with an SGDClassifier. How much does PCA help now?
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Load the data
    """)
    return


@app.cell
def _():
    from sklearn.model_selection import train_test_split
    from sklearn.datasets import fetch_openml

    MNIST = fetch_openml("mnist_784", as_frame=False)
    Xtr, Xte, ytr, yte = train_test_split(
        MNIST.data,
        MNIST.target,
        test_size=1 / 7,
        stratify=MNIST.target,
    )
    return Xte, Xtr, yte, ytr


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Train a Random Forest Classifier
    """)
    return


@app.cell
def _(Xte, Xtr, yte, ytr):
    import time
    from sklearn.ensemble import RandomForestClassifier

    rf_clf = RandomForestClassifier(random_state=42)

    _start = time.perf_counter()
    rf_clf.fit(Xtr, ytr)
    rf_time = time.perf_counter() - _start

    print(f"Accuracy: {rf_clf.score(Xte, yte):.2%}")
    print(f"Training: {rf_time:.3f}s")
    return RandomForestClassifier, time


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Train a Random Forest Classifier with PCA
    """)
    return


@app.cell
def _(Xte, Xtr, time):
    from sklearn.decomposition import PCA

    pca = PCA(n_components=0.95, random_state=42)

    _start = time.perf_counter()
    pca.fit(Xtr)
    pca_time = time.perf_counter() - _start

    Xtr_reduced, Xte_reduced = pca.transform(Xtr), pca.transform(Xte)
    return Xte_reduced, Xtr_reduced, pca_time


@app.cell
def _(
    RandomForestClassifier,
    Xte_reduced,
    Xtr_reduced,
    pca_time,
    time,
    yte,
    ytr,
):
    rf_pca_clf = RandomForestClassifier(random_state=42)

    _start = time.perf_counter()
    rf_pca_clf.fit(Xtr_reduced, ytr)
    rf_pca_time = time.perf_counter() - _start

    print(f"Accuracy: {rf_pca_clf.score(Xte_reduced, yte):.2%}")
    print(f"Training: {rf_pca_time:.3f}s")
    print(f"Training PCA: {pca_time:.3f}s")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Apparently it does not improve the speed, it also does not improve the performance. This is because a random forest already works well on high dimensional datasets, therefore using PCA just slows it down and results in a worse model.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Try again with an SGDClassifier
    """)
    return


@app.cell
def _(Xte, Xtr, time, yte, ytr):
    from sklearn.linear_model import SGDClassifier

    sgd_clf = SGDClassifier(random_state=42)

    _start = time.perf_counter()
    sgd_clf.fit(Xtr, ytr)
    sgd_time = time.perf_counter() - _start

    print(f"Accuracy: {sgd_clf.score(Xte, yte):.2%}")
    print(f"Training: {sgd_time:.3f}s")
    return (SGDClassifier,)


@app.cell
def _(SGDClassifier, Xte_reduced, Xtr_reduced, pca_time, time, yte, ytr):
    sgd_pca_clf = SGDClassifier(random_state=42)

    _start = time.perf_counter()
    sgd_pca_clf.fit(Xtr_reduced, ytr)
    sgd_pca_time = time.perf_counter() - _start

    print(f"Accuracy: {sgd_pca_clf.score(Xte_reduced, yte):.2%}")
    print(f"Training: {sgd_pca_time:.3f}s")
    print(f"Training PCA: {pca_time:.3f}s")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Here, SGDClassifier works really well with PCA. Its training time is only 20% and we get a little performance bump.
    """)
    return


if __name__ == "__main__":
    app.run()
