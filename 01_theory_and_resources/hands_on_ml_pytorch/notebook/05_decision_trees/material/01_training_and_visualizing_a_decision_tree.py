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
def _():
    return


if __name__ == "__main__":
    app.run()
