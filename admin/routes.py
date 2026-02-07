from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from app import csrf
from database import get_connection

# Forms
from admin.forms import (
    AdminLoginForm, UserForm, EquipmentForm,
    PestForm, FarmCropForm, WeatherForm
)

# Utils
from admin.utils import (
    verify_password, admin_login_required,
    login_admin, logout_admin
)

# Models
from models.equipment import (
    get_all_equipment, get_equipment, add_equipment,
    update_equipment, delete_equipment
)
from models.pests import (
    get_all_pests, get_pest, add_pest,
    update_pest, delete_pest
)
from models.farm_crops import (
    get_all_farm_crops, get_farm_crop,
    add_farm_crop, update_farm_crop, delete_farm_crop
)
from models.weather import (
    get_all_weather, get_weather,
    add_weather, update_weather, delete_weather
)
from models.farms import get_all_farms
from models.crops import get_all_crops
from models.market_price import (
    get_all_market_prices, get_market_price,
    add_market_price, update_market_price, delete_market_price
)
from admin.forms import MarketPriceForm

# models
from models.insurance import (
    get_all_insurance, get_insurance,
    add_insurance, update_insurance, delete_insurance
)

# form import (if not already)
from admin.forms import InsuranceForm
# helpers for select choices (should already exist)
from models.farms import get_all_farms
from models.crops import get_all_crops

from models.sales import (
    get_all_sales, get_sale,
    add_sale, update_sale, delete_sale
)
from admin.forms import SalesForm
from models.farm_crops import get_all_farm_crops
from models.farm_pest_records import (
    get_all_farm_pest_records, get_farm_pest_record,
    add_farm_pest_record, update_farm_pest_record, delete_farm_pest_record
)
from admin.forms import FarmPestForm
from models.pests import get_all_pests
from models.farm_crops import get_all_farm_crops
from models.equipment_allocation import (
    get_all_allocations, get_allocation,
    add_allocation, update_allocation, delete_allocation
)
from admin.forms import EquipmentAllocationForm
from models.equipment import get_all_equipment
from models.farms import get_all_farms
from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from app import csrf
from database import get_connection
import pymysql

# Blueprint
admin_bp = Blueprint("admin", __name__, template_folder="../templates/admin")


# ==============================
# ADMIN LOGIN
# ==============================
@admin_bp.route("/login", methods=["GET", "POST"])
def login():
    form = AdminLoginForm()

    if form.validate_on_submit():
        email = form.email.data
        password = form.password.data

        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM Admins WHERE email=%s", (email,))
        admin = cursor.fetchone()
        conn.close()

        if admin and verify_password(admin["password"], password):
            login_admin(admin["admin_id"], admin["name"])
            flash("Login successful!", "success")
            return redirect(url_for("admin.dashboard"))

        flash("Invalid credentials!", "danger")

    return render_template("admin/login.html", form=form)



# ==============================
# DASHBOARD
# ==============================
@admin_bp.route("/dashboard")
@admin_login_required
def dashboard():
    return render_template("admin/dashboard.html",
                           admin_name=session.get("admin_name"))



# ==============================
# USERS
# ==============================
@admin_bp.route("/users")
@admin_login_required
def manage_users():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Farmers")
    farmers = cursor.fetchall()
    conn.close()
    return render_template("admin/manage_users.html", users=farmers)


@admin_bp.route("/users/add", methods=["GET", "POST"])
@admin_login_required
def add_user():
    form = UserForm()
    if form.validate_on_submit():
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO Farmers (name, email, phone, address)
            VALUES (%s, %s, %s, %s)
        """, (form.name.data, form.email.data,
              form.phone.data, form.address.data))
        conn.commit()
        conn.close()

        flash("User added!", "success")
        return redirect(url_for("admin.manage_users"))

    return render_template("admin/add_user.html", form=form)


@admin_bp.route("/users/edit/<int:farmer_id>", methods=["GET", "POST"])
@admin_login_required
def edit_user(farmer_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Farmers WHERE farmer_id=%s", (farmer_id,))
    farmer = cursor.fetchone()
    conn.close()

    if not farmer:
        flash("User not found!", "danger")
        return redirect(url_for("admin.manage_users"))

    form = UserForm(data=farmer)

    if form.validate_on_submit():
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            UPDATE Farmers
            SET name=%s, email=%s, phone=%s, address=%s
            WHERE farmer_id=%s
        """, (form.name.data, form.email.data,
              form.phone.data, form.address.data, farmer_id))
        conn.commit()
        conn.close()

        flash("User updated!", "success")
        return redirect(url_for("admin.manage_users"))

    return render_template("admin/edit_user.html", form=form)


