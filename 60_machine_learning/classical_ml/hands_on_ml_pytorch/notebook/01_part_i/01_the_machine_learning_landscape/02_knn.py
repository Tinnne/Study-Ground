import marimo

__generated_with = "0.23.16"
app = marimo.App()


@app.cell
def _(mo):
    mo.md(r"""
    # K-Nearest Neighbors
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
    import pandas as pd
    import matplotlib.pyplot as plt
    from sklearn.neighbors import KNeighborsRegressor as KNNR

    return KNNR, pd, plt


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
    ## Set X and y Value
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
    data.plot(
        kind="scatter",
        grid=True,
        x="GDP per capita (USD)",
        y="Life satisfaction",
        figsize=(10, 6),
    )
    plt.axis([23500, 60000, 5, 8])
    plt.title("Life Satisfaction vs GDP per Capita (USD)")
    plt.show()
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Modeling
    """)
    return


@app.cell
def _(KNNR, X, y):
    model = KNNR()
    model.fit(X, y)
    print("Number of neighbors:", model.n_neighbors)
    Puerto_Rico_GDP = [[34_442.8]]
    print("Predicted life satisfaction in Puerto Rico:", model.predict(Puerto_Rico_GDP))
    return Puerto_Rico_GDP, model


@app.cell
def _(mo):
    mo.md(r"""
    ## Plot Model
    """)
    return


@app.cell
def _(Puerto_Rico_GDP, data, model, plt):
    ax = data.plot(
        kind="scatter",
        grid=True,
        x="GDP per capita (USD)",
        y="Life satisfaction",
        figsize=(10, 6),
        label="All Countries",
    )

    Puerto_Rico_Pred = model.predict(Puerto_Rico_GDP)
    ax.scatter(
        Puerto_Rico_GDP,
        Puerto_Rico_Pred,
        color="red",
        s=120,
        marker="X",
        label="Puerto Rico Prediction",
    )

    plt.title("Life Satisfaction vs GDP per Capita (USD)")
    plt.legend()
    plt.show()
    return


if __name__ == "__main__":
    app.run()
