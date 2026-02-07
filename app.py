from flask import Flask, render_template
from config import Config
from flask_wtf.csrf import CSRFProtect

# ---------------------------------------
# CREATE APP
# ---------------------------------------
app = Flask(__name__, template_folder="templates", static_folder="static")

# Load all config values (SECRET_KEY, etc.)
app.config.from_object(Config)

# ---------------------------------------
# ENABLE CSRF PROTECTION
# ---------------------------------------
csrf = CSRFProtect(app)

# ---------------------------------------
# IMPORT BLUEPRINTS AFTER CSRF IS CREATED
# (prevents circular import error)
# ---------------------------------------
from admin.routes import admin_bp
from user.routes import user_bp
from labor.routes import labor_bp

# ---------------------------------------
# OPTIONAL: Disable CSRF for labor only
# ---------------------------------------
csrf.exempt(labor_bp)

# Secret key for sessions
app.secret_key = "your_secret_key_here"

# ---------------------------------------
# REGISTER BLUEPRINTS
# ---------------------------------------
app.register_blueprint(admin_bp, url_prefix="/admin")
app.register_blueprint(user_bp, url_prefix="/user")
app.register_blueprint(labor_bp, url_prefix="/labor")

# ---------------------------------------
# HOME ROUTE
# ---------------------------------------
@app.route("/")
def index():
    return render_template("index.html")

# ---------------------------------------
# MAIN
# ---------------------------------------
if __name__ == "__main__":
    app.run(debug=True)
