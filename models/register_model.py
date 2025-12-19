from config import db

class Registration(db.Model):
    __tablename__ = "registration"

    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(100))
    last_name = db.Column(db.String(100))
    dob = db.Column(db.Date)
    email = db.Column(db.String(150), unique=True)
    phone_number = db.Column(db.String(15))
    gender = db.Column(db.String(15))
    address = db.Column(db.Text)
