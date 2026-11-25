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

    Clustering is the task of identifying similar instances and assigning them to clusters, or groups of similar instances. Just like classification tasks, each instances gets assigned to a group. The difference is that clustering does not have any labels. Therefore the algorithm need to figure it out on their own how they would group the instances.

    Clustering is used in a wide variety of applications:
    - Customer segmentation

        Segment customers base on their data, which hels to understand customers and what each would need. Such as adapting products and targeted marketing campaings.

    - Data Analysis

        Split up a dataset into multiple clusters, then analyze each cluster seperately.

    - Dimensionality Reduction

        Each instance feature can be replaced with its cluster affinities with other clusters. Which can be used as a method of dimensionality reduction.

    - Feature Engineering

        Cluster affinities can be used as extra features to get a better model performance

    - Anomaly Detection

        Instances that have a low affinity to all cluster is likely to be an anomaly, which is used for detecting anomalies happening inside of a system.

    - Semi-Supervised Learning

        When only a subset of the training set have been labeled, we can cluster the data and then give instances with the same cluster the label of the labeled data.

    - Search Engines

        Some search engines allow reverse image search, to build those sytems, the images on the internet are clustered first, and a search query will return instances that have the highest similarity score

    - Image Segmentation

        Image segmentation cluster pixels by their color and replacing it with the mean of its cluster. THis is used in many object detection and tracking systems.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### k-Means Clustering
    """)
    return


@app.cell
def _():
    from sklearn.datasets import make_blobs
    from sklearn.cluster import KMeans

    k = 5
    X, y = make_blobs(
        n_samples=2000,
        n_features=2,
        centers=k,
        random_state=42,
    )
    return KMeans, X, k


@app.cell(hide_code=True)
def _(X):
    # plot the dataset

    import matplotlib.pyplot as plt

    def plot_clusters(X, y=None):
        plt.scatter(X[:, 0], X[:, 1], c=y, s=1)
        plt.xlabel("$x_1$")
        plt.ylabel("$x_2$", rotation=0)

    plt.figure(figsize=(8, 4))
    plot_clusters(X)
    plt.gca().set_axisbelow(True)
    plt.grid()

    plt.show()
    return (plt,)


@app.cell
def _(KMeans, X, k):
    kmeans = KMeans(n_clusters=k, random_state=42)
    y_pred_kmeans = kmeans.fit_predict(X)
    y_pred_kmeans
    return (kmeans,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Each instances of the training set will be assigned into one of the clusters.
    """)
    return


@app.cell
def _(kmeans):
    kmeans.labels_
    return


@app.cell
def _(kmeans):
    kmeans.cluster_centers_
    return


@app.cell(hide_code=True)
def _(X, kmeans, plt):
    # Decision Boundaries

    import numpy as np

    def plot_data(X):
        plt.plot(X[:, 0], X[:, 1], "k.", markersize=2)

    def plot_centroids(centroids, weights=None, circle_color="w", cross_color="k"):
        if weights is not None:
            centroids = centroids[weights > weights.max() / 10]
        plt.scatter(
            centroids[:, 0],
            centroids[:, 1],
            marker="o",
            s=35,
            linewidths=8,
            color=circle_color,
            zorder=10,
            alpha=0.9,
        )
        plt.scatter(
            centroids[:, 0],
            centroids[:, 1],
            marker="x",
            s=2,
            linewidths=12,
            color=cross_color,
            zorder=11,
            alpha=1,
        )

    def plot_decision_boundaries(
        clusterer,
        X,
        resolution=1000,
        show_centroids=True,
        show_xlabels=True,
        show_ylabels=True,
    ):
        mins = X.min(axis=0) - 0.1
        maxs = X.max(axis=0) + 0.1
        xx, yy = np.meshgrid(
            np.linspace(mins[0], maxs[0], resolution),
            np.linspace(mins[1], maxs[1], resolution),
        )
        Z = clusterer.predict(np.c_[xx.ravel(), yy.ravel()])
        Z = Z.reshape(xx.shape)

        plt.contourf(Z, extent=(mins[0], maxs[0], mins[1], maxs[1]), cmap="Pastel2")
        plt.contour(
            Z, extent=(mins[0], maxs[0], mins[1], maxs[1]), linewidths=1, colors="k"
        )
        plot_data(X)
        if show_centroids:
            plot_centroids(clusterer.cluster_centers_)

        if show_xlabels:
            plt.xlabel("$x_1$")
        else:
            plt.tick_params(labelbottom=False)
        if show_ylabels:
            plt.ylabel("$x_2$", rotation=0)
        else:
            plt.tick_params(labelleft=False)

    plt.figure(figsize=(8, 4))
    plot_decision_boundaries(kmeans, X)

    plt.show()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    When we plot the decision boundary, we get a voronoi tessellation. Most of the instances are clearly assigned however ones with two close centroids are probably mislabeled, and ones near the decision boundaries are probably too.

    Instead of assigning each instance to a single cluster (hard clustering), we can get a score per cluster for each instance (soft clustering).
    """)
    return


@app.cell
def _(X, kmeans):
    kmeans.transform(X[:4]).round(2)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    With the `transform` method we obtain a k-dimensional, which can be a way of nonlinear dimensionality reduction technique. And for the scores it shows how near the instance is to each centroid, which means it belongs to the cluster where the distance to centroid is the smallest.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    #### The k-means algorithm

    For us to label the instances for k-means, we need the centroid. However to find the centroids we need the labeled instances. Therefore k-means start with random centroids, then it label the instances, update the centroids, and so on until it converges. Since the MSE will always go down on each step, the algorithm is guaranteed to converge. Its time complexity is generally linear to m, k, and n. However on datasets with no clustering strucutre, it will be slow (this is a rare case).

    > k-means is guaranteed to converge, however it doesn't mean it always converges to the global optimum. Whether it does or not depets on the centroid initialization step.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    #### Centroid initialization methods

    First, if we a rough estimation on where the centroids would be, we can use a pre-initialized centroids. Second, we can run the algorithm multiple times and pick the best solution (`KMeans` class does this automatically). To know which is the best we use a performance metric called the model's inertia.

    $Equation$: A Model's Inertia

    $\text{inertia} = \displaystyle\sum_i \Vert \mathbf{x}^{(i)} - \mathbf{c}^{(i)} \Vert^2 $

    where:
    - $\mathbf{x}$: Training instances
    - $\mathbf{c}$: Centroids

    A model with a smaller inertia is the better model, while a larger inertia indicates a worse model. However since it is based on the distance between instances and centroids, it is highly dependend on the scale of the features. Therefore, two models with different dataset or different scaling on the dataset cannot be compared using its inertia value.
    """)
    return


