import marimo

__generated_with = "0.25.2"
app = marimo.App()


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Chapter 6: Ensemble Learning and Random Forest
    When we ask a complex question to a thousand people, usually the aggregate answer will be better than asking an exps is called as *wisdom of the crowd*. Similarly, if we aggregate the predictions of a group of predictors, we will often get better predictions than a single predictor. A group of predictors is called an ensemle, making the method called *Ensemble Learning*.

    Ensemble methods are usually used near the end of a project, since we need to build good predictors first, then combine them into a better predictor. There are downsides of an ensemble model:
    - It requires more computing resources;
    - It can be more complex to deploy and manage;
    - The predictiona are harder to interpret.
    However usually the pros outweight the cons making ensemble learning really popular.

    This chapter will discuss several of the most popular ensemble methods such as voting classifiers, bagging and pasting ensembles, random forests, boosting, and stacking ensembles.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Voting Classifiers

    After trying out a few models, we have multiple models with a similar performance

    ![Diverse Classifier](images/01_diverse_classifiers.png)

    A simple way to create an even better classifier is to aggregate the predictions of each classifier. The class that gets the most votes is the ensemble's prediction. This is called as a *hard voting classifier*

    ![Voting Classifiers](images/02_voting_classifiers.png)

    Often times the ensemble classifier would achieve a higher accuracy than the best classifier in the ensemble.

    > Ensemble methods work best when the predictors are independent. One way to get diverse classifiers is to train them using different algorithms.

    Scikit-Learn provides a VotingClassifier class that's quite easy to use.
    """)
    return


@app.cell
def _():
    import numpy as np
    import pandas as pd
    import matplotlib.pyplot as plt

    SEED = 42
    rng = np.random.default_rng(SEED)
    return SEED, np, pd, plt, rng


@app.cell
def _(SEED):
    from sklearn.datasets import make_moons
    from sklearn.ensemble import RandomForestClassifier, VotingClassifier
    from sklearn.linear_model import LogisticRegression
    from sklearn.model_selection import train_test_split
    from sklearn.svm import SVC

    X, y = make_moons(n_samples=500, noise=0.3, random_state=SEED)
    X_train, X_test, y_train, y_test = train_test_split(X, y, random_state=SEED)

    voting_clf = VotingClassifier(
        estimators=[
            ("lr", LogisticRegression(random_state=SEED)),
            ("rf", RandomForestClassifier(random_state=SEED)),
            ("svc", SVC(probability=True, random_state=SEED)),
        ]
    )

    voting_clf.fit(X_train, y_train)
    return (
        LogisticRegression,
        RandomForestClassifier,
        SVC,
        X_test,
        X_train,
        train_test_split,
        voting_clf,
        y_test,
        y_train,
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    When we fit a `VotingClassifier`, it clones every estimator and fits the clone. The original are accessible through `estimators` attribute, and we use the `estimators_` attribute for the cloned estimator. To also access the estimator names, we use the `named_estimators` or `named_estimators_` attribute
    """)
    return


@app.cell
def _(X_test, voting_clf, y_test):
    for name, clf in voting_clf.named_estimators_.items():
        print(f"{name} = {clf.score(X_test, y_test):.2%}")
    return


@app.cell
def _(X_test, voting_clf):
    print(f"Voting Classifier Result\t: {voting_clf.predict(X_test[:1])}")
    print(
        f"Each Predictor Result\t\t:{[clf.predict(X_test[:1]) for clf in voting_clf.estimators_]}"
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    From the results above we can see that the model is doing a hard voting. Two models vote 1 and 1 model vote 0, resulting in the final vote of 1.
    """)
    return


@app.cell
def _(X_test, voting_clf, y_test):
    voting_clf.score(X_test, y_test)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    And we can see it here, that the final model performs better than all the individual predictor. While each predictor is in the 86 to 89% range, the final model accuracy is 91%.

    What we currently use is hard voting, where it takes the most voted class as the final prediction. Another method is *soft voting*, it uses the class probability from each prodictor. This means a more confident estimation will be weighted more compared to a less confident estimation. This will usually result in a better model. However, we must ensure that every predictor is able to estimate class probability.
    """)
    return


