import marimo

__generated_with = "0.25.2"
app = marimo.App()


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Support Vector Machines
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Support Vector Machine (SVM) is a powerful and versatile machine learning model, capable of performing linear and nonlinear classification, regression, and even novelty detection. It shines with small to medium sized datasets (hundred to thousands of instances), especiall for classification. However it does not scale well as the dataset gets larger
    """)
    return


@app.cell
def _():
    import numpy as np
    import matplotlib.pyplot as plt

    SEED = 42
    return SEED, np, plt


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Linear SVM Classification

    ![margin_classification](images/01_margin_classification.png)

    The image above shows how a linear SVM model works. The left shows three possible decision boundaries on a linear classifier, the dashed line is a model so bad, it doesn't properly seperate the classes. The other two lines work perfectly on this training set. However we can see that their decision boundaries is pretty close to the instances, which makes them probably misclasify actual instances that are outside of the boundaries of the training set. SVM trie to handle this by creating a line that seperate the two classes as far away from the closest training instance.

    On a SVM model, adding more training instance "off the street" will not affect the decision boundaries, however instances on the edge of the street (support vectors) will surely update the boundaries.

    ![scaling_on_svl](images/02_scaling_on_svm.png)

    SVM are pretty sensitive to the scale of the features. We can see on the image above that when the data has been scaled, the decision boundary looks better.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Soft Margin Classification

    If the rule is to have all instance off the street and on the corect side, it is called *hard margin classification*. There are two issues with this rule, it only works on linearly seperable data and it is really sensitive to outliers. The image below shows this issue.

    ![hard_margin_issues](images/03_hard_margin_issues.png)

    To avoid those issues, we need a model that is more flexible  with a good balance between keeping the street as large as possible and limiting the margin violations (instances in the stree/wrong side). This method is called *soft margin classification*.

    SVM has the hyperparameter `C`, this parameter regularize an SVM model. A higher `C` will have a smaller street, while a smaller `C` will make a larget street. With a smaller c, the model will have more instances supporting the street, which makes it less prone to overfitting. However a c value too small wil lead to underfitting.

    We can use Scikit-Learn `LinearSVC` for Linear SVM Classification.
    """)
    return


@app.cell
def _(SEED):
    from sklearn.datasets import load_iris
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler
    from sklearn.svm import LinearSVC

    iris = load_iris(as_frame=True)
    X_iris = iris.data[["petal length (cm)", "petal width (cm)"]].values
    y_iris = iris.target == 2  # Iris Virginica

    svm_clf = make_pipeline(StandardScaler(), LinearSVC(C=1, random_state=SEED))
    svm_clf.fit(X_iris, y_iris)
    return LinearSVC, StandardScaler, make_pipeline, svm_clf


@app.cell
def _(svm_clf):
    X_iris_sample = [[5.5, 1.7], [5.0, 1.5]]
    svm_clf.predict(X_iris_sample)
    return (X_iris_sample,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    As usual we use `predict` to know the model's prediction. we can see it predict the first instance as Iris Virginica.
    """)
    return


@app.cell
def _(X_iris_sample, svm_clf):
    svm_clf.decision_function(X_iris_sample)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    And we can use the `decision_function` attribute to know the distance between the instance and the decision boundary. The decision_fuction uses positive for instances which is True and otherwise for False. However if we use the SVC class, and set the `probability` hyperparameter to True, the model will fit an extra model to map SVM decision function scores to an estimated probability. (This process will take more resource since it require 5-fold CV to generate out-of-sample prediction, and then traning a LogisticRegression on top).
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Nonlinear SVM Classification

    While Linear SVM are efficient and work surprisingly well, many datasets are not linearly separable. One way to handle this is to add more features, which can result in a linearly separable dataset.

    ![separability_with_more_featues](images/04_linear_separability_from_added_features.png)

    To do so we can create a pipeline using the `PolynomialFeatures` transformer. Let's test this on the moons dataset.
    """)
    return


@app.cell
def _(LinearSVC, SEED, StandardScaler, make_pipeline):
    from sklearn.preprocessing import PolynomialFeatures
    from sklearn.datasets import make_moons

    X_moons, y_moons = make_moons(n_samples=100, noise=0.15, random_state=SEED)

    polynomial_svm_clf = make_pipeline(
        PolynomialFeatures(degree=3),
        StandardScaler(),
        LinearSVC(C=10, max_iter=10_000, random_state=SEED),
    )
    polynomial_svm_clf.fit(X_moons, y_moons)
    return X_moons, polynomial_svm_clf, y_moons


