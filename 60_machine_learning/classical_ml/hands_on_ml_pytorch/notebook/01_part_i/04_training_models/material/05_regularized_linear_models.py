import marimo

__generated_with = "0.24.0"
app = marimo.App()


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Chapter 4: Training Models - Regularized Linear Models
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
    import matplotlib.pyplot as plt

    return np, plt


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Chart Setup
    """)
    return


@app.cell
def _(plt):
    plt.rc("font", size=14)
    plt.rc("axes", labelsize=14, titlesize=14)
    plt.rc("legend", fontsize=14)
    plt.rc("xtick", labelsize=10)
    plt.rc("ytick", labelsize=10)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Initial Data
    """)
    return


@app.cell
def _(np):
    rng = np.random.default_rng(seed=42)

    m = 200  # number of instances
    X = 6 * rng.random((m, 1)) - 3
    y = 0.5 * X**2 + 2 * X + 3 + rng.standard_normal((m, 1))
    return X, m, y


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Regularization
    Regularization is a way to reduce overfitting on a model. The fewer degrees of freedom, the harder it is for the model to overfit the data, but this only works on polynomial models.

    We may assume that linear models being as simple as it is needs no regularization, but it does. Linear models have several assumptions:
    - Output and input has a linear relationship
    - The noise has zero mean, constant variance, and is independent of the inputs,
    - the input matix has full rank (colinear inputs)

    but a dataset does not always have those characteristics, as an example a plain one-hot encoded data will have colinearity, this will break a linear model since it does not know what values to assign to the colinear features. Applying regularization into a linear model can help stabilize it, resulting in a more accurate model.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Ridge Regression (L2)
    Ridge Regression or Tikhonov Regularization is a regularized version of a lienar model. The term equal to $\frac{\alpha}m \sum^n_{i=1} \theta^2_i$ is added to the MSE. This constrain forces the model to keep the weights as small as possible while fitting the data. $\alpha$ controls how much the model is regularized, $\alpha=0$ is just a regular linear model. If $\alpha$ is large, the weights will end up close to zero.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    $Equation$: Ridge Regression Cost Function

    $J(\boldsymbol\theta) = \text{MSE}(\boldsymbol\theta) + \frac{\alpha}m \sum^n_{i=1} \theta^2_i$

    > $J(\boldsymbol\theta)$ is usually used to indicate a cost function without a short name

    > Before applying ridge regression, it is important to scale the data since it is sensitive to the scale of the the input feature.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    In the image below we can see what happens when ridge regression using different $\alpha$ values is applied into a linear and polynomial model. A higher regularization leads to a flatter prediction, reducing the model's variance but increasing its bias.

    ![l2_on_linear_models](images/5_1_l2_on_linear_models.png)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    There are two options when performing ridge regression, using the closed-form solution or by performing gradient descent. Having the same concerns with complexity as a regular linear model.

    $Equation$: Ridge Regression Closed-Form Solution

    $\hat{\boldsymbol\theta} = (\boldsymbol{X}^T\boldsymbol{X} + \alpha\boldsymbol{A})^{-1}\boldsymbol{X}^Ty$
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Closed-Form Solution
    """)
    return


@app.cell
def _(X, y):
    from sklearn.linear_model import Ridge

    ridge_reg = Ridge(
        alpha=0.1, solver="cholesky"
    )  # using matix factorization technique by Andre-Louis Cholesky
    ridge_reg.fit(X, y)

    print(ridge_reg.predict([[1.5]]))
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Stochastic Gradient Descent
    """)
    return


