from flask import Flask, render_template, request, redirect, url_for
import csv
import os

app = Flask(__name__)

CSV_FILE = "instance/pets.csv"

# Ensure CSV exists with headers
if not os.path.exists("instance"):
    os.makedirs("instance")
if not os.path.isfile(CSV_FILE):
    with open(CSV_FILE, mode="w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Name", "Type", "Weight (lbs)"])  # headers

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        name = request.form.get("name")
        pet_type = request.form.get("type")
        weight = request.form.get("weight")

        if name and pet_type and weight:
            try:
                weight_lbs = float(weight)
                with open(CSV_FILE, mode="a", newline="") as file:
                    writer = csv.writer(file)
                    writer.writerow([name, pet_type, weight_lbs])
            except ValueError:
                pass  # ignore invalid input

        return redirect(url_for("index"))

    # Read pets back from CSV
    pets = []
    with open(CSV_FILE, mode="r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            pets.append({
                "name": row["Name"],
                "type": row["Type"],
                "weight": row["Weight (lbs)"]
            })

    return render_template("index.html", pets=pets)

if __name__ == "__main__":
    app.run(debug=True)
