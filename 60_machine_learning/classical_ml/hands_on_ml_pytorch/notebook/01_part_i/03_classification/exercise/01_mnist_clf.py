import marimo

__generated_with = "0.24.0"
app = marimo.App()


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # MNIST Classification
    """)
    return


@app.cell
def _():
    import numpy as np
    import matplotlib.pyplot as plt

    from sklearn.datasets import fetch_openml

    return fetch_openml, np, plt


@app.cell
def _(fetch_openml):
    mnist = fetch_openml("mnist_784", as_frame=False)
    return (mnist,)


@app.cell
def _(mnist):
    X, y = mnist.data, mnist.target
    X
    return X, y


@app.cell
def _(y):
    y
    return


@app.cell
def _(X):
    some_digit = X[0]
    return (some_digit,)


@app.cell
def _(X, plt):
    def plot_digit(image_data):
        image = image_data.reshape(28, 28)
        plt.imshow(image, cmap="binary")
        plt.axis("off")

    plt.figure(figsize=(9, 9))

    for _idx, _image_data in enumerate(X[:100]):
        plt.subplot(10, 10, _idx + 1)
        plot_digit(_image_data)
    return (plot_digit,)


@app.cell
def _(X, y):
    X_train, X_test, y_train, y_test = X[:60000], X[60000:], y[:60000], y[60000:]
    return X_test, X_train, y_test, y_train


@app.cell
def _(y_test, y_train):
    y_train_5 = y_train == "5"
    y_test_5 = y_test == "5"
    return (y_train_5,)


@app.cell
def _(X_train, y_train_5):
    from sklearn.linear_model import SGDClassifier

    sdg_clf = SGDClassifier(random_state=42)
    sdg_clf.fit(X_train, y_train_5)
    return SGDClassifier, sdg_clf


@app.cell
def _(X_train, sdg_clf, y_train_5):
    from sklearn.model_selection import cross_val_score

    cross_val_score(sdg_clf, X_train, y_train_5, cv=5, scoring="accuracy")
    return (cross_val_score,)


@app.cell
def _(X_train, cross_val_score, y_train_5):
    from sklearn.dummy import DummyClassifier

    dummy_clf = DummyClassifier()
    dummy_clf.fit(X_train, y_train_5)
    cross_val_score(dummy_clf, X_train, y_train_5, cv=5, scoring="accuracy")
    return


@app.cell
def _(X_train, sdg_clf, y_train_5):
    from sklearn.model_selection import StratifiedKFold
    from sklearn.base import clone

    skfolds = StratifiedKFold(n_splits=3)

    for train_index, test_index in skfolds.split(X_train, y_train_5):
        clone_clf = clone(sdg_clf)
        X_train_folds = X_train[train_index]
        y_train_folds = y_train_5[train_index]
        X_test_fold = X_train[test_index]
        y_test_fold = y_train_5[test_index]

        clone_clf.fit(X_train_folds, y_train_folds)
        y_pred = clone_clf.predict(X_test_fold)
        n_correct = sum(y_pred == y_test_fold)
        print(n_correct / len(y_pred))
    return


@app.cell
def _(X_train, sdg_clf, y_train_5):
    from sklearn.model_selection import cross_val_predict

    y_train_pred_cv = cross_val_predict(sdg_clf, X_train, y_train_5, cv=3)
    return cross_val_predict, y_train_pred_cv


@app.cell
def _(y_train_5, y_train_pred_cv):
    from sklearn.metrics import confusion_matrix

    cm = confusion_matrix(y_train_5, y_train_pred_cv)
    cm
    return (confusion_matrix,)


@app.cell
def _(confusion_matrix, y_train_5):
    y_train_perfect_predictions = y_train_5
    confusion_matrix(y_train_5, y_train_perfect_predictions)
    return


@app.cell
def _(y_train_5, y_train_pred_cv):
    from sklearn.metrics import precision_score, recall_score

    precision_score(y_train_5, y_train_pred_cv)
    return precision_score, recall_score


@app.cell
def _(recall_score, y_train_5, y_train_pred_cv):
    recall_score(y_train_5, y_train_pred_cv)
    return


@app.cell
def _(y_train_5, y_train_pred_cv):
    from sklearn.metrics import f1_score

    f1_score(y_train_5, y_train_pred_cv)
    return (f1_score,)


@app.cell
def _(sdg_clf, some_digit):
    y_scores = sdg_clf.decision_function([some_digit])
    y_scores
    return (y_scores,)


@app.cell
def _(y_scores):
    _threshold = 0
    _y_some_digit_pred = y_scores > _threshold
    _y_some_digit_pred
    return


@app.cell
def _(y_scores):
    _threshold = 3000
    _y_some_digit_pred = y_scores > _threshold
    _y_some_digit_pred
    return


@app.cell
def _(X_train, cross_val_predict, sdg_clf, y_train_5):
    y_scores_cv = cross_val_predict(sdg_clf, X_train, y_train_5, cv=3, method="decision_function")
    return (y_scores_cv,)


@app.cell
def _(plt, y_scores_cv, y_train_5):
    from sklearn.metrics import precision_recall_curve

    _threshold = 3000
    precisions, recalls, thresholds_prc = precision_recall_curve(y_train_5, y_scores_cv)

    plt.figure(figsize=(8, 4))
    plt.plot(thresholds_prc, precisions[:-1], "b--", label="Precision", linewidth=2)
    plt.plot(thresholds_prc, recalls[:-1], "g-", label="Recall", linewidth=2)
    plt.vlines(_threshold, 0, 1.0, "k", "dotted", label="threshold")

    # extra code – this section just beautifies Figure 3–5
    _idx = (thresholds_prc >= _threshold).argmax()  # first index ≥ threshold
    plt.plot(thresholds_prc[_idx], precisions[_idx], "bo")
    plt.plot(thresholds_prc[_idx], recalls[_idx], "go")
    plt.axis([-50000, 50000, 0, 1])
    plt.grid()
    plt.xlabel("Threshold")
    plt.legend(loc="center right")
    plt.show()
    return precision_recall_curve, precisions, recalls, thresholds_prc


@app.cell
def _(precisions, thresholds_prc):
    idx_for_90_precision = (precisions >= 0.90).argmax()
    threshold_for_90_precision = thresholds_prc[idx_for_90_precision]
    threshold_for_90_precision
    return (threshold_for_90_precision,)


@app.cell
def _(threshold_for_90_precision, y_scores_cv):
    y_train_pred_90 = y_scores_cv >= threshold_for_90_precision
    return (y_train_pred_90,)


@app.cell
def _(precision_score, y_train_5, y_train_pred_90):
    precision_score(y_train_5, y_train_pred_90)
    return


@app.cell
def _(recall_score, y_train_5, y_train_pred_90):
    recall_score(y_train_5, y_train_pred_90)
    return


@app.cell
def _(y_scores, y_train_5):
    from sklearn.metrics import roc_curve

    fpr, tpr, thresholds = roc_curve(y_train_5, y_scores)
    return fpr, thresholds, tpr


@app.cell
def _(fpr, plt, threshold_for_90_precision, thresholds, tpr):
    from matplotlib import patches  # extra code – for the curved arrow

    idx_for_threshold_at_90 = (thresholds <= threshold_for_90_precision).argmax()
    tpr_90, fpr_90 = tpr[idx_for_threshold_at_90], fpr[idx_for_threshold_at_90]

    plt.figure(figsize=(6, 5))  # extra code – not needed, just formatting
    plt.plot(fpr, tpr, linewidth=2, label="ROC curve")
    plt.plot([0, 1], [0, 1], "k:", label="Random classifier's ROC curve")
    plt.plot([fpr_90], [tpr_90], "ko", label="Threshold for 90% precision")

    # extra code – just beautifies Figure 3–7
    plt.gca().add_patch(
        patches.FancyArrowPatch(
            (0.20, 0.89),
            (0.07, 0.70),
            connectionstyle="arc3,rad=.4",
            arrowstyle="Simple, tail_width=1.5, head_width=8, head_length=10",
            color="#444444",
        )
    )
    plt.text(0.12, 0.71, "Higher\nthreshold", color="#333333")
    plt.xlabel("False Positive Rate (Fall-Out)")
    plt.ylabel("True Positive Rate (Recall)")
    plt.grid()
    plt.axis([0, 1, 0, 1])
    plt.legend(loc="lower right", fontsize=13)

    plt.show()
    return


@app.cell
def _(y_scores, y_train_5):
    from sklearn.metrics import roc_auc_score

    roc_auc_score(y_train_5, y_scores)
    return (roc_auc_score,)


@app.cell
def _():
    from sklearn.ensemble import RandomForestClassifier

    forest_clf = RandomForestClassifier(random_state=42)
    return (forest_clf,)


@app.cell
def _(X_train, cross_val_predict, forest_clf, y_train_5):
    y_probas_forest = cross_val_predict(
        forest_clf, X_train, y_train_5, cv=3, method="predict_proba"
    )
    return (y_probas_forest,)


@app.cell
def _(y_probas_forest):
    y_probas_forest[:3]
    return


@app.cell
def _(precision_recall_curve, y_probas_forest, y_train_5):
    y_scores_forest = y_probas_forest[:, 1]
    precisions_forest, recalls_forest, _thresholds_forest = precision_recall_curve(
        y_train_5, y_scores_forest
    )
    return precisions_forest, recalls_forest, y_scores_forest


@app.cell
def _(plt, precisions, precisions_forest, recalls, recalls_forest):
    plt.figure(figsize=(6, 5))  # extra code – not needed, just formatting

    plt.plot(recalls_forest, precisions_forest, "b-", linewidth=2, label="Random Forest")
    plt.plot(recalls, precisions, "--", linewidth=2, label="SGD")

    # extra code – just beautifies Figure 3–8
    plt.xlabel("Recall")
    plt.ylabel("Precision")
    plt.axis([0, 1, 0, 1])
    plt.grid()
    plt.legend(loc="lower left")

    plt.show()
    return


@app.cell
def _(f1_score, y_probas_forest, y_train_5):
    y_train_pred_forest = y_probas_forest[:, 1] >= 0.5
    f1_score(y_train_5, y_train_pred_forest)
    return


@app.cell
def _(roc_auc_score, y_scores_forest, y_train_5):
    roc_auc_score(y_train_5, y_scores_forest)
    return


@app.cell
def _(X_train, y_train):
    from sklearn.svm import SVC

    svm_clf = SVC(random_state=42)
    svm_clf.fit(X_train[:2000], y_train[:2000])
    return SVC, svm_clf


@app.cell
def _(some_digit, svm_clf):
    svm_clf.decision_function([some_digit])
    return


@app.cell
def _(svm_clf):
    svm_clf.classes_
    return


@app.cell
def _(SVC, X_train, y_train):
    from sklearn.multiclass import OneVsRestClassifier

    ovr_clf = OneVsRestClassifier(SVC(random_state=42))
    ovr_clf.fit(X_train[:2000], y_train[:2000])
    return (ovr_clf,)


@app.cell
def _(ovr_clf):
    ovr_clf.classes_
    return


@app.cell
def _(ovr_clf, some_digit):
    ovr_clf.decision_function([some_digit])
    return


@app.cell
def _(SGDClassifier, X_train, y_train):
    sgd_clf = SGDClassifier(random_state=42)
    sgd_clf.fit(X_train, y_train)
    return (sgd_clf,)


@app.cell
def _(sgd_clf, some_digit):
    sgd_clf.predict([some_digit])
    return


@app.cell
def _(sgd_clf, some_digit):
    sgd_clf.decision_function([some_digit]).round()
    return


@app.cell
def _(X_train, cross_val_score, sdg_clf, y_train):
    cross_val_score(sdg_clf, X_train, y_train, cv=3, scoring="accuracy")
    return


@app.cell
def _(X_train, cross_val_score, sdg_clf, y_train):
    from sklearn.preprocessing import StandardScaler

    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train.astype("float64"))
    cross_val_score(sdg_clf, X_train_scaled, y_train, cv=3, scoring="accuracy")
    return (X_train_scaled,)


@app.cell
def _(X_train_scaled, cross_val_predict, plt, sdg_clf, y_train):
    from sklearn.metrics import ConfusionMatrixDisplay

    y_train_pred = cross_val_predict(sdg_clf, X_train_scaled, y_train, cv=3)
    ConfusionMatrixDisplay.from_predictions(y_train, y_train_pred)
    plt.show()
    return ConfusionMatrixDisplay, y_train_pred


@app.cell
def _(ConfusionMatrixDisplay, plt, y_train, y_train_pred):
    ConfusionMatrixDisplay.from_predictions(
        y_train, y_train_pred, normalize="true", values_format=".0%"
    )
    plt.show()
    return


@app.cell
def _(ConfusionMatrixDisplay, plt, y_train, y_train_pred):
    sample_weight = y_train_pred != y_train
    _fig, axs = plt.subplots(nrows=1, ncols=2, figsize=(9, 4))
    plt.rc("font", size=10)
    ConfusionMatrixDisplay.from_predictions(
        y_train,
        y_train_pred,
        ax=axs[0],
        sample_weight=sample_weight,
        normalize="true",
        values_format=".0%",
    )
    axs[0].set_title("Errors normalized by row")
    ConfusionMatrixDisplay.from_predictions(
        y_train,
        y_train_pred,
        ax=axs[1],
        sample_weight=sample_weight,
        normalize="pred",
        values_format=".0%",
    )
    axs[1].set_title("Errors normalized by column")

    plt.show()
    plt.rc("font", size=14)  # make fonts great again
    return


@app.cell
def _(X_train, y_train, y_train_pred):
    cl_a, cl_b = "0", "8"
    X_aa = X_train[(y_train == cl_a) & (y_train_pred == cl_a)]
    X_ab = X_train[(y_train == cl_a) & (y_train_pred == cl_b)]
    X_ba = X_train[(y_train == cl_b) & (y_train_pred == cl_a)]
    X_bb = X_train[(y_train == cl_b) & (y_train_pred == cl_b)]
    return X_aa, X_ab, X_ba, X_bb, cl_a, cl_b


@app.cell
def _(X_aa, X_ab, X_ba, X_bb, cl_a, cl_b, plt):
    # extra code – this cell generates Figure 3–11
    size = 5
    pad = 0.2
    plt.figure(figsize=(size, size))
    for images, (label_col, label_row) in [
        (X_ba, (0, 0)),
        (X_bb, (1, 0)),
        (X_aa, (0, 1)),
        (X_ab, (1, 1)),
    ]:
        for idx, image_data in enumerate(images[: size * size]):
            _x = idx % size + label_col * (size + pad)
            _y = idx // size + label_row * (size + pad)
            plt.imshow(
                image_data.reshape(28, 28),
                cmap="binary",
                extent=(_x, _x + 1, _y, _y + 1),
            )
    plt.xticks([size / 2, size + pad + size / 2], [str(cl_a), str(cl_b)])
    plt.yticks([size / 2, size + pad + size / 2], [str(cl_b), str(cl_a)])
    plt.plot([size + pad / 2, size + pad / 2], [0, 2 * size + pad], "k:")
    plt.plot([0, 2 * size + pad], [size + pad / 2, size + pad / 2], "k:")
    plt.axis([0, 2 * size + pad, 0, 2 * size + pad])
    plt.xlabel("Predicted label")
    plt.ylabel("True label")

    plt.show()
    return


@app.cell
def _(np, y_train):
    y_train_large = y_train >= "7"
    y_train_odd = y_train.astype("int8") % 2 == 1
    y_multilabel = np.c_[y_train_large, y_train_odd]
    return (y_multilabel,)


@app.cell
def _(X_train, y_multilabel):
    from sklearn.neighbors import KNeighborsClassifier

    knn_clf = KNeighborsClassifier()
    knn_clf.fit(X_train, y_multilabel)
    return (knn_clf,)


@app.cell
def _(knn_clf, some_digit):
    knn_clf.predict([some_digit])
    return


@app.cell
def _(X_train, cross_val_predict, f1_score, knn_clf, y_multilabel):
    y_train_knn_pred = cross_val_predict(knn_clf, X_train, y_multilabel, cv=3)
    f1_score(y_multilabel, y_train_knn_pred, average="macro")
    return


@app.cell
def _(SVC, X_train, y_multilabel):
    from sklearn.multioutput import ClassifierChain

    chain_clf = ClassifierChain(SVC(), cv=3, random_state=42)
    chain_clf.fit(X_train[:2000], y_multilabel[:2000])
    return (chain_clf,)


@app.cell
def _(chain_clf, some_digit):
    chain_clf.predict([some_digit])
    return


@app.cell
def _(X_test, X_train, np):
    rng = np.random.default_rng(seed=42)
    noise_train = rng.integers(0, 100, (len(X_train), 784))
    X_train_mod = X_train + noise_train
    noise_test = rng.integers(0, 100, (len(X_test), 784))
    X_test_mod = X_test + noise_test
    y_train_mod = X_train
    y_test_mod = X_test
    return X_test_mod, X_train_mod, y_test_mod, y_train_mod


@app.cell
def _(X_test_mod, plot_digit, plt, y_test_mod):
    plt.subplot(121)
    plot_digit(X_test_mod[0])
    plt.subplot(122)
    plot_digit(y_test_mod[0])
    return


@app.cell
def _(X_test_mod, X_train_mod, knn_clf, plot_digit, plt, y_train_mod):
    knn_clf.fit(X_train_mod, y_train_mod)
    clean_digit = knn_clf.predict([X_test_mod[0]])
    plot_digit(clean_digit)
    plt.show()
    return


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
