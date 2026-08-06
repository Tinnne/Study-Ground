import marimo

__generated_with = "0.23.9"
app = marimo.App()


@app.cell
def _():
    import polars as pl
    from datetime import datetime

    return datetime, pl


@app.cell
def _(datetime, pl):
    list_df = pl.DataFrame(
        {
            "names": [
                ["Anne", "Averill", "Adams"],
                ["Brandon", "Brooke", "Borden", "Branson"],
                ["Camila", "Campbell"],
                ["Dennis", "Doyle"],
            ],
            "children_ages": [
                [5, 7],
                [],
                [],
                [8, 11, 18],
            ],
            "medical_appointments": [
                [],
                [],
                [],
                [datetime(2022, 5, 22, 16, 30)],
            ],
        }
    )
    list_df
    return


@app.cell
def _(pl):
    array_df = pl.DataFrame(
        {
            "bit_flags": [
                [True, True, True, True, False],
                [False, True, True, True, True],
            ],
            "tic_tac_toe": [
                [
                    [" ", "x", "o"],
                    [" ", "x", " "],
                    ["o", "x", " "],
                ],
                [
                    ["o", "x", "x"],
                    [" ", "o", "x"],
                    [" ", " ", "o"],
                ],
            ],
        },
        schema={
            "bit_flags": pl.Array(pl.Boolean, 5),
            "tic_tac_toe": pl.Array(pl.String, (3, 3)),
        },
    )
    array_df
    return


@app.cell
def _(pl):
    import numpy as np

    array = np.arange(0, 120).reshape((5, 2, 3, 4))
    pl.Series(array)
    return


@app.cell
def _(pl):
    weather = pl.DataFrame(
        {
            "station": [f"Station {idx}" for idx in range(1, 6)],
            "temperatures": [
                "20 5 5 E1 7 13 19 9 6 20",
                "18 8 16 11 23 E2 8 E2 E2 E2 90 70 40",
                "19 24 E9 16 6 12 10 22",
                "E2 E0 15 7 8 10 E1 24 17 13 6",
                "14 8 E0 16 22 24 E1",
            ],
        }
    )
    weather
    return (weather,)


@app.cell
def _(pl, weather):
    weather_list = weather.with_columns(
        pl.col("temperatures").str.split(" ")
    )
    weather_list
    return (weather_list,)


@app.cell
def _(weather_list):
    weather_list.explode("temperatures", empty_as_null=False)
    return


@app.cell
def _(pl, weather_list):
    result = weather_list.with_columns(
        pl.col("temperatures").list.head(3).alias("head"),
        pl.col("temperatures").list.tail(3).alias("tail"),
        pl.col("temperatures").list.slice(-3, 2).alias("two_next_to_last"),
    )
    result
    return


if __name__ == "__main__":
    app.run()