@app.cell
def _(X_test, X_train, voting_clf, y_test, y_train):
    voting_clf.voting = "soft"
    voting_clf.named_estimators["svc"].probability = True
    voting_clf.fit(X_train, y_train)
    voting_clf.score(X_test, y_test)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    We can see here that only by changing the voting system from Hard to Soft voting we get another bump on the model's performance.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Bagging and Pasting

    ![random sampling](images/03_random_train_set_sampling.png)

    One way to get a diverse set of predictors is to use different training algorithms. Another way is to use different subsets of the training set. When sampling is performed with replacement it is bagging, without it is pasting.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    In practice ensemble often ends up with similar bias, but a lower variance than a single predictor. Therefore it works best with high-variance and low-bias models (e.g., ensembles of decision trees not ensembles of linear regressors)

    > Use bagging when the data is noisy or the model is prone to overfitting. otherwise prefer pasting as it avoids redundancy, making the model more computationally efficient.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Bagging and Pasting in Scikit-Learn

    Scikit-Learn offers a simple API for both baggin and pasting, the `BaggingClassifier` class.
    """)
    return


@app.cell
def _(SEED, X_train, y_train):
    from sklearn.ensemble import BaggingClassifier
    from sklearn.tree import DecisionTreeClassifier

    bag_clf = BaggingClassifier(
        DecisionTreeClassifier(),
        n_estimators=500,
        max_samples=100,
        n_jobs=-1,
        # bootstrap=False, # Set this to change the mode to pasting
        random_state=SEED,
    )
    bag_clf.fit(X_train, y_train)
    return BaggingClassifier, DecisionTreeClassifier, bag_clf


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > A BaggingClassifier automatically performs soft voting instead of hard voting if the base classifier can estimate class probabilities
    """)
    return


@app.cell(hide_code=True)
def _(DecisionTreeClassifier, SEED, X_train, bag_clf, np, plt, y_train):
    # Comparison of Decision Tree w/wo Bagging

    def plot_decision_boundary(clf, X, y, alpha=1.0):
        axes = [-1.5, 2.4, -1, 1.5]
        x1, x2 = np.meshgrid(
            np.linspace(axes[0], axes[1], 100), np.linspace(axes[2], axes[3], 100)
        )
        X_new = np.c_[x1.ravel(), x2.ravel()]
        y_pred = clf.predict(X_new).reshape(x1.shape)

        plt.contourf(x1, x2, y_pred, alpha=0.3 * alpha, cmap="Wistia")
        plt.contour(x1, x2, y_pred, cmap="Greys", alpha=0.8 * alpha)
        colors = ["#78785c", "#c47b27"]
        markers = ("o", "^")
        for idx in (0, 1):
            plt.plot(
                X[:, 0][y == idx],
                X[:, 1][y == idx],
                color=colors[idx],
                marker=markers[idx],
                linestyle="none",
            )
        plt.axis(axes)
        plt.xlabel(r"$x_1$")
        plt.ylabel(r"$x_2$", rotation=0)

    _tree_clf = DecisionTreeClassifier(random_state=SEED)
    _tree_clf.fit(X_train, y_train)

    _fig, _axes = plt.subplots(ncols=2, figsize=(10, 4), sharey=True)
    plt.sca(_axes[0])
    plot_decision_boundary(_tree_clf, X_train, y_train)
    plt.title("Decision Tree")
    plt.sca(_axes[1])
    plot_decision_boundary(bag_clf, X_train, y_train)
    plt.title("Decision Trees with Bagging")
    plt.ylabel("")

    plt.show()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    From the chart above we can see that bagging overall results in a better model. The ensemble's predictions has a comparable bias, however a smaller variance. (makes roughly the same amount of error, however the decision boundary is less irregular)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Out-of-Bag Evaluation

    With bagging some training instances mau be sampled serveral times, while others may not be sample at all. Default `BaggingClassifier`  samples *m* training instances. With this process it can be proven mathematically that only about 63% of the training instances are sampled on average for each predictor. The remaining 37% which is not sampled are called out-of-bag (OOB) instances.

    A bagging ensemble can be evaluated using OOB instances without the need for a seperate validaton set. With enough estimators, each instance will be an OOB instance for multiple estimators. Which means that those estimators can be used to make a fair ensemble prediction for that instance.

    In Scikit learn we can set `oob_score=True` when creating a `BaggingClassifier` to request an automatic OOB evaluation after training.
    """)
    return


@app.cell
def _(BaggingClassifier, DecisionTreeClassifier, SEED, X_train, y_train):
    bag_clf_with_oob = BaggingClassifier(
        DecisionTreeClassifier(),
        n_estimators=500,
        oob_score=True,
        n_jobs=-1,
        random_state=SEED,
    )
    bag_clf_with_oob.fit(X_train, y_train)
    bag_clf_with_oob.oob_score_
    return (bag_clf_with_oob,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Based on the OOB Instances, it is estimated that the model performance will be around 89%
    """)
    return


