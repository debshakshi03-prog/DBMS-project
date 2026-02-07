from functools import wraps
from flask import session, redirect, url_for, flash

def labor_login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if "labor_id" not in session:
            flash("Please login as a labor worker first!", "danger")
            return redirect(url_for("labor.login"))
        return f(*args, **kwargs)
    return decorated


def labor_login(worker_id, worker_name):
    session["labor_id"] = worker_id
    session["labor_name"] = worker_name


def labor_logout():
    session.pop("labor_id", None)
    session.pop("labor_name", None)
