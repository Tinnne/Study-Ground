import marimo

__generated_with = "0.23.9"
app = marimo.App()


@app.cell
def _():
    import polars as pl

    return (pl,)


@app.cell
def _(pl):
    s = pl.Series("ints", [1, 2, 3, 4, 5])
    s
    return


@app.cell
def _(pl):
    s1 = pl.Series("ints", [1, 2, 3, 4, 5])
    s2 = pl.Series("uints", [1, 2, 3, 4, 5], dtype=pl.UInt64)
    print(s1.dtype, s2.dtype)
    return


@app.cell
def _(pl):
    from datetime import date

    df = pl.DataFrame(
        {
            "name": ["Alice Archer", "Ben Brown", "Chloe Cooper", "Daniel Donovan"],
            "birthdate": [
                date(1997, 1, 10),
                date(1985, 2, 15),
                date(1983, 3, 22),
                date(1981, 4, 30),
            ],
            "weight": [57.9, 72.5, 53.6, 83.1],  # (kg)
            "height": [1.56, 1.77, 1.65, 1.75],  # (m)
        }
    )

    df
    return (df,)


@app.cell
def _(df):
    df.head(3)
    return


@app.cell
def _(df):
    df.sample(2)
    return


@app.cell
def _(df):
    df.glimpse()
    return


@app.cell
def _(df):
    df.describe()
    return


@app.cell
def _(df):
    df.schema
    return


@app.cell
def _(pl):
    df2 = pl.DataFrame(
        {
            "name": ["Alice", "Ben", "Chloe", "Daniel"],
            "age": [27, 39, 41, 43],
        },
        schema={"name": None, "age": pl.UInt8},
    )
    df2
    return


@app.cell
def _(pl):
    df3 = pl.DataFrame(
        {
            "name": ["Alice", "Ben", "Chloe", "Daniel"],
            "age": [27, 39, 41, 43],
        },
        schema_overrides={"age": pl.UInt8},
    )
    df3
    return


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
