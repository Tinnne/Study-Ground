import marimo

__generated_with = "0.24.0"
app = marimo.App()


@app.function
def hash_function(key):
    return sum(id * ord(char) for id, char in enumerate(repr(key), start=1))


@app.cell
def _():
    hash_function("austinkane" * 10_000_000)


@app.cell
def _():

    return


if __name__ == "__main__":
    app.run()
