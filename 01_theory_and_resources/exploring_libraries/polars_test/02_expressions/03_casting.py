import marimo

__generated_with = "0.23.9"
app = marimo.App()


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Casting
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
            "integers": [1, 2, 3],
            "big_integers": [10000002, 2, 30000003],
            "floats": [4.0, 5.8, -6.3],
        }
    )
    df
    return (df,)


@app.cell
def _(df, pl):
    cast = df.select(
        pl.col("integers").cast(pl.Float32).alias("integers_as_floats"),
        pl.col("floats").cast(pl.Int32).alias("floats_as_integers"),
    )
    cast
    return


@app.cell
def _(df, pl):
    print(f"Before downcasting: {df.estimated_size()} bytes")
    downcast = df.with_columns(
        pl.col("integers").cast(pl.Int16),
        pl.col("floats").cast(pl.Float32),
    )
    print(f"After downcasting: {downcast.estimated_size()} bytes")
    return


@app.cell
def _(df, pl):
    from polars.exceptions import InvalidOperationError
    try:
        big_to_small = df.select(pl.col("big_integers").cast(pl.Int8))
        print(big_to_small)
    except InvalidOperationError as err:
        print(err)
    return


@app.cell
def _(df, pl):
    big_to_small_strict = df.select(pl.col("big_integers").cast(pl.Int8, strict=False))
    big_to_small_strict
    return


@app.cell
def _(pl):
    df_string = pl.DataFrame(
        {
            "integers_as_strings": ["1", "2", "3"],
            "floats_as_strings": ["4.0", "5.8", "-6.3"],
            "floats": [4.0, 5.8, -6.3],
        }
    )

    str_to_num = df_string.select(
        pl.col("integers_as_strings").cast(pl.Int32),
        pl.col("floats_as_strings").cast(pl.Float64),
        pl.col("floats").cast(pl.String),
    )
    str_to_num
    return


@app.cell
def _(pl):
    df_bool = pl.DataFrame(
        {
            "integers": [-1, 0, 2, 3, 4],
            "floats": [0.0, 1.0, 2.0, 3.0, 4.0],
            "bools": [True, False, True, False, True],
        }
    )

    num_to_bool = df_bool.select(
        pl.col("integers").cast(pl.Boolean),
        pl.col("floats").cast(pl.Boolean),
        pl.col("bools").cast(pl.Int8),
    )
    num_to_bool
    return


@app.cell
def _(pl):
    from datetime import date, datetime, time

    df_date = pl.DataFrame(
        {
            "date": [
                date(1970, 1, 1),  # epoch
                date(1970, 1, 10),  # 9 days later
            ],
            "datetime": [
                datetime(1970, 1, 1, 0, 0, 0),  # epoch
                datetime(1970, 1, 1, 0, 1, 0),  # 1 minute later
            ],
            "time": [
                time(0, 0, 0),  # reference time
                time(0, 0, 1),  # 1 second later
            ],
        }
    )

    date_to_num = df_date.select(
        pl.col("date").cast(pl.Int64).alias("days_since_epoch"),
        pl.col("datetime").cast(pl.Int64).alias("us_since_epoch"),
        pl.col("time").cast(pl.Int64).alias("ns_since_midnight"),
    )
    date_to_num
    return (date,)


@app.cell
def _(date, pl):
    df_date2 = pl.DataFrame(
        {
            "date": [date(2022, 1, 1), date(2022, 1, 2)],
            "string": ["2022-01-01", "2022-01-02"],
        }
    )

    result = df_date2.select(
        pl.col("date").dt.to_string("%Y-%m-%d"),
        pl.col("string").str.to_datetime("%Y-%m-%d"),
    )
    result
    return


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
