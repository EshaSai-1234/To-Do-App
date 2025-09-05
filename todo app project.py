from flask import Flask, request, redirect, render_template_string

app = Flask(__name__)
tasks = []

TEMPLATE = """
<!doctype html>
<html>
<head>
    <title>TODO List</title>
    <style>
        body { font-family: Arial; max-width: 600px; margin: auto; }
        form { margin-top: 10px; }
        ul { padding-left: 0; }
        li { list-style: none; margin-bottom: 8px; }
        .task-item { display: flex; justify-content: space-between; align-items: center; }
        .delete-button button { background: none; border: none; color: red; cursor: pointer; font-size: 18px; }
    </style>
</head>
<body>
    <h2>My TODO List</h2>

    <form method="POST">
        <input name="task" placeholder="New Task" required>
        <button type="submit">Add</button>
    </form>

    <ul>
        {% for i, t in enumerate(tasks) %}
            <li class="task-item">
                {{ t }}
                <form method="POST" action="/delete/{{ i }}" class="delete-button" onsubmit="return confirm('Delete this task?');">
                    <button type="submit">❌</button>
                </form>
            </li>
        {% else %}
            <li>No tasks yet!</li>
        {% endfor %}
    </ul>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        task = request.form.get("task")
        if task:
            tasks.append(task)
        return redirect("/")
    return render_template_string(TEMPLATE, tasks=tasks)

@app.route("/delete/<int:task_id>", methods=["POST"])
def delete(task_id):
    if 0 <= task_id < len(tasks):
        tasks.pop(task_id)
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)
