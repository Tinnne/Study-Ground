import marimo

__generated_with = "0.23.9"
app = marimo.App()


@app.cell
def _():
    import polars as pl

    return (pl,)


@app.cell
def _(pl):
    pl.col("weight") / (pl.col("height") ** 2)
    return


@app.cell
def _(pl):
    bmi_expr = pl.col("weight") / (pl.col("height") ** 2)
    bmi_expr
    return (bmi_expr,)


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
    return date, df


@app.cell
def _(bmi_expr, df):
    result = df.select(
        bmi=bmi_expr,
        avg_bmi=bmi_expr.mean(),
        std_bmi=bmi_expr.std(),
        ideal_max_bmi=25,
    )
    result
    return


@app.cell
def _(bmi_expr, df):
    result2 = df.select(dev=(bmi_expr - bmi_expr.mean()) / bmi_expr.std())
    result2
    return


@app.cell
def _(bmi_expr, df):
    result3 = df.with_columns(
        bmi=bmi_expr,
        avg_bmi=bmi_expr.mean(),
        std_bmi=bmi_expr.std(),
        ideal_max_bmi=25,
    )
    result3
    return


@app.cell
def _(date, df, pl):
    result4 = df.filter(
        pl.col("birthdate").is_between(date(1982, 12, 31), date(1996, 1, 1)),
        pl.col("height") > 1.7,
    )
    result4
    return


@app.cell
def _(df, pl):
    result5 = df.group_by(
        (pl.col("birthdate").dt.year() // 10 * 10).alias("decade"),
    ).agg(pl.col("name"))
    result5
    return


@app.cell
def _(df, pl):
    result6 = df.group_by(
        (pl.col("birthdate").dt.year() // 10 * 10).alias("decade"),
        (pl.col("height") < 1.7).alias("short?"),
    ).agg(pl.col("name"))
    result6
    return


@app.cell
def _(df, pl):
    result7 = df.group_by(
        (pl.col("birthdate").dt.year() // 10 * 10).alias("decade"),
        (pl.col("height") < 1.7).alias("short?"),
    ).agg(
        pl.len(),
        pl.col("height").max().alias("tallest"),
        pl.col("weight", "height").mean().name.prefix("avg_"),
    )
    result7
    return


@app.cell
def _(df, pl):
    expr110 = (pl.col(pl.Float64) * 1.1).name.suffix(" * 1.1")
    df.select(expr110)
    return


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
