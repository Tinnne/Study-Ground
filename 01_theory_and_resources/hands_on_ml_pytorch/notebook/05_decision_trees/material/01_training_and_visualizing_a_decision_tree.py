import marimo

__generated_with = "0.25.1"
app = marimo.App()


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Chapter 5: Decision Trees - Training and Visualizing a Decision Tree
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Import Libraries
    """)
    return


@app.cell(hide_code=True)
def _():
    import numpy as np
    import pandas as pd

    import matplotlib.pyplot as plt

    from sklearn.datasets import load_iris
    from sklearn.tree import DecisionTreeClassifier

    return DecisionTreeClassifier, load_iris, np, plt


@app.cell
def _():
    import sklearn
    sklearn.set_config(display="text")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    As an example lets train a decision tree on the iris dataset.
    """)
    return


@app.cell
def _(load_iris):
    iris = load_iris(as_frame=True)
    X_iris = iris.data[["petal length (cm)", "petal width (cm)"]].values
    y_iris = iris.target
    return X_iris, iris, y_iris


@app.cell
def _(DecisionTreeClassifier, X_iris, y_iris):
    tree_clf = DecisionTreeClassifier(max_depth=2, random_state=42)
    tree_clf.fit(X_iris, y_iris)
    return (tree_clf,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    To see how the decison tree works we can visualize it using the graphviz library, specifically using `export_graphviz` function to make a `.dot` file.
    """)
    return


@app.cell
def _(iris, tree_clf):
    from sklearn.tree import export_graphviz

    export_graphviz(
        tree_clf,
        out_file="iris_tree.dot",
        feature_names =["petal length (cm)", "petal width (cm)"],
        class_names=iris.target_names,
        rounded=True,
        filled=True
    )
    return (export_graphviz,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    since i'm having issues with graphviz not detecting, i state it explicitly here
    """)
    return


@app.cell
def _():
    import os

    graphviz_bin_path = r"C:\Program Files\Graphviz\bin"
    if graphviz_bin_path not in os.environ["PATH"]:
        os.environ["PATH"] += os.pathsep + graphviz_bin_path
    return


