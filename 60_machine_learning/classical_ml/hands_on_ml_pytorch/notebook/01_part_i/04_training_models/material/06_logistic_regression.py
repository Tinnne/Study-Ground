import marimo

__generated_with = "0.24.0"
app = marimo.App()


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Chapter 4: Training Models - Logistic Regression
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
    Logistic Regression is a regression algorithm that is used for classification. Logistic regression outputs a number between 0 to 1 that indicates the probability of the class.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Estimating Probabilities

    Similar to a linear regression model, a logistic regression model computs the weighted sum of the input features (plus bias). However, instead of giving a plain number, it outputs the logistic of this result:

    $Equation$: Logistic Model Estimated Probability (Vectorized Form)

    $\hat{p} = h_{\boldsymbol\theta}(x) = \sigma(\boldsymbol\theta^Tx)$

    In this equation:
    - $\hat{p}$ is the probability (0-1)
    - $h_{\boldsymbol\theta}(x)$ is the hypothesis function
    - $\sigma(\cdot)$ is the logistic function (converts input to sigmoid)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    $Equation$: Logistic Function ($\sigma$)

    $\sigma(t) = \dfrac{1}{1 + \text{exp} (-t)}$

    this function acts as a converter that will take any number and squashes it between 0 to 1.

    ![logistic_function](images/6_1_logistic_function.png)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > $t$ is know as the *logit*. The name comes from the fact that the logit function is an inverse of the logistic function.
    >
    > $Equation$: Logit Function
    >
    > $\text{logit}(p) = \log(\frac{p}{1-p})$
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Training and Cost Function

    The objective of training a logistic model is to set the parameter vector $\boldsymbol\theta$ so that the model estimates high probabilites for positive instances ($y=1$) and low probabilities for negative instances ($y=0$)

    $Equation$: Cost Function of a Single Training Instance

    $c(\boldsymbol\theta) = \begin{cases}
    -\log(\hat{p}) & \text{if } y = 1 \\
    -\log(1-\hat{p}) & \text{if } y = 0
    \end{cases}$

    The cost function makes sense since -log(t) grows very large when approaching 0 which we do not want when training for y=1, and vice verca for y=0.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The cost for the whole training is the average cost over all training instance. We can calculate it with a function usually called *log loss*

    $Equation$: Logistic Regression Cost Function (Log Loss)

    $J(\boldsymbol\theta) = - \frac{1}{m} \sum^{m}_{i=1} \left[ y^{(i)} \log\left(\hat{p}^{(i)} \right) + \left( 1-y^{(i)} \right)\log\left(1-\hat{p}^{(i)}\right) \right] $

    In this equation:
    - y is used as a logic gate to use whether $\left(\hat{p}^{(i)}\right)$ or $\left(1-\hat{p}^{(i)}\right)$
    - It then calculates the sum of the cost of all training instances, and divides it by the amount of instances ($m$)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    There is no know closed-form formation to calculate the value of $\boldsymbol\theta$ for a logistic regression model. On the good side, the cost function is convex which means any optimization algorithm is guaranteed to find the global minimum.

    $Equation$: Logistic Cost Function Partial Derivatives

    $\dfrac{\partial}{\partial\theta_j}J(\boldsymbol\theta) = \dfrac{1}{m} \sum\limits^{m}_{i=1} \left(\sigma\left(\boldsymbol\theta^T\boldsymbol{x}^{(i)} \right) - y^{(i)} \right) x^{(i)}_j $
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Decision Boundaries

    Now we use Logistic Regression to classify te Iris Flower Dataset
    """)
    return


@app.cell
def _():
    from sklearn.datasets import load_iris

    iris = load_iris(as_frame=True)
    list(iris)
    return (iris,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Split the data and train a logistic regression model
    """)
    return


