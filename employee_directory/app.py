from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Sample employee data
employees = [
    {"name": "John Doe", "department": "HR", "position": "Manager"},
    {"name": "Alice Smith", "department": "IT", "position": "Developer"},
    {"name": "Bob Johnson", "department": "Finance", "position": "Analyst"},
]

# Home page - view & search employees
@app.route("/")
def index():
    dept = request.args.get("department")

    if dept:
        filtered = [e for e in employees if e["department"].lower() == dept.lower()]
    else:
        filtered = employees

    return render_template("index.html", employees=filtered, selected_dept=dept)

# Add employee
@app.route("/add", methods=["GET", "POST"])
def add_employee():
    if request.method == "POST":
        name = request.form.get("name")
        department = request.form.get("department")
        position = request.form.get("position")

        employees.append({
            "name": name,
            "department": department,
            "position": position
        })

        return redirect(url_for("index"))

    return render_template("add_employee.html")

if __name__ == "__main__":
    app.run(debug=True)