@app.cell
def _():
    from graphviz import Source

    Source.from_file("iris_tree.dot")
    return (Source,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Making Predictions
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    To see how a decision tree work, we go from the root node through the child node and until to the leaf node.

    1. The root asks if the petal length is less than 2.45
       1. yes -> it is `setosa` flower
       2. no -> is the petal width less than 1.75
          1. yes -> it is `versicolor`
          2. no -> it is `virginica`

    > Since decision trees compare with exact values, they do not require any feature scaling or centering.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    These are the attributes of a node and their respective description:
    - Samples: Node's samples counts how many training instance goes through that node.
    - Gini

      It stands for Gini Impurity which measures how many class a node apply. A node with gini=0 is a pure node which its condition only apply to one class. The higher the gini value is the more "impure" the node is.

      $Equation$: Gini Impurity

      $G_i = 1 - \sum^n_{k=1}p_{i,k}^2$

      In this case:
      - $G_i$ is the Gini Impurity of the $i^{th} node.
      - $p_{i,k}$ is the ratio of k instances among the training instance in the $i^{th}$ node.

       For example the depth-2 left node: $1 - (0/54)^2 – (49/54)^2 – (5/54)^2 ≈ 0.168$.

    > Scikit-Learn uses the CART algorithm which produces binary trees (trees with two child nodes), however on other algorithms it is possible to have decision trees with more than two childs.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    One advantage of a decision tree is they are easy to interpret, we can see how they decide based on the conditions of each node, these kind of models are called *white box models*. On the other side, models like random forests and neural networks are considered as *black box models* since the reason behind their decisions are hard to explain.

    The field of *Interpretable* ML aims at creating ML systems that can explain their decision in a way that humans can understand. This is important in many domains, for example this allows a doctor to review an ML algorithm's decision.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Estimating Class Probabilities
    Since a leaf node in a decision tree can be an impure node, it can be used to estimate the probability of that instance belonging to class-k. When the node is impure, the available class can be used to calculate the probability of that class being true. Which in return give the probability of the instance belonging to class-k
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## The CART Training Algoruthm
    CART (Classificaton and Regression Tree) works by splitting the training set into two subsets using a single feature $k$ and a threshold $t_k$. To decide the value of those values, CART try to achive the purest node, weighted by their size.

    $Equation$: CART Cost Function for Classification

    $J(k,t_k) = \frac{m_{left}}mG_{left} + \frac{m_{right}}mG_{right}$

    $
    \text{where}
    \begin{cases}
    G_{\text{left/right}} \text{ measures the impurity of the left/right subset} \\
    m_{\text{left/right}} \text{ is the number of instances in the left/right subset} \\
    m = m_{\text{left}} + m_{\text{right}}
    \end{cases}
    $
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    When the CART algorithm has successfully split the training set, it will do the same for the subsets untul it reaches the maximum depth or the purest node.

    > CART is a greedy algoritym, it search for an optimum split on the top, and repeats the process for each level. It does not check back whether the split will lead the to the highest purity a couple nodes down. A greedy algorithm will perform reasonably good but it is not guaranteed to be optimal. However finding the optimal tree is known as a NP-complete problem with $O(exp(m))$ complexity
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Computational Complexity
    Traversing a decision tree does ot require a lot of time relative to the size of the data set, it only requires $O(log_2(m))$. Which makes it scale well when dealing with a larger training set. THe complexity of a decision tree it self is $O(n \times m\log_2(m))$.

    > Decision trees have a parameter called max_depth which will help on speeding up training and reducing the risk of overfitting.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Gini Impurity or Entropy?

    Other than the Gini Impurity, Entropy Impurity can also be used as the `criterion hyperparameter`. Entropy it self measures molecular disorder. When the molecules are well ordered entropy is 0. In Machine Learning, Entropy is frequently used as an impurity measure. When it contains instance of only one class, the entropy zero.

    $Equation$: Entropy

    $H_i = -\sum_{\substack{k=1 \\ p_{i,k} \neq 0}}^{n} p_{i,k} \log_2\left(p_{i,k}\right)$

    Compared with Gini Impurity, Entropy Impurity actually lead to similar tress. However Gini Impurity is faster to compute, therefore a good default. Entropy also have its advantage, producing a more balanced tree while gini tends to isolat the most frequent class on its own branch.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Regularization Hyperparameters

    Decision tres make very few assumption about the training data (as opposed to linear models which assume the data is linear, for example). When left unconstrained, the tree will adapt to the training data, very closely making it prone to overfitting. Such models are known as non-parametric model, not because they have no parameters but because the number of parameter could increase as the training go. On the other side, parametric model has a predetermined amount of parameters, which limit its degree of freedom making it less prone to overfitting.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    To reduce the risk of a decision tree overfitting, we apply regularization to it. The regularization of a decision tree depends on the algorithm being used. One general regularization is max_depth which limits the maximum depth of the decision tree.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The `DecisionTreeCassifier` class has a few parameters that restrinc the shape of the tree:
    - max_features: Maximum number of features that are evaluated at each node.
    - max_leaf_nodes: Maximum number of leaf nodes.
    - min_samples_split: Minimum number of samples a node must have before it can split.
    - min_samples_leaf: Minimum number of sample a leaf node must have to be created.
    - min_weight_fraction_leaf: Same as min samples leaf but expressed as a fraction of the total number of weighted instance.
    - min_impurity_decrease: Only split a node if this split reduces impurity this by amount.
    - ccp_alpha: Controls the *minimal cost-complexity pruning* (MCPP). Which means pruning the tree if it does not reduce impurity enough compared to the number of trees
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    To limit the model's complexity we increase min_* hyperparameters or cpp_alpha, or decrease max_* hyperparameters.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Lets test regularization on the moons dataset: a toy dataset for binary classification, with the data shaped as two interleaving cresent moons.
    """)
    return


@app.cell
def _(DecisionTreeClassifier):
    from sklearn.datasets import make_moons

    X_moons, y_moons = make_moons(n_samples=250, noise=0.2, random_state=42)

    tree_clf1 = DecisionTreeClassifier(random_state=42)
    tree_clf2 = DecisionTreeClassifier(min_samples_leaf=5, random_state=42)
    tree_clf1.fit(X_moons, y_moons)
    tree_clf2.fit(X_moons, y_moons)
    return X_moons, make_moons, tree_clf1, tree_clf2, y_moons


@app.cell(hide_code=True)
def _(X_moons, np, plt, tree_clf1, tree_clf2, y_moons):
    # Difference of clf1 and clf2

    def plot_decision_boundary(clf, X, y, axes, cmap):
        x1, x2 = np.meshgrid(np.linspace(axes[0], axes[1], 100),
                             np.linspace(axes[2], axes[3], 100))
        X_new = np.c_[x1.ravel(), x2.ravel()]
        y_pred = clf.predict(X_new).reshape(x1.shape)

        plt.contourf(x1, x2, y_pred, alpha=0.3, cmap=cmap)
        plt.contour(x1, x2, y_pred, cmap="Greys", alpha=0.8)
        colors = {"Wistia": ["#78785c", "#c47b27"], "Pastel1": ["red", "blue"]}
        markers = ("o", "^")
        for idx in (0, 1):
            plt.plot(X[:, 0][y == idx], X[:, 1][y == idx],
                     color=colors[cmap][idx], marker=markers[idx], linestyle="none")
        plt.axis(axes)
        plt.xlabel(r"$x_1$")
        plt.ylabel(r"$x_2$", rotation=0)

    fig, axes = plt.subplots(ncols=2, figsize=(10, 4), sharey=True)
    plt.sca(axes[0])
    plot_decision_boundary(tree_clf1, X_moons, y_moons,
                           axes=[-1.5, 2.4, -1, 1.5], cmap="Wistia")
    plt.title("No restrictions")
    plt.sca(axes[1])
    plot_decision_boundary(tree_clf2, X_moons, y_moons,
                           axes=[-1.5, 2.4, -1, 1.5], cmap="Wistia")
    plt.title(f"min_samples_leaf = {tree_clf2.min_samples_leaf}")
    plt.ylabel("")

    plt.show()
    return


@app.cell
def _(make_moons, tree_clf1, tree_clf2):
    X_moons_test, y_moons_test = make_moons(n_samples=1000, noise=0.2, random_state=43)

    print(f"tree_clf1 accuracy: {tree_clf1.score(X_moons_test, y_moons_test)}")
    print(f"tree_clf2 accuracy: {tree_clf2.score(X_moons_test, y_moons_test)}")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    As we can see based on the chart and the model's performance, the unregularized model, is overfitting on the training set which result in a lower accuracy on the test set.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Regression

    Decision trees are also capable of perfoeming regressin tasks, while linear regression is only able to fit linear data, decision trees can fit all sort if complex datasets.
    """)
    return


@app.cell
def _(np):
    from sklearn.tree import DecisionTreeRegressor

    _rng = np.random.default_rng(seed=42)
    X_quad = _rng.random((200, 1)) - 0.5
    y_quad = X_quad * 2 + 0.025 * _rng.standard_normal((200, 1))
    return DecisionTreeRegressor, X_quad, y_quad


@app.cell
def _(DecisionTreeRegressor, X_quad, y_quad):
    tree_reg = DecisionTreeRegressor(max_depth=2, random_state=42)
    tree_reg.fit(X_quad, y_quad)
    return (tree_reg,)


@app.cell(hide_code=True)
def _(Source, export_graphviz, tree_reg):
    # Visualize the tree
    export_graphviz(
        tree_reg,
        out_file="my_regression_tree.dot",
        feature_names=["x1"],
        rounded=True,
        filled=True
    )
    Source.from_file("my_regression_tree.dot")
    return


@app.cell
def _(mo):
    mo.md(r"""

    """)
    return


if __name__ == "__main__":
    app.run()
