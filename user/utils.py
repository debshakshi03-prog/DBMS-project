from functools import wraps
from flask import session, redirect, url_for
from werkzeug.security import check_password_hash

# ============================
# VERIFY PASSWORD
# ============================
def verify_password(hashed_password, plain_password):
    """
    Compare hashed password from database with user input.
    """
    return check_password_hash(hashed_password, plain_password)


# ============================
# LOGIN USER (store session)
# ============================
def login_user(user_id, farmer_name):
    session["user_id"] = user_id
    session["user_name"] = farmer_name


# ============================
# LOGOUT USER
# ============================
def logout_user():
    session.pop("user_id", None)
    session.pop("user_name", None)
    session.pop("farmer_id", None)


# ============================
# LOGIN REQUIRED DECORATOR
# ============================
def user_login_required(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        if "user_id" not in session:
            return redirect(url_for("user.login"))
        return f(*args, **kwargs)
    return wrapper
