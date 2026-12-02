from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, current_user, login_required
from extensions import db
from app.models.user import User
from app.forms.auth_forms import LoginForm, RegisterForm, ForgotPasswordForm

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard.user_dashboard'))
    
    form = RegisterForm()
    if form.validate_on_submit():
        user = User(
            full_name=form.full_name.data.strip(),
            username=form.username.data.strip(),
            email=form.email.data.strip().lower(),
            location=form.location.data.strip() if form.location.data else '',
            role='learner'
        )
        user.set_password(form.password.data)
        db.session.add(user)
        db.session.commit()
        
        flash('Welcome to SkillSwap! Your account has been created. Please sign in to complete your profile.', 'success')
        return redirect(url_for('auth.login'))
        
    return render_template('auth/register.html', form=form)

