from flask import Blueprint, render_template, request, redirect, url_for, flash, make_response
from .extensions import db
from .models import Project, Tag, Message
from .forms import ContactForm
from .email import send_mail

public_bp = Blueprint('public', __name__)

@public_bp.get('/')
def index():
    q = request.args.get('q','').strip().lower()
    tag = request.args.get('tag','').strip().lower()
    projects = Project.query.order_by(Project.created_at.desc()).all()
    if q:
        projects = [p for p in projects if q in (p.title+p.short+p.body).lower()]
    if tag:
        projects = [p for p in projects if any(t.name.lower()==tag for t in p.tags)]
    return render_template('public/index.html', projects=projects, q=q, tag=tag)

@public_bp.get('/project/<slug>')
def project_detail(slug):
    p = Project.query.filter_by(slug=slug).first_or_404()
    return render_template('public/project_detail.html', p=p)

@public_bp.route('/contact', methods=['GET','POST'])
def contact():
    form = ContactForm()
    if form.validate_on_submit():
        m = Message(name=form.name.data, email=form.email.data, body=form.body.data)
        db.session.add(m); db.session.commit()
        send_mail(subject="New message from portfolio", body=f"From: {m.name} <{m.email}>\n\n{m.body}", to_addr=m.email)
        flash('Thanks! Your message has been sent.', 'success')
        return redirect(url_for('public.contact'))
    return render_template('public/contact.html', form=form)

@public_bp.post('/theme')
def theme_toggle():
    theme = request.form.get('theme', 'light')
    resp = make_response(redirect(request.referrer or url_for('public.index')))
    resp.set_cookie('theme', theme, max_age=60*60*24*365)
    return resp
