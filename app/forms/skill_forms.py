from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SelectField, IntegerField, DateTimeLocalField, SubmitField
from wtforms.validators import DataRequired, Length, NumberRange, Optional

CATEGORY_CHOICES = [
    ('Programming & Tech', 'Programming & Tech'),
    ('Design & Creative', 'Design & Creative'),
    ('Languages', 'Languages'),
    ('Business & Marketing', 'Business & Marketing'),
    ('Music & Audio', 'Music & Audio'),
    ('Photography & Video', 'Photography & Video'),
    ('Writing & Content', 'Writing & Content'),
    ('Culinary & Cooking', 'Culinary & Cooking'),
    ('Fitness & Wellness', 'Fitness & Wellness'),
    ('Crafts & DIY', 'Crafts & DIY'),
    ('Academics & Science', 'Academics & Science')
]

PROFICIENCY_CHOICES = [
    ('Beginner', 'Beginner (Basic understanding)'),
    ('Intermediate', 'Intermediate (Practical experience)'),
    ('Advanced', 'Advanced (Deep hands-on knowledge)'),
    ('Expert', 'Expert (Professional / Industry level)')
]

class AddUserSkillForm(FlaskForm):
    skill_name = StringField('Skill Name', validators=[DataRequired(), Length(max=80)],
                            render_kw={"placeholder": "e.g. Python, UI/UX Design, Spanish, Acoustic Guitar"})
    category = SelectField('Category', choices=CATEGORY_CHOICES, validators=[DataRequired()])
    proficiency_level = SelectField('Your Proficiency Level', choices=PROFICIENCY_CHOICES, default='Intermediate')
    years_of_experience = IntegerField('Years of Experience', validators=[DataRequired(), NumberRange(min=0, max=50)], default=2)
    description = TextAreaField('What can you teach others?', validators=[Length(max=500)],
                               render_kw={"rows": 3, "placeholder": "Share what specific topics, tools, or techniques you can guide a peer through..."})
    submit = SubmitField('Add Teaching Skill')


class EditUserSkillForm(FlaskForm):
    skill_name = StringField('Skill Name', validators=[DataRequired(), Length(max=80)])
    category = SelectField('Category', choices=CATEGORY_CHOICES, validators=[DataRequired()])
    proficiency_level = SelectField('Your Proficiency Level', choices=PROFICIENCY_CHOICES)
    years_of_experience = IntegerField('Years of Experience', validators=[DataRequired(), NumberRange(min=0, max=50)])
    description = TextAreaField('Description', validators=[Length(max=500)], render_kw={"rows": 3})
    submit = SubmitField('Save Skill')


class AddWantedSkillForm(FlaskForm):
    skill_name = StringField('Skill You Want to Learn', validators=[DataRequired(), Length(max=80)],
                            render_kw={"placeholder": "e.g. Figma, Docker, French, Sourdough Baking"})
    category = SelectField('Category', choices=CATEGORY_CHOICES, validators=[DataRequired()])
    target_level = SelectField('Target Goal Level', choices=[
        ('Beginner', 'Beginner (Get started from scratch)'),
        ('Intermediate', 'Intermediate (Build real projects)'),
        ('Advanced', 'Advanced (Mastery and best practices)')
    ], default='Beginner')
    notes = TextAreaField('Learning Goals / Focus Areas', validators=[Length(max=400)],
                         render_kw={"rows": 3, "placeholder": "What are your specific learning milestones or questions?"})
    submit = SubmitField('Add to Learning Wishlist')

