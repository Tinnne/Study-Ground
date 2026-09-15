import marimo

__generated_with = "0.24.0"
app = marimo.App()


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Chapter 4: Training Models - Polynomial Regression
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
    plt.rc('font', size=14)
    plt.rc('axes', labelsize=14, titlesize=14)
    plt.rc('legend', fontsize=14)
    plt.rc('xtick', labelsize=10)
    plt.rc('ytick', labelsize=10)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Initial Data
    """)
    return


@app.cell
def _(np):
    from sklearn.preprocessing import add_dummy_feature

    _rng = np.random.default_rng(seed=42)
    _m = 1_000 # number of instances
    X = 2*_rng.random((_m, 1)) # column vector
    y = 4 + 3*X + _rng.standard_normal((_m, 1)) # column vector
    X_b = add_dummy_feature(X)
    return X, y


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""

    """)
    return


@app.cell
def _(np, plt):
    _rng = np.random.default_rng(seed=42)
    _m = 200  # number of instances
    X2 = 6 * _rng.random((_m, 1)) - 3
    y2 = 0.5 * X2 ** 2 + 2* X2 + 3 + _rng.standard_normal((_m, 1))

    plt.figure(figsize=(6, 4))
    plt.plot(X2, y2, "b.")
    plt.xlabel("$x_1$")
    plt.ylabel("$y$", rotation=0)
    plt.axis((-3, 3, 0, 10))
    plt.grid()
    plt.show()
    return X2, y2


@app.cell
def _(X2, np, plt, y2):
    from sklearn.linear_model import LinearRegression
    from sklearn.preprocessing import PolynomialFeatures

    poly_features = PolynomialFeatures(degree=2, include_bias=False)
    X_poly = poly_features.fit_transform(X2)
    _lin_reg = LinearRegression()
    _lin_reg.fit(X_poly, y2)

    _X_new = np.linspace(-3, 3, 100).reshape(100, 1)
    X_new_poly = poly_features.transform(_X_new)
    y_new = _lin_reg.predict(X_new_poly)

    plt.figure(figsize=(6, 4))
    plt.plot(X2, y2, "b.")
    plt.plot(_X_new, y_new, "r-")
    plt.axis((-3, 3, 0, 10))
    plt.show()
    return LinearRegression, PolynomialFeatures


@app.cell
def _(LinearRegression, X2, np, plt, y2):
    from sklearn.model_selection import learning_curve

    _train_sizes, _train_scores, _valid_scores = learning_curve(LinearRegression(), X2, y2, train_sizes=np.linspace(0.01, 1.0, 40), cv=5, scoring="neg_root_mean_squared_error")
    _train_errors = -_train_scores.mean(axis=1)
    _valid_errors = -_valid_scores.mean(axis=1)

    plt.figure(figsize=(6, 4))
    plt.plot(_train_sizes, _train_errors, "r-", label="Train")
    plt.plot(_train_sizes, _valid_errors, "b-", label="Validation")
    plt.xlabel("Training set size")
    plt.ylabel("RMSE")
    plt.axis((0, 160, 1, 2))
    plt.legend()
    plt.grid()
    plt.show()
    return (learning_curve,)


@app.cell
def _(LinearRegression, PolynomialFeatures, X, learning_curve, np, plt, y):
    from sklearn.pipeline import make_pipeline

    polynomial_reg = make_pipeline(
        PolynomialFeatures(degree=10, include_bias=False),
        LinearRegression()
    )

    _train_sizes, _train_scores, _valid_scores = learning_curve(polynomial_reg, X, y, train_sizes=np.linspace(0.01, 1.0, 40), cv=5, scoring="neg_root_mean_squared_error")
    _train_errors = -_train_scores.mean(axis=1)
    _valid_errors = -_valid_scores.mean(axis=1)

    plt.figure(figsize=(6, 4))
    plt.plot(_train_sizes, _train_errors, "r-", label="Train")
    plt.plot(_train_sizes, _valid_errors, "b-", label="Validation")
    plt.xlabel("Training set size")
    plt.ylabel("RMSE")
    plt.axis((0, 160, 0, 2))
    plt.legend()
    plt.grid()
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