@app.cell
def _(iris):
    from sklearn.linear_model import LogisticRegression
    from sklearn.model_selection import train_test_split

    X = iris.data[["petal width (cm)"]].values
    _y = iris.target_names[iris.target] == "virginica"
    X_train, _X_test, y_train, _y_test = train_test_split(X, _y, random_state=42)

    log_reg = LogisticRegression(random_state=42)
    log_reg.fit(X_train, y_train)
    print(log_reg.predict([[1.2], [3.0]]))
    print(log_reg.predict_proba([[1.2], [3.0]]))
    return LogisticRegression, X_train, log_reg, train_test_split, y_train


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    We can see that the model is predicting whether the instance is an iris virginica flower or not. With `predict` it returns Boolean values, while `predict_proba` return probability for both positive and negative.

    The chart below shows the model prediction on the flower, based on its petal width. We can see that below 1 it is confident its not iris virginica, and above 2 its confident its iris virginica. Around 1-2 where there is an overlap betweer iris virginica and other virginica flowers, the model is not so sure, however it will still returns true or false with `predict` according to which class have the higher proba.
    """)
    return


@app.cell(hide_code=True)
def _(X_train, log_reg, np, plt, y_train):

    _X_new = np.linspace(0, 3, 1000).reshape(-1, 1)  # reshape to get a column vector
    _y_proba = log_reg.predict_proba(_X_new)
    decision_boundary = _X_new[_y_proba[:, 1] >= 0.5][0, 0]

    plt.figure(figsize=(8, 3))  # extra code – not needed, just formatting
    plt.plot(_X_new, _y_proba[:, 0], "b--", linewidth=2, label="Not Iris virginica proba")
    plt.plot(_X_new, _y_proba[:, 1], "g-", linewidth=2, label="Iris virginica proba")

    plt.plot(
        [decision_boundary, decision_boundary],
        [0, 1],
        "k:",
        linewidth=2,
        label="Decision boundary",
    )
    plt.arrow(
        x=decision_boundary,
        y=0.08,
        dx=-0.3,
        dy=0,
        head_width=0.05,
        head_length=0.1,
        fc="b",
        ec="b",
    )
    plt.arrow(
        x=decision_boundary,
        y=0.92,
        dx=0.3,
        dy=0,
        head_width=0.05,
        head_length=0.1,
        fc="g",
        ec="g",
    )
    plt.plot(X_train[y_train == 0], y_train[y_train == 0], "bs")
    plt.plot(X_train[y_train == 1], y_train[y_train == 1], "g^")

    plt.xlabel("Petal width (cm)")
    plt.ylabel("Probability")
    plt.legend(loc="center left")
    plt.axis((0, 3, -0.02, 1.02))
    plt.grid()

    plt.show()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    We can also do the same with the other feature, now we have a chart with two features and there are lines showing how confident the model is on whether the flower is an iris virginica or not.
    """)
    return


