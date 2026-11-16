import marimo

__generated_with = "0.25.2"
app = marimo.App()


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Fine-Tuning Decision Trees
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Train and fine-tune a decision tree for the moons dataset by following these steps:
    1. Use `make_moons(n_samples=10000, noise-0.4)` to generate a moons dataset.
    2. Use `train_test_split()` to split the dataset into a training set and a test set.
    3. Use grid search with cross-validation (with the help of the `GridSearchCV` class) to find good hyperparemeter values for a `DecisionTreeClassifier`. Hint: try various values for `max_leaf_nodes`.
    4. Train it on the full training set using these hyperparameters, and measure your model's performance on the test set. You should get roughly 85% to 87% accuracy.
    """)
    return


@app.cell
def _():
    # Dataset
    from sklearn.datasets import make_moons
    from sklearn.model_selection import train_test_split

    # Model Training
    from sklearn.tree import DecisionTreeClassifier
    from sklearn.model_selection import GridSearchCV

    # Evaluation
    from sklearn.metrics import f1_score, accuracy_score

    # Model Visualization
    import numpy as np
    import matplotlib.pyplot as plt

    return (
        DecisionTreeClassifier,
        GridSearchCV,
        accuracy_score,
        f1_score,
        make_moons,
        np,
        plt,
        train_test_split,
    )


@app.cell
def _():
    SEED = 42
    return (SEED,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Lets start by loading the moons data using the `make_moons` function from scikit-learn.
    """)
    return


@app.cell
def _(SEED, make_moons, train_test_split):
    X_moons, y_moons = make_moons(n_samples=10_000, noise=0.4, random_state=SEED)
    X_train, X_test, y_train, y_test = train_test_split(
        X_moons, y_moons, test_size=0.2, random_state=SEED, stratify=y_moons
    )
    return X_moons, X_test, X_train, y_moons, y_test, y_train


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    There are several params on a decision tree, but these are the ones we're going to use for the grid search.
    """)
    return


@app.cell
def _():
    decision_tree_params = {
        "max_depth": [2, 4, 8, 16],
        "ccp_alpha": [0, 0.0005, 0.001, 0.005],
        "max_leaf_nodes": [8, 16, 24, 32, 64],
    }
    return (decision_tree_params,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Lets train it using cross validation and use accuracy as the evaluation metrics
    """)
    return


@app.cell
def _(
    DecisionTreeClassifier,
    GridSearchCV,
    SEED,
    X_train,
    decision_tree_params,
    y_train,
):
    search = GridSearchCV(
        DecisionTreeClassifier(random_state=SEED),
        decision_tree_params,
        scoring="accuracy",
        cv=5,
        n_jobs=-1,
    )
    search.fit(X_train, y_train)
    search.best_params_
    return (search,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    As the questions predict, we get the accuracy and f1 score around 85% to 87%. This is the expected result based on the amount of noise on the data.
    """)
    return


@app.cell
def _(X_test, accuracy_score, f1_score, search, y_test):
    y_pred = search.predict(X_test)

    def clf_eval_metrics(y_test, y_pred):
        print("Classification Evaluation Metrics:")
        print(f"> Accuracy: {accuracy_score(y_test, y_pred):.2%}")
        print(f"> F1: {f1_score(y_test, y_pred):.2%}")

    clf_eval_metrics(y_test, y_pred)
    return


@app.cell
def _(X_moons, np, plt, search, y_moons):
    def plot_decision_boundary(clf, X, y, axes, cmap):
        x1, x2 = np.meshgrid(
            np.linspace(axes[0], axes[1], 100), np.linspace(axes[2], axes[3], 100)
        )
        X_new = np.c_[x1.ravel(), x2.ravel()]
        y_pred = clf.predict(X_new).reshape(x1.shape)

        plt.contourf(x1, x2, y_pred, alpha=0.3, cmap=cmap)
        plt.contour(x1, x2, y_pred, cmap="Greys", alpha=0.8)
        colors = {"Wistia": ["#78785c", "#c47b27"], "Pastel1": ["red", "blue"]}
        markers = ("o", "^")
        for idx in (0, 1):
            plt.plot(
                X[:, 0][y == idx],
                X[:, 1][y == idx],
                color=colors[cmap][idx],
                marker=markers[idx],
                linestyle="none",
                alpha=0.4,
            )
        plt.axis(axes)
        plt.xlabel(r"$x_1$")
        plt.ylabel(r"$x_2$", rotation=0)

    plot_decision_boundary(
        search, X_moons, y_moons, axes=[-1.5, 2.4, -1, 1.5], cmap="Wistia"
    )
    plt.title("No restrictions")
    return


if __name__ == "__main__":
    app.run()
