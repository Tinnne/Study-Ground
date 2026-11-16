import marimo

__generated_with = "0.25.2"
app = marimo.App()


@app.cell
def _():
    import duckdb as ddb

    age = ddb.sql("SELECT 20 AS age")
    ddb.sql("SELECT age*2 AS twice FROM age")
    return (ddb,)


@app.cell
def _(ddb):
    import pandas as pd

    df = pd.DataFrame({"age": [20]})
    ddb.sql("SELECT * FROM df")
    return


@app.cell
def _(ddb):
    ddb.sql("SELECT * FROM 'data/housing.csv'")
    return


@app.cell
def _(ddb):
    con = ddb.connect("test_db.duckdb")

    con.execute("""
        CREATE OR REPLACE VIEW housing AS
        SELECT * FROM 'data/housing.csv'
    """)

    con_df = con.sql("""
        SELECT
            ocean_proximity,
            SUM(households) AS households,
            SUM(population) AS population,
            SUM(total_rooms) AS total_rooms,
            SUM(total_bedrooms) AS total_bedrooms,
            ROUND(
                SUM(population)/SUM(total_bedrooms),
                2
            ) as person_per_bedroom
        FROM housing
        GROUP BY ocean_proximity
        ORDER BY population DESC
    """).df()
    con_df
    return


@app.cell
def _(ddb):
    summary = ddb.sql("""
        SELECT
            ocean_proximity,
            SUM(households) AS households,
            SUM(population) AS population,
            SUM(total_rooms) AS total_rooms,
            SUM(total_bedrooms) AS total_bedrooms,
            ROUND(
                SUM(population)/SUM(total_bedrooms),
                2
            ) as person_per_bedroom
        FROM 'data/housing.csv'
        GROUP BY ocean_proximity
        ORDER BY population DESC
    """)
    summary
    return (summary,)


@app.cell
def _(summary):
    summary.write_csv("data/housing_summary.csv")
    return


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
