import marimo

__generated_with = "0.25.2"
app = marimo.App()


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Chapter 7: Dimensionality Reduction

    There are a lot of machine learning problems with thousands or even milions of features for each training instance. These features make the training extremely slow and much harder to find a good solution, this is known as *the curse of dimensionality*

    Fotunately, it is possible to reduce the number of features on a dataset. For example, on the MNIST dataset, the pixel on the image borders are almost always white, which means droppign these pixels won't result in a big loss on information. Additionally, two neighboring pixels are usually highly correlated, which means merging then will not leave a lot of information out, while removinng redundancy and probably noise.

    > Dimensionality reduction does not always produce the best result, too much of it may cause useful information to be lost. Some models like neural networks already work really well with high-dimensionality data, which means dimensionality reduction will sometimes give no impact.

    Another advantange that dimensionality reduction gives is interpretability. Reducing the data dimensionality into 2 or 3 dimensions makes it possible to be plotted, which can be used to detect patterns, and help us better understand the data.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## The Curse of Dimensionality

    Since humans are 3 dimensional beings, we struggle to visualize higher dimension being or objects. We only need one more dimension abouve our dimension to make us struggle, a 4D hypercube is already hard. While ml datasets may have hundreds or thousands of dimensions.

    And it turns out that the behaviour of high dimensional space is really different. on a 2 dimensional square, we have 0.4% chance for a point to be on a border, 0.6% for 3D cube, 0.8% for 4D cube and so on. With a high dimensional hypercube the number can reach more than 99.999999%. The distance between units also change, the average distance between two points is roughly 0.52 on a 2D square, 0.66 on a 3D square and so on. A high dimensional hypercube will have a lot of distance between two points as a result of the multiple dimesnions.

    Those factors mean that high-dimensional datasets tend to be very sparse since most training instance are likely far away from each other. Making distance/similarity based methods less effective. And models that scales poorly with more dimensions like svm and dense nn will not perform. Since new instances will be far away from the training instance, the predictions will be less reliable. The model would also be likely to fit into the noise, which means regularization are pretty important on high dimensionality data.

    Those drawbacks could theoretically be solved by having more training set. However it would require a extreme amount of training set and it will increase exponentialy as more dimensions are added
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Main Approaches for Dimensionality Reduction

    ### Projection

    Most of the time, training instances are not spread out uniformly accross all dimension. Many are almost constant, while others are highly correlated.Which means the training instance lie on a much lower-dimensional subspace.

    For example a linear dataset with 2 features will look like a line on a 2d plane. if we flatten the line into one d, what we have done is dimensionaly reduction by using projection. While it is not useful to do this on a 2 dimensional dataset, the same concept is used on higher dimensionality dataset. By finding a lower dimensional shape inside a higher dimensional space.

    ## Manifold Learning

    ![manifold_squashed](images/01_manifold_squash.png)

    While projection is really fast and often works well, it is not always the best approach. If the datasets are stacked or spiral shaped, squashing them into a lower dimension will result in a lost of information. Manifold learning handles this kind of data by unrolling the roll instead of squashing it. This reduces the dimension while mantaining the information that the dataset have on the higher dimensional space.

    There are several assumptions that are made on manifold learning. First, the *manifold assumption* assume that the dataset lie close to a much lower-dimensional manifold. Second, we assume that the task at hand will be easier to express on a lower dimensiona. However this is not always the case since sometimes datasets may be easier to split on a lower dimensional dataset.

    ![decision_boundary_on_manifold](images/02_db_on_manifold.png)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## PCA

    Principal Component Analysis (PCA) works by identifying the closest hyperplane to the dataset, and projects the dataset into it.

    ### Preserving the Variance

    Before projecting the training set onto a lower-dimensional hyperplane, we need to find the best hyperplane to project it to. The best option is to choose the axis that preserve the maximum amount of variance, since it is the axis that preserve the most information. Another justification is that it is the axis with them smallest MSE to the original dataset.

    ### Principal Components

    PCA works by searching the axis that accounts for the largest amount of variant. After it finds one, it will search for a second orthogonal axis, and so on as many axes as the number of dimensions. The $i^{th}$ axis is called the $i^{th}$ pricipal component (PC) of the data.

    > PCA may change a lot every time there is a new training set. Therefor when PCA algorithm is updated, the model should also be retrained.

    To find the PC of a training set, we can use SVD. SVD will decompose the product to three matrices $ \textbf{U} \sum \textbf{V}^T$, where $\textbf{V}$ contains the unit vectors that define all the PC.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    $Equation$ Pricipal Components Matrix

    $
    \mathbf{V} = \begin{pmatrix}
      | & | & & | \\
      \mathbf{c}_1 & \mathbf{c}_2 & \cdots & \mathbf{c}_n  \\
      | & | & & |
    \end{pmatrix}
    $
    """)
    return


@app.cell(hide_code=True)
def _():
    # Dataset Generator

    import numpy as np
    from scipy.spatial.transform import Rotation

    m = 60
    X = np.zeros((m, 3))  # initialize 3D dataset
    rng = np.random.default_rng(seed=42)
    angles = (rng.random(m) ** 3 + 0.5) * 2 * np.pi  # uneven distribution
    X[:, 0], X[:, 1] = np.cos(angles), np.sin(angles) * 0.5  # oval
    X += 0.28 * rng.standard_normal((m, 3))  # add more noise
    X = Rotation.from_rotvec([np.pi / 29, -np.pi / 20, np.pi / 4]).apply(X)
    X += [0.2, 0, 0.2]  # shift a bit
    return X, np, rng


@app.cell
def _(X, np):
    X_centered = X - X.mean(axis=0)
    U, s, Vt = np.linalg.svd(X_centered)
    Vt
    return Vt, X_centered


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Projection Down to d Dimensions

    After we identified all of the PC, we can reduce the dimensionality by projecting the dataset into the hyperplane. To configure the intended amount of dimensions, we adjust the amount of PCs. 2 PCs meant 2D projection, 3PCs meant 3D projection and so on.

    $Equation$: Projecting the training set down to a d dimensions

    $\textbf{X}_{d-proj} = \textbf{XW}_d$
    """)
    return


