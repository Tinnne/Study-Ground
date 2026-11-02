import marimo

__generated_with = "0.24.0"
app = marimo.App()


@app.cell
def _():
    from hash_table.hash_distribution import plot, distribute  # noqa: PLC0415
    from string import printable  # noqa: PLC0415

    return distribute, plot, printable


@app.cell
def _(distribute, plot, printable):
    plot(distribute(printable, num_containers=2))


@app.cell
def _(distribute, plot, printable):
    plot(distribute(printable, num_containers=5))


@app.cell
def _(distribute, plot, printable):
    plot(distribute(printable, num_containers=25))


if __name__ == "__main__":
    app.run()
