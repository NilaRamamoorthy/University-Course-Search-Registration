from flask import Flask, render_template, request, redirect, url_for, jsonify

app = Flask(__name__)

# Sample courses
courses = [
    {"code": "CS101", "name": "Intro to Computer Science", "dept": "CS"},
    {"code": "CS102", "name": "Data Structures", "dept": "CS"},
    {"code": "EE101", "name": "Circuit Analysis", "dept": "EE"},
    {"code": "ME101", "name": "Thermodynamics", "dept": "ME"},
]

# In-memory registration storage
registrations = []

@app.route("/courses")
def course_list():
    dept = request.args.get("dept")
    if dept:
        filtered = [c for c in courses if c["dept"].lower() == dept.lower()]
    else:
        filtered = courses
    return render_template("courses.html", courses=filtered, dept=dept)

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form.get("name")
        course_code = request.form.get("course_code")
        if not name or not course_code:
            return "All fields are required", 400
        registrations.append({"name": name, "course_code": course_code})
        return redirect(url_for("confirm_registration", name=name))
    return render_template("register.html", courses=courses)

@app.route("/confirm-registration/<name>")
def confirm_registration(name):
    # Find all courses registered by this student
    registered_courses = [r["course_code"] for r in registrations if r["name"] == name]
    return render_template("confirm.html", name=name, courses=registered_courses)

if __name__ == "__main__":
    app.run(debug=False)
