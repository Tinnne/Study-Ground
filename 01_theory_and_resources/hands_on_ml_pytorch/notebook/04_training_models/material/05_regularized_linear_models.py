import marimo

__generated_with = "0.24.0"
app = marimo.App()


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
