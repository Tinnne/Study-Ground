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


@app.cell
def _():
    import pandas as pd

    import matplotlib.pyplot as plt

    from sklearn.datasets import load_iris
    from sklearn.tree import DecisionTreeClassifier

    return DecisionTreeClassifier, load_iris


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
    return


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
    return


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

    Other than the Gini Impurity, Entropy Impurity can also be used as the `criterion hyperparameter`. Entropy it self measures molecular disorder. When the molecules are well ordered entropy is 0. In Machine Learning, Entropy is frequently used as an impurity measure.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""

    """)
    return


if __name__ == "__main__":
    app.run()