@admin_bp.route("/users/delete/<int:farmer_id>", methods=["POST"])
@csrf.exempt
@admin_login_required
def delete_user(farmer_id):
    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("SET FOREIGN_KEY_CHECKS = 0")
        cursor.execute("DELETE FROM Farmers WHERE farmer_id=%s", (farmer_id,))
        cursor.execute("SET FOREIGN_KEY_CHECKS = 1")
        conn.commit()
        flash("User deleted instantly!", "success")
    except Exception as e:
        conn.rollback()
        flash(f"Delete failed: {e}", "danger")
    finally:
        conn.close()

    return redirect(url_for("admin.manage_users"))



# ==============================
# EQUIPMENT
# ==============================
@admin_bp.route("/equipment")
@admin_login_required
def equipment_list():
    return render_template("admin/equipment_list.html",
                           equipment=get_all_equipment())


@admin_bp.route("/equipment/add", methods=["GET", "POST"])
@admin_login_required
def equipment_add():
    form = EquipmentForm()
    if form.validate_on_submit():
        add_equipment(form.name.data, form.type.data,
                      form.purchase_date.data, form.cost.data)
        flash("Equipment added!", "success")
        return redirect(url_for("admin.equipment_list"))
    return render_template("admin/equipment_form.html", form=form)


@admin_bp.route("/equipment/edit/<int:id>", methods=["GET", "POST"])
@admin_login_required
def equipment_edit(id):
    eq = get_equipment(id)
    if not eq:
        flash("Equipment not found!", "danger")
        return redirect(url_for("admin.equipment_list"))

    form = EquipmentForm(data=eq)

    if form.validate_on_submit():
        update_equipment(id, form.name.data, form.type.data,
                         form.purchase_date.data, form.cost.data)
        flash("Updated!", "success")
        return redirect(url_for("admin.equipment_list"))

    return render_template("admin/equipment_form.html", form=form)


@admin_bp.route("/equipment/delete/<int:id>", methods=["POST"])
@csrf.exempt
@admin_login_required
def equipment_delete(id):
    delete_equipment(id)
    flash("Equipment deleted!", "info")
    return redirect(url_for("admin.equipment_list"))



# ==============================
# PESTS
# ==============================
@admin_bp.route("/pests")
@admin_login_required
def pests_list():
    return render_template("admin/pests_list.html",
                           pests=get_all_pests())


@admin_bp.route("/pests/add", methods=["GET", "POST"])
@admin_login_required
def pest_add():  # FIXED NAME
    form = PestForm()
    if form.validate_on_submit():
        add_pest(form.name.data, form.type.data,
                 form.symptoms.data, form.remedy.data)
        flash("Pest added!", "success")
        return redirect(url_for("admin.pests_list"))
    return render_template("admin/pests_form.html", form=form)


@admin_bp.route("/pests/edit/<int:id>", methods=["GET", "POST"])
@admin_login_required
def pest_edit(id):
    pest = get_pest(id)
    if not pest:
        flash("Not found!", "danger")
        return redirect(url_for("admin.pests_list"))

    form = PestForm(data=pest)

    if form.validate_on_submit():
        update_pest(id, form.name.data, form.type.data,
                    form.symptoms.data, form.remedy.data)
        flash("Updated!", "success")
        return redirect(url_for("admin.pests_list"))

    return render_template("admin/pests_form.html", form=form)


@admin_bp.route("/pests/delete/<int:id>", methods=["POST"])
@csrf.exempt
@admin_login_required
def pests_delete(id):
    delete_pest(id)
    flash("Deleted!", "info")
    return redirect(url_for("admin.pests_list"))



