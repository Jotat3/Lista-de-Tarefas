from flask import Flask, render_template, request, redirect

app = Flask(__name__)

def load_tasks():
    tasks = []
    try:
        with open("tasks.txt", "r", encoding="utf-8") as file:
            for i, line in enumerate(file):
                line = line.strip()
                if "|" not in line:
                    continue

                status, text = line.split("|", 1)
                tasks.append({
                    "id": i,
                    "text": text,
                    "done": status == "1"
                })
    except FileNotFoundError:
        pass
    return tasks

def save_tasks(tasks):
    with open("tasks.txt", "w", encoding="utf-8") as file:
        for task in tasks:
            status = "1" if task["done"] else "0"
            file.write(f"{status}|{task['text']}\n")

@app.route("/")
def index():
    tasks = load_tasks()
    pending = [t for t in tasks if not t["done"]]
    done = [t for t in tasks if t["done"]]
    return render_template("index.html", pending=pending, done=done)

@app.route("/add", methods=["POST"])
def add():
    text = request.form.get("task")
    if text:
        tasks = load_tasks()
        tasks.append({
            "id": len(tasks),
            "text": text,
            "done": False
        })
        save_tasks(tasks)
    return redirect("/")

@app.route("/done/<int:task_id>")
def done(task_id):
    tasks = load_tasks()

    for task in tasks:
        if task["id"] == task_id:
            task["done"] = not task["done"]
            break

    save_tasks(tasks)
    return redirect("/")

@app.route("/delete/<int:task_id>")
def delete(task_id):
    tasks = load_tasks()
    tasks = [task for task in tasks if task["id"] != task_id]
    save_tasks(tasks)
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)



