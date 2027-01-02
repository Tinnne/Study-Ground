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

      Estimating the _Probability Density Function_ (PDF) of the random process that generated the dataset.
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
    from sklearn.cluster import KMeans
    from sklearn.datasets import make_blobs

    k_blobs = 5
    X_blob, _ = make_blobs(
        n_samples=2000,
        n_features=2,
        centers=k_blobs,
        random_state=42,
    )
    return KMeans, X_blob, k_blobs, make_blobs


@app.cell(hide_code=True)
def _(X_blob):
    # plot the dataset

    import matplotlib.pyplot as plt

    def plot_clusters(X, y=None):
        plt.scatter(X[:, 0], X[:, 1], c=y, s=1)
        plt.xlabel("$x_1$")
        plt.ylabel("$x_2$", rotation=0)

    plt.figure(figsize=(8, 4))
    plot_clusters(X_blob)
    plt.gca().set_axisbelow(True)
    plt.grid()

    plt.show()
    return (plt,)


@app.cell
def _(KMeans, X_blob, k_blobs):
    kmeans = KMeans(n_clusters=k_blobs, random_state=42)
    y_pred_kmeans = kmeans.fit_predict(X_blob)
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
def _(X_blob, kmeans, plt):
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
        plt.contour(Z, extent=(mins[0], maxs[0], mins[1], maxs[1]), linewidths=1, colors="k")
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
    plot_decision_boundaries(kmeans, X_blob)

    plt.show()
    return (np,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    When we plot the decision boundary, we get a voronoi tessellation. Most of the instances are clearly assigned however ones with two close centroids are probably mislabeled, and ones near the decision boundaries are probably too.

    Instead of assigning each instance to a single cluster (hard clustering), we can get a score per cluster for each instance (soft clustering).
    """)
    return


@app.cell
def _(X_blob, kmeans):
    kmeans.transform(X_blob[:4]).round(2)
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
def _(X_blob, kmeans):
    # Score follows the "greater is better" rule therefore the value is negative inertia
    kmeans.score(X_blob)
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
def _(KMeans, X_blob, plt):
    # Inertia and k

    kmeans_per_k = [KMeans(n_clusters=k, random_state=43).fit(X_blob) for k in range(1, 10)]
    _inertias = [model.inertia_ for model in kmeans_per_k]

    plt.figure(figsize=(8, 3.5))
    plt.plot(range(1, 10), _inertias, "bo-")
    plt.xlabel("$k$")
    plt.ylabel("Inertia")
    plt.annotate(
        "",
        xy=(3, _inertias[2]),
        xytext=(3.8, 30000),
        arrowprops={"facecolor": "black", "shrink": 0.1},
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
def _(X_blob, kmeans):
    from sklearn.metrics import silhouette_score

    silhouette_score(X_blob, kmeans.labels_)
    return (silhouette_score,)


@app.cell(hide_code=True)
def _(X_blob, kmeans_per_k, plt, silhouette_score):
    # Silhoutte Score and k

    _silhouette_scores = [silhouette_score(X_blob, model.labels_) for model in kmeans_per_k[1:]]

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

    Even though k-means have a lot of merits, it is not perfect. First, requires multiple runs to avoid suboptimal results, and we need to specify the number of clusters which is quite hard. It also does not behave well when the clusters have varying sizes, desities, or non spherical shapes.

    > For k-means it is important to scale the inpot features to avoid stretched clusters. It does not guarantee all clusters to be spherical, but it generally helps.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Using Clustering for Image Segmentation

    Image segmentation is the task of partitioning an image into multiple segments, and there are several variants of it:

    - Color Segmentation: Pixels with similar color gets assigned to the same segment.
    - Semantic Segmentaion: Pixels that belong to the same object type are assigned to the same segment.
    - Instance Segmentation Pixels that beling to the same individual object are assigned to the same segment.

    The current SOTA in semantic or instance segmentation is achieved by using complex architectures based on CNN or Vision Transformers.

    However, now we are going to try using k-means to do color segmentation which is much simpler. To do so, we use the Pollow package.
    """)
    return


@app.cell
def _():
    import urllib.request
    from pathlib import Path

    homlp_root = "https://github.com/ageron/handson-mlp/raw/main/"
    _filename = "ladybug.png"
    image_filepath = Path(f"my_{_filename}")
    if not image_filepath.is_file():
        print("Downloading", _filename)
        url = f"{homlp_root}/images/unsupervised_learning/{_filename}"
        urllib.request.urlretrieve(url, image_filepath)
    return (image_filepath,)


