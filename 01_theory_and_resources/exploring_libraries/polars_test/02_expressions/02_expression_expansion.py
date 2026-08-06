import marimo

__generated_with = "0.23.9"
app = marimo.App()


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Expression Expansion
    """)
    return


@app.cell
def _():
    import polars as pl

    return (pl,)


@app.cell
def _(pl):
    df = pl.DataFrame(
        {
            "ticker": ["AAPL", "NVDA", "MSFT", "GOOG", "AMZN"],
            "company_name": ["Apple", "NVIDIA", "Microsoft", "Alphabet (Google)", "Amazon"],
            "price": [229.9, 138.93, 420.56, 166.41, 188.4],
            "day_high": [231.31, 139.6, 424.04, 167.62, 189.83],
            "day_low": [228.6, 136.3, 417.52, 164.78, 188.44],
            "year_high": [237.23, 140.76, 468.35, 193.31, 201.2],
            "year_low": [164.08, 39.23, 324.39, 121.46, 118.35],
        }
    )
    df
    return (df,)


@app.cell
def _(df, pl):
    eur_usd_rate = 1.09

    col_name = df.with_columns(
        (
            pl.col(
                "price",
                "day_high",
                "day_low",
                "year_high",
                "year_low"
            )
            / eur_usd_rate
        ).round(2)
    )
    col_name
    return (eur_usd_rate,)


@app.cell
def _(df, eur_usd_rate, pl):
    data_type = df.with_columns((pl.col(pl.Float64) / eur_usd_rate).round(2))
    data_type
    return


@app.cell
def _(df, pl):
    pattern_match = df.select(pl.col("ticker", "^.*_high$", "^.*_low$"))
    pattern_match
    return


@app.cell
def _(df, pl):
    all = df.select(pl.all())
    all
    return


@app.cell
def _(df, pl):
    exclude = df.select(pl.all().exclude("^day_.*$"))
    exclude
    return


@app.cell
def _(df, pl):
    exclude2 = df.select(pl.col(pl.Float64).exclude("^day_.*$"))
    exclude2
    return


@app.cell
def _(df, eur_usd_rate, pl):
    from polars.exceptions import DuplicateError
    gbp_usd_rate = 1.31

    try:
        df.select(
            pl.col("price")/ gbp_usd_rate,
            pl.col("price")/ eur_usd_rate,
        )
    except DuplicateError as e:
        print("DuplicateError:", e)
    return (gbp_usd_rate,)


@app.cell
def _(df, eur_usd_rate, gbp_usd_rate, pl):
    alias = df.select(
        pl.col("price").alias("price (USD)"),
        (pl.col("price")/ gbp_usd_rate).alias("price (GBP)"),
        (pl.col("price")/ eur_usd_rate).alias("price (EUR)"),
    )
    alias
    return


@app.cell
def _(df, eur_usd_rate, gbp_usd_rate, pl):
    prefix_suffix = df.select(
        (pl.col("^year_.*$") / eur_usd_rate).name.prefix("in_eur_"),
        (pl.col("day_high", "day_low") / gbp_usd_rate).name.suffix("_gbp"),
    )
    prefix_suffix
    return


@app.cell
def _(df, pl):
    dynamic_name = df.select(pl.all().name.map(str.title))
    dynamic_name
    return


@app.cell
def _(df, pl):
    def amplitude_expressions(time_periods):
        for tp in time_periods:
            yield (pl.col(f"{tp}_high") - pl.col(f"{tp}_low"))\
                    .round(2).alias(f"{tp}_amplitude")

    expr_gen = df.with_columns(amplitude_expressions(["day", "year"]))
    expr_gen
    return


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