@app.cell
def _(Vt, X_centered):
    W2 = Vt[:2].T
    X2D_manual = X_centered @ W2
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Using Scikit-Learn

    Scikit-Learn already supported PCA, we use Scikit-Learn's `PCA` class. It uses SVD to calculate the PCs, and it also automatically center the data.
    """)
    return


@app.cell
def _(X):
    from sklearn.decomposition import PCA

    pca = PCA(n_components=2)
    X2D = pca.fit_transform(X)
    return PCA, pca


@app.cell
def _(pca):
    pca.components_
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Explained Variance Ratio

    Available through the `explained_variance_ratio_` attribute, explained variance ratio indicates the proportion of the dataset's variance that lies along each PC.
    """)
    return


@app.cell
def _(pca):
    pca.explained_variance_ratio_
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Based on the output above we can see that the first PC is able to express 82% of the data's variance. And the second PC express 10% of it.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Choosing the Right Number of Dimensions

    Instead deciding on an arbitrary number.of dimensions, it is sumpler to choose the number of dimensions that add up to a sufficient portion of the variance.

    > If the dimensionality reduction is done for data visualization, 2D or 3D is still the best option, since any higher would make the data hard to visualize.
    """)
    return


@app.cell
def _(PCA, np, pca):
    from sklearn.datasets import fetch_openml

    mnist = fetch_openml("mnist_784", as_frame=False)
    Xtr_mnist, ytr_mnist = mnist.data[:60_000], mnist.target[:60_000]
    Xte_mnist, yte_mnist = mnist.data[60_000:], mnist.target[60_000:]

    pca_mnist = PCA()
    pca.fit(Xtr_mnist)
    cumsum = np.cumsum(pca.explained_variance_ratio_)
    d = np.argmax(cumsum >= 0.95) + 1
    d
    return Xtr_mnist, ytr_mnist


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Now, instead of calculating it on our own, we can use the `n_components` and instead of specifying the number of PCs, we can insert a float between 0.0 and 1.0, indicating the ratio of variance to preserve
    """)
    return