@app.cell(hide_code=True)
def _(X_moons, np, plt, polynomial_svm_clf, y_moons):
    # Decision Boundary for Moons Dataset

    def plot_dataset(X, y, axes):
        plt.plot(X[:, 0][y == 0], X[:, 1][y == 0], "bs")
        plt.plot(X[:, 0][y == 1], X[:, 1][y == 1], "g^")
        plt.axis(axes)
        plt.grid(True)
        plt.xlabel("$x_1$")
        plt.ylabel("$x_2$", rotation=0)

    def plot_predictions(clf, axes):
        x0s = np.linspace(axes[0], axes[1], 100)
        x1s = np.linspace(axes[2], axes[3], 100)
        x0, x1 = np.meshgrid(x0s, x1s)
        X = np.c_[x0.ravel(), x1.ravel()]
        y_pred = clf.predict(X).reshape(x0.shape)
        y_decision = clf.decision_function(X).reshape(x0.shape)
        plt.contourf(x0, x1, y_pred, cmap=plt.cm.brg, alpha=0.2)
        plt.contourf(x0, x1, y_decision, cmap=plt.cm.brg, alpha=0.1)

    plot_predictions(polynomial_svm_clf, [-1.5, 2.5, -1, 1.5])
    plot_dataset(X_moons, y_moons, [-1.5, 2.5, -1, 1.5])

    plt.show()
    return plot_dataset, plot_predictions


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Polynomial Kernel

    Adding polynomial features is a simple implementation that works great with all sort of machine learnin algorithms. However this method cannot deal with complex datasets, a degree to low won't fit well, while a degree too high would make the model slow to train.

    Fortunately theres a technique called *kernel trick* whichmmakes it possible to get the same result as a high polynomial degree model without having to add them.
    """)
    return


@app.cell
def _(StandardScaler, X_moons, make_pipeline, y_moons):
    from sklearn.svm import SVC

    poly_kernel_svm_clf = make_pipeline(
        StandardScaler(),
        SVC(kernel="poly", degree=3, coef0=1, C=5),
    )
    poly_kernel_svm_clf.fit(X_moons, y_moons)
    return SVC, poly_kernel_svm_clf


@app.cell(hide_code=True)
def _(
    SVC,
    StandardScaler,
    X_moons,
    make_pipeline,
    plot_dataset,
    plot_predictions,
    plt,
    poly_kernel_svm_clf,
    y_moons,
):
    # Poly Kernel Degree and Coef

    poly100_kernel_svm_clf = make_pipeline(
        StandardScaler(), SVC(kernel="poly", degree=10, coef0=100, C=5)
    )
    poly100_kernel_svm_clf.fit(X_moons, y_moons)

    _fig, _axes = plt.subplots(ncols=2, figsize=(10.5, 4), sharey=True)

    plt.sca(_axes[0])
    plot_predictions(poly_kernel_svm_clf, [-1.5, 2.45, -1, 1.5])
    plot_dataset(X_moons, y_moons, [-1.5, 2.4, -1, 1.5])
    plt.title("degree=3, coef0=1, C=5")

    plt.sca(_axes[1])
    plot_predictions(poly100_kernel_svm_clf, [-1.5, 2.45, -1, 1.5])
    plot_dataset(X_moons, y_moons, [-1.5, 2.4, -1, 1.5])
    plt.title("degree=10, coef0=100, C=5")
    plt.ylabel("")

    plt.show()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    We can see the model trained on the left. SVC also supports increasint the degree which will result in an overfitting model, thats why we increase the `coef0` which regularize how much influence the high-degree terms get.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Similarity Features

    Another technique to handle nonlinear problems is to add features computed using a similarity function.

    ![similarity_features](images/05_similarity_features.png)

    To do so, we can set certain landmarks, and calculate the similarity of each instances to those landmarks. To set the landmarks the easiest approach is to create a landmark for every instance in the dataset. however this would make a dataset of m instance and n features into a dataset of m instance and m features. With a lot of instances, this method will not scale.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Gaussian RBF Kernel
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Same as the polynomial feature, the similarity feature can be usefull for a bunch of machine learnin methods, even though it is computationaly expensive. Therefore the kernel trick does it SVM magic, making it possible to achieve a similar result without actually doing so. Let's try it on `SVC` with `Gaussian RBF` Kernel.
    """)
    return


