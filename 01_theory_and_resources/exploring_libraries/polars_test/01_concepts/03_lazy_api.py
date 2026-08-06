import marimo

__generated_with = "0.23.9"
app = marimo.App()


@app.cell
def _():
    import polars as pl

    return (pl,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Eager API
    """)
    return


@app.cell
def _(pl):
    df = pl.read_csv("iris/iris.csv")
    df_small = df.filter(pl.col("sepal_length") > 5)
    df_agg = df_small.group_by("species").agg(pl.col("sepal_width").mean())
    df_agg
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Lazy API
    """)
    return


@app.cell
def _(pl):
    q = (
        pl.scan_csv("iris/iris.csv")
        .filter(pl.col("sepal_length") > 5)
        .group_by("species", maintain_order=True)
        .agg(avg_width=pl.col("sepal_width").mean().round(3))
        .sort("species", descending=True)
    )
    lazy_df = q.collect()
    lazy_df
    return (q,)


@app.cell
def _(q):
    print(q.explain())
    return


@app.cell
def _(pl):
    (pl.col(pl.Float64) * 1.1).name.suffix("*1.1")
    return


@app.cell
def _(pl):
    schema = pl.Schema(
        {
            "int_1": pl.Int16,
            "int_2": pl.Int32,
            "float_1": pl.Float64,
            "float_2": pl.Float64,
            "float_3": pl.Float64,
        }
    )

    print(
        pl.LazyFrame(schema=schema)
        .select((pl.col(pl.Float64) * 1.1).name.suffix("*1.1"))
        .explain()
    )
    return


if __name__ == "__main__":
    app.run()
