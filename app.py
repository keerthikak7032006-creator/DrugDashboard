from flask import Flask, render_template, request
import pandas as pd

app = Flask(__name__)

# Read drug dataset
data = pd.read_csv("drug_target.csv")


# Home page
@app.route("/")
def home():
    return render_template("index.html")


# Search drug information
@app.route("/search", methods=["POST"])
def search():

    drug_name = request.form["drug"]

    # Search drug name in CSV file
    result = data[data["Drug_Name"].str.lower() == drug_name.lower()]

    if not result.empty:
        result = result.to_dict(orient="records")
        return render_template("result.html", drug=result)

    else:
        return "Drug not found"


if __name__ == "__main__":
    app.run(debug=True)