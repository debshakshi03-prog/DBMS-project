from database import db

class GovernmentScheme(db.Model):
    __tablename__ = 'Government_Schemes'
    scheme_id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    description = db.Column(db.Text)
    benefit_amount = db.Column(db.Numeric(10,2))