# ==============================
# FARM CROPS
# ==============================
@admin_bp.route("/farm-crops")
@admin_login_required
def farm_crops_list():
    return render_template("admin/farm_crops_list.html",
                           records=get_all_farm_crops())


@admin_bp.route("/farm-crops/add", methods=["GET", "POST"])
@admin_login_required
def farm_crops_add():
    form = FarmCropForm()

    form.farm_id.choices = [(f["farm_id"], f["location"])
                            for f in get_all_farms()]
    form.crop_id.choices = [(c["crop_id"], c["crop_name"])
                            for c in get_all_crops()]

    if form.validate_on_submit():
        add_farm_crop(
            form.farm_id.data,
            form.crop_id.data,
            form.season.data,
            form.year.data
        )
        flash("Farm crop added!", "success")
        return redirect(url_for("admin.farm_crops_list"))

    return render_template("admin/farm_crops_form.html", form=form)


@admin_bp.route("/farm-crops/edit/<int:id>", methods=["GET", "POST"])
@admin_login_required
def farm_crops_edit(id):
    rec = get_farm_crop(id)
    if not rec:
        flash("Record not found!", "danger")
        return redirect(url_for("admin.farm_crops_list"))

    form = FarmCropForm(data=rec)

    form.farm_id.choices = [(f["farm_id"], f["location"])
                            for f in get_all_farms()]
    form.crop_id.choices = [(c["crop_id"], c["crop_name"])
                            for c in get_all_crops()]

    if form.validate_on_submit():
        update_farm_crop(
            id,
            form.farm_id.data,
            form.crop_id.data,
            form.season.data,
            form.year.data
        )
        flash("Updated!", "success")
        return redirect(url_for("admin.farm_crops_list"))

    return render_template("admin/farm_crops_form.html", form=form)


@admin_bp.route("/farm-crops/delete/<int:id>", methods=["POST"])
@csrf.exempt
@admin_login_required
def farm_crops_delete(id):
    delete_farm_crop(id)
    flash("Deleted!", "info")
    return redirect(url_for("admin.farm_crops_list"))



# ==============================
# WEATHER
# ==============================
@admin_bp.route("/weather")
@admin_login_required
def weather_list():
    return render_template("admin/weather_list.html",
                           weather=get_all_weather())


@admin_bp.route("/weather/add", methods=["GET", "POST"])
@admin_login_required
def weather_add():
    form = WeatherForm()

    form.farm_id.choices = [(f["farm_id"], f["location"])
                            for f in get_all_farms()]

    if form.validate_on_submit():
        add_weather(
            form.farm_id.data,
            form.date.data,
            form.temperature.data,
            form.rainfall.data,
            form.humidity.data
        )
        flash("Weather added!", "success")
        return redirect(url_for("admin.weather_list"))

    return render_template("admin/weather_form.html", form=form)


@admin_bp.route("/weather/edit/<int:id>", methods=["GET", "POST"])
@admin_login_required
def weather_edit(id):   # FIXED NAME
    rec = get_weather(id)
    if not rec:
        flash("Weather not found!", "danger")
        return redirect(url_for("admin.weather_list"))

    form = WeatherForm(data=rec)
    form.farm_id.choices = [(f["farm_id"], f["location"])
                            for f in get_all_farms()]

    if form.validate_on_submit():
        update_weather(
            id,
            form.farm_id.data,
            form.date.data,
            form.temperature.data,
            form.rainfall.data,
            form.humidity.data
        )
        flash("Weather updated!", "success")
        return redirect(url_for("admin.weather_list"))

    return render_template("admin/weather_form.html", form=form)


@admin_bp.route("/weather/delete/<int:id>", methods=["POST"])
@csrf.exempt
@admin_login_required
def weather_delete(id):
    delete_weather(id)
    flash("Weather record deleted!", "info")
    return redirect(url_for("admin.weather_list"))


@admin_bp.route("/weather/charts")
@admin_login_required
def weather_charts():
    data = get_all_weather()

    dates = [str(d["date"]) for d in data]
    temps = [float(d["temperature"] or 0) for d in data]
    rain = [float(d["rainfall"] or 0) for d in data]
    hum = [float(d["humidity"] or 0) for d in data]

    return render_template(
        "admin/weather_charts.html",
        dates=dates, temps=temps,
        rain=rain, hum=hum
    )
