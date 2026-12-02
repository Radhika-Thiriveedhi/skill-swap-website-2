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

