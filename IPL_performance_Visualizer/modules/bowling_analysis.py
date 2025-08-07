import matplotlib.pyplot as plt
import seaborn as sns

def plot_best_economy_bowlers(df, min_balls=300):
    df['runs_total'] = df['runs_off_bat'] + df['extras']
    balls = df.groupby('bowler')['ball'].count()
    runs = df.groupby('bowler')['runs_total'].sum()
    economy = (runs / (balls / 6)).sort_values()
    economy = economy[balls >= min_balls].head(10)

    plt.figure(figsize=(10,6))
    sns.barplot(x=economy.values, y=economy.index, hue=economy.index, palette='coolwarm', legend=False)
    plt.title("Top Economy Bowlers (Min 50 overs)")
    plt.xlabel("Economy Rate")
    plt.tight_layout()
    plt.savefig("static/visuals/top_economy_bowlers.png")
    plt.close()