@app.cell
def _(PCA, Xtr_mnist):
    pca_mnist_n = PCA(n_components=0.95)
    Xtr_mnist_reduced = pca_mnist_n.fit_transform(Xtr_mnist)
    return (pca_mnist_n,)


@app.cell
def _(pca_mnist_n):
    pca_mnist_n.n_components_
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Alternatively if we are using dimensionality reductio as a preprocessing step, then we can also tune the number of dimensions, the same way we tune hyperparameters.
    """)
    return


@app.cell
def _(PCA, Xtr_mnist, np, ytr_mnist):
    from sklearn.model_selection import RandomizedSearchCV
    from sklearn.ensemble import RandomForestClassifier
    from sklearn.pipeline import make_pipeline

    clf_pca = make_pipeline(
        PCA(random_state=42),
        RandomForestClassifier(random_state=42),
    )

    clf_pca_param_distrib = {
        "pca__n_components": np.arange(10, 80),
        "randomforestclassifier__n_estimators": np.arange(50, 500),
    }
    pca_rnd_search = RandomizedSearchCV(
        clf_pca,
        clf_pca_param_distrib,
        n_iter=10,
        cv=3,
        random_state=42,
    )
    pca_rnd_search.fit(Xtr_mnist[:1000], ytr_mnist[:1000])
    return (pca_rnd_search,)


@app.cell
def _(pca_rnd_search):
    pca_rnd_search.best_params_
    return


@app.cell
def _(pca_rnd_search):
    pca_rnd_search.best_estimator_.named_steps["pca"].explained_variance_ratio_.sum()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Interestingly, the optimal number of dimensions is pretty low, the data with the most dimensions is not the best. It result in 57 dimensions, which contain 86% of the original data's variance. This is because the remainder variance may be noise, which is why removing it results in a better model.

    > A lower dimension dataset will improve training and inferece speed, however reducing it too much may result in the lost of information.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### PCA for Compression

    With the PCA dimension reduction, we only use 57 features instead of 784 feature. Which means it is only 7.2% of the original dataset size, while only losing 15% of the original variance. This is a pretty good compression ratio. Also it is possible to decompress the reduced dataset back to 784 dimensions by applying inverst trainsformation (it will not return the original dataset, but pretty similar). The error between the reconstructed data and original data is called reconstruction error.

    $Equation$: PCA Inverse Transformation

    $\textbf{X}_{\text{recovered}} = \textbf{X}_{d-\text{proj}}\textbf{W}_d^T$
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Randomized PCA

    if we sed the `svd_solver` hyperparameter to "randomized" scikit-learn will use a stochastic algorithm caled randomized PCA that will find an approximation of the first PC. Which makes its computational complexity $O(m \times d^2) + O(d^3)$ instead of $O(m \times n^2) + O(n^3)$.
    """)
    return


@app.cell
def _(PCA, Xtr_mnist):
    rnd_pca = PCA(n_components=154, svd_solver="randomized", random_state=42)
    X_reduced_rnd_pca = rnd_pca.fit_transform(Xtr_mnist)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Incremental PCA

    The drawbacks of the previous algorithm is that it requires the whole dataset to fit into memory, fortunately there is Incremental PCA (IPCA) which allows splitting the training set into mini-batches.

    To do so, we us Scikit-Learn's `IncrementalPCA` class.

    > Use the `partial_fit()` method to use mini-batch.
    """)
    return


@app.cell
def _(Xtr_mnist, np):
    from sklearn.decomposition import IncrementalPCA

    n_batches = 100
    inc_pca = IncrementalPCA(n_components=154)
    for Xba_mnist_inc in np.array_split(Xtr_mnist, n_batches):
        inc_pca.partial_fit(Xba_mnist_inc)

    Xtr_mnist_inc_reduced = inc_pca.transform(Xtr_mnist)
    return IncrementalPCA, n_batches


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Alternatively, we can use NumPy's `memmap` class which makes it so that file stored on disk looked like it were entirely on memory.
    """)
    return