@app.cell
def _(X_test, bag_clf_with_oob, y_test):
    from sklearn.metrics import accuracy_score

    y_pred = bag_clf_with_oob.predict(X_test)
    accuracy_score(y_test, y_pred)
    return (accuracy_score,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    However when we test it, the model performance is actually 90%, so the OOB evaluation is a bit pessimistic.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Random Patches and Random Subspaces

    The `BaggingClassifier` class supports sampling the features as well. It is controled by `max_features` and `bootstrap_features` hyperparameters. This technique is pretty usefull when dealing with high-dimensional inputs, since it will considerably speed up training. Sampling both training instance and features is called the *random patches* method. While keeping all instances but sampling the features is called the *random subspaces* method.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Random Forests

    A Random Forest is an ensemble of decision tres, generally trained via the bagging method (or sometimes pasting), typically with max_samples set to the size of the training set. To do this we do not need to pass a `DecisionTreeClassifier` into `BaggingClassifier`, we can use the `RandomForestClassifier` Class.

    Now lets train a Random Forest with 500 trees, with 16 max_leaf_nodes.
    """)
    return


@app.cell
def _(
    RandomForestClassifier,
    X_test,
    X_train,
    accuracy_score,
    y_test,
    y_train,
):
    rf_clf = RandomForestClassifier(
        n_estimators=500, max_leaf_nodes=16, n_jobs=-1, random_state=4
    )
    rf_clf.fit(X_train, y_train)

    y_pred_rf = rf_clf.predict(X_test)
    accuracy_score(y_test, y_pred_rf)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    And just like that we get a model with 92% accuracy on the moons dataset

    The `RandomForestClassifier` introducs extra randomness by searching the best featre among a random subset of features, it samples $\sqrt{n}$ features. We can access it by using the `max_features` attribute of the class("sqrt" is already the default).
    > This approach trades more bias for a lower variance.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Extra-Trees

    Now, there is an additional way to make a Random Forest more random by using a random threshold for each feature rather than searching for the best possible thresholds. To do this, we just set the attribute `splitter="random"` when creating a decision tree. This is called an *Extremely Randomized Trees* (abbreviated as *extra-trees*). Similar to the sampling approach, randomizing the split will output a more random set of predictors. The trade off is higher bias for a lower variance. This may cause the model to perform worse that a Random Forest, however when suspecting overfitting on noisy or high-dimensional datasets, extra-trees may perform better.

    To create extra-trees we can use Scikit-Learn's `ExtraTreesClassifier`, its API is identical to `RandomForestClassifier` class, however `bootstrap` defaults to false.
    """)
    return


