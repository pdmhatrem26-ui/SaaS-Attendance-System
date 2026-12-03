
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

students = [
    {"id": 1, "name": "Rahul Sharma", "roll": "101", "status": "Present"},
    {"id": 2, "name": "Priya Patel", "roll": "102", "status": "Absent"},
    {"id": 3, "name": "Amit Kumar", "roll": "103", "status": "Present"},
    {"id": 4, "name": "Sneha Joshi", "roll": "104", "status": "Absent"},
    {"id": 5, "name": "Rohan Shah", "roll": "105", "status": "Present"}
]

@app.route("/")
def home():
    present = sum(1 for s in students if s["status"] == "Present")
    absent = len(students) - present
    percentage = round((present / len(students)) * 100, 1) if students else 0

    return render_template(
        "index.html",
        students=students,
        present=present,
        absent=absent,
        percentage=percentage
    )

@app.route("/mark/<int:student_id>/<status>")
def mark_attendance(student_id, status):
    if status not in ["Present", "Absent"]:
        return redirect(url_for("home"))

    for student in students:
        if student["id"] == student_id:
            student["status"] = status
            break

    return redirect(url_for("home"))

@app.route("/add", methods=["POST"])
def add_student():
    name = request.form.get("name", "").strip()
    roll = request.form.get("roll", "").strip()

    if name and roll and not any(s["roll"] == roll for s in students):
        new_id = max([s["id"] for s in students], default=0) + 1
        students.append({
            "id": new_id,
            "name": name,
            "roll": roll,
            "status": "Absent"
        })

    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(debug=True)
