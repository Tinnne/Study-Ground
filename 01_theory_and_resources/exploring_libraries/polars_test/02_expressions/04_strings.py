import marimo

__generated_with = "0.23.9"
app = marimo.App()


@app.cell
def _():
    import polars as pl

    return (pl,)


@app.cell
def _(pl):
    df = pl.DataFrame(
        {
            "language": ["English", "Dutch", "Portuguese", "Finish"],
            "fruit": ["pear", "peer", "pêra", "päärynä"],
        }
    )
    df
    return (df,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Byte and Char Count
    """)
    return


@app.cell
def _(df, pl):
    df.with_columns(
        pl.col("fruit").str.len_bytes().alias("byte_count"),
        pl.col("fruit").str.len_chars().alias("letter_count")
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Parsing Strings
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Existence of Pattern
    """)
    return


@app.cell
def _(df, pl):
    df.select(
        pl.col("fruit"),
        pl.col("fruit").str.starts_with("p").alias("starts_with_p"),
        pl.col("fruit").str.contains("p..r").alias("p..r"),
        pl.col("fruit").str.contains("e+").alias("e+"),
        pl.col("fruit").str.ends_with("r").alias("ends_with_r"),
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Extract Pattern
    """)
    return


@app.cell
def _(pl):
    url_df = pl.DataFrame(
        {
            "urls": [
                "http://vote.com/ballon_dor?candidate=messi&ref=polars",
                "http://vote.com/ballon_dor?candidat=jorginho&ref=polars",
                "http://vote.com/ballon_dor?candidate=ronaldo&ref=polars",
            ]
        }
    )
    url_df.select(
        pl.col("urls").str.extract(r"candidate=(\w+)", group_index=1),
    )
    return


@app.cell
def _(pl):
    nrs_df = pl.DataFrame({"text": ["123 bla 45 asd", "xyz 678 910t"]})
    nrs_df.select(
        pl.col("text").str.extract_all(r"(\d+)").alias("extracted_nrs"),
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Replace Pattern
    """)
    return


@app.cell
def _(pl):
    pat_df = pl.DataFrame({"text": ["123abc", "abc456"]})
    pat_df.with_columns(
        pl.col("text"),
        pl.col("text").str.replace(r"\d", "-").alias("text_replace_one"),
        pl.col("text").str.replace_all(r"\d", "-").alias("text_replace_all"),
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Modifying Strings
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Concatenating Strings
    """)
    return


@app.cell
def _(pl):
    pl.DataFrame(
        {
            "first_name": ["Ada", "Grace", "Edsger"],
            "last_name": ["Lovelace", "Hopper", "Dijkstra"],
        }
    ).with_columns(
        full_name=pl.col("first_name") + pl.lit(" ") + pl.col("last_name"),
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Case Conversion
    """)
    return


@app.cell
def _(pl):
    addresses = pl.DataFrame(
        {
            "addresses": [
                "128 PERF st",
                "Rust blVD, 158",
                "PoLaRs Av, 12",
                "1042 Query sq",
            ]
        }
    )
    addresses.select(
        pl.col("addresses").alias("originals"),
        pl.col("addresses").str.to_titlecase(),
        pl.col("addresses").str.to_lowercase().alias("lower"),
        pl.col("addresses").str.to_uppercase().alias("upper"),
    )

    return (addresses,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Stripping characters from the ends
    """)
    return


@app.cell
def _(addresses, pl):
    addr = pl.col("addresses")
    chars = ", 0123456789"
    result = addresses.select(
        addr,
        addr.str.strip_chars(chars).alias("strip"),
        addr.str.strip_chars_end(chars).alias("end"),
        addr.str.strip_chars_start(chars).alias("start"),
        addr.str.strip_prefix("128 ").alias("prefix"),
        addr.str.strip_suffix(", 158").alias("suffix"),
    )
    print(result)
    return


@app.cell
def _(pl):
    slicing_df = pl.DataFrame(
        {
            "fruits": ["pear", "mango", "dragonfruit", "passionfruit"],
            "n": [1, -1, 4, -4],
        }
    )

    fruits = pl.col("fruits")
    slicing_df.with_columns(
        fruits.str.slice(pl.col("n")).alias("slice"),
        fruits.str.head(pl.col("n")).alias("head"),
        fruits.str.tail(pl.col("n")).alias("tail"),
    )
    return


if __name__ == "__main__":
    app.run()
