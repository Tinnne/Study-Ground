import marimo

__generated_with = "0.24.0"
app = marimo.App()


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Chapter 4: Training Models - Logistic Regression
    """)
    return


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
def _(ElasticNet, X_sin, plt, y_sin):
    from sklearn.preprocessing import PolynomialFeatures
    from sklearn.pipeline import make_pipeline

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
    return (make_pipeline,)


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