@app.cell
def _(X_test, X_train, accuracy_score, y_test, y_train):
    from sklearn.ensemble import ExtraTreesClassifier

    et_clf = ExtraTreesClassifier(
        n_estimators=500, max_leaf_nodes=16, n_jobs=-1, random_state=4
    )
    et_clf.fit(X_train, y_train)

    y_pred_et = et_clf.predict(X_test)
    accuracy_score(y_test, y_pred_et)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Feature Importance

    Another great quality of a random forest model is that they can calculate the relative importance of each feature. Scikit-Learn measures a feature's importance by looking at houw much the tree nodes use that feature to reduce the impurity. It is a weighted average the amount of training samples as its weight.

    The feature importance is calculated automatically for each feature after training, which is scaled so the sum of all importances is 1. It is accesible from the `feature_importance_` attribute.
    """)
    return


@app.cell
def _(RandomForestClassifier, SEED):
    from sklearn.datasets import load_iris

    iris = load_iris(as_frame=True)
    rf_clf_iris = RandomForestClassifier(n_estimators=500, random_state=SEED)
    rf_clf_iris.fit(iris.data, iris.target)
    for _score, _name in zip(rf_clf_iris.feature_importances_, iris.data.columns):
        print(f"{_score:.2%} {_name}")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Boosting

    Boosting (originally called *hypothesis boosting*) referes to any ensemble method that combine several weak learners into a strong learner. The general idea is to train predictors sequentially, correcting its predecessor on each loop. There are many boosting methods available, two the most popular are AdaBoost(Adaptive Boosting) and Gradient Boosting.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### AdaBoost

    With AdaBoost (Adaptive Boosting), each new predictor pay attention to the training instances where its predecessor underfits. Which means the new predictors focus on the hard cases. So AdaBoost starts by training a base model, the training instances where the model underfits will be given a higher weight when training the next predictor and the loop continues. Once all of the predictors have been trained, it works very much like bagging or pasting, with the exception that every predictor have its own weight according to their accuracy on the weighted training set.

    > The drawback of a sequential training method is that hte training cannot be parallelized since each predictor can only be trained after the previous predictor has been trained and evaluated. Therefore it does not scale as well as bagging or pasting.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    $Equation$: Weighted Error Rate of the $j^{th}$ Predictor.

    $r_j = \displaystyle\sum^{m}_{\substack{i=1 \\ \hat{y}^{(i)}_{j} \neq \hat{y}^{(i)}}} w^{(i)} \quad \text{where } \hat{y}^{(i)}_{j} \text{ is the } j^{th} \text{ predictor's prediction for the } i^{th} \text{ instance} $

    On this equation is instance weight $w^{(i)}$ is initially set to 1/m. After a predictor is trained, its weighted error rate $r_1$ is computed.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    $Equation$: Predictor Weight

    $\alpha_{j} = \eta \log \frac{1-r_j}{r_j}$

    Then the algorithm computed the predictor's weight ($\alpha_{j}$) where $\eta$ is the lerrning rate (default is 1). The more accurate the predictor is the higher its weight will be. If the predictor answers somewhat randomly the weight will be close to zero. However if it is mostly wrong, then its weight will be negative.

    > The original AdaBoost algorithm does not use any learning rate, therefore the default is 1.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    $Equation$: Weight Update Rule

    $\text{for } i = 1, 2, \ldots, m$

    $w^{(i)} \leftarrow
    \begin{cases}
    w^{(i)} & \text{if } \hat{y}^{(i)} = y^{(i)} \\
    w^{(i)} \exp(\alpha_j) & \text{if } \hat{y}^{(i)} \neq y^{(i)}
    \end{cases}$

    Next the weights of each traning instance is updated. If the model's prediction is wrong it will be multiplied by $\exp(\alpha_j)$. When the model's prediction is true it is left out. After the are the weights are calculated, they are normalized so the sum is once again 1 ($\frac{w^{(i)}}{\sum^m_{i=1}w^{(i)}}$).
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The whole process is then repeated untuk the desired number of predictors is reached or when a perfect predictor is found. To make the ensemble's prediction AdaBoost simply computs the predictions of all the predictors and weighs them using predictor weights $\alpha_j$.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    $Equation$: AdaBoost Predictions

    $\hat{y}(\mathbf{x}) = \underset{k}{\operatorname{argmax}} \displaystyle\sum_{\substack{j=1 \\ \hat{y}_j(\mathbf{x}) = k}}^N \alpha_j \quad \text{where } N \text{ is the number of predictors}$
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Scikit-Learn uses a multiclass version of AdaBoost called SAMME (Stagewise Additive Modeling using a Multiclass Exponential loss Function)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    $Equation$: SAMME Predictor Weight

    $\alpha_j = \eta \log \frac{1-r_j}{r_j} + \ln(K - 1)$
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    K stands for the amount of classes in the dataset. If it were to have the same predictor weight as AdaBoost, the 50% target would be to hard to achieve for a weak multiclass leaner. Therefore SAMME relaxes this, and when $K=2$, $\ln(2-1) = 0$ making it the same equation as AdaBoost

    > When an AdaBoost ensemble is overfitting, two options are to reduce the number of estimators or regularize the base estimator.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Now lets train an AdaBoost classifier for the moons dataset. Using 30 decision stumps and max_depth=1 for the decision tree(this is the default base estimator).
    """)
    return


