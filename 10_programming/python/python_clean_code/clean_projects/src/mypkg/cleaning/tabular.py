import pandas as pd


def remove_outliers(df: pd.DataFrame, col: str) -> pd.DataFrame:
    print(f"Cleaning outliers in {col}...")
    return df[df[col] < df[col].quantile(0.95)]