@app.cell
def _(X, y):
    from sklearn.linear_model import SGDRegressor

    _m = 200
    # l2 indicates that ridge is being used as regularization
    sgd_reg_l2 = SGDRegressor(
        penalty="l2",
        alpha=0.1 / _m,
        tol=None,
        max_iter=1000,
        eta0=0.01,
        random_state=42,
    )
    sgd_reg_l2.fit(X, y.ravel())

    print(sgd_reg_l2.predict([[1.5]]))
    return (SGDRegressor,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > There is also `RidgeCV` which performs cross-validation to tune the hyperparameters. It is similar to `GridSearchCV` however it is optimized for ridge and  will run much faster. Other linear estimators also have efficient CV variants, such as `LassoCV` and `ElasticNetCV`.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Lasso Regression (L1)

    *Least Absolute Shrinkage and selection operator regression* or Lasso Regression is a regularized version of linear regression just like Ridge. However it uses the $l_1$ norm instead of the $l_2$ norm on ridge.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    $Equation$: Lasso Regression Cost Function

    $J(\boldsymbol\theta) = \text{MSE}(\boldsymbol\theta) + 2\alpha \sum^n_{i=1} |\theta_i|$

    We can see that instead of being multiplied by $\frac{\alpha}2$, Lasso is multiplied by $2\alpha$ this change is made to ensure the optimal $\alpha$ value is independent from the training set size.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Same as before, the chart below uses different values of $\alpha$. But this time its a Lasso Regression Model. On the polynomial model with $\alpha=0.01$ we can see that the shape is similar to to quadratic function, this is because the weights of the high-degree polynomial features are equal to zero. Lasso actually does feature selection and outputs a sparse model with a few nonzero feature weights.

    ![l1_on_linear_models](images/5_2_l1_on_linear_models.png)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The cost function for lasso at $\theta_i = 0 \text{(for i = 1, 2, ..., n)}$ is not differentiable, but gradient descent still works if we use a subgradient vector **g**.

    > Differentiable means the ability to measure a slope wherever the model is on the gradient. the cost function of lasso is not, therefore we use a subgradient where it will give a good enough answer when the model is on a place where a slope is immesureable.

    $Equation$: Lasso Regression Subgradient Vector

    $g(\boldsymbol{\theta}) = \nabla_{\boldsymbol{\theta}} \text{MSE}(\boldsymbol{\theta}) + 2\alpha
    \begin{pmatrix}
    \text{sign}(\theta_1) \\
    \text{sign}(\theta_2) \\
    \vdots \\
    \text{sign}(\theta_n)
    \end{pmatrix}
    \quad \text{where } \text{sign}(\theta_i) =
    \begin{cases}
    -1 & \text{if } \theta_i < 0 \\
    0 & \text{if } \theta_i = 0 \\
    +1 & \text{if } \theta_i > 0
    \end{cases}$
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Here's an example of Lasso Regression using Scikit-Learn's `Lasso` class
    """)
    return


@app.cell
def _(X, y):
    from sklearn.linear_model import Lasso

    lasso_reg = Lasso(alpha=0.1)
    lasso_reg.fit(X, y)

    print(lasso_reg.predict([[1.5]]))
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > We can also use SDGRegressor(penalty="l1", alpha=0.1)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Elastic Net (L1+L2)

    Lasso does feature selection, Ridge reduces the weight, when we need the best of both worlds we use Elastic Net. The regularization term is a sum of both ridge and lasso regularization term with the mix ratio $r$.  when $r = 0$ it is equivalent to ridge_regression, and when $r = 1$ it is equivalent to lasso regression.

    $Equation$: Elastic Net Cost Function

    $J(\boldsymbol\theta) = \text{MSE}(\boldsymbol\theta) + r(2\alpha \sum^n_{i=1} |\theta_i|) + (1-r)(\frac{\alpha}m \sum^n_{i=1} \theta^2_i)$
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Here's an example of Elastic Net Regression using Scikit-Learn's `ElasticNet` class.
    """)
    return


@app.cell
def _(X, y):
    from sklearn.linear_model import ElasticNet

    elastic_net = ElasticNet(alpha=0.1, l1_ratio=0.5)
    elastic_net.fit(X, y)
    print(elastic_net.predict([[1.5]]))
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## General Guide to Linear Model Regularization
    - Ridge as a default.
    - Lasso or Elastic Net when we think only a few features is usefull.
    - Generally prefer Elastic New since Lasso may behave erratically
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Early Stopping

    Another wa to regularize iterative learning algorithms(such as GD) is by stopping the training as soon validation error reaches a minimum. As the epoch goes by, the model learns more about the training set and may overfit it, if we stop it at the right time when the training and validation error is at its lowest, we get the best performing model. This simple and efficient technique is called "beautiful free lunch" by Geoffrey Hinton(frequently called The Godfather of AI).

    > On some cases, the validation error may come back down after a while, this is called *double descent* and is fairly common with large neural networks.
    """)
    return


@app.cell
def _(SGDRegressor, X, m, y):
    from copy import deepcopy
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler, PolynomialFeatures
    from sklearn.metrics import root_mean_squared_error

    X_train, y_train = X[: m // 2], y[: m // 2, 0]
    X_valid, y_valid = X[m // 2 :], y[m // 2 :, 0]

    preprocessing = make_pipeline(
        PolynomialFeatures(degree=90, include_bias=False), StandardScaler()
    )
    X_train_prep = preprocessing.fit_transform(X_train)
    X_valid_prep = preprocessing.transform(X_valid)

    sgd_reg = SGDRegressor(penalty=None, eta0=0.002, random_state=42)
    n_epochs = 500
    best_valid_rmse = float("inf")
    train_errors, val_errors = [], []

    for epoch in range(n_epochs):
        sgd_reg.partial_fit(X_train_prep, y_train)
        y_valid_predict = sgd_reg.predict(X_valid_prep)
        val_error = root_mean_squared_error(y_valid, y_valid_predict)
        if val_error < best_valid_rmse:
            best_valid_rmse = val_error
            best_model = deepcopy(sgd_reg)

        y_train_predict = sgd_reg.predict(X_train_prep)
        train_error = root_mean_squared_error(y_train, y_train_predict)
        val_errors.append(val_error)
        train_errors.append(train_error)
    return best_valid_rmse, n_epochs, train_errors, val_errors


@app.cell(hide_code=True)
def _(best_valid_rmse, n_epochs, np, plt, train_errors, val_errors):

    best_epoch = np.argmin(val_errors)
    plt.figure(figsize=(6, 4))
    plt.annotate(
        "Best model",
        xy=(best_epoch, best_valid_rmse),
        xytext=(best_epoch, best_valid_rmse + 0.5),
        ha="center",
        arrowprops={"facecolor": "black", "shrink": 0.05},
    )
    plt.plot([0, n_epochs], [best_valid_rmse, best_valid_rmse], "k:", linewidth=2)
    plt.plot(val_errors, "b-", linewidth=3, label="Validation set")
    plt.plot(best_epoch, best_valid_rmse, "bo")
    plt.plot(train_errors, "r--", linewidth=2, label="Training set")
    plt.legend(loc="upper right")
    plt.xlabel("Epoch")
    plt.ylabel("RMSE")
    plt.axis([0, n_epochs, 0, 3.5])
    plt.grid()

    plt.show()
    return


if __name__ == "__main__":
    app.run()