@app.cell
def _(
    DecisionTreeClassifier,
    SEED,
    X_test,
    X_train,
    accuracy_score,
    y_test,
    y_train,
):
    from sklearn.ensemble import AdaBoostClassifier

    ada_clf = AdaBoostClassifier(
        DecisionTreeClassifier(max_depth=1),
        n_estimators=30,
        learning_rate=0.5,
        random_state=SEED,
    )
    ada_clf.fit(X_train, y_train)

    y_pred_ada = ada_clf.predict(X_test)
    accuracy_score(y_test, y_pred_ada)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ### Gradient Boosting

    Just like AdaBoost, Gradient Boosting works by sequentially adding predictors to an ensemble. However instead of tweaking the instance weights at every iteration, this method tries to fit the new predictor to the residual errors made by the previous predictor.

    Now lets train a gradient boosting algorithm using decision trees as the base predictor. This is know as *Gradient Tree Boosting* or *Gradient Boosted Regression Trees* (GBRT).
    """)
    return


@app.cell
def _(SEED, rng):
    from sklearn.tree import DecisionTreeRegressor

    _m = 100  # number of instance
    X_gb = rng.random((_m, 1)) - 0.5
    _noise = 0.05 * rng.standard_normal(_m)
    y_gb = 3 * X_gb[:, 0] ** 2 + _noise  # y = 3x^2 + Gaussian Noise

    tree_reg1 = DecisionTreeRegressor(max_depth=2, random_state=SEED)
    tree_reg1.fit(X_gb, y_gb)
    return DecisionTreeRegressor, X_gb, tree_reg1, y_gb


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The next step is to train a second decision tree on the residual errors made by the first predictor.
    """)
    return


@app.cell
def _(DecisionTreeRegressor, SEED, X_gb, tree_reg1, y_gb):
    y2_gb = y_gb - tree_reg1.predict(X_gb)
    tree_reg2 = DecisionTreeRegressor(max_depth=2, random_state=SEED + 1)
    tree_reg2.fit(X_gb, y2_gb)
    return tree_reg2, y2_gb


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Then we do the same thing using the second predictor's residual error.
    """)
    return


@app.cell
def _(DecisionTreeRegressor, SEED, X_gb, tree_reg2, y2_gb):
    y3_gb = y2_gb - tree_reg2.predict(X_gb)
    tree_reg3 = DecisionTreeRegressor(max_depth=2, random_state=SEED + 2)
    tree_reg3.fit(X_gb, y3_gb)
    return tree_reg3, y3_gb


@app.cell
def _(np, tree_reg1, tree_reg2, tree_reg3):
    X_gb_new = np.array([[-0.4], [0.0], [0.5]])
    sum(tree.predict(X_gb_new) for tree in (tree_reg1, tree_reg2, tree_reg3))
    return (X_gb_new,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    With the tree predictors we add each predictor's prediction to have the ensemble's prediction. Usually the ensemble's predictions will gradually get better as trees are added to the ensemble.

    An easier way to train GBRT is to use Scikit-Learn's `GradientBoostingRegressor` class. Similar to `RandomForestRegressor` it has hyperparameters to control the growth of the decision tree, number of trees, and the ensemble training.
    """)
    return


