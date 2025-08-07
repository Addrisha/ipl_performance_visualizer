import pandas as pd
import matplotlib.pyplot as plt

def plot_dismissal_types(_):
    try:
        df = pd.read_csv("data/ipl_dismissals_data.csv")
    except Exception as e:
        print("Failed to load dismissal data:", e)
        return

    if 'dismissal_kind' not in df.columns or df.empty:
        print("No dismissal data found.")
        return

    dismissals = df['dismissal_kind'].value_counts()

    if dismissals.empty:
        print("Dismissal kind column has no values.")
        return

    plt.figure(figsize=(8,6))
    dismissals.plot(kind='pie', autopct='%1.1f%%', startangle=140)
    plt.title("Dismissal Types")
    plt.ylabel("")
    plt.tight_layout()
    plt.savefig("static/visuals/dismissal_types_pie.png")
    plt.close()
    print("✅ dismissal_types_pie.png generated.")
