import marimo

__generated_with = "0.23.16"
app = marimo.App()


@app.cell
def _(mo):
    mo.md(r"""
    # Linear Model
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Import Libraries
    """)
    return


@app.cell
def _():
    import numpy as np
    import pandas as pd
    import matplotlib.pyplot as plt
    from sklearn.linear_model import LinearRegression as LR

    return LR, np, pd, plt


@app.cell
def _(mo):
    mo.md(r"""
    ## Import Data
    """)
    return


@app.cell
def _(pd):
    data_root = "https://github.com/ageron/data/raw/main/"
    data = pd.read_csv(data_root + "lifesat/lifesat.csv")
    data.head()
    return (data,)


@app.cell
def _(mo):
    mo.md(r"""
    ## Set X and y values
    """)
    return


@app.cell
def _(data):
    X = data[["GDP per capita (USD)"]].values
    y = data["Life satisfaction"].values
    return X, y


@app.cell
def _(mo):
    mo.md(r"""
    ## Visualize Data
    """)
    return


@app.cell
def _(data, plt):
    data.plot(kind="scatter", grid=True, x="GDP per capita (USD)", y="Life satisfaction")
    plt.axis([23500, 60000, 5, 8])
    plt.title("Life Satisfaction Vs GDP per Capita (USD)")
    plt.show()
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Modeling
    """)
    return


@app.cell
def _(LR, X, y):
    model = LR()
    model.fit(X, y)
    print("Intercept:", model.intercept_)
    print("Coefficient:", model.coef_)
    Puerto_Rico_GDP = [[34_442.8]]
    print("Predicted life satisfaction in Puerto Rico:", model.predict(Puerto_Rico_GDP))
    return (model,)


@app.cell
def _(mo):
    mo.md(r"""
    ## Plot Model
    """)
    return


@app.cell
def _(data, model, np, plt):
    data.plot(
        kind="scatter",
        grid=True,
        x="GDP per capita (USD)",
        y="Life satisfaction",
        figsize=(10, 6),
    )
    xline = np.linspace(
        data["GDP per capita (USD)"].min(), data["GDP per capita (USD)"].max(), 100
    ).reshape(-1, 1)
    yline = model.predict(xline)
    plt.plot(xline, yline, color="red")
    plt.title("Life Satisfaction vs GDP per Capita (USD)")
    plt.show()
    return


if __name__ == "__main__":
    app.run()
