from flask import Blueprint, render_template, redirect, url_for, flash, request, jsonify
from flask_login import login_required, current_user
from extensions import db
from app.models.skill import Skill, UserSkill, WantedSkill
from app.models.user import User
from app.forms.skill_forms import (
    AddUserSkillForm, EditUserSkillForm, AddWantedSkillForm, CATEGORY_CHOICES, PROFICIENCY_CHOICES
)

skill_bp = Blueprint('skills', __name__)

@skill_bp.route('/explore')
def explore_skills():
    search_query = request.args.get('q', '').strip()
    category_filter = request.args.get('category', '').strip()
    level_filter = request.args.get('level', '').strip()

    query = UserSkill.query.join(User).filter(User.is_active == True, UserSkill.is_active == True)

    if search_query:
        query = query.filter(
            (UserSkill.skill_name.ilike(f'%{search_query}%')) |
            (UserSkill.description.ilike(f'%{search_query}%')) |
            (User.full_name.ilike(f'%{search_query}%'))
        )
    
    if category_filter:
        query = query.filter(UserSkill.category == category_filter)
        
    if level_filter:
        query = query.filter(UserSkill.proficiency_level == level_filter)

    skills = query.order_by(UserSkill.created_at.desc()).all()
    
    # Available categories for sidebar / filter pills
    categories = [c[0] for c in CATEGORY_CHOICES]
    levels = [p[0] for p in PROFICIENCY_CHOICES]

    return render_template('skills/explore_skills.html',
                           skills=skills,
                           search_query=search_query,
                           category_filter=category_filter,
                           level_filter=level_filter,
                           categories=categories,
                           levels=levels)


@skill_bp.route('/add', methods=['GET', 'POST'])
@login_required
def add_skill():
    form = AddUserSkillForm()
    if form.validate_on_submit():
        skill = UserSkill(
            user_id=current_user.id,
            skill_name=form.skill_name.data.strip(),
            category=form.category.data,
            proficiency_level=form.proficiency_level.data,
            years_of_experience=form.years_of_experience.data,
            description=form.description.data.strip() if form.description.data else ''
        )
        db.session.add(skill)
        db.session.commit()
        flash(f"'{skill.skill_name}' added to your teaching skills!", 'success')
        return redirect(url_for('profile.my_profile'))

    return render_template('skills/add_skill.html', form=form)


@skill_bp.route('/edit/<int:skill_id>', methods=['GET', 'POST'])
@login_required
def edit_skill(skill_id):
    skill = db.get_or_404(UserSkill, skill_id)
    if skill.user_id != current_user.id and not current_user.is_admin:
        flash("You do not have permission to edit this skill.", "danger")
        return redirect(url_for('profile.my_profile'))

    form = EditUserSkillForm(obj=skill)
    if form.validate_on_submit():
        skill.skill_name = form.skill_name.data.strip()
        skill.category = form.category.data
        skill.proficiency_level = form.proficiency_level.data
        skill.years_of_experience = form.years_of_experience.data
        skill.description = form.description.data.strip() if form.description.data else ''
        db.session.commit()
        flash(f"Skill '{skill.skill_name}' updated successfully.", 'success')
        return redirect(url_for('profile.my_profile'))

    return render_template('skills/edit_skill.html', form=form, skill=skill)


@skill_bp.route('/delete/<int:skill_id>', methods=['POST'])
@login_required
def delete_skill(skill_id):
    skill = db.get_or_404(UserSkill, skill_id)
    if skill.user_id != current_user.id and not current_user.is_admin:
        flash("You do not have permission to delete this skill.", "danger")
        return redirect(url_for('profile.my_profile'))

    name = skill.skill_name
    db.session.delete(skill)
    db.session.commit()
    flash(f"'{name}' removed from your skills.", 'info')
    return redirect(url_for('profile.my_profile'))


@skill_bp.route('/wanted/add', methods=['GET', 'POST'])
@login_required
def add_wanted_skill():
    form = AddWantedSkillForm()
    if form.validate_on_submit():
        wanted = WantedSkill(
            user_id=current_user.id,
            skill_name=form.skill_name.data.strip(),
            category=form.category.data,
            target_level=form.target_level.data,
            notes=form.notes.data.strip() if form.notes.data else ''
        )
        db.session.add(wanted)
        db.session.commit()
        flash(f"'{wanted.skill_name}' added to your learning wishlist!", 'success')
        return redirect(url_for('profile.my_profile'))
        
    return render_template('skills/add_wanted_skill.html', form=form)


@skill_bp.route('/wanted/delete/<int:wanted_id>', methods=['POST'])
@login_required
def delete_wanted_skill(wanted_id):
    wanted = db.get_or_404(WantedSkill, wanted_id)
    if wanted.user_id != current_user.id and not current_user.is_admin:
        flash("You do not have permission to delete this entry.", "danger")
        return redirect(url_for('profile.my_profile'))

    name = wanted.skill_name
    db.session.delete(wanted)
    db.session.commit()
    flash(f"'{name}' removed from your wishlist.", 'info')
    return redirect(url_for('profile.my_profile'))


@skill_bp.route('/<int:skill_id>')
def skill_details(skill_id):
    skill = db.get_or_404(UserSkill, skill_id)
    # Other people who teach similar skills or in the same category
    related_skills = UserSkill.query.filter(
        UserSkill.category == skill.category,
        UserSkill.id != skill.id
    ).limit(3).all()
    return render_template('skills/skill_details.html', skill=skill, related_skills=related_skills)



@skill_bp.route('/api/list')
def api_list():
    """Return active community offered skills as JSON with optional category filter."""
    category = request.args.get('category', '').strip()
    query = UserSkill.query.join(User).filter(
        User.is_active == True, UserSkill.is_active == True
    )
    if category:
        query = query.filter(UserSkill.category == category)
    skills = query.order_by(UserSkill.created_at.desc()).all()
    return jsonify([{
        'id': s.id,
        'skill_name': s.skill_name,
        'category': s.category,
        'proficiency_level': s.proficiency_level,
        'years_of_experience': s.years_of_experience,
        'instructor': s.user.full_name if s.user else None,
    } for s in skills])



@skill_bp.route('/api/categories')
def api_categories():
    """Return supported skill categories and proficiency levels."""
    return jsonify({
        'categories': [c[0] for c in CATEGORY_CHOICES],
        'levels': [p[0] for p in PROFICIENCY_CHOICES],
    })