@app.cell
def _(SEED, X_gb, X_gb_new, y_gb):
    from sklearn.ensemble import GradientBoostingRegressor

    gbrt = GradientBoostingRegressor(
        max_depth=2,
        n_estimators=3,
        learning_rate=1.0,
        random_state=SEED,
    )
    gbrt.fit(X_gb, y_gb)
    gbrt.predict(X_gb_new)
    return (GradientBoostingRegressor,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    We can see that the class delivers exactly the same predictions as the previous model.
    """)
    return


@app.cell(hide_code=True)
def _(X_gb, np, plt, tree_reg1, tree_reg2, tree_reg3, y2_gb, y3_gb, y_gb):
    # Gradient Boosting predictions for each iteration

    def plot_predictions(
        regressors, X, y, axes, style, label=None, data_style="b.", data_label=None
    ):
        x1 = np.linspace(axes[0], axes[1], 500)
        y_pred = sum(regressor.predict(x1.reshape(-1, 1)) for regressor in regressors)
        plt.plot(X[:, 0], y, data_style, label=data_label)
        plt.plot(x1, y_pred, style, linewidth=2, label=label)
        if label or data_label:
            plt.legend(loc="upper center")
        plt.axis(axes)

    plt.figure(figsize=(11, 11))

    plt.subplot(3, 2, 1)
    plot_predictions(
        [tree_reg1],
        X_gb,
        y_gb,
        axes=[-0.5, 0.5, -0.2, 0.8],
        style="g-",
        label="$h_1(x_1)$",
        data_label="Training set",
    )
    plt.ylabel("$y$  ", rotation=0)
    plt.title("Residuals and tree predictions")

    plt.subplot(3, 2, 2)
    plot_predictions(
        [tree_reg1],
        X_gb,
        y_gb,
        axes=[-0.5, 0.5, -0.2, 0.8],
        style="r-",
        label="$h(x_1) = h_1(x_1)$",
        data_label="Training set",
    )
    plt.title("Ensemble predictions")

    plt.subplot(3, 2, 3)
    plot_predictions(
        [tree_reg2],
        X_gb,
        y2_gb,
        axes=[-0.5, 0.5, -0.4, 0.6],
        style="g-",
        label="$h_2(x_1)$",
        data_style="k+",
        data_label="Residuals: $y - h_1(x_1)$",
    )
    plt.ylabel("$y$  ", rotation=0)

    plt.subplot(3, 2, 4)
    plot_predictions(
        [tree_reg1, tree_reg2],
        X_gb,
        y_gb,
        axes=[-0.5, 0.5, -0.2, 0.8],
        style="r-",
        label="$h(x_1) = h_1(x_1) + h_2(x_1)$",
    )

    plt.subplot(3, 2, 5)
    plot_predictions(
        [tree_reg3],
        X_gb,
        y3_gb,
        axes=[-0.5, 0.5, -0.4, 0.6],
        style="g-",
        label="$h_3(x_1)$",
        data_style="k+",
        data_label="Residuals: $y - h_1(x_1) - h_2(x_1)$",
    )
    plt.xlabel("$x_1$")
    plt.ylabel("$y$  ", rotation=0)

    plt.subplot(3, 2, 6)
    plot_predictions(
        [tree_reg1, tree_reg2, tree_reg3],
        X_gb,
        y_gb,
        axes=[-0.5, 0.5, -0.2, 0.8],
        style="r-",
        label="$h(x_1) = h_1(x_1) + h_2(x_1) + h_3(x_1)$",
    )
    plt.xlabel("$x_1$")

    plt.show()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The learning rate scales the contribution of each tree. If it is set to a lower value, more trees will be required to fit the training set, but the predictions will usually generalize better. This technique is called *shrinkage*.

    A Gradient Boosting algorithm is regularized by reducing the amount of tress, with too much tree it will overfit, and with not enough tree it will underfit. One way to find the optimal number of trees is to do cross-validation. However a simpler way is to set the `n_iter_no_change` hyperparameter which will stop adding more trees if the last n trees does not help, its simply early stopping.
    """)
    return


