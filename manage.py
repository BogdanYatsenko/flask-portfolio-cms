from flask.cli import FlaskGroup
from app import create_app
from app.extensions import db
from app.models import User

def create_app_cli():
    return create_app()

cli = FlaskGroup(create_app=create_app_cli)

@cli.command('create-admin')
def create_admin():
    import getpass
    email = input('Admin email: ').strip()
    password = getpass.getpass('Admin password: ')
    if not email or not password:
        print('Email and password required')
        return
    u = User.query.filter_by(email=email).first()
    if u:
        print('Admin already exists')
        return
    u = User(email=email)
    u.set_password(password)
    db.session.add(u); db.session.commit()
    print('Admin created')

if __name__ == '__main__':
    cli()
