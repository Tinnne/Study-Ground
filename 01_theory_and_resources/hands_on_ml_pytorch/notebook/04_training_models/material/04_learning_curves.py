import marimo

__generated_with = "0.24.0"
app = marimo.App()


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Chapter 4: Training Models - Learning Curves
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
    rng = np.random.default_rng(seed=42)

    m = 200  # number of instances
    X = 6 * rng.random((m, 1)) - 3
    y = 0.5 * X ** 2 + 2* X + 3 + rng.standard_normal((m, 1))
    return X, y


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    A higher-degree polynomial regression will likely fit the training set much better than a plain linear regression. However, fitting the training set does not mean the model will perform well on the test set. A model that fits the training set well but performs bad on test set is called an *overfitting model*.

    We know from the data that the best degree is a quadratic formula. But in general we wouldn't know what function to generate the data. Therefore we need a way to tell how complex the model should be, and whether it overfits or underfits the data. One way to do this is by doing cross-validation to know the model's generalization performance. If it performs well on training set but generalizes poorly according to cross-validation metrics, the model is overfitting. If it performs poorly on both, the model is underfitting.

    Another way to tell this is by looking at the *Learning Curves*, which are plots of the model's training error and validation error as the model interates the data.
    """)
    return


@app.cell(hide_code=True)
def _(X, np, plt, y):
    # Linear Regression
    from sklearn.linear_model import LinearRegression
    from sklearn.model_selection import learning_curve

    _train_sizes, _train_scores, _valid_scores = learning_curve(LinearRegression(), X, y, train_sizes=np.linspace(0.01, 1.0, 40), cv=5, scoring="neg_root_mean_squared_error")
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
    return LinearRegression, learning_curve


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    If we see the chart above, we can see that the model is underfitting. At first when the training set is small the model fits the data pretty well, however as the
    """)
    return


@app.cell(hide_code=True)
def _(LinearRegression, X, learning_curve, np, plt, y):
    # 10th Degree Polynomial Regression
    from sklearn.preprocessing import PolynomialFeatures
    from sklearn.pipeline import make_pipeline

    polynomial_reg_10 = make_pipeline(
        PolynomialFeatures(degree=10, include_bias=False),
        LinearRegression()
    )

    _train_sizes, _train_scores, _valid_scores = learning_curve(polynomial_reg_10, X, y, train_sizes=np.linspace(0.01, 1.0, 40), cv=5, scoring="neg_root_mean_squared_error")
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
    return PolynomialFeatures, make_pipeline


@app.cell(hide_code=True)
def _(
    LinearRegression,
    PolynomialFeatures,
    X,
    learning_curve,
    make_pipeline,
    np,
    plt,
    y,
):
    # 2nd Degree Polynomial Regression
    polynomial_reg_2 = make_pipeline(
        PolynomialFeatures(degree=2, include_bias=False),
        LinearRegression()
    )

    _train_sizes, _train_scores, _valid_scores = learning_curve(polynomial_reg_2, X, y, train_sizes=np.linspace(0.01, 1.0, 40), cv=5, scoring="neg_root_mean_squared_error")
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
    return


if __name__ == "__main__":
    app.run()
