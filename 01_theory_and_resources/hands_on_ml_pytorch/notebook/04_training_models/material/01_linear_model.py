import marimo

__generated_with = "0.24.0"
app = marimo.App()


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Chapter 4: Training Models - Linear Regression
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    $Equation$: A simple linear model of life satisfaction

    life_satisfaction = $\theta_0 + \theta_1 \times \textnormal{GDP\_per\_capita}$

    with `GDP_per_capita` as variable and $\theta$ are the model's parameters.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    $Equation$: Linear Regression Model Prediction

    $\hat{y} = \theta_0 + \theta_1x_1  + \theta_2x_2 + ... + \theta_nx_n$

    In this equation:
    - $\hat{y}$ is the predicted value
    - $n$ is the number of features
    - $x_i$ is the $i^{th}$ feature value
    - $\theta_j$ is the $j^{th}$ model parameter, including the bias term $\theta_0$ and the feature weights $\theta_1, \theta_2, ..., \theta_n$
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    It can also be written using a vectorized form

    $Equation$: Linear Regression Model Prediction (Vectorized Form)

    $\hat{y} = h_\theta(x) = \theta \cdot x$

    In this equation:
    - $h_\theta$ is the hypothesis function, using the model parameters $\theta$
    - $\theta$ is the model's parameter vector, containing the bias term $\theta_0$ and the feature weights $\theta_1$ to $\theta_n$
    - $x$ is the instance's feature vector, containing $x_0$ to $x_n$, with $x_0$ always equal to 1
    - $\theta \cdot x$ is the dot product of the vectors $\theta$ and $x$, which is equal to $\theta_0 + \theta_1x_1  + \theta_2x_2 + ... + \theta_nx_n$
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Training a model means setting its parameter so that the model fits its training set. To do that we need a measure to know how good the model fits. The most common performance measure for a regression model is RMSE, therefore in training we need to find a $\theta$ value which minimizes the RMSE. In practice it is easier to minimize MSE.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    $Equation$: MSE Cost Function for a Linear Regression Model

    $MSE(X,y,h_\theta) = \frac{1}{m} \sum^{m}_{i=1} (\theta^Tx^{(i)} - y^{(i)})^2$

    The existance of $h_\theta$ indicates that the model is parametrized by the vector $\theta$
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    To find the value of $\theta$ that minimizes the MSE, we use the *normal equation*

    $Equation$: Normal Equation

    $\hat\theta = (X^T)^{-1}X^Ty$

    In this equation:
    - $\hat\theta$ is the value of $\theta$ that minimizes the cost function
    - $y$ is the vector of target values containing $y^{(1)}$ to $y^{(m)}$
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
    import pandas as pa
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
    plt.rc('font', size=14)
    plt.rc('axes', labelsize=14, titlesize=14)
    plt.rc('legend', fontsize=14)
    plt.rc('xtick', labelsize=10)
    plt.rc('ytick', labelsize=10)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    #### Generating some linear looking data
    """)
    return


@app.cell
def _(np, plt):
    _rng = np.random.default_rng(seed=42)
    _m = 1_000 # number of instances
    X = 2*_rng.random((_m, 1)) # column vector
    y = 4 + 3*X + _rng.standard_normal((_m, 1)) # column vector
    # since it is 4+3x the expected model parameter should be
    # bias = 4
    # theta1 = 3


    plt.figure(figsize=(6, 4))
    plt.plot(X, y, ".")
    plt.xlabel("$x_1$")
    plt.ylabel("$Y$", rotation=0)
    plt.grid()
    plt.show()
    return X, y


@app.cell
def _(X, np, y):
    from sklearn.preprocessing import add_dummy_feature

    X_b = add_dummy_feature(X)
    theta_best = np.linalg.inv(X_b.T @ X_b) @ X_b.T @ y
    theta_best
    return X_b, add_dummy_feature, theta_best


@app.cell
def _(add_dummy_feature, np, theta_best):
    X_new = np.array([[0], [2]])
    x_new_b = add_dummy_feature(X_new)
    y_predict = x_new_b @ theta_best
    y_predict
    return X_new, y_predict


@app.cell
def _(X, X_new, plt, y, y_predict):
    plt.figure(figsize=(6, 4))
    plt.plot(X, y, ".")
    plt.plot(X_new, y_predict, "r-", label="Predictions")
    plt.xlabel("$x_1$")
    plt.ylabel("$Y$", rotation=0)
    plt.grid()
    plt.legend()
    plt.show()
    return


@app.cell
def _(X, y):
    from sklearn.linear_model import LinearRegression

    lin_reg = LinearRegression()
    lin_reg.fit(X, y)
    lin_reg.intercept_, lin_reg.coef_
    return LinearRegression, lin_reg


@app.cell
def _(X_new, lin_reg):
    lin_reg.predict(X_new)
    return


@app.cell
def _(X_b, np, y):
    _eta = 0.1
    _n_epochs = 1000
    _m = len(X_b)

    _rng = np.random.default_rng(seed=42)
    _theta = _rng.standard_normal((2, 1))

    for _epoch in range(_n_epochs):
        _gradients = 2/_m*X_b.T@(X_b@_theta-y)
        _theta = _theta-_eta*_gradients
    _theta
    return


@app.cell
def _(X_b, np, y):
    _n_epochs = 50
    t0, t1 = 5, 50
    _m = len(X_b)

    def learning_schedule(t):
        return t0/(t+t1)

    _rng = np.random.default_rng(seed=42)
    _theta = _rng.standard_normal((2, 1))
    for _epoch in range(_n_epochs):
        for iteration in range(_m):
            random_index = _rng.integers(_m)
            xi = X_b[random_index : random_index+1]
            yi = y[random_index : random_index+1]
            _gradients = 2 * xi.T @ (xi @ _theta - yi)
            _eta = learning_schedule(_epoch * _m + iteration)
            _theta = _theta - _eta * _gradients
    _theta
    return


@app.cell
def _(X, y):
    from sklearn.linear_model import SGDRegressor

    sdg_reg = SGDRegressor(max_iter=1000, tol=1e-5, penalty=None, eta0=0.01, n_iter_no_change=100, random_state=42)
    sdg_reg.fit(X, y.ravel())
    sdg_reg.intercept_, sdg_reg.coef_
    return (SGDRegressor,)


@app.cell
def _(X, np, plt):
    _rng = np.random.default_rng(seed=42)
    _m = 200  # number of instances
    _X = 6 * _rng.random((_m, 1)) - 3
    y2 = 0.5 * _X ** 2 + 2* _X + 3 + _rng.standard_normal((_m, 1))

    plt.figure(figsize=(6, 4))
    plt.plot(X, y2, "b.")
    plt.xlabel("$x_1$")
    plt.ylabel("$y$", rotation=0)
    plt.axis([-3, 3, 0, 10])
    plt.grid()

    plt.show()
    return (y2,)


@app.cell
def _(LinearRegression, X, np, plt, y2):
    from sklearn.preprocessing import PolynomialFeatures
    poly_features = PolynomialFeatures(degree=2, include_bias=False)
    X_poly = poly_features.fit_transform(X)
    _lin_reg = LinearRegression()
    _lin_reg.fit(X_poly, y2)

    _X_new = np.linspace(-3, 3, 100).reshape(100, 1)
    X_new_poly = poly_features.transform(_X_new)
    y_new = _lin_reg.predict(X_new_poly)

    plt.figure(figsize=(6, 4))
    plt.plot(X, y2, "b.")
    plt.plot(_X_new, y_new, "r-")
    plt.axis([-3, 3, 0, 10])
    plt.show()
    return (PolynomialFeatures,)


@app.cell
def _(LinearRegression, X, np, plt, y):
    from sklearn.model_selection import learning_curve

    _train_sizes, _train_scores, _valid_scores = learning_curve(LinearRegression(), X, y, _train_sizes=np.linspace(0.01, 1.0, 40), cv=5, scoring="neg_root_mean_squared_error")
    _train_errors = -_train_scores.mean(axis=1)
    _valid_errors = -_valid_scores.mean(axis=1)

    plt.figure(figsize=(6, 4))
    plt.plot(_train_sizes, _train_errors, "r-", label="Train")
    plt.plot(_train_sizes, _valid_errors, "b-", label="Validation")
    plt.xlabel("Training set size")
    plt.ylabel("RMSE")
    plt.grid()
    plt.legend()
    plt.axis([0, 160, 1, 2])
    plt.show()
    return (learning_curve,)


@app.cell
def _(LinearRegression, PolynomialFeatures, X, learning_curve, np, plt, y):
    from sklearn.pipeline import make_pipeline

    polynomial_reg = make_pipeline(
        PolynomialFeatures(degree=10, include_bias=False),
        LinearRegression()
    )

    _train_sizes, _train_scores, _valid_scores = learning_curve(polynomial_reg, X, y, _train_sizes=np.linspace(0.01, 1.0, 40), cv=5, scoring="neg_root_mean_squared_error")
    _train_errors = -_train_scores.mean(axis=1)
    _valid_errors = -_valid_scores.mean(axis=1)

    plt.figure(figsize=(6, 4))
    plt.plot(_train_sizes, _train_errors, "r-", label="Train")
    plt.plot(_train_sizes, _valid_errors, "b-", label="Validation")
    plt.xlabel("Training set size")
    plt.ylabel("RMSE")
    plt.grid()
    plt.legend()
    plt.axis([0, 160, 0, 2])
    plt.show()
    return (make_pipeline,)


@app.cell
def _(X, y):
    from sklearn.linear_model import Ridge
    ridge_reg = Ridge(alpha=0.1, solver="cholesky")
    ridge_reg.fit(X, y)
    ridge_reg.predict([[1.5]])
    return


@app.cell
def _(SGDRegressor, X, y):
    _m = 200
    sgd_reg = SGDRegressor(penalty="l2", alpha=0.1 / _m, tol=None, max_iter=1000, eta0=0.01, random_state=42)
    sgd_reg.fit(X, y.ravel())
    sgd_reg.predict([[1.5]])
    return


@app.cell
def _(X, y):
    from sklearn.linear_model import Lasso
    lasso_reg = Lasso(alpha=0.1)
    lasso_reg.fit(X, y)
    lasso_reg.predict([[1.5]])
    return


@app.cell
def _(X, y):
    from sklearn.linear_model import ElasticNet
    elastic_net = ElasticNet(alpha=0.1, l1_ratio=0.5)
    elastic_net.fit(X, y)
    elastic_net.predict([[1.5]])
    return (ElasticNet,)


@app.cell
def _(np, plt):
    import math
    X_sin = np.linspace(-50, 50, 5000).reshape(-1, 1)
    y_sin = np.sin(X_sin).ravel()

    plt.figure(figsize=(6, 4))
    plt.plot(X_sin, y_sin, "b-")
    plt.grid()
    plt.show()
    return X_sin, y_sin


@app.cell
def _(ElasticNet, PolynomialFeatures, X_sin, make_pipeline, plt, y_sin):
    polynomial_regression = make_pipeline(
        PolynomialFeatures(degree=10, include_bias=False),
        ElasticNet(alpha=0.2)
    )
    polynomial_regression.fit(X_sin, y_sin)

    _y_sin_pred = polynomial_regression.predict(X_sin)

    plt.figure(figsize=(6, 4))
    plt.plot(X_sin, y_sin, "b-", label="Actual")
    plt.plot(X_sin, _y_sin_pred, "r-", label="Prediction")
    plt.grid()
    plt.legend()
    plt.show()
    return


@app.cell
def _(X_sin, plt, y_sin):
    from sklearn.svm import SVR
    model = SVR(kernel="rbf", gamma=0.1)
    model.fit(X_sin, y_sin)
    _y_sin_pred = model.predict(X_sin)
    plt.figure(figsize=(6, 4))
    plt.plot(X_sin, y_sin, "b-", label="Actual")
    plt.plot(X_sin, _y_sin_pred, "r-", label="Prediction")
    plt.grid()
    plt.legend()
    plt.show()
    return


@app.cell
def _(X_sin, make_pipeline, plt, y_sin):
    from sklearn.neural_network import MLPRegressor
    from sklearn.preprocessing import StandardScaler
    nn_model = make_pipeline(
        StandardScaler(),
        MLPRegressor(
            hidden_layer_sizes=(200, 200),
            # activation='tanh',
            solver='adam',
            max_iter=5000,
            random_state=42
        )
    )
    nn_model.fit(X_sin, y_sin)
    _y_sin_pred = nn_model.predict(X_sin)
    plt.figure(figsize=(6, 4))
    plt.plot(X_sin, y_sin, "b-", label="Actual")
    plt.plot(X_sin, _y_sin_pred, "r-", label="Prediction")
    plt.grid()
    plt.legend()
    plt.show()
    return


@app.cell
def _():
    import torch
    cuda_avail = torch.cuda.is_available()
    cuda_device = torch.cuda.get_device_name()
    print(f"Cuda Device Available: {cuda_device}") if cuda_avail else print(f"Device Not Available")
    return


if __name__ == "__main__":
    app.run()
