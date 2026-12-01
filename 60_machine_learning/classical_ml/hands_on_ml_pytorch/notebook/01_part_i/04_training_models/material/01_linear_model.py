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

    $\hat\theta = (X^TX)^{-1}X^Ty$

    In this equation:
    - $\hat\theta$ is the value of $\theta$ that minimizes the cost function
    - $y$ is the vector of target values containing $y^{(1)}$ to $y^{(m)}$
    """)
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
    _m = 1_000  # number of instances
    X = 2 * _rng.random((_m, 1))  # column vector
    y = 4 + 3 * X + _rng.standard_normal((_m, 1))  # column vector
    # since it is 4+3x the expected model parameter should be
    # bias = 4
    # theta_1 = 3

    plt.figure(figsize=(6, 4))
    plt.plot(X, y, ".")
    plt.xlabel("$x_1$")
    plt.ylabel("$Y$", rotation=0)
    plt.grid()
    plt.show()
    return X, y


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    #### Compute $\hat\theta$ using the Normal Equation

    $\hat\theta = (X^TX)^{-1}X^Ty$
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Since X is only and 1000x1 array (1 feature) and our model needs bias and weight, we need two parameters ($\theta_0$ and $\theta_1$). `add_dummy_features` prepends a 1000x1 column of 1s to X, as a result the normal function solve both bias($\theta_0$) and weight($\theta_1$).

    Translation:
    - $X^T$ = X.T
    - $X^{-1}$ = np.linalg.inv(X)
    - $X^T \times X$ = X.T @ X
    """)
    return


@app.cell
def _(X, np, y):
    from sklearn.preprocessing import add_dummy_feature

    X_b = add_dummy_feature(X)
    theta_best = np.linalg.inv(X_b.T @ X_b) @ X_b.T @ y
    theta_best
    return add_dummy_feature, theta_best


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Its pretty close to $\theta_0$ = 4 and $\theta_1$ = 3, however since noise is injected into the data, it is imposibble to recover the exact parameters with the data size.

    With the parameters calculated, now we can make predictions using $\hat\theta$
    """)
    return


@app.cell
def _(add_dummy_feature, np, theta_best):
    X_new = np.array([[0], [2]])
    X_new_b = add_dummy_feature(X_new)
    y_predict = X_new_b @ theta_best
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


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    #### Linear Regression with Scikit-Learn

    It is pretty straightforward, we just need to import the function and `fit` it using X and y
    """)
    return


@app.cell
def _(X, y):
    from sklearn.linear_model import LinearRegression

    lin_reg = LinearRegression()
    lin_reg.fit(X, y)
    lin_reg.intercept_, lin_reg.coef_
    return (lin_reg,)


@app.cell
def _(X_new, lin_reg):
    lin_reg.predict(X_new)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Scikit-Learn's `LinearRegression` class is actually based on the `scipy.linalg.lstsq()` (least squares). This function calculates $\hat\theta = X^+y$, where $X^+$ is the *pseudoinverse* of $X$ (Moore Penrose Inverse).

    The pseudoinvers is computed using a matrix factorization technique called [*singular value decomposition* (SVD)](https://www.geeksforgeeks.org/data-science/singular-value-decomposition-svd/) that decomposes the training set matrix $X$ into matrix multiplication of three matrices $U \sum V^T$.

    The Normal Equation computes the invers of $X^T X$ which is an $(n+1) x (n+1)$ having computational complexity of $O(n^{2.4})$ to $O(n^3)$. On the other side, the SVD approach is only about $O(n^2)$.
    """)
    return


if __name__ == "__main__":
    app.run()
