import marimo

__generated_with = "0.23.9"
app = marimo.App()


@app.cell
def _():
    import time

    import numpy as np
    import pandas as pd
    import polars as pl

    return np, pd, pl, time


@app.cell
def _(np, pd):
    def create_data(filename="data.csv"):
        n = 1_000_000
        df = pd.DataFrame(
            {
                "id": np.arange(n),
                "group": np.random.choice(["A", "B", "C", "D"], n),
                "value": np.random.randn(n),
                "category": np.random.choice(["X", "Y", "Z"], n),
            }
        )
        df.to_csv(filename, index=False)

    create_data()


@app.cell
def _(pd, time):
    def benchmark_pandas(filename):
        start = time.perf_counter()

        # Load
        df = pd.read_csv(filename)

        # Filter and Aggregate
        (df[df["value"] > 0].groupby("group").agg({"value": "mean"}))

        end = time.perf_counter()
        return end - start

    return (benchmark_pandas,)


@app.cell
def _(pl, time):
    def benchmark_polars_eager(filename):
        start = time.perf_counter()
        df = pl.read_csv(filename)

        (df.filter(pl.col("value") > 0).group_by("group").agg(pl.col("value").mean()))

        end = time.perf_counter()
        return end - start

    return (benchmark_polars_eager,)


@app.cell
def _(pl, time):
    def benchmark_polars_lazy(filename):
        start = time.perf_counter()

        query = (
            pl.scan_csv(filename)
            .filter(pl.col("value") > 0)
            .group_by("group")
            .agg(pl.col("value").mean())
        )

        query.collect()

        end = time.perf_counter()
        return end - start

    return (benchmark_polars_lazy,)


@app.cell
def _(benchmark_pandas, benchmark_polars_eager, benchmark_polars_lazy):
    t_pandas = benchmark_pandas("data.csv")
    t_polars_e = benchmark_polars_eager("data.csv")
    t_polars_l = benchmark_polars_lazy("data.csv")

    print(f"Pandas Time:       {t_pandas:.4f}s")
    print(
        f"Polars (Eager):    {t_polars_e:.4f}s  ({t_pandas / t_polars_e:.1f}x faster)"
    )
    print(
        f"Polars (Lazy):     {t_polars_l:.4f}s  ({t_pandas / t_polars_l:.1f}x faster)"
    )


if __name__ == "__main__":
    app.run()
