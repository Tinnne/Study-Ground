import seaborn as sns


def show_dist(df, col):
    print(f"Plotting distribution for {col}...")
    sns.histplot(df[col])
