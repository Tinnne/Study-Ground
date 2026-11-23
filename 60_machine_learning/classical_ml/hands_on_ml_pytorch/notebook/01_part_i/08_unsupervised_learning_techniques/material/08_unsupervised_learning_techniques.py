import marimo

__generated_with = "0.25.2"
app = marimo.App()


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Chapter 8: Unsupervised Learning Techniques

    The previous chapter has discussed the most common unsupervised learning task: dimensionality reduction. In this chapter we will look on other tasks:

    - Clustering

        Group similar instances togeter into clusters. A great tool for data analysis, customer segmentation, recommender systems, search engines, image segmentation, semi-supervised learning, dimensionality reduction, and more.

    - Anomaly Detection

        Learn what normal looks like, then use that to detect anomalies. Usefull for fraud detection, defective product detection, identifying new trends in time series, or removing outliers.

    - Density Estimation

        Estimating the *Probability Density Function* (PDF) of the random process that generated the dataset.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Clustering Algorithms: k-Means and DBSCAN
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### k-Means Clustering
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Limits of k-Means
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Using Clustering for Image Segmentation
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### DBSCAN
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Other Clustering Algorithms
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Gaussian Mixtures
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Using Gaussian Mixtures for Anomaly Detection
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Selecting the Number of Clusters
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Bayesian Gaussian Mixture Models
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Other Algorithms for Anomaly and Novelty Detection
    """)
    return


if __name__ == "__main__":
    app.run()
