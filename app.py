
from flask import Flask, request, redirect
from markupsafe import escape

app = Flask(__name__)

tasks = []

@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":
        task = request.form.get("task", "").strip()

        if task:
            tasks.append({
                "name": task,
                "completed": False
            })

        return redirect("/")

    items = ""

    for i, task in enumerate(tasks):

        status = "Completed" if task["completed"] else "Pending"

        items += f"""
        <li style="margin-bottom:15px;">
            {escape(task['name'])} - {status}

            <form action="/complete/{i}" method="post"
                  style="display:inline">
                <button type="submit">Complete</button>
            </form>

            <form action="/delete/{i}" method="post"
                  style="display:inline">
                <button type="submit">Delete</button>
            </form>
        </li>
        """

    total_tasks = len(tasks)
    completed_tasks = sum(1 for task in tasks if task["completed"])
    pending_tasks = total_tasks - completed_tasks

    return f"""
    <html>
    <head>
        <title>Student Task Tracker</title>
    </head>

    <body style="font-family:Arial; margin:40px">

        <h1>Student Task Tracker</h1>

        <form method="post">
            <input name="task"
                   placeholder="Enter a task" required>
            <button type="submit">Add Task</button>
        </form>

        <h2>My Tasks</h2>

        <h3>Total Tasks: {total_tasks}</h3>
        <h3>Completed Tasks: {completed_tasks}</h3>
        <h3>Pending Tasks: {pending_tasks}</h3>

        <form action="/clear-completed" method="post">
            <button type="submit">Clear All Completed Tasks</button>
        </form>

        <ul>{items}</ul>

    </body>
    </html>
    """


@app.route("/complete/<int:task_id>", methods=["POST"])
def complete(task_id):

    if 0 <= task_id < len(tasks):
        tasks[task_id]["completed"] = True

    return redirect("/")


@app.route("/delete/<int:task_id>", methods=["POST"])
def delete(task_id):

    if 0 <= task_id < len(tasks):
        tasks.pop(task_id)

    return redirect("/")


@app.route("/clear-completed", methods=["POST"])
def clear_completed():

    tasks[:] = [task for task in tasks if not task["completed"]]

    return redirect("/")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
