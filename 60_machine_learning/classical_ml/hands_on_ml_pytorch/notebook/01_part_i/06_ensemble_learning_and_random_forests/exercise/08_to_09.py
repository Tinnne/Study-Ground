import marimo

__generated_with = "0.25.2"
app = marimo.App()


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # 8. Hard/Soft Voting Ensemble
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    1. Load the MNIST dataset and split it into a training set, a validation set, and a test set (50:10:10).
    2. Then train various classifiers such as a random forest, extra-trees, and an SVM.
    3. Try and combine them into an ensemble that outperforms each individual classifier on the validation set, using soft/hard voting.
    4. Try it on the test set and see how much better does it perform compared to the individual models
    """)
    return


@app.cell
def _():
    import numpy as np

    SEED = 42
    return SEED, np


@app.cell
def _():
    from sklearn.datasets import fetch_openml

    mnist = fetch_openml("mnist_784", as_frame=False)
    X = mnist.data
    y = mnist.target.astype(int)
    return X, y


@app.cell
def _(SEED, X, y):
    from sklearn.model_selection import train_test_split

    Xtr, Xtmp, ytr, ytmp = train_test_split(
        X,
        y,
        test_size=2 / 7,
        stratify=y,
        random_state=SEED,
    )
    Xval, Xte, yval, yte = train_test_split(
        Xtmp,
        ytmp,
        test_size=0.5,
        stratify=ytmp,
        random_state=SEED,
    )
    return Xte, Xtr, Xval, yte, ytr, yval


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Predictors
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Random Forest Classifier
    """)
    return


@app.cell
def _(SEED, Xtr, Xval, ytr, yval):
    from sklearn.ensemble import RandomForestClassifier

    rf_clf = RandomForestClassifier(random_state=SEED)
    rf_clf.fit(Xtr, ytr)
    rf_clf_score = rf_clf.score(Xval, yval)
    rf_clf_score

    # Acc: 96.69%
    # TT: 24.6s
    return RandomForestClassifier, rf_clf, rf_clf_score


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Extra-Trees Classifier
    """)
    return


@app.cell
def _(SEED, Xtr, Xval, ytr, yval):
    from sklearn.ensemble import ExtraTreesClassifier

    et_clf = ExtraTreesClassifier(random_state=SEED)
    et_clf.fit(Xtr, ytr)
    et_clf_score = et_clf.score(Xval, yval)
    et_clf_score

    # Acc: 96.86%
    # TT: 18.5s
    return et_clf, et_clf_score


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Support Vector Classification
    """)
    return


@app.cell
def _(SEED, Xtr, Xval, ytr, yval):
    from sklearn.svm import SVC

    svm_clf = SVC(probability=True, random_state=SEED)
    svm_clf.fit(Xtr, ytr)
    svm_clf_score = svm_clf.score(Xval, yval)
    svm_clf_score

    # Acc: 97.71%
    # TT: 10m 19.5s
    return svm_clf, svm_clf_score


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Voting Ensemble
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Hard Voting
    """)
    return


@app.cell
def _(Xtr, Xval, et_clf, rf_clf, svm_clf, ytr, yval):
    from sklearn.ensemble import VotingClassifier

    hvt_clf = VotingClassifier(
        estimators=[
            ("rf", rf_clf),
            ("et", et_clf),
            ("svm", svm_clf),
        ],
        voting="hard",
        n_jobs=-1,
    )
    hvt_clf.fit(Xtr, ytr)
    hvt_clf_score = hvt_clf.score(Xval, yval)
    hvt_clf_score

    # Acc: 97.34%
    # TT: 9m 14.3s
    return hvt_clf, hvt_clf_score


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <!-- ## Soft Voting -->
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Soft Voting
    """)
    return


@app.cell
def _(Xval, hvt_clf, yval):
    import copy

    svt_clf = copy.copy(hvt_clf)
    svt_clf.voting = "soft"
    svt_clf_score = svt_clf.score(Xval, yval)
    svt_clf_score

    # Acc: 97.74%
    return (svt_clf_score,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <!-- ## Performance on Test Set -->
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Final Results
    """)
    return


@app.cell
def _(et_clf_score, hvt_clf_score, rf_clf_score, svm_clf_score, svt_clf_score):
    print(f"Random Forest: {rf_clf_score:.2%}")
    print(f"Extra-Trees: {et_clf_score:.2%}")
    print(f"SVM: {svm_clf_score:.2%}")
    print(f"Hard Voting: {hvt_clf_score:.2%}")
    print(f"Soft Voting: {svt_clf_score:.2%}")

    # Random Forest: 96.55%
    # Extra-Trees: 96.79%
    # SVM: 97.69%
    # Hard Voting: 97.04%
    # Soft Voting: 97.82%
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    It turns out soft voting results in a slightly better model. However we can see that SVM is not far behind. If we see the error rate, svm is 2.3% while soft voting is 2.2 (reduced 5% of the errors).
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # 9. Stacking Ensemble
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    1. Run the individual estimators from the previous excercise to make predictions on the validation set. And make it a new training set.
    2. Train a classifier on this new training set.
    3. Evaluate the ensemble on the test set.
    4. Try again, but using the `StackingClassifier`. Does it perform better? If so, why?
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Self Made Stacking Ensemble
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Using `predict` Method
    """)
    return


