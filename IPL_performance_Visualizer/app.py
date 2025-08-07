from flask import Flask, render_template, send_from_directory
import os

from modules.load_data import load_and_merge_all
from modules.batting_analysis import plot_top_batsmen
from modules.bowling_analysis import plot_best_economy_bowlers
from modules.season_trends import plot_season_run_trend
from modules.dismissals_analysis import plot_dismissal_types

app = Flask(__name__)
df = load_and_merge_all()

def generate_all_plots():
    os.makedirs("static/visuals", exist_ok=True)
    plot_top_batsmen(df)
    plot_best_economy_bowlers(df)
    plot_season_run_trend(df)
    plot_dismissal_types(df)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/visuals/<filename>")
def visuals(filename):
    return send_from_directory("static/visuals", filename)

if __name__ == "__main__":
    generate_all_plots()
    app.run(debug=True)