@app.cell
def _(SVC, StandardScaler, X_moons, make_pipeline, y_moons):
    rbf_kernel_svm_clf = make_pipeline(
        StandardScaler(), SVC(kernel="rbf", gamma=5, C=0.001)
    )
    rbf_kernel_svm_clf.fit(X_moons, y_moons)
    return


@app.cell(hide_code=True)
def _(
    SVC,
    StandardScaler,
    X_moons,
    make_pipeline,
    plot_dataset,
    plot_predictions,
    plt,
    y_moons,
):
    # Various Hyperparameters for Gaussian RBF Kernel

    gamma1, gamma2 = 0.1, 5
    C1, C2 = 0.001, 1000
    _hyperparams = (gamma1, C1), (gamma1, C2), (gamma2, C1), (gamma2, C2)

    svm_clfs = []
    for _gamma, _C in _hyperparams:
        _rbf_kernel_svm_clf = make_pipeline(
            StandardScaler(), SVC(kernel="rbf", gamma=_gamma, C=_C)
        )
        _rbf_kernel_svm_clf.fit(X_moons, y_moons)
        svm_clfs.append(_rbf_kernel_svm_clf)

    _fig, _axes = plt.subplots(
        nrows=2,
        ncols=2,
        figsize=(10.5, 7),
        sharex=True,
        sharey=True,
    )

    for _i, _svm_clf in enumerate(svm_clfs):
        plt.sca(_axes[_i // 2, _i % 2])
        plot_predictions(_svm_clf, [-1.5, 2.45, -1, 1.5])
        plot_dataset(X_moons, y_moons, [-1.5, 2.45, -1, 1.5])
        _gamma, _C = _hyperparams[_i]
        plt.title(f"gamma={_gamma}, C={_C}")
        if _i in (0, 1):
            plt.xlabel("")
        if _i in (1, 3):
            plt.ylabel("")

    plt.show()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    On the models above there are two main hyperparameter, `gamma` and `C`. Increasing gamma will make the curve narrower as a result each instance range of influence is smaller. So gamma acts like a regularixation hyperparameter, when a model is overfittng reduce gamma, when its onderfitting increase gamma.

    Other kernels also exist, but they are usually specialized for specific data structures. For example string kernels exist and are sometimes used when classifying text documents or DNA sequences.

    > To pick a kernel to use, a rule of thumb is to tru linear kernel first. the LinearSVC is way faster than SVC(kernel="linear") so use it. If the training set is not too large other kernels such as Gaussian RBF can be tested. FInally if there is spare time, experiment tith the other kernels.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### SVM Classes and Computational Complexity

    LinearSVC is based on the liblinear libary, which implements an optimized algorithm for linear SVMs. It does not support kernel trick, but it scales almost linearly with the number of training instance and features, with computational complexity roughly $O(m \times n)$. However it will take longer if high precision is required which is controled by tolerance($\epsilon$) hyperparameter (tol in Scikit-Learn).

    The SVN class is based on libsvm library, which implements algorithm that support the kernel trick. The traininf complexity is usually between. $O(m^2 \times n)$ an $O(m^3 \times n)$. This means that the algorithm will get painfully slow when the training set gets large. Therefore its best only for small to medium sized nolinear training sets.

    The SGDClassifier class also performs large margin classification by default. With the parameter `alpha`, `penalty` and `learning_rate` it can be adjusted to output a similar result as linear SVMs. It use Stohastic GD which supports incremental learning which uses little memory. which is a good fit large datasets which will not fit on ram(out-of-core learning). It aloo scales really well with its $O(m \times n)$ complexity.

    | Class         | Time complexity            | Out-of-core support | Scaling required | Kernel trick |
    |---------------|----------------------------|---------------------|------------------|--------------|
    | LinearSVC     | O(m × n)                   | No                  | Yes              | No           |
    | SVC           | O(m² × n) to O(m³ × n)     | No                  | Yes              | Yes          |
    | SGDClassifier | O(m × n)                   | Yes                 | Yes              | No           |
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## SVM Regression
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Under the Hood of Linear SVM Classifiers
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## The Dual Problem
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Kernelized SVMs
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Excercises
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
 
    """)
    return


if __name__ == "__main__":
    app.run()
