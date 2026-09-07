import marimo

__generated_with = "0.24.0"
app = marimo.App()


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Setup
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Initiate Virtual Environment
    > uv sync\
    > uv add marimo
    """)
    return


if __name__ == "__main__":
    app.run()
