from flask import Flask, request, redirect, render_template_string

app = Flask(__name__)
tasks = []

TEMPLATE = """
<!doctype html>
<title>TODO List</title>
<h2>My TODO List</h2>

<form method="POST">
    <input name="task" placeholder="New Task" required>
    <button type="submit">Add</button>
</form>

<ul>
    {% for t in tasks %}
        <li>{{ t }}</li>
    {% else %}
        <li>No tasks yet!</li>
    {% endfor %}
</ul>
"""

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        task = request.form.get("task")
        if task:
            tasks.append(task)
        return redirect("/")
    return render_template_string(TEMPLATE, tasks=tasks)

if __name__ == "__main__":
    app.run(debug=True)
