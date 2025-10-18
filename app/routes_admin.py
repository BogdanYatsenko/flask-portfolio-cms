import os
from flask import Blueprint, render_template, request, redirect, url_for, flash, current_app
from flask_login import login_user, login_required, current_user, logout_user
from .extensions import db
from .models import User, Project, Tag
from .forms import LoginForm, ProjectForm
from .utils import save_upload, slugify

admin_bp = Blueprint('admin', __name__, template_folder='templates')

@admin_bp.route('/login', methods=['GET','POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('admin.dashboard'))
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()
        if user and user.check_password(form.password.data):
            login_user(user)
            return redirect(url_for('admin.dashboard'))
        flash('Invalid credentials', 'danger')
    return render_template('admin/login.html', form=form)

@admin_bp.get('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('admin.login'))

@admin_bp.get('/')
@login_required
def dashboard():
    projects = Project.query.order_by(Project.created_at.desc()).all()
    return render_template('admin/dashboard.html', projects=projects)

@admin_bp.route('/project/new', methods=['GET','POST'])
@login_required
def project_new():
    form = ProjectForm()
    if form.validate_on_submit():
        slug = form.slug.data or slugify(form.title.data)
        p = Project(
            title=form.title.data,
            slug=slugify(slug),
            short=form.short.data or '',
            body=form.body.data or '',
            url=form.url.data or '',
        )
        # tags
        tag_names = [t.strip() for t in (form.tags.data or '').split(',') if t.strip()]
        tags = []
        for name in tag_names:
            t = Tag.query.filter_by(name=name).first()
            if not t:
                t = Tag(name=name)
                db.session.add(t)
            tags.append(t)
        p.tags = tags
        # cover
        cover_url = save_upload(form.cover.data, current_app.config['UPLOAD_FOLDER'])
        if cover_url:
            p.cover_image = cover_url
        db.session.add(p)
        db.session.commit()
        flash('Project created', 'success')
        return redirect(url_for('admin.dashboard'))
    return render_template('admin/project_form.html', form=form, action='Create')

@admin_bp.route('/project/<int:pid>/edit', methods=['GET','POST'])
@login_required
def project_edit(pid):
    p = Project.query.get_or_404(pid)
    form = ProjectForm(obj=p)
    if form.validate_on_submit():
        p.title = form.title.data
        p.slug = slugify(form.slug.data or p.title)
        p.short = form.short.data or ''
        p.body = form.body.data or ''
        p.url = form.url.data or ''
        # tags
        tag_names = [t.strip() for t in (form.tags.data or '').split(',') if t.strip()]
        tags = []
        for name in tag_names:
            t = Tag.query.filter_by(name=name).first()
            if not t:
                t = Tag(name=name)
                db.session.add(t)
            tags.append(t)
        p.tags = tags
        # cover
        cover_url = save_upload(form.cover.data, current_app.config['UPLOAD_FOLDER'])
        if cover_url:
            p.cover_image = cover_url
        db.session.commit()
        flash('Project updated', 'success')
        return redirect(url_for('admin.dashboard'))
    # pre-fill tags
    form.tags.data = ', '.join(t.name for t in p.tags)
    return render_template('admin/project_form.html', form=form, action='Update')

@admin_bp.post('/project/<int:pid>/delete')
@login_required
def project_delete(pid):
    p = Project.query.get_or_404(pid)
    db.session.delete(p)
    db.session.commit()
    flash('Project deleted', 'info')
    return redirect(url_for('admin.dashboard'))
