from config import db

class Login(db.Model):
    __tablename__ = "login"

    login_id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(150), unique=True)
    password = db.Column(db.String(255))
