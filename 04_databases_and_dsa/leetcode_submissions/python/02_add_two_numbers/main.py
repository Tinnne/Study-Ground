import marimo

__generated_with = "0.23.9"
app = marimo.App()


@app.cell
def _():
    l1 = [2, 4, 3]
    l2 = [3, 4, 5]
    l3 = []
    for i in range(0, len(l1)):
        l3.append(l1[i] + l2[i])
    l3
    return


if __name__ == "__main__":
    app.run()
