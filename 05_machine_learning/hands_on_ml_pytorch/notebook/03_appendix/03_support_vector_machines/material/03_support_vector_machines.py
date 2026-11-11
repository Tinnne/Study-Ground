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
    return LinearSVC, StandardScaler, X_iris, make_pipeline, svm_clf, y_iris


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

    For regression purposes, SVM tries to fit as many instances on the street while limiting margin violations(off the street). The width of the street is controled by the hyperparameter $\epsilon$.

    ![epsilon_on_svr](images/06_epsilon_on_svr.png)

    Increasing $\epsilon$ reduces the number of support vectors which regularizes the model. New training instances that are within the margin will not affect the model's prediction (those are called $\epsilon\text{-insensitive}$.
    """)
    return


@app.cell
def _(np):
    def generate_polynomial_data(
        n_samples=100, coefs=(5.0, 3.0), noise_std=2.0, x_range=(0, 10), seed=42
    ):
        """Generate y = c0 + c1*x + c2*x^2 + ... + Gaussian noise.

        coefs is ordered from the lowest degree up: (c0, c1, c2, ...).
        The degree of the polynomial is len(coefs) - 1.
        """
        rng = np.random.default_rng(seed)
        X = rng.uniform(x_range[0], x_range[1], size=(n_samples, 1))
        x = X.ravel()
        y = sum(c * x**k for k, c in enumerate(coefs))
        y = y + rng.normal(0, noise_std, size=n_samples)
        return X, y

    def generate_linear_data(
        n_samples=100, slope=3.0, intercept=5.0, noise_std=2.0, x_range=(0, 10), seed=42
    ):
        """Generate y = slope * x + intercept + Gaussian noise (degree 1)."""
        return generate_polynomial_data(
            n_samples,
            coefs=(intercept, slope),
            noise_std=noise_std,
            x_range=x_range,
            seed=seed,
        )

    return generate_linear_data, generate_polynomial_data


@app.cell
def _(SEED, StandardScaler, generate_linear_data, make_pipeline):
    from sklearn.svm import LinearSVR

    X_lin, y_lin = generate_linear_data(n_samples=100, noise_std=4)
    svm_lin_reg = make_pipeline(
        StandardScaler(),
        LinearSVR(epsilon=0.5, random_state=SEED),
    )
    svm_lin_reg.fit(X_lin, y_lin)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    To tackle nonlinear data, same as SVM Classification we can use kernelized SVM model.
    """)
    return