@app.cell
def _(GradientBoostingRegressor, SEED, X_gb, y_gb):
    gbrt_es = GradientBoostingRegressor(
        max_depth=2,
        learning_rate=0.05,
        n_estimators=500,
        n_iter_no_change=10,
        random_state=SEED,
    )
    gbrt_es.fit(X_gb, y_gb)
    gbrt_es.n_estimators_
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    We can see that the model stops improving after 53 predictors and it stops the training. When `n_iter_no_change` parameter is set, the fit() method will automatically split the training set into smaller training and validation set. This allows the model to evaluate its performance as it iterates. The size of the validation set is taken from `validation_fraction` parameter which is 0.1 or 10% by default. and the tolerance parameter, `tol` determines the performance improvement that counts as negligible (default=0.0001).

    It also supports `subsample` hyperparameter which as similar as bagging trades a higher bias for a lower variance, whole speeds up training considerably. This is known as *stochastic gradient boosting*.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Histogram-Based Gradient Boosting

    Another implementation of GBRT is *histogram-based gradient boosting* (HGB). HGB works by binning the input features and replacing them with integers. Therefore it makes the possible thresholds and makes training way faster. The time complexity of HGB is $O(b \times m)$ compared to GBRT's $O(n \times m \times \log(m))$ time complexity.

    Since it bins several values into one, HGB will result in a loss of precision, however this will also be a form of regularization to reduce the risk of overfitting. For HGB, Scikit-Learn have the `HistGradientBoosting` Regressor/Classifier class. They work similar with `GradientBoosting` class with a few differences:
    - Early stopping will be automatically turned on when number of instaces is greater than 10,000.
    - Subsampling is not supported
    - n_estimators is renamed to max_iter
    - `max_leaf_nodes`, `min_samples_leaf`, `max_depth`, and `max_features` are the only tweakable tree hyperparameters.

    Another plus is that HGB supports missing values(it automatically allocate a bin for missing values) and categorical features natively(it will do label encoding).
    """)
    return


@app.cell
def _(pd, train_test_split):
    # Data Generator

    from pathlib import Path
    import tarfile
    import urllib.request

    def load_housing_data():
        tarball_path = Path("datasets/housing.tgz")
        if not tarball_path.is_file():
            Path("datasets").mkdir(parents=True, exist_ok=True)
            url = "https://github.com/ageron/data/raw/main/housing.tgz"
            urllib.request.urlretrieve(url, tarball_path)
            with tarfile.open(tarball_path) as housing_tarball:
                housing_tarball.extractall(path="datasets")
        return pd.read_csv(Path("datasets/housing/housing.csv"))

    housing = load_housing_data()
    housing["ocean_proximity"] = housing["ocean_proximity"].astype("category")
    housing_X = housing.drop("median_house_value", axis=1)
    housing_y = housing["median_house_value"]

    housing_Xtr, housing_Xte, housing_ytr, housing_yte = train_test_split(
        housing_X,
        housing_y,
        test_size=0.2,
        random_state=42,
    )
    return housing_Xte, housing_Xtr, housing_yte, housing_ytr


@app.cell
def _(SEED, housing_Xte, housing_Xtr, housing_yte, housing_ytr):
    from sklearn.metrics import root_mean_squared_error, r2_score
    from sklearn.ensemble import HistGradientBoostingRegressor

    hgb_reg = HistGradientBoostingRegressor(
        categorical_features="from_dtype", random_state=SEED
    )
    hgb_reg.fit(housing_Xtr, housing_ytr)
    housing_hgb_pred = hgb_reg.predict(housing_Xte)
    print(f"RMSE: {root_mean_squared_error(housing_yte, housing_hgb_pred):.0f}")
    print(f"R2: {r2_score(housing_yte, housing_hgb_pred):.2%}")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    In conclusion, HGB is a good option when we have a fairly large dataset with categorical features and missing values, it performs well, doesn't require much preprocessign work, and training is fast. However the binning process may cause it to be less accurate than a GBRT model.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Stacking

    Stacking(Stacked Generalization) works by training a model to perform the aggregation task. So severale models will act as the predictor, and then a final model (called a blender) will receive the predictions of each predictor and makes the final prediction.

    ![Stacking](images/04_stacking.png)

    To create the training set for the blender, we do not train the model and use its raw prediction result as output. We do a cross validation on every predictor and use the out-of-sample predictions as the training set. Which is then used to train the blender. Finally, the predictor are retrainde one last time using the full training set.
    > It is also a viable option to train multiple blenders on top of the predictors, and the adding another final blender.

    As usually Scikit-Learn have a class for this which is the `Stacking` Classifier/Regressor Class. Since it is a replacement of voting system, we can replace the previous `VotingClassifier` to `StackingClassifier`.
    """)
    return