@app.cell
def _(image_filepath, np):
    import PIL

    image = np.asarray(PIL.Image.open(image_filepath))
    image.shape
    return (image,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    We can see that the image is 3 dimensional, the first is height, second is width, and the final weight is the color channels. Which on this case is RGB. However different images may have a different amount of channer, RGB has 3, grayscale images will only have 1, while images with alpha may have 4.
    """)
    return


@app.cell
def _(KMeans, image):
    X_image = image.reshape(-1, 3)
    image_kmeans = KMeans(n_clusters=8, random_state=42).fit(X_image)
    segmented_image = image_kmeans.cluster_centers_[image_kmeans.labels_]
    segmented_image = segmented_image.reshape(image.shape)
    return (X_image,)


@app.cell(hide_code=True)
def _(KMeans, X_image, image, plt):
    # Segmented Image result

    segmented_imgs = []
    n_colors = (10, 8, 6, 4, 2)
    for n_clusters in n_colors:
        _kmeans = KMeans(n_clusters=n_clusters, random_state=42).fit(X_image)
        segmented_img = _kmeans.cluster_centers_[_kmeans.labels_]
        segmented_imgs.append(segmented_img.reshape(image.shape))

    plt.figure(figsize=(10, 5))
    plt.subplots_adjust(wspace=0.05, hspace=0.1)

    plt.subplot(2, 3, 1)
    plt.imshow(image)
    plt.title("Original image")
    plt.axis("off")

    for idx, n_clusters in enumerate(n_colors):
        plt.subplot(2, 3, 2 + idx)
        plt.imshow(segmented_imgs[idx] / 255)
        plt.title(f"{n_clusters} colors")
        plt.axis("off")

    plt.show()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Using Clustering for Semi-Supervised Learning

    Another use case for clustering is in semi-supervised learning, when we have a lot of unlabeled instances and a few of labeled instances, clustering can help on deciding the label for those instances.
    """)
    return


@app.cell
def _():
    from sklearn.datasets import load_digits

    X_digits, y_digits = load_digits(return_X_y=True)
    Xtr_digits, ytr_digits = X_digits[:1400], y_digits[:1400]
    Xte_digits, yte_digits = X_digits[1400:], y_digits[1400:]
    return Xte_digits, Xtr_digits, yte_digits, ytr_digits


@app.cell
def _(Xte_digits, Xtr_digits, yte_digits, ytr_digits):
    from sklearn.linear_model import LogisticRegression

    n_labeled = 50
    _log_reg = LogisticRegression(max_iter=10_000)
    _log_reg.fit(Xtr_digits[:n_labeled], ytr_digits[:n_labeled])
    _log_reg.score(Xte_digits, yte_digits)
    return (LogisticRegression,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    We can see that the model's accuracy is not great since it only trains on the small subset of data that is already labeled.
    """)
    return


@app.cell
def _(KMeans, Xtr_digits):
    k_digits = 50
    kmeans_digits = KMeans(n_clusters=k_digits, random_state=42)
    X_digits_dist = kmeans_digits.fit_transform(Xtr_digits)
    representative_digits_idx = X_digits_dist.argmin(axis=0)
    X_representative_digits = Xtr_digits[representative_digits_idx]
    return (
        X_digits_dist,
        X_representative_digits,
        k_digits,
        kmeans_digits,
        representative_digits_idx,
    )


@app.cell
def _(X_representative_digits, k_digits, plt):
    plt.figure(figsize=(8, 2))
    for _index, X_representative_digit in enumerate(X_representative_digits):
        plt.subplot(k_digits // 10, 10, _index + 1)
        plt.imshow(
            X_representative_digit.reshape(8, 8),
            cmap="binary",
            interpolation="bilinear",
        )
        plt.axis("off")

    plt.show()
    return


@app.cell
def _(np):
    # manualy labeled digits
    y_representative_digits = np.array(
        [
            8,
            0,
            1,
            3,
            6,
            7,
            5,
            4,
            2,
            8,
            2,
            3,
            9,
            5,
            3,
            9,
            1,
            7,
            9,
            1,
            4,
            6,
            9,
            7,
            5,
            2,
            2,
            1,
            3,
            3,
            6,
            0,
            4,
            9,
            8,
            1,
            8,
            4,
            2,
            4,
            2,
            3,
            9,
            7,
            8,
            9,
            6,
            5,
            6,
            4,
        ]
    )
    return (y_representative_digits,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Now, we have a dataset with 50 labeled instance, and each instance is a representation of each cluster. Now lets test the performance
    """)
    return


