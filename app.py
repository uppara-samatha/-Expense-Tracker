from flask import Flask, render_template, request, redirect
import csv

app = Flask(__name__)

# Load expenses from CSV
def load_expenses():
    expenses = []
    try:
        with open("expenses.csv", "r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                row["amount"] = float(row["amount"])
                expenses.append(row)
    except FileNotFoundError:
        pass
    return expenses

# Save expenses to CSV
def save_expenses(expenses):
    with open("expenses.csv", "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["name", "amount", "category"])
        writer.writeheader()
        writer.writerows(expenses)

@app.route("/", methods=["GET", "POST"])
def index():
    expenses = load_expenses()
    if request.method == "POST":
        name = request.form["name"]
        amount = float(request.form["amount"])
        category = request.form["category"]
        expenses.append({"name": name, "amount": amount, "category": category})
        save_expenses(expenses)
        return redirect("/")
    return render_template("index.html", expenses=expenses)

@app.route("/total")
def total():
    expenses = load_expenses()
    total_amount = sum(e["amount"] for e in expenses)
    category_totals = {}
    for e in expenses:
        category_totals[e["category"]] = category_totals.get(e["category"], 0) + e["amount"]
    return render_template("total.html", total=total_amount, category_totals=category_totals)

if __name__ == "__main__":
    app.run(debug=True)
