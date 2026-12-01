import marimo

__generated_with = "0.25.2"
app = marimo.App()


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Creating a Random Forest Classifier
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Grow a forest by following these steps:
    1. Continuing the previous exercise, generate 1,000 subsets of the training set, each containing 100 instances selected randomly. Hint: you can use Scikit-Learn's `ShuffleSplit` class for this.
    2. Train one decision tree on each subset, using the best hyperparameter values found in the previous exercise. Evaluate these 1,000 decision trees on the test set. Since they were trained on smaller sets, these decision trees will likely perform worse than the first decision tree, achieving only about 80% accuracy.
    3. Now comes the magic. For each test set instance, generate the predictions of the 1,000 decision trees, and keep only the most frequent prediction (you can use SciPy's `mode()` function for this). This approach gives you *majority-vote predictions* over the test set,
    4. Evaluate these predictions on the test set: you should obtain a slightly higher accuracy than your first model (about 0.5 to 1.5% higher). Congratulations, you have trained a random forest classifier!
    """)
    return


@app.cell
def _():
    import numpy as np

    from sklearn.datasets import make_moons
    from sklearn.model_selection import train_test_split

    from sklearn.model_selection import ShuffleSplit
    from sklearn.tree import DecisionTreeClassifier

    from scipy.stats import mode

    from sklearn.metrics import accuracy_score, f1_score

    return (
        DecisionTreeClassifier,
        ShuffleSplit,
        accuracy_score,
        f1_score,
        make_moons,
        mode,
        np,
        train_test_split,
    )


@app.cell
def _():
    SEED = 42
    return (SEED,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Lets start by loading the dataset using the same configuration as the previous question with
    > ``` python
    > make_moons(n_samples=10_000, noise=0.4)
    > ```
    """)
    return


@app.cell
def _(make_moons):
    X_moons, y_moons = make_moons(n_samples=10_000, noise=0.4, random_state=42)
    return X_moons, y_moons


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Next let's split the dataset into 1,000 subsets using `ShuffleSplit`

    Shuffle Split reference from the docs:
    >``` python
    > >>> rs = ShuffleSplit(n_splits=5, train_size=0.5, test_size=.25,
    > ...                   random_state=0)
    > >>> for i, (train_index, test_index) in enumerate(rs.split(X)):
    > ...     print(f"Fold {i}:")
    > ...     print(f"  Train: index={train_index}")
    > ...     print(f"  Test:  index={test_index}")
    > ```

    And use the best parameters from the previous question `{"ccp_alpha": 0,  "max_depth": 8,  "max_leaf_nodes": 32}` for the parameters.
    """)
    return


@app.cell
def _(DecisionTreeClassifier, SEED, ShuffleSplit, X_moons, np, y_moons):
    y_pred = np.empty([10000])

    rs = ShuffleSplit(n_splits=1000, test_size=0.2, random_state=SEED)
    for _i, (_train_index, _test_index) in enumerate(rs.split(X_moons)):
        model = DecisionTreeClassifier(max_depth=8, max_leaf_nodes=32, random_state=42)
        model.fit(X_moons[_train_index], y_moons[_train_index])
        y_pred[_test_index] = model.predict(X_moons[_test_index])
    return rs, y_pred


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Now we evaluate the performance
    """)
    return


@app.cell
def _(accuracy_score, f1_score, y_moons, y_pred):
    def clf_eval_metrics(y_test, y_pred):
        print("Classification Evaluation Metrics:")
        print(f"> Accuracy: {accuracy_score(y_test, y_pred):.2%}")
        print(f"> F1: {f1_score(y_test, y_pred):.2%}")

    clf_eval_metrics(y_moons, y_pred)
    return (clf_eval_metrics,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The question estimated that the accuracy will be around 80%, surprisingly our model is able to achive 85% accuracy, which is a bit worse than the previous model. However it is within the error rate, so we can say that the model performance is similar.

    Now we will use the preditions for all of the tree and take the mode for each test instance
    """)
    return


@app.cell
def _(
    DecisionTreeClassifier,
    SEED,
    X_moons,
    mode,
    np,
    rs,
    train_test_split,
    y_moons,
):
    # Split the data first to prevent data leakage
    X_train, X_test, y_train, y_test = train_test_split(
        X_moons, y_moons, test_size=0.2, stratify=y_moons, random_state=SEED
    )

    # Initiate the pred and models
    y_pred_forest = np.empty([rs.n_splits, y_test.shape[0]])
    model_forest = [DecisionTreeClassifier(max_depth=8, max_leaf_nodes=32, random_state=42)] * 1000

    # Fit and Predict the Models
    for _i, (_train_index, test_index) in enumerate(rs.split(X_train)):
        model_forest[_i].fit(X_train[_train_index], y_train[_train_index])
        y_pred_forest[_i] = model_forest[_i].predict(X_test)

    # Use mode to get the final prediction for each instances
    y_pred_forest_final = mode(y_pred_forest, axis=0)[0]
    return y_pred_forest_final, y_test


@app.cell
def _(clf_eval_metrics, y_pred_forest_final, y_test):
    clf_eval_metrics(y_test, y_pred_forest_final)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    It turns out that using a majority-vote prediction does improve the model's performance. On the current dataset, it improves the performance around 1%. However since more models is being used, the training and inference time will be longer. Using a DecisionTree we can ignore it tho, since the models is pretty quick to infer.
    """)
    return


if __name__ == "__main__":
    app.run()
