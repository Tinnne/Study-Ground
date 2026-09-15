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


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Frequently, real data are more complex than a straight line. Linear model even though its called 'linear' model is able to fit nonlinear data. This is done by adding powers of each feature as new features. This technique is called *Polynomial Regression*

    First lets generate data based on a simple quadratic equation

    $Equation$: Quadratic Equation

    $y = ax^2 + bx + c$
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
def _(X, plt, y):

    plt.figure(figsize=(6, 4))
    plt.plot(X, y, "b.")
    plt.xlabel("$x_1$")
    plt.ylabel("$y$", rotation=0)
    plt.axis((-3, 3, 0, 10))
    plt.grid()
    plt.show()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    A straight line wouldn't be the best fit for this data. For this case we use Scikit-Learn's `PolynomialFeatures` clsss to transform the training data and add the square fo each feature as a new feature.
    """)
    return


@app.cell
def _(X):
    from sklearn.preprocessing import PolynomialFeatures

    poly_features = PolynomialFeatures(degree=2, include_bias=False)
    X_poly = poly_features.fit_transform(X)
    print(X[0])
    print(X_poly[0])
    return X_poly, poly_features


@app.cell
def _(X_poly, y):
    from sklearn.linear_model import LinearRegression

    lin_reg = LinearRegression()
    lin_reg.fit(X_poly, y)
    print(lin_reg.intercept_, lin_reg.coef_)
    return (lin_reg,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The original function was $y = 0.5x_1^2 + 2.0x_1 + 3.0 + \text{Gaussian noise}$ so the model estimating $y = 0.5x_1^2 + 2.11x_1 + 3.0$ is actually pretty working really well, we can also see it with the chart below.
    """)
    return


@app.cell(hide_code=True)
def _(X, lin_reg, np, plt, poly_features, y):

    X_new = np.linspace(-3, 3, 100).reshape(100, 1)
    X_new_poly = poly_features.transform(X_new)
    y_new = lin_reg.predict(X_new_poly)

    plt.figure(figsize=(6, 4))
    plt.plot(X, y, "b.")
    plt.plot(X_new, y_new, "r-")
    plt.axis((-3, 3, 0, 10))
    plt.show()
    return


if __name__ == "__main__":
    app.run()
