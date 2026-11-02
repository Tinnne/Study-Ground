import marimo

__generated_with = "0.24.0"
app = marimo.App()


@app.cell
def _():
    from hash_table.hash_distribution import plot, distribute  # noqa: PLC0415
    from string import printable  # noqa: PLC0415

    return distribute, plot, printable


@app.function
def hash_function(key):
    return sum(id * ord(char) for id, char in enumerate(repr(key).lstrip("'"), start=1))


@app.cell
def _():
    hash_function("austinkane")


@app.cell
def _(distribute, plot, printable):
    plot(distribute(printable, 10, hash_function))


@app.cell
def _():
    import sys  # noqa: PLC0415

    sys.hash_info.algorithm


if __name__ == "__main__":
    app.run()
