import os
from .extensions import db
from .models import User

def ensure_admin():
    email = os.getenv('ADMIN_EMAIL')
    password = os.getenv('ADMIN_PASSWORD')
    if not email or not password:
        return
    user = User.query.filter_by(email=email).first()
    if user:
        return
    user = User(email=email)
    user.set_password(password)
    db.session.add(user)
    db.session.commit()
