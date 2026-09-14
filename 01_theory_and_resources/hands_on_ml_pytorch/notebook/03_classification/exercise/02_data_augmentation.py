import marimo

__generated_with = "0.24.0"
app = marimo.App()


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 2. Data Augmentation
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Exercise: _Write a function that can shift an MNIST image in any direction (left, right, up, or down) by one pixel. You can use the `shift()` function from the `scipy.ndimage` module. For example, `shift(image, [2, 1], cval=0)` shifts the image two pixels down and one pixel to the right. Then, for each image in the training set, create four shifted copies (one per direction) and add them to the training set. Finally, train your best model on this expanded training set and measure its accuracy on the test set. You should observe that your model performs even better now! This technique of artificially growing the training set is called _data augmentation_ or _training set expansion_._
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
    import numpy as np
    import pandas as pd
    import seaborn as sns
    import matplotlib.pyplot as plt

    from sklearn.datasets import fetch_openml

    from sklearn.neighbors import KNeighborsClassifier

    from scipy.ndimage import shift

    return KNeighborsClassifier, fetch_openml, np, plt, shift


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Import Data
    """)
    return


@app.cell
def _(fetch_openml):
    mnist = fetch_openml('mnist_784', as_frame=False)
    X, y = mnist.data, mnist.target
    X
    return X, y


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Train Test Split
    """)
    return


@app.cell
def _(X, y):
    X_train, X_test, y_train, y_test = X[:60000], X[60000:], y[:60000], y[60000:]
    return X_test, X_train, y_test, y_train


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Data Augmentation
    """)
    return


@app.cell
def _(shift):
    def shift_image(image, dx, dy):
        image = image.reshape(28, 28)
        shifted_image = shift(image, (dx, dy))
        return shifted_image.reshape([-1])

    return (shift_image,)


@app.cell
def _(X_train, plt, shift_image):
    image = X_train[1000]
    shifted_image_down = shift_image(image, 0, 5)
    shifted_image_left = shift_image(image, -5, 0)

    plt.figure(figsize=(12, 3))
    plt.subplot(131)
    plt.title("Original")
    plt.imshow(image.reshape(28, 28),
               interpolation="nearest", cmap="Greys")
    plt.subplot(132)
    plt.title("Shifted down")
    plt.imshow(shifted_image_down.reshape(28, 28),
               interpolation="nearest", cmap="Greys")
    plt.subplot(133)
    plt.title("Shifted left")
    plt.imshow(shifted_image_left.reshape(28, 28),
               interpolation="nearest", cmap="Greys")
    plt.show()
    return


@app.cell
def _(X_train, y_train):
    X_train_augmented = [image for image in X_train]
    y_train_augmented = [label for label in y_train]
    return X_train_augmented, y_train_augmented


@app.cell
def _(X_train, np, shift_image, y_train):
    for dx, dy in((-1, 0), (1, 0), (0, -1), (0, 1)):
        for image, label in zip(X_train, y_train):
            X_train_augmented.append(shift_image(image, dx, dy))
            y_train_augmented.append(label)

    X_train_augmented = np.array(X_train_augmented)
    y_train_augmented = np.array(y_train_augmented)
    return X_train_augmented, y_train_augmented


@app.cell
def _(np):
    rng = np.random.default_rng(seed=42)
    shuffle_idx = rng.permutation(len(X_train_augmented))
    X_train_augmented = X_train_augmented[shuffle_idx]
    y_train_augmented = y_train_augmented[shuffle_idx]
    return X_train_augmented, y_train_augmented


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Modeling
    """)
    return


@app.cell
def _(KNeighborsClassifier, X_train_augmented, y_train_augmented):
    knn_clf = KNeighborsClassifier(n_neighbors=4, weights="distance")
    knn_clf.fit(X_train_augmented, y_train_augmented)
    return (knn_clf,)


@app.cell
def _(X_test, knn_clf, y_test):
    knn_clf.score(X_test, y_test)
    return


@app.cell
def _(KNeighborsClassifier, X_train_augmented, y_train_augmented):
    from sklearn.decomposition import PCA
    from sklearn.pipeline import Pipeline

    # Reduce 784 pixels to 50 dimensions
    pca = PCA(n_components=50)
    knn = KNeighborsClassifier(n_neighbors=4, weights='distance', n_jobs=-1)

    # Combine them into a single object for deployment
    pipe = Pipeline([('pca', pca), ('knn', knn)])
    pipe.fit(X_train_augmented, y_train_augmented)
    return (pipe,)


@app.cell
def _(X_test, pipe, y_test):
    pipe.score(X_test, y_test)
    return


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