# ---------------------------
# SIMPLE WEATHER ANALYTICS (SAFE, NO EXISTING CODE CHANGE)
# ---------------------------
@admin_bp.route('/weather-analytics')
@admin_login_required
def weather_analytics():
    conn = get_connection()
    cursor = conn.cursor(pymysql.cursors.DictCursor)  # <-- ensure dict cursor

    cursor.execute("""
        SELECT date, temperature, rainfall, humidity
        FROM Weather_Data
        ORDER BY date ASC
    """)
    rows = cursor.fetchall()
    conn.close()

    dates = [str(r['date']) for r in rows]
    temps = [float(r['temperature'] or 0) for r in rows]
    rain = [float(r['rainfall'] or 0) for r in rows]
    hum = [float(r['humidity'] or 0) for r in rows]

    return render_template(
        'admin/weather_analytics.html',
        dates=dates,
        temps=temps,
        rain=rain,
        hum=hum
    )

@admin_bp.route('/reports')
@admin_login_required
def reports():
    return render_template("admin/reports.html")
@admin_bp.route('/market-price')
@admin_login_required
def market_price_list():
    data = get_all_market_prices()
    return render_template("admin/market_price_list.html", prices=data)



@admin_bp.route('/market-price/add', methods=['GET', 'POST'])
@admin_login_required
def market_price_add():
    form = MarketPriceForm()

    # Load crop choices
    crops = get_all_crops()
    form.crop_id.choices = [(c["crop_id"], c["crop_name"]) for c in crops]

    if form.validate_on_submit():
        add_market_price(
            form.crop_id.data,
            form.date.data,
            form.price_per_unit.data,
            form.market_location.data
        )
        flash("Market price added!", "success")
        return redirect(url_for("admin.market_price_list"))

    return render_template("admin/market_price_form.html", form=form)

@admin_bp.route('/market-price/edit/<int:id>', methods=['GET', 'POST'])
@admin_login_required
def market_price_edit(id):

    record = get_market_price(id)
    if not record:
        flash("Market price not found!", "danger")
        return redirect(url_for("admin.market_price_list"))

    form = MarketPriceForm(data=record)

    crops = get_all_crops()
    form.crop_id.choices = [(c["crop_id"], c["crop_name"]) for c in crops]

    if form.validate_on_submit():
        update_market_price(
            id,
            form.crop_id.data,
            form.date.data,
            form.price_per_unit.data,
            form.market_location.data
        )
        flash("Market price updated!", "success")
        return redirect(url_for("admin.market_price_list"))

    return render_template("admin/market_price_form.html", form=form)
@admin_bp.route('/market-price/delete/<int:id>', methods=['POST'])
@csrf.exempt
@admin_login_required
def market_price_delete(id):
    delete_market_price(id)
    flash("Deleted!", "info")
    return redirect(url_for("admin.market_price_list"))
# ---------------------------
# INSURANCE - LIST
# ---------------------------
@admin_bp.route('/insurance')
@admin_login_required
def insurance_list():
    records = get_all_insurance()
    return render_template('admin/insurance_list.html', records=records)


# ---------------------------
# INSURANCE - ADD
# ---------------------------

@admin_bp.route('/insurance/add', methods=['GET', 'POST'])
@admin_login_required
def insurance_add():
    form = InsuranceForm()

    # Load farmers correctly
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT farmer_id, name FROM Farmers")
    farmers = cursor.fetchall()
    conn.close()

    form.farmer_id.choices = [(f['farmer_id'], f['name']) for f in farmers]

    # Load crops
    form.crop_id.choices = [(c['crop_id'], c['crop_name']) for c in get_all_crops()]

    if form.validate_on_submit():
        add_insurance(
            form.farmer_id.data,
            form.crop_id.data,
            form.policy_number.data,
            form.start_date.data,
            form.end_date.data,
            form.coverage_amount.data
        )
        flash("Insurance added!", "success")
        return redirect(url_for('admin.insurance_list'))

    return render_template('admin/insurance_form.html', form=form)


