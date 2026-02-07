from database import db

class Fertilizer(db.Model):
    __tablename__ = 'Fertilizer'
    fertilizer_id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    type = db.Column(db.String(50))
    manufacturer = db.Column(db.String(100))
    price = db.Column(db.Numeric(10,2))