@app.cell(hide_code=True)
def _(LogisticRegression, iris, np, plt, train_test_split):

    _X = iris.data[["petal length (cm)", "petal width (cm)"]].values
    _y = iris.target_names[iris.target] == "virginica"
    _X_train, _X_test, _y_train, _y_test = train_test_split(_X, _y, random_state=42)

    _log_reg = LogisticRegression(C=2, random_state=42)
    _log_reg.fit(_X_train, _y_train)

    # for the contour plot
    x0, x1 = np.meshgrid(
        np.linspace(2.9, 7, 500).reshape(-1, 1),
        np.linspace(0.8, 2.7, 200).reshape(-1, 1),
    )
    _X_new = np.c_[x0.ravel(), x1.ravel()]  # one instance per point on the figure
    _y_proba = _log_reg.predict_proba(_X_new)
    _zz = _y_proba[:, 1].reshape(x0.shape)

    # for the decision boundary
    left_right = np.array([2.9, 7])
    boundary = -(
        (_log_reg.coef_[0, 0] * left_right + _log_reg.intercept_[0]) / _log_reg.coef_[0, 1]
    )

    plt.figure(figsize=(10, 4))
    plt.plot(_X_train[_y_train == 0, 0], _X_train[_y_train == 0, 1], "bs")
    plt.plot(_X_train[_y_train == 1, 0], _X_train[_y_train == 1, 1], "g^")
    _contour = plt.contour(x0, x1, _zz, cmap=plt.cm.brg)
    plt.clabel(_contour, inline=1)
    plt.plot(left_right, boundary, "k--", linewidth=3)
    plt.text(3.5, 1.27, "Not Iris virginica", color="b", ha="center")
    plt.text(6.5, 2.3, "Iris virginica", color="g", ha="center")
    plt.xlabel("Petal length")
    plt.ylabel("Petal width")
    plt.axis((2.9, 7, 0.8, 2.7))
    plt.grid()

    plt.show()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > Similar to other linear models, logistic regression can be regularized using $l_1$ or $l_2$ penalties. Scikit-Learn it self applies $l_2$ by default
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Softmax Regression

    The plain logistic regression only supports binary classification with two classes and outputs between true or false. To be able to support multiple class directly, a logistic regression can be generalized and is known as *softmax regression* or *multinomial logistic regression*.

    Softmax Regression works by calculating $s_k(\boldsymbol{x})$ for each class $k$, then estimates the probability of each class by applying the *softmax function* or *normalized exponential* to the scores.

    $Equation$: Softmax Score for Class K

    $s_k(\boldsymbol{x}) = \left(\boldsymbol\theta^{(k)} \right)^T \boldsymbol{x} $

    When the scores for each class for the instance $\boldsymbol{x}$ has been calculated, we can estimate the probability $\hat{p}_k$ by using the softmax function

    $Equation$: Softmax Function

    $\hat{p}_k = \sigma(\boldsymbol{s(x)})_k = \dfrac{\exp(s_k(\boldsymbol{x}))}{\sum^K_{j=1} \exp(s_j(\boldsymbol{x}))} $

    In this equation:
    - K is the number of classes
    - $\boldsymbol{s(x)}$ is a vector containing the scores of each class for the instance $\boldsymbol{x}$
    - $\sigma(\boldsymbol{s(x)})_k$ is the estimated probability that the instance $\boldsymbol{x}$ belongs to class k

    Similar to Logistic Regression, Softmax Regression's final output is picked based on the class that have the highest probability.

    $Equation$: Softmax Regression Classifier Prediction

    $\hat{y} = \argmax\limits_k \sigma(\boldsymbol{s(x)})_k = \argmax\limits_k s_k(\boldsymbol{x}) = \argmax\limits_k \left(\left(\boldsymbol{\theta}^{(k)} \right)^T \boldsymbol{x} \right) $

    > the $argmax$ operator return the value of a variable the maximizes a function. In this case, it returns the value of $k$ that maximizes the estimated probability of $\sigma(\boldsymbol{s(x)})_k$

    For the cost function, the model must give a high score for the target class, and give a low score for other classes. The cost function is called *Cross Entropy*. Cross Entropy works because it penalizes the model when it gives a low probability for a target class.

    $Equation$: Cross Entropy Cost Function

    $J(\boldsymbol\Theta) = -\dfrac{1}{m} \sum\limits^m_{i=1} \sum\limits^K_{k=1} y^{(i)}_k \log\left(\hat{p}^{(i)}_k \right) $

    > When there are just two classes (K = 2), the cost function is equivalent to the logistic regression cost function.

    And finally here is the Gradient Vector for Softmax Regression

    $Equation$: Cross Entropy Gradient Vector for class K

    $\nabla_{\boldsymbol\theta}^{(k)} J(\boldsymbol\Theta) = \dfrac{1}{m} \sum\limits^{m}_{i=1} \left(\hat{p}_k^{(i)} - y_k^{(i)} \right) \boldsymbol{x}^{(i)} $

    Now we use Scikit-Learn's `LogisticRegression` to apply softmax regression. The class automatically uses Softmax Regression when more than two class is inputed to the training set.
    """)
    return


@app.cell
def _(LogisticRegression, iris, train_test_split):
    _X = iris.data[["petal length (cm)", "petal width (cm)"]]
    _y = iris["target"]
    _X_train, _X_test, _y_train, _y_test = train_test_split(_X, _y, random_state=42)

    softmax_reg = LogisticRegression(
        C=30, random_state=42
    )  # C is the alpha for logistic regression, the higher it is the less regularized the model is
    softmax_reg.fit(_X_train, _y_train)
    print(softmax_reg.predict([[5, 2]]))
    print(softmax_reg.predict_proba([[5, 2]]).round(4))
    return (softmax_reg,)


@app.cell(hide_code=True)
def _(iris, np, plt, softmax_reg):

    from matplotlib.colors import ListedColormap

    custom_cmap = ListedColormap(["#fafab0", "#9898ff", "#a0faa0"])

    _X = iris.data[["petal length (cm)", "petal width (cm)"]].to_numpy()
    _y = iris["target"]

    _x0, _x1 = np.meshgrid(
        np.linspace(0, 8, 500).reshape(-1, 1), np.linspace(0, 3.5, 200).reshape(-1, 1)
    )
    _X_new = np.c_[_x0.ravel(), _x1.ravel()]

    _y_proba = softmax_reg.predict_proba(_X_new)
    _y_predict = softmax_reg.predict(_X_new)

    _zz1 = _y_proba[:, 1].reshape(_x0.shape)
    _zz = _y_predict.reshape(_x0.shape)

    plt.figure(figsize=(10, 4))
    plt.plot(_X[_y == 2, 0], _X[_y == 2, 1], "g^", label="Iris virginica")
    plt.plot(_X[_y == 1, 0], _X[_y == 1, 1], "bs", label="Iris versicolor")
    plt.plot(_X[_y == 0, 0], _X[_y == 0, 1], "yo", label="Iris setosa")

    plt.contourf(_x0, _x1, _zz, cmap=custom_cmap)
    _contour = plt.contour(_x0, _x1, _zz1, cmap="hot")
    plt.clabel(_contour, inline=1)
    plt.xlabel("Petal length")
    plt.ylabel("Petal width")
    plt.legend(loc="center left")
    plt.axis((0.5, 7, 0, 3.5))
    plt.grid()

    plt.show()
    return


if __name__ == "__main__":
    app.run()