@admin_bp.route('/insurance/edit/<int:id>', methods=['GET', 'POST'])
@admin_login_required
def insurance_edit(id):
    rec = get_insurance(id)
    if not rec:
        flash("Insurance not found!", "danger")
        return redirect(url_for('admin.insurance_list'))

    form = InsuranceForm(data=rec)

    # Load farmers correctly
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT farmer_id, name FROM Farmers")
    farmers = cursor.fetchall()
    conn.close()

    form.farmer_id.choices = [(f['farmer_id'], f['name']) for f in farmers]

    # Load crops
    form.crop_id.choices = [(c['crop_id'], c['crop_name']) for c in get_all_crops()]

    if form.validate_on_submit():
        update_insurance(
            id,
            form.farmer_id.data,
            form.crop_id.data,
            form.policy_number.data,
            form.start_date.data,
            form.end_date.data,
            form.coverage_amount.data
        )
        flash("Insurance updated!", "success")
        return redirect(url_for('admin.insurance_list'))

    return render_template('admin/insurance_form.html', form=form)


# ---------------------------
# INSURANCE - DELETE
# ---------------------------
@admin_bp.route('/insurance/delete/<int:id>', methods=['POST'])
@csrf.exempt
@admin_login_required
def insurance_delete(id):
    delete_insurance(id)
    flash("Insurance deleted!", "info")
    return redirect(url_for('admin.insurance_list'))
# ==============================
# SALES LIST
# ==============================
@admin_bp.route('/sales')
@admin_login_required
def sales_list():
    records = get_all_sales()
    return render_template('admin/sales_list.html', records=records)


# ==============================
# ADD SALES
# ==============================
@admin_bp.route('/sales/add', methods=['GET','POST'])
@admin_login_required
def sales_add():
    form = SalesForm()

    # Load farm crop choices
    farm_crops = get_all_farm_crops()
    form.farm_crop_id.choices = [(f['farm_crop_id'], f"Farm {f['farm_id']} - Crop {f['crop_id']}") for f in farm_crops]

    if form.validate_on_submit():
        add_sale(
            form.farm_crop_id.data,
            form.quantity.data,
            form.price_per_unit.data,
            form.buyer_name.data,
            form.sale_date.data
        )
        flash("Sale record added!", "success")
        return redirect(url_for('admin.sales_list'))

    return render_template('admin/sales_form.html', form=form)


# ==============================
# EDIT SALES
# ==============================
@admin_bp.route('/sales/edit/<int:id>', methods=['GET','POST'])
@admin_login_required
def sales_edit(id):
    rec = get_sale(id)
    if not rec:
        flash("Sale not found!", "danger")
        return redirect(url_for('admin.sales_list'))

    form = SalesForm(data=rec)

    farm_crops = get_all_farm_crops()
    form.farm_crop_id.choices = [(f['farm_crop_id'], f"Farm {f['farm_id']} - Crop {f['crop_id']}") for f in farm_crops]

    if form.validate_on_submit():
        update_sale(
            id,
            form.farm_crop_id.data,
            form.quantity.data,
            form.price_per_unit.data,
            form.buyer_name.data,
            form.sale_date.data
        )
        flash("Sale updated!", "success")
        return redirect(url_for('admin.sales_list'))

    return render_template('admin/sales_form.html', form=form)


# ==============================
# DELETE SALES
# ==============================
@admin_bp.route('/sales/delete/<int:id>', methods=['POST'])
@csrf.exempt
@admin_login_required
def sales_delete(id):
    delete_sale(id)
    flash("Sale deleted!", "info")
    return redirect(url_for('admin.sales_list'))
@admin_bp.route('/farm-pest-records')
@admin_login_required
def farm_pest_list():
    records = get_all_farm_pest_records()
    return render_template('admin/farm_pest_list.html', records=records)
