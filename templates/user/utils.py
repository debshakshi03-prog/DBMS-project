from werkzeug.security import check_password_hash
from flask import session, redirect, url_for, flash
from database import get_connection

def verify_password(hashed, plain):
    return check_password_hash(hashed, plain)

def is_user_logged_in():
    return session.get("user_logged_in", False)

def user_login_required(func):
    def wrapper(*args, **kwargs):
        if not is_user_logged_in():
            flash("Please login to access user pages", "warning")
            return redirect(url_for('user.login'))
        return func(*args, **kwargs)
    wrapper.__name__ = func.__name__
    return wrapper

def login_user(user_id, name):
    session['user_logged_in'] = True
    session['user_id'] = user_id
    session['user_name'] = name

def logout_user():
    # Only clear user session keys; keep admin keys separate if both use same session
    keys = ['user_logged_in','user_id','user_name','farmer_id']
    for k in keys:
        session.pop(k, None)
