import marimo

__generated_with = "0.23.9"
app = marimo.App()


@app.cell
def _():
    nums = [1, 3, 5, 3]
    result = {index: num for index, num in enumerate(nums)}
    result
    return (result,)


@app.cell
def _(result):
    if 3 in result.values():
        print(result[2])
    return


if __name__ == "__main__":
    app.run()