@app.cell
def _(StandardScaler, generate_polynomial_data, make_pipeline):
    from sklearn.svm import SVR

    X_poly, y_poly = generate_polynomial_data(n_samples=100, noise_std=4)
    svm_poly_reg = make_pipeline(
        StandardScaler(),
        SVR(
            kernel="poly",
            degree=2,
            C=0.01,
            epsilon=0.1,
        ),
    )
    svm_poly_reg.fit(X_poly, y_poly)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Under the Hood of Linear SVM Classifiers

    A linear SVM classifier prediction starts with computing the decision function $\mathbf{\theta^Tx} = \theta_0x_0 + \theta_1x_1 + \dots + \theta_nx_n$. If the result is positive, then the predicted class $\hat{y}$ is positive, otherwise its negative.

    > $\mathbf{\theta^Tx} = \theta_0x_0 + \theta_1x_1 + \dots + \theta_nx_n$ \
    > is the same as \
    > $\mathbf{w^Tx} + b = w_1x_1 + \dots + w_nx_n + b$
    >
    > $\theta_0$ is used to represent the bias of the model, that is why $x_0 = 1$. Another representation of a model's bias is `b`. Next, $\theta_1 \text{ to } \theta_n$ represent the model's weights, which can also be represented as $w_1$ to $w_n$.

    Now to train a linear SVM Classifier, we need to find the weights and bias that make the street as wide as possible while limiting margin violations. The width of the street correlates strongly with the weights vector, a smaller weight($w$) will result in a wider streed, vice versa. Previously we have the decision_function, points where the decision function result is -1 or 1 are the borders of the street. Since a smaller $w$ will result in a wider street, the target is to find the lowest $w$ while keeping the the violations low.

    Next we want to avoid violations (training instances on the street or on the wrong side). Therefore we need the decision function to be greater than.1 for all positive instances and lower than -1 for negative training instances. if we define $t^{(i)} = -1$ for negative instances, and $t^{(i)} = 1$ for positive instances, then we can write the constraint $t^{(i)}(\mathbf{w}^T\mathbf{x}^{(i)} + b) \ge 1 $
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    $Equation$: Hard Margin Linear SVM Classifier Objective

    $\underset{\mathbf{w},\,b}{\text{minimize}} \quad \frac{1}{2}\mathbf{w}^{\top}\mathbf{w}$

    $\text{subject to} \quad t^{(i)}\left(\mathbf{w}^{\top}\mathbf{x}^{(i)} + b\right) \ge 1, \quad i = 1, \dots, m$

    > We use $\frac{1}{2}\mathbf{w}^{\top}\mathbf{w}$ rather than $\lVert \mathbf{w} \rVert$ because it has a nice derrivative and $\lVert \mathbf{w} \rVert$ is not differentiable at $\mathbf{w} = 0$
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    For the soft margin objective, we need to introduce a *slack variable* ($\zeta \ge 0$) for each instance. $\zeta^{(i)}$ measures how much the $i^{th}$ instance is allowed to violate the margin. Now theres a conflict of objective since we need to make $\zeta$ as small as possible to reduce the violations, but also $w$ as small as possible to increase the margin. This is where C comes in, it allows us to define the tradeoff between the two objectives
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    $Equation$: Soft Margin Linear SVM Classifier Objective

    $\underset{w,b,\zeta}{\text{minimize}} \quad \text{C} \sum^{m}_{i=1}\zeta^{(i)} $

    $\text{subject to} \quad t^{(i)}(\mathbf{w}^T\mathbf{x}^{i} + b) \ge 1 - \zeta^{i} \quad \text{and} \quad \zeta^{(i)} \ge 0 \quad \text{for } i = 1,2,\dots,m $

    Both hard and soft margin probles are convex quadratic optimization problems with linear contrains. Such probems are known as *quadratic programming* (QP) problems. The are many off-the-shelf solvers for QP problems. Therefore QP solvers are one of the ways to train an SVM model. Gradient Descent also works for SVMs with the *hinge loss* or *squared hinge loss*.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## The Dual Problem

    A constrained optimization problem is known as a promal problem. It is possible to to express a different but closely related problem called a dual problem. Dual problems usually have a lower bound to the solution of the promal problem, and on some conditions it can have the same solution. SVM happen to meet these conditions, so we can pick which to solve.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    $Equation$: Dual Form of The Linear SVM Objective

    $\begin{aligned}
    \underset{\boldsymbol{\alpha}}{\text{minimize}} \quad & \frac{1}{2}\sum_{i=1}^{m}\sum_{j=1}^{m}\alpha^{(i)}\alpha^{(j)}t^{(i)}t^{(j)}\,\mathbf{x}^{(i)\top}\mathbf{x}^{(j)} \;-\; \sum_{i=1}^{m}\alpha^{(i)} \\
    \text{subject to} \quad & \alpha^{(i)} \ge 0 \quad \text{for all } i = 1, 2, \dots, m \quad \text{and} \quad \sum_{i=1}^{m}\alpha^{(i)}t^{(i)} = 0
    \end{aligned}$
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    $Equation$: From the Dual Solution to The Primal Solution

    $\begin{aligned}
    \hat{\mathbf{w}} &= \sum_{i=1}^{m}\hat{\alpha}^{(i)}t^{(i)}\mathbf{x}^{(i)} \\[1.5ex]
    \hat{b} &= \frac{1}{n_s}\sum_{\substack{i=1 \\ \hat{\alpha}^{(i)} > 0}}^{m}\left(t^{(i)} - \hat{\mathbf{w}}^{\top}\mathbf{x}^{(i)}\right)
    \end{aligned}$
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Dual problem is faster to solve than the primal one when the number of training instances is smaller than the number of features. It also enables the kernel trick while the primal problem does not
    """)
    return


@app.cell
def _(np):
    from sklearn.base import BaseEstimator
    from sklearn.utils import check_random_state

    class MyLinearSVC(BaseEstimator):
        def __init__(self, C=1, eta0=1, eta_d=10000, n_epochs=1000, random_state=None):
            self.C = C
            self.eta0 = eta0
            self.n_epochs = n_epochs
            self.random_state = random_state
            self.eta_d = eta_d
            self.rng = check_random_state(random_state)

        def eta(self, epoch):
            return self.eta0 / (epoch + self.eta_d)

        def fit(self, X, y):
            # Random initialization
            w = self.rng.standard_normal((X.shape[1], 1))  # n feature weights
            b = 0

            t = np.array(y, dtype=np.float64).reshape(-1, 1) * 2 - 1
            X_t = X * t
            self.Js = []

            # Training
            for epoch in range(self.n_epochs):
                support_vectors_idx = (X_t.dot(w) + t * b < 1).ravel()
                X_t_sv = X_t[support_vectors_idx]
                t_sv = t[support_vectors_idx]

                J = 1 / 2 * (w * w).sum() + self.C * (
                    (1 - X_t_sv.dot(w)).sum() - b * t_sv.sum()
                )
                self.Js.append(J)

                w_gradient_vector = w - self.C * X_t_sv.sum(axis=0).reshape(-1, 1)
                b_derivative = -self.C * t_sv.sum()

                w = w - self.eta(epoch) * w_gradient_vector
                b = b - self.eta(epoch) * b_derivative

            self.intercept_ = np.array([b])
            self.coef_ = np.array([w])
            support_vectors_idx = (X_t.dot(w) + t * b < 1).ravel()
            self.support_vectors_ = X[support_vectors_idx]
            return self

        def decision_function(self, X):
            return X.dot(self.coef_[0]) + self.intercept_[0]

        def predict(self, X):
            return self.decision_function(X) >= 0

    return (MyLinearSVC,)


@app.cell
def _(MyLinearSVC, X_iris, np, y_iris):
    C = 2
    cus_svm_clf = MyLinearSVC(C=C, eta0=10, eta_d=1000, n_epochs=60000, random_state=2)
    cus_svm_clf.fit(X_iris, y_iris)
    cus_svm_clf.predict(np.array([[5, 2], [4, 1]]))
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Kernelized SVMs

    In machine learning, a kernel is a function capable of computing the dot product $\phi(a)^T \phi(b)$ without having to compute the transformation or even know the transformation. This makes the process much more computationally efficient while producing the same results.

    $Equation$: Common Kernels

    $\begin{aligned}
    \text{Linear:} \quad & K(\mathbf{a,b}) = \mathbf{a^Tb} \\
    \text{Polynomial:} \quad & K(\mathbf{a,b}) = (\gamma\mathbf{a^Tb} + r)^d \\
    \text{Gaussian RBF:} \quad & K(\mathbf{a,b}) = \exp(-\gamma\lVert \mathbf{a-b} \rVert) \\
    \text{Sigmoid:} \quad & K(\mathbf{a,b}) = \tanh(\gamma\mathbf{a^Tb} + r) \\
    \end{aligned}$
    """)
    return


if __name__ == "__main__":
    app.run()
