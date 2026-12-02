from flask import Flask, request, redirect, render_template_string

app = Flask(__name__)

students = []
next_id = 1

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Student Records</title>
</head>
<body>
    <h1>Student Records</h1>

    {% if error %}
        <p style="color: red;"><strong>Error: {{ error }}</strong></p>
    {% endif %}

    <form method="POST" action="/">
        <label>Name:</label>
        <input type="text" name="name"><br><br>
        <label>Grade (0-100):</label>
        <input type="text" name="grade"><br><br>
        <button type="submit">Add Student</button>
    </form>

    <h2>Statistics</h2>
    <ul>
        <li>Total Students: {{ total }}</li>
        <li>Average Grade: {{ average }}</li>
        <li>Highest Grade Student: {{ highest }}</li>
    </ul>

    <h2>Records</h2>
    <table border="1" cellpadding="5">
        <tr>
            <th>ID</th>
            <th>Name</th>
            <th>Grade</th>
            <th>Delete</th>
        </tr>
        {% for s in students %}
        <tr>
            <td>{{ s.id }}</td>
            <td>{{ s.name }}</td>
            <td>{{ s.grade }}</td>
            <td>
                <form method="POST" action="/delete/{{ s.id }}" style="margin:0;">
                    <button type="submit">Delete</button>
                </form>
            </td>
        </tr>
        {% endfor %}
    </table>
</body>
</html>
"""

def calculate_average(records):
    if not records:
        return "N/A"
    return round(sum(s["grade"] for s in records) / len(records), 2)

def get_highest_student(records):
    if not records:
        return "N/A"
    top = max(records, key=lambda s: s["grade"])
    return f"{top['name']} ({top['grade']})"

def count_students(records):
    return len(records)

@app.route("/", methods=["GET", "POST"])
def index():
    global next_id
    error = None

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        grade_raw = request.form.get("grade", "").strip()

        if not name:
            error = "Student name cannot be empty."
        else:
            try:
                grade = int(grade_raw)
                if grade < 0 or grade > 100:
                    error = "Grade must be between 0 and 100."
                else:
                    students.append({"id": next_id, "name": name, "grade": grade})
                    next_id += 1
                    return redirect("/")
            except ValueError:
                error = "Grade must be a valid integer."

    return render_template_string(
        HTML_TEMPLATE,
        students=students,
        total=count_students(students),
        average=calculate_average(students),
        highest=get_highest_student(students),
        error=error
    )

@app.route("/delete/<int:student_id>", methods=["POST"])
def delete_student(student_id):
    global students
    students = [s for s in students if s["id"] != student_id]
    return redirect("/")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)