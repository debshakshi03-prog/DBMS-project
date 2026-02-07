from database import db

class FarmerPhone(db.Model):
    __tablename__ = 'Farmer_Phones'
    phone_id = db.Column(db.Integer, primary_key=True)
    farmer_id = db.Column(db.Integer, db.ForeignKey('Farmers.farmer_id'))
    phone_number = db.Column(db.String(20))
