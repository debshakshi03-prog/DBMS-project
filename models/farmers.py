from database import db

class Farmer(db.Model):
    __tablename__ = 'Farmers'
    farmer_id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    gender = db.Column(db.String(10))
    address = db.Column(db.String(200))
    date_of_birth = db.Column(db.Date)
