import marimo

__generated_with = "0.25.2"
app = marimo.App()


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # 10. One-Versus-All SVM Clasifier
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    1. Train an SVM classifier on the wine dataset, which you can load using `sklearn.datasets.load_wine()`.
    2. This dataset contains the chemical analyses of 178 wine samples produced by 3 different cultivators: the goal is to train a classification model capable of predicting the cultivator based on the wine's chemical analysis. Since SVM classifiers are binary classifiers, you will need to use one-versus-all to classify all three classes. What accuracy can you reach?
    """)
    return


@app.cell
def _():
    SEED = 42
    return (SEED,)


@app.cell
def _(SEED):
    from sklearn.model_selection import train_test_split
    from sklearn.datasets import load_wine

    wine = load_wine(as_frame=True)
    X = wine.data
    y = wine.target
    Xtr, Xte, ytr, yte = train_test_split(
        X, y, test_size=0.2, stratify=y, random_state=SEED
    )
    return Xte, Xtr, yte, ytr


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Manual Approach on One-Versus-All
    """)
    return


@app.cell
def _(yte, ytr):
    ytr_0 = ytr == 0
    ytr_1 = ytr == 1
    ytr_2 = ytr == 2

    yte_0 = yte == 0
    yte_1 = yte == 1
    yte_2 = yte == 2
    return ytr_0, ytr_1, ytr_2


@app.cell
def _(SEED, Xtr, ytr_0, ytr_1, ytr_2):
    from sklearn.preprocessing import StandardScaler
    from sklearn.svm import SVC

    scaler = StandardScaler()
    Xtr_scaled = scaler.fit_transform(Xtr)

    clf_0 = SVC(random_state=SEED).fit(Xtr_scaled, ytr_0)
    clf_1 = SVC(random_state=SEED).fit(Xtr_scaled, ytr_1)
    clf_2 = SVC(random_state=SEED).fit(Xtr_scaled, ytr_2)
    return SVC, StandardScaler, clf_0, clf_1, clf_2, scaler


@app.cell
def _(Xte, clf_0, clf_1, clf_2, scaler):
    import numpy as np

    Xte_scaled = scaler.transform(Xte)

    clf_0_dec = clf_0.decision_function(Xte_scaled)
    clf_1_dec = clf_1.decision_function(Xte_scaled)
    clf_2_dec = clf_2.decision_function(Xte_scaled)

    pred_val = np.array([clf_0_dec, clf_1_dec, clf_2_dec])
    return np, pred_val


@app.cell
def _(np, pred_val):
    pred = np.zeros(len(pred_val[1]))
    for i, col in enumerate(pred_val.T):
        max_val = max(col)
        for j in range(len(col)):
            if col[j] == max_val:
                pred[i] = j
    pred
    return (pred,)


@app.cell
def _(pred, yte):
    from sklearn.metrics import accuracy_score, f1_score

    print(f"Accuracy: {accuracy_score(yte, pred):.2%}")
    print(f"Macro F1: {f1_score(yte, pred, average='macro'):.2%}")
    return accuracy_score, f1_score


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Native Scikit-Learn's SVM Classes
    """)
    return


@app.cell
def _(SEED, StandardScaler, Xtr, ytr):
    from sklearn.pipeline import make_pipeline
    from sklearn.svm import LinearSVC
    from sklearn.model_selection import cross_val_score

    lin_clf = make_pipeline(
        StandardScaler(),
        LinearSVC(random_state=SEED),
    )
    cross_val_score(lin_clf, Xtr, ytr).mean()
    return cross_val_score, make_pipeline


@app.cell
def _(SEED, SVC, StandardScaler, Xtr, cross_val_score, make_pipeline, ytr):
    svm_clf = make_pipeline(
        StandardScaler(),
        SVC(random_state=SEED),
    )
    cross_val_score(svm_clf, Xtr, ytr).mean()
    return (svm_clf,)


@app.cell
def _(svm_clf):
    tp = svm_clf.get_params()
    print(tp)
    return


@app.cell
def _(SEED, Xtr, cross_val_score, svm_clf, ytr):
    from sklearn.model_selection import RandomizedSearchCV
    from scipy.stats import loguniform, uniform
    param_distrib = {
        "svc__C": uniform(1, 10),
        "svc__gamma": loguniform(0.001, 0.1),
    }
    svm_rnd_clf = RandomizedSearchCV(
        svm_clf,
        param_distrib,
        n_iter=100,
        cv=5,
        random_state=SEED,
    )
    svm_rnd_clf.fit(Xtr, ytr)
    cross_val_score(svm_rnd_clf, Xtr, ytr).mean()
    return (svm_rnd_clf,)


@app.cell
def _(svm_rnd_clf):
    svm_rnd_clf.best_params_
    return


@app.cell
def _(svm_rnd_clf):
    svm_rnd_clf.best_score_
    return


@app.cell
def _(Xte, accuracy_score, f1_score, svm_rnd_clf, yte):
    pred_rnd = svm_rnd_clf.predict(Xte)

    print(f"Accuracy: {accuracy_score(yte, pred_rnd):.2%}")
    print(f"Macro F1: {f1_score(yte, pred_rnd, average='macro'):.2%}")
    return


if __name__ == "__main__":
    app.run()
