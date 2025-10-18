from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, TextAreaField, FileField, BooleanField
from wtforms.validators import DataRequired, Email, Length, URL, Optional

class LoginForm(FlaskForm):
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired()])

class ProjectForm(FlaskForm):
    title = StringField('Title', validators=[DataRequired(), Length(max=160)])
    slug = StringField('Slug', validators=[DataRequired(), Length(max=180)])
    short = StringField('Short', validators=[Optional(), Length(max=280)])
    url = StringField('External URL', validators=[Optional(), URL()])
    tags = StringField('Tags (comma separated)', validators=[Optional()])
    body = TextAreaField('Body', validators=[Optional()])
    cover = FileField('Cover image (png/jpg/webp)', validators=[Optional()])

class ContactForm(FlaskForm):
    name = StringField('Name', validators=[DataRequired(), Length(max=120)])
    email = StringField('Email', validators=[DataRequired(), Email()])
    body = TextAreaField('Message', validators=[DataRequired(), Length(min=10)])

class ConfirmForm(FlaskForm):
    confirm = BooleanField('Confirm', validators=[DataRequired()])
