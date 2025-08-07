import matplotlib.pyplot as plt
import seaborn as sns

def plot_top_batsmen(df, top_n=10):
    group_col = 'striker' if 'striker' in df.columns else 'batter'
    df['runs_off_bat'] = df['runs_off_bat'].fillna(0)
    top = df.groupby(group_col)['runs_off_bat'].sum().sort_values(ascending=False).head(top_n)

    plt.figure(figsize=(10,6))
    sns.barplot(x=top.values, y=top.index, hue=top.index, palette='Spectral', legend=False)
    plt.title(f'Top {top_n} Run Scorers')
    plt.xlabel("Runs")
    plt.tight_layout()
    plt.savefig("static/visuals/top_batsmen.png")
    plt.close()