@app.cell
def _(Xtr_mnist, np):
    filename = "mnist.mmap"
    X_mmap_create = np.memmap(filename, dtype="float32", mode="write", shape=Xtr_mnist.shape)
    X_mmap_create[:] = Xtr_mnist
    X_mmap_create.flush()
    return (filename,)


@app.cell
def _(IncrementalPCA, filename, n_batches, np):
    X_mmap = np.memmap(filename, dtype="float32", mode="readonly").reshape(-1, 784)
    mmap_batch_size = X_mmap.shape[0] // n_batches
    mmap_inc_pca = IncrementalPCA(n_components=154, batch_size=mmap_batch_size)
    mmap_inc_pca.fit(X_mmap)
    return


@app.cell
def _(mo):
    mo.md(r"""
    > For very high dimensional PCA can be slow since its computational complexity is $O(m \times d^2) + O(d^3)$
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Random Projection
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    As its name suggests, this algorithm projects the data to a lower dimensional space using random linear projection. Even though at first we may think this is not a good idea, it appears that a random projection is actually very likely to preserve distances. However, if too many dimensions are dropped, the information loss will be significant. Fortunately, there is a formula we can use created by Johnson and Lindenstrauss.

    $Equation$: Johnson-Lindenstrauss Minimum Dimension

    $d \ge \dfrac{4\log{(m)}}{\frac{1}{2} \epsilon^2 -\frac{1}{3} \epsilon^3}$
    """)
    return


@app.cell
def _():
    from sklearn.random_projection import johnson_lindenstrauss_min_dim

    m_rnd_proj = 5000       # Instances
    e_rnd_proj = 0.1        # square distance limit
    johnson_lindenstrauss_min_dim(m_rnd_proj, eps=e_rnd_proj)
    return e_rnd_proj, johnson_lindenstrauss_min_dim, m_rnd_proj


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Now we know that for a dataset with 5000 instances, to keep its square distance under 10%, we require 7300 dimensions. Next we can use it by creating a random matrix and project the dataset into it
    """)
    return


@app.cell
def _(e_rnd_proj, johnson_lindenstrauss_min_dim, m_rnd_proj, np, rng):
    n_rnd_proj = 20_000

    _rng = np.random.default_rng(seed=42)
    d_rnd_proj = johnson_lindenstrauss_min_dim(m_rnd_proj, eps=e_rnd_proj)
    P_rnd_proj = rng.standard_normal((d_rnd_proj, n_rnd_proj)) / np.sqrt(d_rnd_proj)

    X_rnd_proj = rng.standard_normal((m_rnd_proj, n_rnd_proj))
    X_reduced_rnd_proj = X_rnd_proj @ P_rnd_proj.T
    return (X_rnd_proj,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Randomized projection is really fast compared to the other algorithms. To train it we only require the loss ($\epsilon$) and instance ($m$). On situations where randomized PCA take too long, we can use Random Projection. However as it is faster, it loss a bit more signal than PCA.
    """)
    return


