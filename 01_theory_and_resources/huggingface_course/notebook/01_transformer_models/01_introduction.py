import marimo

__generated_with = "0.24.0"
app = marimo.App()


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Introduction
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## NLP & LLMs
    - NLP (Natural Language Processing) is a field focused on enabling computers to understand, interpret, and generate human language.
    - LLMs (Large Language Models) are subset of NLP models which have massive size, extensive training data, and ability to perform a wide range of language task with minimal task specific training.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Course Overview
    - Chapter 1 to 4: Main concepts of the Transformers library.
    - Chapter 5 to 8: Basics of Datasets and Tokenizers.
    - Chapter 9: Build and Share demos of your Models.
    - Chapter 10 to 12: Fine-tuning, Curating Datasets, and Build Reasoning Models.
    """)
    return


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
