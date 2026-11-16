import marimo

__generated_with = "0.25.2"
app = marimo.App()


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # 9. Linear SVM Comparison
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    1. Train a Linear SVC on a linearly separable dataset.
    2. Then train an SVC and a SGDClassifier on the same dataset.
    3. See if you can get them to produce roughly the same model.
    """)
    return


@app.cell
def _():
    from sklearn.datasets import load_iris

    from sklearn.model_selection import train_test_split
    from sklearn.preprocessing import StandardScaler

    from sklearn.linear_model import SGDClassifier
    from sklearn.svm import SVC, LinearSVC

    SEED = 42
    return LinearSVC, SEED, SGDClassifier, SVC, StandardScaler, load_iris


@app.cell
def _(load_iris):
    iris = load_iris(as_frame=True)
    X_iris = iris.data[["petal length (cm)", "petal width (cm)"]].values
    y_iris = iris.target

    setosa_or_versicolor = (y_iris == 0) | (y_iris == 1)
    X_iris = X_iris[setosa_or_versicolor]
    y_iris = y_iris[setosa_or_versicolor]
    return X_iris, y_iris


@app.cell
def _(StandardScaler, X_iris):
    # Xtr, Xte, ytr, yte = train_test_split(X_iris, y_iris, stratify=y_iris, test_size=0.2, random_state=SEED)
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X_iris)
    return X_scaled, scaler


@app.cell
def _(LinearSVC, SEED, SGDClassifier, SVC, X_scaled, y_iris):
    C = 5
    alpha = 0.05

    lin_clf = LinearSVC(random_state=SEED).fit(X_scaled, y_iris)
    svm_clf = SVC(kernel="linear", random_state=SEED).fit(X_scaled, y_iris)
    sgd_clf = SGDClassifier(random_state=SEED, alpha=alpha).fit(X_scaled, y_iris)
    return lin_clf, sgd_clf, svm_clf


@app.cell
def _(X_scaled, lin_clf, sgd_clf, svm_clf, y_iris):
    print(f"Linear SVM: {lin_clf.score(X_scaled, y_iris):.2%}")
    print(f"SVM: {svm_clf.score(X_scaled, y_iris):.2%}")
    print(f"SGD: {sgd_clf.score(X_scaled, y_iris):.2%}")
    return


@app.cell
def _(X_iris, lin_clf, scaler, sgd_clf, svm_clf, y_iris):
    import matplotlib.pyplot as plt

    def compute_decision_boundary(model):
        w = -model.coef_[0, 0] / model.coef_[0, 1]
        b = -model.intercept_[0] / model.coef_[0, 1]
        return scaler.inverse_transform([[-10, -10 * w + b], [10, 10 * w + b]])

    lin_line = compute_decision_boundary(lin_clf)
    svc_line = compute_decision_boundary(svm_clf)
    sgd_line = compute_decision_boundary(sgd_clf)

    # Plot all three decision boundaries
    plt.figure(figsize=(11, 4))
    plt.plot(lin_line[:, 0], lin_line[:, 1], "k:", label="LinearSVC")
    plt.plot(svc_line[:, 0], svc_line[:, 1], "b--", linewidth=2, label="SVC")
    plt.plot(sgd_line[:, 0], sgd_line[:, 1], "r-", label="SGDClassifier")
    plt.plot(X_iris[:, 0][y_iris==1], X_iris[:, 1][y_iris==1], "bs") # label="Iris versicolor"
    plt.plot(X_iris[:, 0][y_iris==0], X_iris[:, 1][y_iris==0], "yo") # label="Iris setosa"
    plt.xlabel("Petal length")
    plt.ylabel("Petal width")
    plt.legend(loc="upper center")
    plt.axis([0, 5.5, 0, 2])
    plt.grid()

    plt.show()
    return


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
