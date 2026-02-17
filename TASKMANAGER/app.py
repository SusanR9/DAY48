from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# In-memory task storage
tasks = [
    {"title": "Learn Flask", "completed": False},
    {"title": "Build Project", "completed": True}
]

# Display task list
@app.route("/")
def index():
    return render_template("index.html", tasks=tasks)

# Add new task
@app.route("/add", methods=["GET", "POST"])
def add_task():
    if request.method == "POST":
        title = request.form.get("title")
        if title:
            tasks.append({"title": title, "completed": False})
        return redirect(url_for("index"))
    return render_template("add_task.html")

# Mark task completed
@app.route("/complete/<int:task_id>")
def complete_task(task_id):
    if 0 <= task_id < len(tasks):
        tasks[task_id]["completed"] = True
    return redirect(url_for("index"))

# Delete task (optional JS confirmation)
@app.route("/delete/<int:task_id>")
def delete_task(task_id):
    if 0 <= task_id < len(tasks):
        tasks.pop(task_id)
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)