@app.cell
def _(
    LogisticRegression,
    X_representative_digits,
    Xte_digits,
    y_representative_digits,
    yte_digits,
):
    _log_reg = LogisticRegression(max_iter=10_000)
    _log_reg.fit(X_representative_digits, y_representative_digits)
    _log_reg.score(Xte_digits, yte_digits)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    And we can see here that we got a performance bump. Since it is usually expensive to label instances manually, especially by experts. It is a good idea to use representative instance rather than labeling randomly.

    Now to take this further, we give the same label to all of the instances in the same cluster as the representation instance. This is called label propagation
    """)
    return


@app.cell
def _(
    LogisticRegression,
    Xte_digits,
    Xtr_digits,
    k_digits,
    kmeans_digits,
    np,
    y_representative_digits,
    yte_digits,
):
    ytr_propagated = np.empty(len(Xtr_digits), dtype=np.int64)
    for _i in range(k_digits):
        ytr_propagated[kmeans_digits.labels_ == _i] = y_representative_digits[_i]

    _log_reg = LogisticRegression(max_iter=10_000)
    _log_reg.fit(Xtr_digits, ytr_propagated)
    _log_reg.score(Xte_digits, yte_digits)
    return (ytr_propagated,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    And we got another significant performance bump. Now, we can do even better by ignoring 50% of instances that are farthes from its centroid, since they are likely to be outliers.
    """)
    return


@app.cell
def _(
    LogisticRegression,
    X_digits_dist,
    Xte_digits,
    Xtr_digits,
    k_digits,
    kmeans_digits,
    np,
    yte_digits,
    ytr_propagated,
):
    percentile_closest = 50

    X_cluster_dist = X_digits_dist[np.arange(len(Xtr_digits)), kmeans_digits.labels_]
    for _i in range(k_digits):
        in_cluster = kmeans_digits.labels_ == _i
        cluster_dist = X_cluster_dist[in_cluster]
        cutoff_distance = np.percentile(cluster_dist, percentile_closest)
        above_cutoff = X_cluster_dist > cutoff_distance
        X_cluster_dist[in_cluster & above_cutoff] = -1
    partially_propagated = X_cluster_dist != -1
    Xtr_partially_propagated = Xtr_digits[partially_propagated]
    ytr_partially_propagated = ytr_propagated[partially_propagated]

    _log_reg = LogisticRegression(max_iter=10_000)
    _log_reg.fit(Xtr_partially_propagated, ytr_partially_propagated)
    _log_reg.score(Xte_digits, yte_digits)
    return partially_propagated, ytr_partially_propagated


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    And finally we get a litte more performance reaching 88% accuracy with the dataset
    """)
    return


@app.cell
def _(LogisticRegression, Xte_digits, Xtr_digits, yte_digits, ytr_digits):
    _log_reg = LogisticRegression(max_iter=10_000)
    _log_reg.fit(Xtr_digits, ytr_digits)
    _log_reg.score(Xte_digits, yte_digits)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Compared to training with a fully labeled dataset we only lost around 2% accuracy, while only having labeled 50 instances of the dataset.
    """)
    return


@app.cell
def _(ytr_digits, ytr_propagated):
    (ytr_propagated == ytr_digits).mean()
    return


