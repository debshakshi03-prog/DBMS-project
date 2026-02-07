# user/routes.py

from flask import Blueprint, render_template, redirect, url_for, flash, session, request
from user.forms import UserLoginForm, UserRegisterForm
from user.utils import verify_password, login_user, logout_user, user_login_required
from werkzeug.security import generate_password_hash
from database import get_connection

# Correct Blueprint (MUST be __name__, NOT _name_)
user_bp = Blueprint('user', __name__, template_folder='../templates/user')


# =====================================================
# USER LOGIN
# =====================================================
@user_bp.route('/login', methods=['GET', 'POST'])
def login():
    form = UserLoginForm()

    if form.validate_on_submit():
        email = form.email.data.strip()
        password = form.password.data

        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM User_Accounts WHERE email=%s", (email,))
        user = cursor.fetchone()
        conn.close()

        if user and verify_password(user["password"], password):
            login_user(user["user_id"], user["farmer_name"])
            session["farmer_id"] = user["farmer_id"]
            flash("Login successful!", "success")
            return redirect(url_for("user.dashboard"))

        flash("Invalid email or password!", "danger")

    return render_template("user/login.html", form=form)


# =====================================================
# USER REGISTRATION (AUTO FARMER + AUTO FARMS)
# =====================================================
@user_bp.route('/register', methods=['GET', 'POST'])
def register():
    form = UserRegisterForm()

    if form.validate_on_submit():
        name = form.name.data.strip()
        email = form.email.data.strip()
        password_hash = generate_password_hash(form.password.data)

        conn = get_connection()
        cursor = conn.cursor()

        # Email check
        cursor.execute("SELECT * FROM User_Accounts WHERE email=%s", (email,))
        if cursor.fetchone():
            flash("Email already exists!", "danger")
            return redirect(url_for("user.register"))

        # Create farmer
        cursor.execute("""
            INSERT INTO Farmers (name, gender, address, date_of_birth)
            VALUES (%s, %s, %s, %s)
        """, (name, "Not-set", "Unknown", "2000-01-01"))
        conn.commit()

        # Get farmer ID
        cursor.execute("SELECT LAST_INSERT_ID() AS fid")
        farmer_id = cursor.fetchone()["fid"]

        # Auto-create 2 sample farms
        cursor.execute("""
            INSERT INTO Farms (farmer_id, location, size, soil_type)
            VALUES (%s, %s, %s, %s)
        """, (farmer_id, "Sample Farm North", 1.5, "Loamy"))

        cursor.execute("""
            INSERT INTO Farms (farmer_id, location, size, soil_type)
            VALUES (%s, %s, %s, %s)
        """, (farmer_id, "Sample Farm South", 2.0, "Clay"))
        conn.commit()

        # Create user account
        cursor.execute("""
            INSERT INTO User_Accounts (farmer_name, email, password, farmer_id)
            VALUES (%s, %s, %s, %s)
        """, (name, email, password_hash, farmer_id))
        conn.commit()

        conn.close()

        flash("Registration successful! 2 farms created automatically.", "success")
        return redirect(url_for("user.login"))

    return render_template("user/register.html", form=form)


# =====================================================
# LOGOUT
# =====================================================
@user_bp.route('/logout')
@user_login_required
def logout():
    logout_user()
    flash("Logged out successfully.", "info")
    return redirect(url_for("user.login"))


# =====================================================
# USER DASHBOARD
# =====================================================
@user_bp.route('/dashboard')
@user_login_required
def dashboard():
    username = session.get("user_name")
    farmer_id = session.get("farmer_id")

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) AS total_farms FROM Farms WHERE farmer_id=%s", (farmer_id,))
    total_farms = cursor.fetchone()["total_farms"]

    cursor.execute("""
        SELECT COUNT(DISTINCT fc.crop_id) AS total_crops
        FROM Farm_Crops fc
        JOIN Farms f ON fc.farm_id = f.farm_id
        WHERE f.farmer_id=%s
    """, (farmer_id,))
    total_crops = cursor.fetchone()["total_crops"]

    cursor.execute("""
        SELECT COUNT(*) AS irrigation_events
        FROM Irrigation ir
        JOIN Farms f ON ir.farm_id = f.farm_id
        WHERE f.farmer_id=%s
    """, (farmer_id,))
    irrigation_events = cursor.fetchone()["irrigation_events"]

    conn.close()

    stats = {
        "total_farms": total_farms,
        "total_crops": total_crops,
        "irrigation_events": irrigation_events
    }

    return render_template("user/dashboard.html", username=username, stats=stats)


# =====================================================
# VIEW FARMS (NO ADD FARM FEATURE)
# =====================================================
@user_bp.route('/farms')
@user_login_required
def farms():
    farmer_id = session.get("farmer_id")

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Farms WHERE farmer_id=%s", (farmer_id,))
    farms = cursor.fetchall()
    conn.close()

    return render_template("user/farms.html", farms=farms)


