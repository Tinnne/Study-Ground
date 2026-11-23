import marimo

__generated_with = "0.25.2"
app = marimo.App()


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # 10. t-SNE to Visualize MNIST

    1. Use t-SNE to reduce the first 5,000 images of the MNIST dataset down to 2 dimensions.
    2. Use a scatterplot to show the result.
    3. Try using other dimensionality reduction algorithms such as:
       - PCA
       - LLE
       - MDS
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
    from sklearn.datasets import fetch_openml

    MNIST = fetch_openml("mnist_784", as_frame=False)
    X = MNIST.data[:5000]
    y = MNIST.target[:5000]
    return X, y


@app.cell
def _():
    import matplotlib.pyplot as plt
    import numpy as np

    def plot_dr(X, y):
        plt.figure(figsize=(12, 10))
        plt.scatter(X[:, 0], X[:, 1], c=y.astype(np.int8), cmap="jet", alpha=0.5)
        plt.axis("off")
        plt.colorbar()
        plt.show()

    return (plot_dr,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## t-SNE for Visualization
    """)
    return


@app.cell
def _(X, plot_dr, y):
    from sklearn.manifold import TSNE

    tsne = TSNE(n_components=2, init="random", random_state=42)
    X_reduced_tsne = tsne.fit_transform(X)
    plot_dr(X_reduced_tsne, y)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## PCA for Visualization
    """)
    return


@app.cell
def _(X, plot_dr, y):
    from sklearn.decomposition import PCA

    pca = PCA(n_components=2, random_state=42)
    X_reduced_pca = pca.fit_transform(X)
    plot_dr(X_reduced_pca, y)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## LLE for Visualization
    """)
    return


@app.cell
def _(X, plot_dr, y):
    from sklearn.manifold import LocallyLinearEmbedding

    lle = LocallyLinearEmbedding(n_components=2, random_state=42)
    X_reduced_lle = lle.fit_transform(X)
    plot_dr(X_reduced_lle, y)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## MDS for Visualization
    """)
    return


@app.cell
def _(X, plot_dr, y):
    from sklearn.manifold import MDS

    mds = MDS(n_components=2, random_state=42)
    X_reduced_mds = mds.fit_transform(X)
    plot_dr(X_reduced_mds, y)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## LDA for Visualization
    """)
    return


@app.cell
def _(X, plot_dr, y):
    from sklearn.discriminant_analysis import LinearDiscriminantAnalysis

    lda = LinearDiscriminantAnalysis(n_components=2)
    X_reduced_lda = lda.fit_transform(X, y)
    plot_dr(X_reduced_lda, y)
    return


if __name__ == "__main__":
    app.run()
