import marimo

__generated_with = "0.23.9"
app = marimo.App()


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Basic Operations
    """)
    return


@app.cell
def _():
    import numpy as np
    import polars as pl

    np.random.seed(42)
    return np, pl


@app.cell
def _(np, pl):
    df = pl.DataFrame(
        {
            "nrs": [1, 2, 3, None, 5],
            "names": ["foo", "ham", "spam", "egg", "spam"],
            "random": np.random.rand(5).tolist(),
            "groups": ["A", "A", "B", "A", "B"],
        }
    )
    df
    return (df,)


@app.cell
def _(df, pl):
    basic = df.select(
        pl.col("nrs"),
        (pl.col("nrs") + 5).alias("nrs + 5"),
        (pl.col("nrs") - 5).alias("nrs - 5"),
        (pl.col("nrs") * pl.col("random")).alias("nrs * random"),
        (pl.col("nrs") / pl.col("random")).alias("nrs / random"),
        (pl.col("nrs") ** 2).alias("nrs ** 2"),
        (pl.col("nrs") % 3).alias("nrs % 3"),
        (pl.col("nrs") // 3).alias("nrs // 3"),
    )
    basic
    return


@app.cell
def _(df, pl):
    compare = df.select(
        pl.col("nrs"),
        (pl.col("nrs") > 1).alias("nrs > 1"),
        (pl.col("nrs") >= 3).alias("nrs >= 3"),
        (pl.col("random") < 0.2).alias("random < 0.2"),
        (pl.col("random") <= 0.5).alias("random <= 0.5"),
        (pl.col("nrs") != 1).alias("nrs != 1"),
        (pl.col("nrs") == 1).alias("nrs == 1"),
    )
    compare
    return


@app.cell
def _(df, pl):
    bool1 = df.select(
        ((~pl.col("nrs").is_null()) & (pl.col("groups") == "A"))
        .alias("number not null and group A"),
        ((pl.col("random") < 0.5) | (pl.col("groups") == "B"))
        .alias("random < 0.5 or group b"),
    )
    bool1
    return


@app.cell
def _(df, pl):
    bool2 = df.select(
        (pl.col("nrs").is_null().not_().and_(pl.col("groups") == "A"))
        .alias("number not null and group A"),
        ((pl.col("random") < 0.5).or_(pl.col("groups") == "B"))
        .alias("random < 0.5 or group b"),
    )
    bool2
    return


@app.cell
def _(df, pl):
    bitwise = df.select(
        pl.col("nrs"),
        (pl.col("nrs") & 6).alias("nrs & 6"),
        (pl.col("nrs") | 6).alias("nrs | 6"),
        (~pl.col("nrs")).alias("not nrs"),
        (pl.col("nrs") ^ 6).alias("nrs ^ 6"),
    )
    bitwise
    return


@app.cell
def _(np, pl):
    long_df = pl.DataFrame({"numbers": np.random.randint(0, 100_000, 100_000).tolist()})

    unique = long_df.select(
        pl.col("numbers").n_unique().alias("n_unique"),
        pl.col("numbers").approx_n_unique().alias("aprox_n_unique")
    )
    unique
    return


@app.cell
def _(df, pl):
    value_counts = df.select(
        pl.col("names").value_counts().alias("value_counts")
    )
    value_counts
    return


@app.cell
def _(df, pl):
    value_counts2 = df.select(
        pl.col("names").unique().alias("unique"),
        pl.col("names").unique_counts().alias("count")
    )
    value_counts2
    return


@app.cell
def _(df, pl):
    conditionals = df.select(
        pl.col("nrs"),
        pl.when(pl.col("nrs") % 2 == 1)
        .then(3 * pl.col("nrs") + 1)
        .otherwise(pl.col("nrs") // 2)
        .alias("collatz")
    )
    conditionals
    return


@app.cell
def _(df, pl):
    conditionals2 = df.select(
        pl.col("nrs"),
        pl.when(pl.col("nrs") == 1).then(pl.col("nrs")*(7**5))
        .when(pl.col("nrs") == 2).then(100)
        .otherwise(pl.col("nrs"))
        .alias("rand_conditional")
    )
    conditionals2
    return


if __name__ == "__main__":
    app.run()
