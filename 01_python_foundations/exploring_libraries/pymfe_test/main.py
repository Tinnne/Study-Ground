import marimo

__generated_with = "0.25.2"
app = marimo.App()


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # PyMFE - Python Meta-Feature Extractor
    """)
    return


@app.cell
def _():
    from sklearn.datasets import load_iris
    from pymfe.mfe import MFE
    import pandas as pd

    return MFE, load_iris, pd


@app.cell
def _(load_iris):
    data = load_iris()
    y = data.target
    X = data.data
    return X, y


@app.cell
def _(MFE, X, pd, y):
    # Extract default measures
    _mfe = MFE()
    _mfe.fit(X, y)
    _ft = _mfe.extract()
    pd.DataFrame(_ft).T
    return


@app.cell
def _(MFE, X, pd, y):
    # Extract general, statistical and information-theoretic measures
    _mfe = MFE(groups=["general", "statistical", "info-theory"])
    _mfe.fit(X, y)
    _ft = _mfe.extract()
    pd.DataFrame(_ft).T
    return


@app.cell
def _(MFE, X, pd, y):
    # Extract all available measures
    _mfe = MFE(groups="all")
    _mfe.fit(X, y)
    _ft = _mfe.extract()
    pd.DataFrame(_ft).T.to_csv("mfe.csv", index=False)
    pd.DataFrame(_ft).T
    return


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
