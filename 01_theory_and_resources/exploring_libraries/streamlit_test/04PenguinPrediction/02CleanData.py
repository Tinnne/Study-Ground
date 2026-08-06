import pandas as pd

data = pd.read_csv("penguins/penguins.csv")

data = data.dropna()
