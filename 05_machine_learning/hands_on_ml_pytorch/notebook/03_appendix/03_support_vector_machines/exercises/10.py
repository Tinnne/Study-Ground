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


if __name__ == "__main__":
    app.run()