@app.cell
def _(partially_propagated, ytr_digits, ytr_partially_propagated):
    (ytr_partially_propagated == ytr_digits[partially_propagated]).mean()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    We can see here that the propagated instance are pretty acurate, with the fully propagated one we obtain 95% accuracy. While the partially propagated instances reach 98% accuracy.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Scikit-Learn provides two class that can propagate labels automatically, `LabelSpreading` and `LabelPropagation` which construct a similarity matrix and then iteratively propagate labels. Ther is also `SelfTrainingClassifier` in the same packages which will train a model on the labeled instances, use it to predict the unlabeled samples, and the update the training set with the label it is most confident.
    """)
    return


@app.cell
def _(
    LogisticRegression,
    Xte_digits,
    Xtr_digits,
    np,
    representative_digits_idx,
    y_representative_digits,
    yte_digits,
    ytr_digits,
):
    from sklearn.semi_supervised import LabelPropagation

    ytr_semi_labeled = np.full(ytr_digits.shape, -1)
    ytr_semi_labeled[representative_digits_idx] = y_representative_digits
    label_prop = LabelPropagation(
        kernel="knn",
    )
    label_prop.fit(Xtr_digits, ytr_semi_labeled)
    ytr_label_prop = label_prop.predict(Xtr_digits)

    _log_reg = LogisticRegression(max_iter=10_000)
    _log_reg.fit(Xtr_digits, ytr_label_prop)
    _log_reg.score(Xte_digits, yte_digits)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    To continue improving the model and training set, the next step is to do active learning. Active learning is when human expert interacts with the learning algorithm and providing labels for specific instances when the algorithm request them. There are multiple strategies, however this is the general strategy:

    1. Train a model on the labeled instances and use it to predict the unlabeled instances.
    2. Instances where the model have a lower confidence/probability are given to the expert for labeling.
    3. Iterate this process until the performance benefit is no longer worth the effort.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### DBSCAN

    Density-Based Spatial Clustering of Applications with Noise (DBSCAN) algorithm defines clusters as continous regions with high density. It works by:

    - For each instance the algorithm counts how many instances are located within a small distance $\epsilon$ to it. $\epsilon$_-neighborhood_.
    - If the instance have at least `min_samples` in its $\epsilon$_-neighborhood_, the it is considered a core instance.
    - All the instances in the neighborhood of a core instance belong to the same cluster, and this may include oter core instances.
    - Any instance that is not a core instance and is not in the same neighborhood to a core instance is considered an anomaly.
    """)
    return


@app.cell
def _(np):
    from sklearn.cluster import DBSCAN
    from sklearn.datasets import make_moons

    X_moons, y_moons = make_moons(n_samples=1000, noise=0.05, random_state=42)
    dbscan = DBSCAN(eps=0.05, min_samples=5)
    dbscan.fit(X_moons)
    np.unique(dbscan.labels_)
    return (dbscan,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    We see that DBSCAN automatically creates the clusters, it created 6 clusters, and there are instances with index -1 which means they are anomalies. the core instances can be accesed with `core_sample_indices_` for its index, and `components_instance` for its values.

    Since it create clusters depending on the core instances and $\epsilon$ we can tune the epsilon to find the best cluster for the dataset. A unique thing about DBSCAN is that it doesnot have a `predict` method, which means it could not predict new instances. This is because classification algorithms would do the job better, so the author decided to let users choose which to use.
    """)
    return


@app.cell
def _(dbscan):
    from sklearn.neighbors import KNeighborsClassifier

    knn = KNeighborsClassifier(n_neighbors=50)
    knn.fit(dbscan.components_, dbscan.labels_[dbscan.core_sample_indices_])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The previous example only use the core instances for training, however we can also use all of the training instance, or the all but the anomalies too. Overall, DBSCAN is a pretty powerful algorithm to handle clusters of any shapes, however it will struggle with density variation on the clusters. And its complexity is roughly $O(m^2n)$, so it does not scale welll

    > We can also use Hierarchical DBSCAN (HDBSCAN) with Scikit-Learn's `HDBSCAN`, which is often better on varying densities.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Other Clustering Algorithms

    There are also a few other notable clustering algorithms:

    - Agglomerative Clustering \
       With this algorithm, a hierarchy is built from bottom up. It is like a bunch of tiny bubbles gradually attaching to each other until it creates a group of big bubbles.

    - BIRCH \
       Balanced Iterative Reducing and Clustering using Hierarchies (BIRCH) is designed for huge datasets. It will build a tree structure and assign each new instance to a cluster, without having to store all of the instances in the tree.

    - Mean-Shift\
       This algorithm place a circle on each instance, then i computes the mean of all the instances inside the circle, and moves the circle to the mean, it does this untul the circles stop moving. Circles that are close are assigned to the same cluster.

    - Affinity Propagation \
       Here the instance talk each other and the elect other instances to represent it. It tends to choose representation (exemplars) near it, however it could sometime pick ones that are further if it wants it to win rather than another.

    - Spectral Clustering \
       This algorithm takes a similarity matrix between instances, reduce its dimensionality, and then uses another clustering algorithm. This algorithm is able to capture complex structures, and can be used to cut graphs.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Gaussian Mixtures

    Gaussian Mixture Model is a probabilistic model that assumes that the instances were generated from several gaussian distributions. A gaussian distribution will result in an ellipsoid cluster, with various shape, size, density, and orientation.

    There are several implementations of GMM, the simplest one requires the amount of gaussian distributions (k) to be stated. Which assumes that the dataset is generated by several gaussian distributions.
    """)
    return


