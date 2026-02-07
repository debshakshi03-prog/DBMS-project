from werkzeug.security import generate_password_hash, check_password_hash
from flask import session, redirect, url_for, flash
from database import get_connection

# ------------------------------------------------------
# HASH PASSWORD
# ------------------------------------------------------
def hash_password(password):
    """Create hashed password using Werkzeug."""
    return generate_password_hash(password)

# ------------------------------------------------------
# VERIFY PASSWORD
# ------------------------------------------------------
def verify_password(hashed_password, plain_password):
    """Verify password."""
    return check_password_hash(hashed_password, plain_password)

# ------------------------------------------------------
# CHECK IF ADMIN IS LOGGED IN
# ------------------------------------------------------
def is_admin_logged_in():
    return session.get("admin_logged_in", False)

# ------------------------------------------------------
# REQUIRE ADMIN LOGIN (USED IN ROUTES)
# ------------------------------------------------------
def admin_login_required(func):
    def wrapper(*args, **kwargs):
        if not is_admin_logged_in():
            flash("Please login as admin first!", "danger")
            return redirect(url_for("admin.login"))
        return func(*args, **kwargs)
    wrapper.__name__ = func.__name__
    return wrapper

# ------------------------------------------------------
# LOG ADMIN IN
# ------------------------------------------------------
def login_admin(admin_id, admin_name):
    session["admin_logged_in"] = True
    session["admin_id"] = admin_id
    session["admin_name"] = admin_name

# ------------------------------------------------------
# LOG ADMIN OUT
# ------------------------------------------------------
def logout_admin():
    session.clear()

# ------------------------------------------------------
# GET LIST OF ALL USERS (FARMERS TABLE)
# ------------------------------------------------------
def get_all_users():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Farmers")
    users = cursor.fetchall()
    conn.close()
    return users