@app.cell
def _(kmeans):
    # Shows the model's Inertia
    kmeans.inertia_
    return


@app.cell
def _(X, kmeans):
    # Score follows the "greater is better" rule therefore the value is negative inertia
    kmeans.score(X)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > There is also a new algorithm called [e-means](https://www.youtube.com/watch?v=AGehkbQrBpY&t=1408s), which is multiple times faster and also better than any other k-means algorithm.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    #### Finding the optimal number of clusters

    On the previous dataset, we can set the amount of clusters to 5, since we know that the dataset have 5 clusters. However on real dataset, it wouldn't be so easy to know the amout of clusters. One idea is to find the k that will have the lowest inertia, however more clusters will always have a lower inertia. So that algorithm will keep adding more clusters until every instance is represented by a cluster.
    """)
    return


@app.cell(hide_code=True)
def _(KMeans, X, plt):
    # Inertia and k

    kmeans_per_k = [KMeans(n_clusters=k, random_state=43).fit(X) for k in range(1, 10)]
    _inertias = [model.inertia_ for model in kmeans_per_k]

    plt.figure(figsize=(8, 3.5))
    plt.plot(range(1, 10), _inertias, "bo-")
    plt.xlabel("$k$")
    plt.ylabel("Inertia")
    plt.annotate(
        "",
        xy=(3, _inertias[2]),
        xytext=(3.8, 30000),
        arrowprops=dict(facecolor="black", shrink=0.1),
    )
    plt.text(4, 30000, "Elbow", horizontalalignment="center")
    plt.grid()

    plt.show()
    return (kmeans_per_k,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    We can see that it is shaped like an arm, and there is an elbow, the point where the inertia lowers way slower after the k amount of cluster. Therefore the more precise way is to use silhoutte score, which is the mean silhoutte coefficient over all the instances.

    $Equation$: Silhoutte Coefficient

    Silhoutte Coef. = $\dfrac{b - a}{max(a, b)}$

    Where:

    - $a$: mean distance to the other instances in the same cluster
    - $b$: mean distane to the instances of the next closest cluster

    Silhoutte Score will range between -1 to 1, A silhoutte coef. of 1 means that the instances are well inside of its own cluster, while a silhoutte coef. of -1 means that the instance is in the wrong cluster.
    """)
    return


@app.cell
def _(X, kmeans):
    from sklearn.metrics import silhouette_score

    silhouette_score(X, kmeans.labels_)
    return (silhouette_score,)


@app.cell(hide_code=True)
def _(X, kmeans_per_k, plt, silhouette_score):
    # Silhoutte Score and k

    _silhouette_scores = [
        silhouette_score(X, model.labels_) for model in kmeans_per_k[1:]
    ]

    plt.figure(figsize=(8, 3))
    plt.plot(range(2, 10), _silhouette_scores, "bo-")
    plt.xlabel("$k$")
    plt.ylabel("Silhouette score")
    plt.grid()

    plt.show()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Using silhoutte scores, we can see the point where our clustering model performs the best, which is on 4 clusters.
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