@app.cell
def _(X_rnd_proj):
    from sklearn.random_projection import GaussianRandomProjection

    gauss_rnd_proj = GaussianRandomProjection(eps=0.1, random_state=42)
    X_reduced_gauss_rnd_proj = gauss_rnd_proj.fit_transform(X_rnd_proj)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Another class we can use is `SparseRandomProjection` which uses a sparse random matrix and then perform the projection. The benefit of tis is the random matrix is very small compared to the dense gaussian matrix. And since zeros are easier to compute, it will also be faster than the gaussian projection, while only losing very slightly on information.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## LLE

    Locally Linear Embedding (LLE) is a nonlinear dimensionality reduction technique. It is a manifold learning technique, it determines how each training instance relates to its nearest neighobors, then looks for a low dimensional representation. It is good for unrolling twisted manifolds, however it does not scale well.
    """)
    return


@app.cell
def _():
    from sklearn.manifold import LocallyLinearEmbedding
    from sklearn.datasets import make_swiss_roll

    X_swiss, t = make_swiss_roll(n_samples=1000, noise=0.2, random_state=42)
    lle = LocallyLinearEmbedding(n_components=2, n_neighbors=10, random_state=42)
    X_unrolled = lle.fit_transform(X_swiss)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    LLE will unroll the swiss roll and maintain the distance between instances. However it only preserve it on a smaller distance, therefore the final unrolled shaped may be different.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    LLE works by first identifying the k-nearest neighbors for each instance, and then it reconstruct the instance by using a linear funtion on the neighbors.

    $Equation$: LLE Step 1 - Linearly Modeling Local Relationships

    $\widehat{\mathbf{W}} =\underset{\mathbf{W}}{\argmin} \displaystyle\sum^{m}_{i=1} \left( \mathbf{x}^{(i)} - \displaystyle\sum^{m}_{j=1} w_{i,j} \mathbf{x}^{(j)} \right)^2$

    $\text{subject to }\begin{cases}
        w_{i,j} = 0 & \text{if } \mathbf{x}^{(j)} \text{ is not one of the } k \text{ n.n. of } \mathbf{x}^{(i)} \\
        \displaystyle\sum_{j=1}^{m} w_{i,j} = 1 & \text{for } i = 1, 2, \cdots, m \\
    \end{cases}$
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    After that, we project the matrix into a lower dimensional space while maintaining the relationship between training instances. Where before we tune the weights, now we keep the weights but tune the instances, to find the optimal position for each instance on a lower dimensional space.

    $Equation$ LLE Step 2.- Reducing Dimensionality while Preserving Relationship

    $ \widehat{\mathbf{Z}} = \underset{\mathbf{Z}}{\argmin} \displaystyle\sum^{m}_{i=1} \left( \mathbf{z}^{(i)} - \displaystyle\sum^{m}_{j=1} \hat{w}_{i,j}\mathbf{z}^{(j)} \right)^2 $
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The computational complexity of Scikit-Learn's `LLE` is:
    - $O(m \log(m)n \log(k))$ for finding the k-nearest neighbors,
    - $O(mnk^3)$ for optimizing the weights
    - $O(dm^2)$ for constructing the low dimensional representations

    The $m^2$ on the last term makes this algorithm scales poorly with large dataset. LLE is heavier than projection, however it can construct a better low dimensional representations, especiall on nonlinear dataset.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Other Dimensionality Reduction Techniques
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Other than the mentioned methods, there are a few other popular methods on Scikit-Learn:

    - `sklearn.manifold.mds`

        Multidimensional Scaling (MDS) reduces dimensionality while preserving the distances between instances. It is the same concept as random projection, but MDS works on low-dimensional data while random projection does not do well.

    - `sklearn.manifold.Isomap`

        Isomap connects each instance to its nearest neighbors, then reduces the dimensionality while preserving the geodesic distance between instances.

    - `sklearn.manifold.TSNE`

        t-Distributed Stochastic Neighbor Embedding (t-SNE) tries to keep similar instances close and dissimilar instances appart. However it is not meant to be used as a preprocessing step for an ml model, more of an visualization tool.

    - `skelarn.discriminant_analysis.LinearDiscriminantAnalysis`

        Linear Discriminant Analysis (LDA) is a linear classification algorithm that learns the most discriminative axes between classes. It then uses the axes to project the data, which will keep classes as far appart as possible.

    - UMAP

        Uniform Manifold Approximation and Projection (UMAP) is similar to t-SNE, however it tries to preserve both the local and global datasets. It also scales better than t-SNE. It is accessible from `umap-learn` package
    """)
    return


if __name__ == "__main__":
    app.run()
