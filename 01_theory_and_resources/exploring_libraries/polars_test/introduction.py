import marimo

__generated_with = "0.23.9"
app = marimo.App()


@app.cell
def _():
    import datetime as dt
    import polars as pl

    return dt, pl


@app.cell
def _(dt, pl):
    df = pl.DataFrame(
        {
            "name": ["Alice Archer", "Ben Brown", "Chloe Cooper", "Daniel Donovan"],
            "birthdate": [
                dt.date(1997, 1, 10),
                dt.date(1985, 2, 15),
                dt.date(1983, 3, 22),
                dt.date(1981, 4, 30),
            ],
            "weight": [57.9, 72.5, 53.6, 83.1],  # (kg)
            "height": [1.56, 1.77, 1.65, 1.75],  # (m)
        }
    )
    df
    return (df,)


@app.cell
def _(df):
    df.write_csv("data/output.csv")
    return


@app.cell
def _(pl):
    df_csv = pl.read_csv("data/output.csv")
    df_csv
    return


@app.cell
def _(df, pl):
    result = df.select(
        pl.col("name").alias("Name"),
        pl.col("birthdate").dt.year().alias("Birth Year"),
        (pl.col("weight") / pl.col("height") ** 2).round(2).alias("BMI")
    )
    result
    return


@app.cell
def _(df, pl):
    result2 = df.select(
        pl.col("name"),
        (pl.col("weight", "height") * 0.95).round(2).name.suffix(" - 5%"),
    )
    result2
    return


@app.cell
def _(df, pl):
    result3 = df.filter(pl.col("birthdate").dt.year() < 1990)
    result3
    return


@app.cell
def _(df, dt, pl):
    result4 = df.filter(
        pl.col("birthdate").is_between(dt.date(1982, 12, 31), dt.date(1996, 1, 1)),
        pl.col("height") > 1.7
    )
    result4
    return


@app.cell
def _(df, pl):
    result5 = df.group_by(
        (pl.col("birthdate").dt.year() // 10 *10).alias("decade"),
        maintain_order=True
    ).len()
    result5
    return


@app.cell
def _(df, pl):
    result6 = df.group_by(
        (pl.col("birthdate").dt.year() // 10 * 10).alias("decade"),
        maintain_order=True
    ).agg(
        pl.len().alias("sample_size"),
        pl.col("weight").mean().round(2).alias("avg_weight"),
        pl.col("height").max().alias("tallest")
    )
    result6
    return


@app.cell
def _(df, pl):
    result7 = (
        df.with_columns(
            (pl.col("birthdate").dt.year() // 10 * 10).alias("decade"),
            pl.col("name").str.split(by=" ").list.first()
        )
        .select(
            pl.all().exclude("birthdate")
        )
        .group_by(
            pl.col("decade"),
            maintain_order=True
        )
        .agg(
            pl.col("name"),
            pl.col("weight", "height").mean().round(2).name.prefix("avg_")
        )
    )
    result7
    return


@app.cell
def _(df, pl):
    df2 = pl.DataFrame(
        {
            "name": ["Ben Brown", "Daniel Donovan", "Alice Archer", "Chloe Cooper"],
            "parent": [True, False, False, False],
            "siblings": [1, 2, 3, 4],
        }
    )

    df.join(df2, on="name", how="left")
    return


@app.cell
def _(df, dt, pl):
    df3 = pl.DataFrame(
        {
            "name": ["Ethan Edwards", "Fiona Foster", "Grace Gibson", "Henry Harris"],
            "birthdate": [
                dt.date(1977, 5, 10),
                dt.date(1975, 6, 23),
                dt.date(1973, 7, 22),
                dt.date(1971, 8, 3),
            ],
            "weight": [67.9, 72.5, 57.6, 93.1],  # (kg)
            "height": [1.76, 1.6, 1.66, 1.8],  # (m)
        }
    )

    pl.concat([df, df3], how="vertical")
    return


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
