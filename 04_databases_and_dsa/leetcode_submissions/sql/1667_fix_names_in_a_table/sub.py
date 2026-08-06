import marimo

__generated_with = "0.23.9"
app = marimo.App()


@app.cell
def _():
    import pandas as pd

    df = pd.DataFrame({
        "user_id": [1, 2],
        "name": ["aLice", "bOB"]
    })
    df
    return (df,)


@app.cell
def _(df):
    df["name"] = df["name"].str.title()
    df
    return


if __name__ == "__main__":
    app.run()
