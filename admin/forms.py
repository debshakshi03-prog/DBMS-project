# admin/forms.py

from flask_wtf import FlaskForm
from wtforms import (
    StringField,
    PasswordField,
    SubmitField,
    EmailField,
    SelectField,
    IntegerField,
    DecimalField,
    DateField,
    TextAreaField,
)
from wtforms.validators import DataRequired, Length, Email, Optional


# ---------------------------
# Admin Login Form
# ---------------------------
class AdminLoginForm(FlaskForm):
    email = EmailField("Admin Email", validators=[DataRequired(), Email()])
    password = PasswordField("Password", validators=[DataRequired()])
    submit = SubmitField("Login")


# ---------------------------
# Add / Edit User Form
# ---------------------------
class UserForm(FlaskForm):
    name = StringField("Full Name", validators=[DataRequired(), Length(min=3, max=50)])
    email = EmailField("Email", validators=[DataRequired(), Email()])
    phone = StringField("Phone Number", validators=[DataRequired(), Length(min=10, max=15)])
    address = StringField("Address", validators=[DataRequired()])
    submit = SubmitField("Save User")


# ---------------------------
# Delete User Form
# ---------------------------
class DeleteUserForm(FlaskForm):
    submit = SubmitField("Delete User")


# ---------------------------
# Equipment Form
# ---------------------------
class EquipmentForm(FlaskForm):
    name = StringField("Name", validators=[DataRequired()])
    type = StringField("Type", validators=[DataRequired()])
    purchase_date = DateField("Purchase Date", format='%Y-%m-%d', validators=[Optional()])
    cost = DecimalField("Cost", places=2, validators=[Optional()])
    submit = SubmitField("Save")


# ---------------------------
# Pest / Disease Form
# ---------------------------
class PestForm(FlaskForm):
    name = StringField("Name", validators=[DataRequired()])
    type = StringField("Type", validators=[Optional()])
    symptoms = TextAreaField("Symptoms", validators=[Optional()])
    remedy = TextAreaField("Remedy / Treatment", validators=[Optional()])
    submit = SubmitField("Save")


# ---------------------------
# Farm Crop Form
# ---------------------------
class FarmCropForm(FlaskForm):
    farm_id = SelectField("Farm", coerce=int, validators=[DataRequired()])
    crop_id = SelectField("Crop", coerce=int, validators=[DataRequired()])
    season = StringField("Season (e.g. Rabi/Aman/Boro)", validators=[Optional()])
    year = IntegerField("Year", validators=[Optional()])
    submit = SubmitField("Save")


# ---------------------------
# Weather Form
# ---------------------------
class WeatherForm(FlaskForm):
    farm_id = SelectField("Farm", coerce=int, validators=[DataRequired()])
    date = DateField("Date", format='%Y-%m-%d', validators=[DataRequired()])
    temperature = DecimalField("Temperature (°C)", places=2, validators=[Optional()])
    rainfall = DecimalField("Rainfall (mm)", places=2, validators=[Optional()])
    humidity = DecimalField("Humidity (%)", places=2, validators=[Optional()])
    submit = SubmitField("Save")
class MarketPriceForm(FlaskForm):
    crop_id = SelectField("Crop", coerce=int, validators=[DataRequired()])
    date = DateField("Date", format='%Y-%m-%d', validators=[DataRequired()])
    price_per_unit = DecimalField("Price Per Unit", places=2, validators=[DataRequired()])
    market_location = StringField("Market Location", validators=[DataRequired()])
    submit = SubmitField("Save")
from wtforms import StringField, DateField, DecimalField
from wtforms.validators import DataRequired

class InsuranceForm(FlaskForm):
    farmer_id = SelectField("Farmer", coerce=int, validators=[DataRequired()])
    crop_id = SelectField("Crop", coerce=int, validators=[DataRequired()])
    policy_number = StringField("Policy Number", validators=[DataRequired()])
    start_date = DateField("Start Date", format='%Y-%m-%d', validators=[DataRequired()])
    end_date = DateField("End Date", format='%Y-%m-%d', validators=[DataRequired()])
    coverage_amount = DecimalField("Coverage Amount", places=2, validators=[DataRequired()])
    submit = SubmitField("Save")
class SalesForm(FlaskForm):
    farm_crop_id = SelectField("Farm Crop", coerce=int, validators=[DataRequired()])
    quantity = DecimalField("Quantity", places=2, validators=[DataRequired()])
    price_per_unit = DecimalField("Price per Unit", places=2, validators=[DataRequired()])
    buyer_name = StringField("Buyer Name", validators=[DataRequired()])
    sale_date = DateField("Sale Date", format="%Y-%m-%d", validators=[DataRequired()])
    submit = SubmitField("Save")
    
class FarmPestForm(FlaskForm):
    farm_crop_id = SelectField("Farm Crop", coerce=int, validators=[DataRequired()])
    pest_id = SelectField("Pest/Disease", coerce=int, validators=[DataRequired()])
    detection_date = DateField("Detection Date", format='%Y-%m-%d', validators=[DataRequired()])
    treatment = TextAreaField("Treatment", validators=[Optional()])
    submit = SubmitField("Save")
class EquipmentAllocationForm(FlaskForm):
    equipment_id = SelectField("Equipment", coerce=int, validators=[DataRequired()])
    farm_id = SelectField("Farm", coerce=int, validators=[DataRequired()])
    start_date = DateField("Start Date", format='%Y-%m-%d', validators=[DataRequired()])
    end_date = DateField("End Date", format='%Y-%m-%d', validators=[Optional()])
    submit = SubmitField("Save")
