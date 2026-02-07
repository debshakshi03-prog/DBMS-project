from flask import Blueprint, render_template, redirect, url_for, flash, session, request
from werkzeug.security import generate_password_hash, check_password_hash
from database import get_connection

labor_bp = Blueprint("labor", __name__, template_folder="../templates/labor")


# ---------------------------
# LABOR REGISTER
# ---------------------------
@labor_bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form["name"]
        username = request.form["username"]
        password = request.form["password"]

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM Labor WHERE username=%s", (username,))
        if cursor.fetchone():
            flash("Username already exists!", "danger")
            return redirect(url_for("labor.register"))

        cursor.execute("""
            INSERT INTO Labor (name, username, password)
            VALUES (%s, %s, %s)
        """, (name, username, generate_password_hash(password)))

        conn.commit()
        conn.close()

        flash("Registration successful!", "success")
        return redirect(url_for("labor.login"))

    return render_template("labor/register.html")


# ---------------------------
# LABOR LOGIN
# ---------------------------
@labor_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM Labor WHERE username=%s", (username,))
        labor = cursor.fetchone()
        conn.close()

        if labor and check_password_hash(labor["password"], password):
            session["labor_id"] = labor["labor_id"]
            session["labor_name"] = labor["name"]
            flash("Login successful!", "success")
            return redirect(url_for("labor.dashboard"))

        flash("Invalid username or password!", "danger")

    return render_template("labor/login.html")


# ---------------------------
# LABOR DASHBOARD
# ---------------------------
@labor_bp.route("/dashboard")
def dashboard():
    if "labor_id" not in session:
        return redirect(url_for("labor.login"))

    return render_template("labor/dashboard.html", name=session["labor_name"])


# ---------------------------
# VIEW TASKS
# ---------------------------
@labor_bp.route("/tasks")
def tasks():
    if "labor_id" not in session:
        return redirect(url_for("labor.login"))

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Labor_Tasks WHERE labor_id=%s", (session["labor_id"],))
    tasks = cursor.fetchall()
    conn.close()

    return render_template("labor/tasks.html", tasks=tasks)


# ---------------------------
# ADD TASK
# ---------------------------
@labor_bp.route("/add-task", methods=["GET", "POST"])
def add_task():
    if "labor_id" not in session:
        return redirect(url_for("labor.login"))

    if request.method == "POST":
        task_name = request.form["task_name"]
        farm = request.form["farm"]
        date = request.form["date"]

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO Labor_Tasks (labor_id, task_name, farm, date, status)
            VALUES (%s, %s, %s, %s, %s)
        """, (session["labor_id"], task_name, farm, date, "Pending"))

        conn.commit()
        conn.close()

        flash("Task added successfully!", "success")
        return redirect(url_for("labor.tasks"))

    return render_template("labor/add_task.html")
