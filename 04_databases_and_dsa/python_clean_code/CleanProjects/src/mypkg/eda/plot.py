import seaborn as sns
import matplotlib.pyplot as plt

def show_dist(df, col):
    print(f"Plotting distribution for {col}...")
    sns.histplot(df[col])