@app.cell
def _(
    LogisticRegression,
    RandomForestClassifier,
    SEED,
    SVC,
    X_test,
    X_train,
    y_test,
    y_train,
):
    from sklearn.ensemble import StackingClassifier

    stacking_clf = StackingClassifier(
        estimators=[
            ("lr", LogisticRegression(random_state=SEED)),
            ("rf", RandomForestClassifier(random_state=SEED)),
            ("svc", SVC(probability=True, random_state=SEED)),
        ],
        final_estimator=RandomForestClassifier(random_state=SEED + 1),
        cv=5,
    )
    stacking_clf.fit(X_train, y_train)
    stacking_clf.score(X_test, y_test)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Summary

    | Ensemble method | When to use it | Example use cases |
    |---|---|---|
    | Hard voting | Balanced classification dataset with multiple strong but diverse classifiers. | Spam detection, sentiment analysis, disease classification |
    | Soft voting | Classification dataset with probabilistic models, where confidence scores matter. | Medical diagnosis, credit risk analysis, fake news detection |
    | Bagging | Structured or semi-structured dataset with high variance and overfitting-prone models. | Financial risk modeling, ecommerce recommendation |
    | Pasting | Structured or semi-structured dataset where more independent models are needed. | Customer segmentation, protein classification |
    | Random forest | High-dimensional structured datasets with potentially noisy features. | Customer churn prediction, genetic data analysis, fraud detection |
    | Extra-trees | Large structured datasets with many features, where speed is critical and reducing variance is important. | Real-time fraud detection, sensor data analysis |
    | AdaBoost | Small to medium-sized, low-noise, structured datasets with weak learners (e.g., decision stumps), where interpretability is helpful. | Credit scoring, anomaly detection, predictive maintenance |
    | Gradient boosting | Medium to large structured datasets where high predictive power is required, even at the cost of extra tuning. | Housing price prediction, risk assessment, demand forecasting |
    | Histogram-based gradient boosting (HGB) | Large structured datasets where training speed and scalability are key. | Click-through rate prediction, ranking algorithms, real-time bidding in advertising |
    | Stacking | Complex, high-dimensional datasets where combining multiple diverse models can maximize accuracy. | Recommendation engines, autonomous vehicle decision-making, Kaggle competitions |
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > Random Forest, AdaBoost, GBRT, and HGB are among the first models to be tested for most machine eearning tasks. Since they require very little preprocessing and perform relatively well, they are great for getting a prototype running quickly.
    """)
    return


if __name__ == "__main__":
    app.run()