@app.cell
def _(make_blobs, np):
    _X1, _y1 = make_blobs(n_samples=1000, centers=((4, -4), (0, 0)), random_state=42)
    _X1 = _X1.dot(np.array([[0.374, 0.95], [0.732, 0.598]]))
    _X2, _y2 = make_blobs(n_samples=250, centers=1, random_state=42)
    _X2 = _X2 + [6, -8]
    X_blob_2 = np.r_[_X1, _X2]
    y_blob_2 = np.r_[_y1, _y2]
    return (X_blob_2,)


@app.cell
def _(X_blob_2):
    from sklearn.mixture import GaussianMixture

    gm = GaussianMixture(n_components=3, n_init=10, random_state=42)
    gm.fit(X_blob_2)
    return (gm,)


@app.cell
def _(gm):
    gm.weights_
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    We can see that the GMM initiated 3 clusters with the weight of 0.4, 0.4, and 0.2 which matched the instance ratio of 500:500:250 on the training set.
    """)
    return


@app.cell
def _(gm):
    gm.means_
    return


@app.cell
def _(gm):
    gm.covariances_
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    And here we can see see that `means_` and `covariance_` shows the mean and covariance of each cluster. To find those values, GMM start by initializing clusters randomly. Then it assigns instances to the cluster(expectation step), and then update the clusters(maximization step), a very similar process to k-means. However GMM uses soft cluster assignments, therefore it weights every instance by the probability of the instance belonging to that cluster.

    > Since it goes through the same process as k-means, GMMs are also prone to converging into suboptimal solitions.
    """)
    return


@app.cell
def _(gm):
    gm.converged_
    return


@app.cell
def _(gm):
    gm.n_iter_
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    We can see that the GMM converged and it took 4 iterations
    """)
    return


@app.cell
def _(X_blob_2, gm):
    gm.predict_proba(X_blob_2).round(2)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Since we have already trained the model we can use `predict` or `predict_proba` to see the assigned cluster or probability for each cluster for every instance. Since GMM is a generative model, we can generate new instance from it.
    """)
    return


@app.cell
def _(gm):
    X_blob_gen, y_blob_gen = gm.sample(6)
    X_blob_gen
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Since GMM uses gaussian distributions, it will work really well with gaussian distributions. However real data is not always gaussian and low dimensional. There is also the challenge of finding the correct number of clusters. These factors will make it harder for GMM to converge to the optimal solution. We can help the algorithm by limiting the number of parameters it has to learn.
    One that we can set is the `covariance_type` hyperparameter.

    > The computational complexity of. GMM depends on the number of instances (m), number of dimensions (n), number of clusters (k) and the constraints on the covariance matrices.
    >
    > (`covariance_type` == spherical or diag) = $O(kmn)$\
    > (`covariance_type` == tied or full) = $O(kmn^2 + kn^3)$
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Using Gaussian Mixtures for Anomaly Detection

    To do anomaly detection with GMM, its is pretty easy since we can flag the instances that is located on a area with a low density, the treshold for the density can be defined based on the usecase. Known domain knowledge could also be helpfull, if the amount of fraudulent transactions is around 2%, setting a 2% threshold will be a good baseline. If there are to many false positive, we lower the baseline. To many false negatives we increase the baseline.
    """)
    return


@app.cell
def _(X_blob_2, gm, np):
    _densities = gm.score_samples(X_blob_2)
    _density_threshold = np.percentile(_densities, 2)
    GMM_anomalies = X_blob_2[_densities < _density_threshold]
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Another task is novelty detection, which assume that the model is trained on a clean dataset. Therefore all the instance within the training set is not an anomaly, and test instances that is different from the training set, will be detected.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Selecting the Number of Clusters

    Similar to a k-means algorithm, GMM requires a predetermined number of clusters. We cannot use silhoutte score here since it is not realible when the clusters are not spherical and have different sizes. Therefore for GMMs we use _theoretical information_.

    $Equation$: Bayesian Information Criterion (BIC)

    $BIC = \log{(m)}p-2\log{\widehat{L}} $

    $Equation$: Akaike Information Criterion (AIC)

    $AIC = 2p-2\log{\widehat{L}} $

    Where:

    - $m$ is the number of instances
    - $p$ is the number of parameters learned by the model
    - $\widehat{L}$ is the maximized value of the likelihood function of the model

    Both penalize models that have more parameters (more clusters) and reward models that fit the data well. Both usuall end up on the same model, however BIC tends to pick the simpler model, which is good, but it may cause the model to not fit as well as AIC.
    """)
    return


