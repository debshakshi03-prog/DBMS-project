from flask import flash

def show_success(message):
    flash(message, "success")

def show_error(message):
    flash(message, "danger")
