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


class SkillRequestForm(FlaskForm):
    requested_skill_name = StringField('Skill You Want to Learn', validators=[DataRequired(), Length(max=80)])
    offered_skill_name = StringField('Skill You Offer in Exchange', validators=[DataRequired(), Length(max=80)],
                                    render_kw={"placeholder": "e.g. Python, Italian, Web Design (or 'Peer Mentorship')"})
    message = TextAreaField('Personal Introduction & Learning Proposal', validators=[DataRequired(), Length(min=10, max=800)],
                           render_kw={"rows": 4, "placeholder": "Hi! I saw you are offering... I'd love to exchange skills and can help you with..."})
    submit = SubmitField('Send Skill Exchange Request')


class ScheduleSessionForm(FlaskForm):
    skill_name = StringField('Topic / Skill', validators=[DataRequired(), Length(max=80)])
    scheduled_at = DateTimeLocalField('Date & Time', format='%Y-%m-%dT%H:%M', validators=[DataRequired()])
    duration_minutes = SelectField('Session Duration', choices=[
        ('30', '30 Minutes - Quick sync & review'),
        ('45', '45 Minutes - Focused session'),
        ('60', '60 Minutes - Standard full session'),
        ('90', '90 Minutes - Deep-dive workshop')
    ], default='60')
    session_type = SelectField('Format', choices=[
        ('online', 'Online Video Call'),
        ('in-person', 'In-Person Meetup')
    ], default='online')
    meeting_link_or_location = StringField('Meeting Link or Location', validators=[DataRequired(), Length(max=255)],
                                          render_kw={"placeholder": "e.g. https://meet.google.com/xyz or 'Local Public Library'"})
    notes = TextAreaField('Session Agenda / Notes', validators=[Length(max=500)],
                         render_kw={"rows": 3, "placeholder": "Topics to cover, setup requirements, repos, or prep notes..."})
    submit = SubmitField('Confirm & Schedule Session')


class ReviewForm(FlaskForm):
    rating = SelectField('Overall Rating', choices=[
        ('5', '5 Stars - Outstanding & Inspiring!'),
        ('4', '4 Stars - Great session, very helpful'),
        ('3', '3 Stars - Good, covered the basics'),
        ('2', '2 Stars - Fair, room for improvement'),
        ('1', '1 Star - Disappointing')
    ], default='5')
    tags = StringField('Compliments / Highlights (Comma-separated)', validators=[Length(max=255)],
                      render_kw={"placeholder": "e.g. Patient, Highly Practical, Clear Explanations, Super Friendly"})
    comment = TextAreaField('Detailed Review & Feedback', validators=[DataRequired(), Length(min=10, max=1000)],
                           render_kw={"rows": 4, "placeholder": "Describe what you worked on together, what you learned, and how they helped you grow..."})
    submit = SubmitField('Submit Review')