@app.cell
def _(
    RandomForestClassifier,
    Xte,
    Xval,
    et_clf,
    np,
    rf_clf,
    svm_clf,
    yte,
    yval,
):
    # Traininig
    rf_pred = rf_clf.predict(Xval)
    et_pred = et_clf.predict(Xval)
    svm_pred = svm_clf.predict(Xval)

    Xval_blend = np.array([rf_pred, et_pred, svm_pred]).T
    blender = RandomForestClassifier(random_state=42)
    blender.fit(Xval_blend, yval)

    # Evaluation
    rf_te_pred = rf_clf.predict(Xte)
    et_te_pred = et_clf.predict(Xte)
    svm_te_pred = svm_clf.predict(Xte)

    Xte_blend = np.array([rf_te_pred, et_te_pred, svm_te_pred]).T
    predict_stack_score = blender.score(Xte_blend, yte)
    predict_stack_score

    # Acc: 97.26%
    return (predict_stack_score,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Using `predict_proba` Method
    """)
    return


@app.cell
def _(
    RandomForestClassifier,
    Xte,
    Xval,
    et_clf,
    np,
    rf_clf,
    svm_clf,
    yte,
    yval,
):
    # Training
    rf_pred_proba = rf_clf.predict_proba(Xval)
    et_pred_proba = et_clf.predict_proba(Xval)
    svm_pred_proba = svm_clf.predict_proba(Xval)

    Xval_blend_proba = np.concat([rf_pred_proba, et_pred_proba, svm_pred_proba], axis=1)
    blender_proba = RandomForestClassifier(random_state=42)
    blender_proba.fit(Xval_blend_proba, yval)

    # Evaluation
    rf_te_pred_proba = rf_clf.predict_proba(Xte)
    et_te_pred_proba = et_clf.predict_proba(Xte)
    svm_te_pred_proba = svm_clf.predict_proba(Xte)

    Xte_blend_proba = np.concat([rf_te_pred_proba, et_te_pred_proba, svm_te_pred_proba], axis=1)
    predict_proba_stack_score = blender_proba.score(Xte_blend_proba, yte)
    predict_proba_stack_score

    # Acc: 97.78%
    return (predict_proba_stack_score,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Stacking Classifier
    """)
    return


@app.cell
def _(
    RandomForestClassifier,
    SEED,
    Xtr,
    Xval,
    et_clf,
    rf_clf,
    svm_clf,
    ytr,
    yval,
):
    from sklearn.ensemble import StackingClassifier

    st_clf = StackingClassifier(
        estimators=[
            ("rf", rf_clf),
            ("et", et_clf),
            ("svm", svm_clf),
        ],
        final_estimator=RandomForestClassifier(random_state=SEED),
        cv=5,  # this is actually already the default
        n_jobs=-1,
    )
    st_clf.fit(Xtr, ytr)
    st_clf.score(Xval, yval)

    # Acc: 98.11%
    # TT: 22m 6.6s
    return (st_clf,)


@app.cell
def _(Xte, st_clf, yte):
    st_clf_score = st_clf.score(Xte, yte)
    st_clf_score
    # Acc: 97.97%
    return (st_clf_score,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Final Results
    """)
    return


@app.cell
def _(
    et_clf_score,
    hvt_clf_score,
    predict_proba_stack_score,
    predict_stack_score,
    rf_clf_score,
    st_clf_score,
    svm_clf_score,
    svt_clf_score,
):
    print(f"Random Forest            : {rf_clf_score:.2%}")
    print(f"Extra-Trees              : {et_clf_score:.2%}")
    print(f"SVM                      : {svm_clf_score:.2%}")
    print(f"Hard Voting              : {hvt_clf_score:.2%}")
    print(f"Soft Voting              : {svt_clf_score:.2%}")
    print(f"`predict` Stacking       : {predict_stack_score:.2%}")
    print(f"`predict_proba` Stacking : {predict_proba_stack_score:.2%}")
    print(f"Stacking                 : {st_clf_score:.2%}")

    # Random Forest            : 96.55%
    # Extra-Trees              : 96.79%
    # SVM                      : 97.69%
    # Hard Voting              : 97.04%
    # Soft Voting              : 97.82%
    # `predict` Stacking       : 97.26%
    # `predict_proba` Stacking : 97.78%
    # Stacking                 : 97.97%
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    We can see that stacking gives an even better performance than soft voting. This shows that stacking is able to squeze the last amount of accuracy. However they also require a lot more training time since they need to cross validate the predictors. Next about the performance of the self made and `StackingClassifier` performance, the self made one may have a lower performance since its blender is trained on way less data(only the validation). Also, the default method for `StackingClassifier` is the `predict_proba` which is why it has a larger gap to the `predict` self made stacking
    """)
    return


if __name__ == "__main__":
    app.run()
