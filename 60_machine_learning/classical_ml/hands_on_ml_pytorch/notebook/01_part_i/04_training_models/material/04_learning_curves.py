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
def _(mo):
    mo.md(r"""
    ## Learning Curves
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Underfitting
    """)
    return


@app.cell(hide_code=True)
def _(X, np, plt, y):
    # Linear Regression (Underfitting)
    from sklearn.linear_model import LinearRegression
    from sklearn.model_selection import learning_curve

    _train_sizes, _train_scores, _valid_scores = learning_curve(
        LinearRegression(),
        X,
        y,
        train_sizes=np.linspace(0.01, 1.0, 40),
        cv=5,
        scoring="neg_root_mean_squared_error",
    )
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
    The learning curve above shows several indication of underfitting:
    - We can see that the training curve jumps straight up on lower training sets, this indicates that the model is not able to fit to most of the data, which means it is not complex enough for the data.
    - Next, the model also settles around the RMSE of 1.63 if we compare it to the overfitting one, this is way higher, which indicates that the model is underfitting
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Overfitting
    """)
    return


@app.cell(hide_code=True)
def _(LinearRegression, X, learning_curve, np, plt, y):
    # 10th Degree Polynomial Regression (Overfitting)
    from sklearn.preprocessing import PolynomialFeatures
    from sklearn.pipeline import make_pipeline

    polynomial_reg_10 = make_pipeline(
        PolynomialFeatures(degree=10, include_bias=False), LinearRegression()
    )

    _train_sizes, _train_scores, _valid_scores = learning_curve(
        polynomial_reg_10,
        X,
        y,
        train_sizes=np.linspace(0.01, 1.0, 40),
        cv=5,
        scoring="neg_root_mean_squared_error",
    )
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
def _(mo):
    mo.md(r"""
    Now, this 10th degree model is overfitting, overfitting actually have a really clear indicator:
    - The training and validation curve has a gap
    - The model performs significantly worse on validation data
    - Validation curve is wildly unstable at lower training size

    All of those indicates that the model fits the training set well, but it does not generalize to data it has not seen, indicating an overfitting model.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Optimal Fit
    """)
    return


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
    # 2nd Degree Polynomial Regression (Optimal Fit)
    polynomial_reg_2 = make_pipeline(
        PolynomialFeatures(degree=2, include_bias=False), LinearRegression()
    )

    _train_sizes, _train_scores, _valid_scores = learning_curve(
        polynomial_reg_2,
        X,
        y,
        train_sizes=np.linspace(0.01, 1.0, 40),
        cv=5,
        scoring="neg_root_mean_squared_error",
    )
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


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Finally, we can see an optimal fit. Even though this model has an higher RMSE compare to a higher degree model, there is no gap between train and validation. Its performance is also pretty good, this is an indicator of an optimal fit model.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > A poorly performing model does not always indicate an underfitting model, it may be the data itself being hard. To know this we need to test multiple model capacities, if no other model can achieve a lower validation error, the model is probably already optimal. Finally consulting to a domain expert is a good way to know the expected performance of certain problems. If the model performs worse than a human expert(using the same data), the model is underfitting.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Bias/Variance Tradeoff

    A model's generalization error an be expressed as the sum of these three errors:
    - Bias: How near the model is to the actual answer.
    - Variance: The model's sensitivity to small variations in the data.
    - Irreducible Error: Noisiness of the data itself that can be handled by cleaning the training set.

    An underfitting model usually have a high bias, where as an overfitting model have a high variance. Increasing a model's complexity will tupically increase its variance and reduce it bias, and vice versa.

    ![bias_variance_tradeoff](images/4_1_bias_variance_tradeoff.png)

    > Another way to handle overfitting models is to give it more data until the validation error gets close to the training error.
    """)
    return


if __name__ == "__main__":
    app.run()