@admin_bp.route('/farm-pest-records/add', methods=['GET', 'POST'])
@admin_login_required
def farm_pest_add():
    form = FarmPestForm()

    # Load choices
    form.farm_crop_id.choices = [(fc['farm_crop_id'], f"{fc['season']} {fc['year']} - {fc['crop_name']}") 
                                 for fc in get_all_farm_crops()]
    form.pest_id.choices = [(p['pest_id'], p['name']) for p in get_all_pests()]

    if form.validate_on_submit():
        add_farm_pest_record(
            form.farm_crop_id.data,
            form.pest_id.data,
            form.detection_date.data,
            form.treatment.data
        )
        flash("Pest record added!", "success")
        return redirect(url_for('admin.farm_pest_list'))

    return render_template('admin/farm_pest_form.html', form=form)

@admin_bp.route('/farm-pest-records/edit/<int:id>', methods=['GET', 'POST'])
@admin_login_required
def farm_pest_edit(id):
    record = get_farm_pest_record(id)

    if not record:
        flash("Record not found!", "danger")
        return redirect(url_for('admin.farm_pest_list'))

    form = FarmPestForm(data=record)

    form.farm_crop_id.choices = [(fc['farm_crop_id'], f"{fc['season']} {fc['year']} - {fc['crop_name']}")
                                 for fc in get_all_farm_crops()]
    form.pest_id.choices = [(p['pest_id'], p['name']) for p in get_all_pests()]

    if form.validate_on_submit():
        update_farm_pest_record(
            id,
            form.farm_crop_id.data,
            form.pest_id.data,
            form.detection_date.data,
            form.treatment.data
        )
        flash("Record updated!", "success")
        return redirect(url_for('admin.farm_pest_list'))

    return render_template('admin/farm_pest_form.html', form=form)

@admin_bp.route('/farm-pest-records/delete/<int:id>', methods=['POST'])
@csrf.exempt
@admin_login_required
def farm_pest_delete(id):
    delete_farm_pest_record(id)
    flash("Record deleted!", "info")
    return redirect(url_for('admin.farm_pest_list'))
@admin_bp.route('/equipment-allocation')
@admin_login_required
def equipment_allocation_list():
    records = get_all_allocations()
    return render_template("admin/equipment_allocation_list.html", records=records)
@admin_bp.route('/equipment-allocation/add', methods=['GET', 'POST'])
@admin_login_required
def equipment_allocation_add():
    form = EquipmentAllocationForm()

    form.equipment_id.choices = [(e["equipment_id"], e["name"]) for e in get_all_equipment()]
    form.farm_id.choices = [(f["farm_id"], f["location"]) for f in get_all_farms()]

    if form.validate_on_submit():
        add_allocation(
            form.equipment_id.data,
            form.farm_id.data,
            form.start_date.data,
            form.end_date.data
        )
        flash("Equipment allocated!", "success")
        return redirect(url_for("admin.equipment_allocation_list"))

    return render_template("admin/equipment_allocation_form.html", form=form)
@admin_bp.route('/equipment-allocation/edit/<int:id>', methods=['GET', 'POST'])
@admin_login_required
def equipment_allocation_edit(id):
    rec = get_allocation(id)
    if not rec:
        flash("Record not found!", "danger")
        return redirect(url_for('admin.equipment_allocation_list'))

    form = EquipmentAllocationForm(data=rec)

    form.equipment_id.choices = [(e["equipment_id"], e["name"]) for e in get_all_equipment()]
    form.farm_id.choices = [(f["farm_id"], f["location"]) for f in get_all_farms()]

    if form.validate_on_submit():
        update_allocation(
            id,
            form.equipment_id.data,
            form.farm_id.data,
            form.start_date.data,
            form.end_date.data
        )
        flash("Allocation updated!", "success")
        return redirect(url_for("admin.equipment_allocation_list"))

    return render_template("admin/equipment_allocation_form.html", form=form)
@admin_bp.route('/equipment-allocation/delete/<int:id>', methods=['POST'])
@csrf.exempt
@admin_login_required
def equipment_allocation_delete(id):
    delete_allocation(id)
    flash("Allocation deleted!", "info")
    return redirect(url_for("admin.equipment_allocation_list"))

# ==============================
# LOGOUT
# ==============================
@admin_bp.route("/logout")
def logout():
    logout_admin()
    flash("Logged out!", "info")
    return redirect(url_for("admin.login"))
