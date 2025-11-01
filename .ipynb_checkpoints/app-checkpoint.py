from flask import Flask, render_template, request
import pandas as pd

app = Flask(__name__)

# --- Load Datasets ---
rainfall = pd.read_csv("datasets/Sub_Division_IMD_2017.csv")
crops = pd.read_csv("datasets/India Agriculture Crop Production.csv")

# --- Clean & Rename Columns ---
rainfall = rainfall.rename(columns={'SUBDIVISION': 'STATE', 'ANNUAL': 'ANNUAL_RAINFALL'})
rainfall['STATE'] = rainfall['STATE'].str.strip().str.title()

crops['State'] = crops['State'].str.strip().str.title()
crops['Crop'] = crops['Crop'].str.strip().str.title()

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    if request.method == "POST":
        state1 = request.form["state1"].title()
        state2 = request.form["state2"].title()

        # --- Average Rainfall Comparison ---
        avg1 = rainfall[rainfall["STATE"] == state1]["ANNUAL_RAINFALL"].mean()
        avg2 = rainfall[rainfall["STATE"] == state2]["ANNUAL_RAINFALL"].mean()

        # --- Top Crops by Production ---
        top1 = (
            crops[crops["State"] == state1]
            .groupby("Crop")["Production"]
            .sum()
            .nlargest(3)
        )
        top2 = (
            crops[crops["State"] == state2]
            .groupby("Crop")["Production"]
            .sum()
            .nlargest(3)
        )

        result = {
            "state1": state1,
            "state2": state2,
            "avg1": round(avg1, 2) if not pd.isna(avg1) else "N/A",
            "avg2": round(avg2, 2) if not pd.isna(avg2) else "N/A",
            "top1": list(top1.index) if not top1.empty else ["No data"],
            "top2": list(top2.index) if not top2.empty else ["No data"]
        }

    return render_template("index.html", result=result)


if __name__ == "__main__":
    app.run(debug=True)