# =====================================================
# VIEW CROPS
# =====================================================
@user_bp.route('/crops')
@user_login_required
def crops():
    farmer_id = session.get("farmer_id")

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT fc.*, c.crop_name
        FROM Farm_Crops fc
        JOIN Crops c ON fc.crop_id = c.crop_id
        JOIN Farms f ON fc.farm_id = f.farm_id
        WHERE f.farmer_id=%s
    """, (farmer_id,))
    crops = cursor.fetchall()

    conn.close()
    return render_template("user/crops.html", crops=crops)


# =====================================================
# ADD CROP
# =====================================================
@user_bp.route('/add-crop', methods=['GET', 'POST'])
@user_login_required
def add_crop():
    farmer_id = session.get("farmer_id")

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM Farms WHERE farmer_id=%s", (farmer_id,))
    farms = cursor.fetchall()

    cursor.execute("SELECT * FROM Crops")
    crops = cursor.fetchall()

    if request.method == "POST":
        cursor.execute("""
            INSERT INTO Farm_Crops (farm_id, crop_id, season, year)
            VALUES (%s, %s, %s, %s)
        """, (
            request.form["farm_id"],
            request.form["crop_id"],
            request.form["season"],
            request.form["year"]
        ))

        conn.commit()
        conn.close()
        flash("Crop added successfully!", "success")
        return redirect(url_for('user.crops'))

    return render_template("user/add_crop.html", farms=farms, crops=crops)


# =====================================================
# IRRIGATION LIST
# =====================================================
@user_bp.route('/irrigation')
@user_login_required
def irrigation():
    farmer_id = session.get("farmer_id")

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT ir.*, f.location
        FROM Irrigation ir
        JOIN Farms f ON ir.farm_id = f.farm_id
        WHERE f.farmer_id=%s
        ORDER BY ir.irrigation_date DESC
    """, (farmer_id,))
    rows = cursor.fetchall()

    conn.close()
    return render_template("user/irrigation.html", rows=rows)


# =====================================================
# ADD IRRIGATION
# =====================================================
@user_bp.route('/add-irrigation', methods=['GET', 'POST'])
@user_login_required
def add_irrigation():
    farmer_id = session.get("farmer_id")

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Farms WHERE farmer_id=%s", (farmer_id,))
    farms = cursor.fetchall()

    if request.method == "POST":
        cursor.execute("""
            INSERT INTO Irrigation (farm_id, method, water_source, irrigation_date, water_used)
            VALUES (%s, %s, %s, %s, %s)
        """, (
            request.form["farm_id"],
            request.form["method"],
            request.form["water_source"],
            request.form["date"],
            request.form["water_used"]
        ))

        conn.commit()
        conn.close()
        flash("Irrigation record added!", "success")
        return redirect(url_for('user.irrigation'))

    return render_template("user/add_irrigation.html", farms=farms)


# =====================================================
# SOIL LIST
# =====================================================
@user_bp.route('/soil')
@user_login_required
def soil():
    farmer_id = session.get("farmer_id")

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT sd.*, f.location
        FROM Soil_Data sd
        JOIN Farms f ON sd.farm_id = f.farm_id
        WHERE f.farmer_id=%s
        ORDER BY sd.test_date DESC
    """, (farmer_id,))
    rows = cursor.fetchall()
    conn.close()

    return render_template("user/soil.html", rows=rows)


# =====================================================
# ADD SOIL DATA
# =====================================================
@user_bp.route('/add-soil', methods=['GET', 'POST'])
@user_login_required
def add_soil():
    farmer_id = session.get("farmer_id")

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Farms WHERE farmer_id=%s", (farmer_id,))
    farms = cursor.fetchall()

    if request.method == "POST":
        cursor.execute("""
            INSERT INTO Soil_Data (farm_id, test_date, ph_level, nitrogen, potassium, phosphorus)
            VALUES (%s, %s, %s, %s, %s, %s)
        """, (
            request.form["farm_id"],
            request.form["test_date"],
            request.form["ph"],
            request.form["nitrogen"],
            request.form["potassium"],
            request.form["phosphorus"]
        ))

        conn.commit()
        conn.close()
        flash("Soil test added!", "success")
        return redirect(url_for('user.soil'))

    return render_template("user/add_soil.html", farms=farms)


# =====================================================
# FERTILIZER LIST
# =====================================================
@user_bp.route('/fertilizers')
@user_login_required
def fertilizers():
    farmer_id = session.get("farmer_id")

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT fu.*, fer.name AS fertilizer_name, f.location
        FROM Fertilizer_Usage fu
        JOIN Farm_Crops fc ON fu.farm_crop_id = fc.farm_crop_id
        JOIN Farms f ON fc.farm_id = f.farm_id
        JOIN Fertilizer fer ON fu.fertilizer_id = fer.fertilizer_id
        WHERE f.farmer_id=%s
        ORDER BY fu.date_applied DESC
    """, (farmer_id,))
    rows = cursor.fetchall()

    conn.close()
    return render_template("user/fertilizers.html", rows=rows)


# =====================================================
# ADD FERTILIZER
# =====================================================
@user_bp.route('/add-fertilizer', methods=['GET', 'POST'])
@user_login_required
def add_fertilizer():
    farmer_id = session.get("farmer_id")

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT fc.farm_crop_id, f.location, c.crop_name
        FROM Farm_Crops fc
        JOIN Farms f ON fc.farm_id = f.farm_id
        JOIN Crops c ON fc.crop_id = c.crop_id
        WHERE f.farmer_id=%s
    """, (farmer_id,))
    farm_crops = cursor.fetchall()

    cursor.execute("SELECT * FROM Fertilizer")
    fertilizers = cursor.fetchall()

    if request.method == "POST":
        cursor.execute("""
            INSERT INTO Fertilizer_Usage (farm_crop_id, fertilizer_id, quantity, date_applied)
            VALUES (%s, %s, %s, %s)
        """, (
            request.form["farm_crop_id"],
            request.form["fertilizer_id"],
            request.form["quantity"],
            request.form["date"]
        ))

        conn.commit()
        conn.close()
        flash("Fertilizer usage added!", "success")
        return redirect(url_for('user.fertilizers'))

    conn.close()
    return render_template("user/add_fertilizer.html",
                           farm_crops=farm_crops, fertilizers=fertilizers)