@app.cell
def _(X_blob_2, gm):
    gm.bic(X_blob_2)
    return


@app.cell
def _(X_blob_2, gm):
    gm.aic(X_blob_2)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The BIC and AIC value will change depending on the amount of clusters, for both the lower the value, the better the model is.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Bayesian Gaussian Mixture Models

    The `BayesianGaussianMixture` class solves the problem of searching the optimal number of clusters. It works by giving weights equal or close to zero to unnecessary clusters. With Bayesian GMM, the `n_components` should be filled with a value that we think is greater that the optimal number of clusters, and the algorithm will automatically eliminate the unnecessary clusters.
    """)
    return


@app.cell
def _(X_blob_2):
    from sklearn.mixture import BayesianGaussianMixture

    bgm = BayesianGaussianMixture(n_components=10, n_init=10, max_iter=500, random_state=42)
    bgm.fit(X_blob_2)
    bgm.weights_.round(2)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    We can see that it zeroes the weight of 7 clusters, which means that the algorithm think that only three clusters are required to fit the data. One drawback about GMMs is that they do not work well on clusters with different shapes. Since a gaussian distribution is naturally a sphere, datasets that are not, like the moons dataset will not be clustered correctly by a GMM.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Other Algorithms for Anomaly and Novelty Detection

    #### Fast-MCD (Minimum Covariance Determinant)

    Accessible through the `EllipticEnvelope` class, Fast-MCD assumes that the dataset is generated from a single gaussian distribution (not a mixture). THerefore while fitting it will also ignore the instances thate it think is not generated from the same gaussian distribution. This makes the algorithm useful for outlier detection and cleaning a dataset.

    #### Isolation Forest

    Isolation Forest algorith m works by building a random forest algorihtm that splits the data untuk all instances are isolated. Instances that are closer together will require a lot of split to be isolated, while instances that are isolated will only require a couple of splits to be isolated. Isolation forest flagged those isolated instances as an anomaly.

    #### Local Outlier Factor (LOF)

    This algorithm compares the density of instaces around a instance and a given instance. An anomaly will usually have lower density that its neighbors since is it more isolated.

    #### One-Class SVM

    SVMs usually work by creating a decision boundary that seperates two or more class. One-Class SVM works with the same concept, it also creates boundaries, it tries to make a boundary that best fit the training set. To do so, it uses a higher dimension to decide the boundary of the dataset. With the existing boundary, new instances that are outside of the instances are flagged as an anomaly. Since this algorithm assumes that the training set is clean of any anomalies, this is a novelty detection algorithm.

    #### PCA and other dimensionality reduction techniques with `inverse_transform`

    When instances are reconstruced after applying dimensionality reduction, it will have reconstruction errors. Instances that are not an anomaly will have a smaller reconstruction error, we use this information to seperate the anomalies with the normal instances.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Additional Material

    ### Likelihood Function

    Probability and likelihood are often used interchangeably in everyday language, however in statistics they have a very different meaning. Probability is used to describe how plausible is an outcome (knowing the parameter values $\theta$), while likelihood describe how plausible a set of parameter values $\theta$, after outcome $\textbf{x}$

    This introduces us to the PDF and likelihood function. PDF is a function of $x$ (with $\theta$ fixed), while likelihood function is a function of $\theta$ (with $x$ fixed). While PDF is a probability distribution, likelihood function is not.
    """)
    return


if __name__ == "__main__":
    app.run()
