import marimo

__generated_with = "0.23.9"
app = marimo.App()


@app.cell
def _():
    import polars as pl

    return (pl,)


@app.cell
def _(pl):
    q1 = (
        pl.scan_csv("iris/iris.csv")
        .filter(pl.col("sepal_length") > 5)
        .group_by("species")
        .agg(pl.col("sepal_width").mean())
    )
    df = q1.collect(engine="streaming")
    df
    return


@app.cell
def _(pl):
    q2 = (
        pl.scan_csv("iris/iris.csv")
        .filter(pl.col("sepal_length") > 5)
        .group_by("species")
        .agg(
            mean_width=pl.col("sepal_width").mean(),
            mean_width2=pl.col("sepal_width").sum() / pl.col("sepal_length").count(),
        )
        .explain()
    )
    print(q2)
    return


@app.cell
def _(pl):
    q3 = (
        pl.scan_csv("iris/iris.csv")
        .filter(pl.col("sepal_length") > 5)
        .group_by("species")
        .agg(
            mean_width=pl.col("sepal_width").mean(),
            mean_width2=pl.col("sepal_width").sum() / pl.col("sepal_length").count(),
        )
        .show_graph(plan_stage="physical", engine="streaming")
    )
    q3
    return


if __name__ == "__main__":
    app.run()
