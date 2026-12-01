import marimo

__generated_with = "0.24.0"
app = marimo.App()


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Chapter 4: Training Models - Gradient Descent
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
    from sklearn.preprocessing import add_dummy_feature

    _rng = np.random.default_rng(seed=42)
    _m = 1_000  # number of instances
    X = 2 * _rng.random((_m, 1))  # column vector
    y = 4 + 3 * X + _rng.standard_normal((_m, 1))  # column vector
    X_b = add_dummy_feature(X)
    return X, X_b, y


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    *Gradient Descent* is a generic optimization algorithm that is able to find optimal solution for a wide range of problems. The idea is to tweak parameters **iteratively** in order to minimize a *cost function*.

    ![gradient_descent](images/2_1_gradient_descent.png)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    One main parameter of Gradient Descent is the step size which is called *Learning Rate*

    Learning rate to small will result in a model that takes a long time to converge.

    ![lr_too_small](images/2_2_lr_too_small.png)

    Learning rate to high will result in a model that fails to find a good solution

    ![lr_too_high](images/2_3_lr_too_high.png)

    Additionally, not all cost functions are shaped like a bowl, they could have holes, ridges, plateaus, and all sorts of terains, making it harder to find the global minimum.

    ![gd_pitfalls](images/2_5_gd_pitfalls.png)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Fortunaltely, MSE is a *convex function* which means that it is bowl shaped without any local minima. Which means gradient descent is guaranteed to reach the global minimum.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Batch Gradient Descent

    Most models have more than one parameter. therefore to use gradient descent, we need to comput the gradient of the cost function with regart do each model parameter $\theta_j$. In other words calculating how much the function will change when $\theta_j$ changes, this is called *partial derivative*.

    $Equation$: Partial Derivatives of the Cost Function

    $\dfrac{\partial}{\partial \theta_j}\text{MSE}(\boldsymbol{\theta}) = \dfrac2m \sum\limits^m_{i=1}\left(\theta^Tx^{(i)}-y^{(i)}\right)x^{(i)}_j$
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Instead of computing the cost function individually, we use the vectorized form to compute all in one go. The gradient vector $\nabla_\theta \text{MSE}(\theta)$ contains all the partial derivatives.

    $Equation$: Gradient Vector of the Cost Function

    $\nabla_{\boldsymbol{\theta}} \text{MSE}(\boldsymbol{\theta}) =
    \begin{pmatrix}
    \dfrac{\partial}{\partial \theta_0} \text{MSE}(\boldsymbol{\theta}) \\[2ex]
    \dfrac{\partial}{\partial \theta_1} \text{MSE}(\boldsymbol{\theta}) \\
    \vdots \\
    \dfrac{\partial}{\partial \theta_n} \text{MSE}(\boldsymbol{\theta})
    \end{pmatrix} = \frac{2}{m} \mathbf{X}^\top (\mathbf{X}\boldsymbol{\theta} - \mathbf{y})$
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > The calculation is given the full training set **X** at each gradient descent step, this is why its called Batch Gradient Descent. Since it uses the whole batch of training data at avery step.

    >This makes it very slow on large training sets, however it scales well with number of features. A linear model with hundreds of thousands of features is much faster using GD compared to Normal Equation or SVD Decompostion.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Now that we have the Gradient vector that directs uphill, we go the opposite direction by going downhill, this is where learning rate ($\eta$) is used.

    $Equation$: Gradient Descent Step

    $\boldsymbol{\theta}^{(next step)} = \boldsymbol{\theta} - \eta\nabla_{\boldsymbol{\theta}}\text{MSE}(\boldsymbol{\theta})$
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    #### Implementation of the algorithm

    it can be seen it gives the same result as Normal Equation and SVD Decomposition, this means that the model successfully converges
    """)
    return


@app.cell
def _(X_b, np, y):
    _eta = 0.1  # learning rate
    _n_epochs = 1000  # iteration (called epoch)
    _m = len(X_b)  # number of instances (rows)

    _rng = np.random.default_rng(seed=42)
    _theta = _rng.standard_normal((2, 1))

    for _epoch in range(_n_epochs):
        _gradients = 2 / _m * X_b.T @ (X_b @ _theta - y)  # Gradient Vector
        _theta = _theta - _eta * _gradients  # GD Step
    print(_theta)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Different learning rates (LR) will decide wether the model converges and how fast it does it

    ![various_lr](images/2_6_various_lr.png)

    This raises a concern, if the LR is too low then it will take so much time to converge, if the LR is too high it may not converge at all. Too find the sweet spot we can use `GridSearchCV`.

    Another thing is epoch, if it is too low the model may not have enough loops to converge, if it is too high the model will waste time doing nothing. A simple solution is to set a very large epoch, but stop the loop when the gradient vector becomes tiny. Tiny is when the gradient vector is smaller that the tolerance ($\epsilon$).
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Stochastic Gradient Descent
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Stochastic Gradient Descent (SGD) solves the main problem of Batch Gradient Descent being slow since it computes the gradient vector for all the training data for each loop. SGD works by picking a random instance of the training set and calculate the gradient vector based on the instance. Working on a single instance makes SGD way faster and makes it possible to train on huge training sets.

    Since SGD is Stochastic (random) the algorithm is much less regular than batch GD. It does not gently decrease untul it reaches the minimum, it jumps up and down only decreasing on average. It will get near the minimum, but never settling, it will always jump around. This means SGW will give a good final parameter, but not the optimal parameter.

    But, the jumps on SGD is also makes it better to escape local minima and find the global minimum. Now the remaining issue is the fact that it never settles, we handle this by decreasing the learning rate when SGD is approaching the global minimum. This is called Learning Schedule, however if the LR is decreasing too fast it may get stuck ini a local minimum or frozen half way, and if its too slow it will end up with suboptimal training if interupted too early.
    """)
    return


@app.cell
def _(X_b, np, y):
    _n_epochs = 50
    _t0, _t1 = 5, 50  # learning schedule parameters
    _m = len(X_b)

    def learning_schedule(t):
        return _t0 / (t + _t1)

    _rng = np.random.default_rng(seed=42)
    _theta = _rng.standard_normal((2, 1))

    for _epoch in range(_n_epochs):
        for iteration in range(_m):
            random_index = _rng.integers(_m)
            xi = X_b[random_index : random_index + 1]
            yi = y[random_index : random_index + 1]
            _gradients = 2 * xi.T @ (xi @ _theta - yi)
            _eta = learning_schedule(_epoch * _m + iteration)
            _theta = _theta - _eta * _gradients
    print(_theta)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    With Scikit-Learn we have an easier way, by calling `SDGRegressor`
    """)
    return


@app.cell
def _(X, y):
    from sklearn.linear_model import SGDRegressor

    sdg_reg = SGDRegressor(
        max_iter=1000,
        tol=1e-5,
        penalty=None,
        eta0=0.01,
        n_iter_no_change=100,
        random_state=42,
    )
    sdg_reg.fit(X, y.ravel())
    print(sdg_reg.intercept_, sdg_reg.coef_)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Mini-Batch Gradient Descent

    Where Batch GD uses the whole training set, and SGD uses an instance, Mini-Batch GD is something in the middle. It uses a small random subset of the training set to calculate the gradient vector on each loop. Being in the middle, Mini-Batch GD will settle closer to the minimum compared to SGD, however harder to escape local minima than SGD. Heres a comparison of the algorithms:

    ![various_gd_algo](images/2_7_gd_algo_paths.png)

    ![comp_table](images/2_8_gd_algo_comp.png)
    """)
    return


if __name__ == "__main__":
    app.run()
