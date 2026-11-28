
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Liste des tâches
tasks = []
next_id = 1

# Page principale
@app.route("/")
def index():
    return render_template("index.html", tasks=tasks)


# Ajouter une tâche
@app.route("/add", methods=["POST"])
def add_task():
    global next_id

    title = request.form.get("title")

    if title:
        tasks.append({
            "id": next_id,
            "title": title,
            "completed": False
        })
        next_id += 1

    return redirect(url_for("index"))


# Terminer une tâche
@app.route("/complete/<int:task_id>")
def complete_task(task_id):
    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = not task["completed"]

    return redirect(url_for("index"))


# Supprimer une tâche
@app.route("/delete/<int:task_id>")
def delete_task(task_id):
    global tasks
    tasks = [task for task in tasks if task["id"] != task_id]

    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)

# DevOps project - feature branch test