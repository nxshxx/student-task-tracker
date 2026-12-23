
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

        if task["completed"]:
            status = "Completed"
        else:
            status = "Pending"

        items += f"""
        <li>
            {escape(task['name'])}
            - {status}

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


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
