import matplotlib.pyplot as plt
import seaborn as sns

def plot_season_run_trend(df):
    df['season'] = df['season'].fillna("Unknown")
    total = df.groupby('season')['runs_off_bat'].sum().reset_index()

    plt.figure(figsize=(10,6))
    sns.lineplot(data=total, x='season', y='runs_off_bat', marker='o')
    plt.title("Total Runs by Season")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("static/visuals/season_run_trend.png")
    plt.close()
