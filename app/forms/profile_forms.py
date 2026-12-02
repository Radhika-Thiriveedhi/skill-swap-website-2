from flask_wtf import FlaskForm
from flask_wtf.file import FileField, FileAllowed
from wtforms import StringField, TextAreaField, SelectField, SubmitField, PasswordField
from wtforms.validators import DataRequired, Length, EqualTo

class EditProfileForm(FlaskForm):
    full_name = StringField('Full Name', validators=[DataRequired(), Length(min=2, max=100)])
    location = StringField('Location (City, Country)', validators=[Length(max=120)])
    bio = TextAreaField('About Me', validators=[Length(max=600)], 
                        render_kw={"rows": 4, "placeholder": "Tell others about your passions, background, and what drives you to learn or teach..."})
    availability = SelectField('Weekly Availability', choices=[
        ('Flexible', 'Flexible / Anytime'),
        ('Weekends Only', 'Weekends Only'),
        ('Weekday Evenings', 'Weekday Evenings (After 5 PM)'),
        ('Weekday Mornings', 'Weekday Mornings'),
        ('1-2 Hours/Week', '1-2 Hours / Week'),
        ('3-5 Hours/Week', '3-5 Hours / Week'),
        ('5+ Hours/Week', '5+ Hours / Week')
    ], default='Flexible')
    avatar_file = FileField('Profile Photo', validators=[FileAllowed(['jpg', 'jpeg', 'png', 'webp', 'gif'], 'Images only!')])
    submit = SubmitField('Save Profile Changes')


class ChangePasswordForm(FlaskForm):
    current_password = PasswordField('Current Password', validators=[DataRequired()])
    new_password = PasswordField('New Password', validators=[DataRequired(), Length(min=6)])
    confirm_password = PasswordField('Confirm New Password', validators=[DataRequired(), EqualTo('new_password', message='Passwords must match.')])
    submit = SubmitField('Update Password')


class ReportUserForm(FlaskForm):
    reason = SelectField('Reason for Report', choices=[
        ('Inappropriate Content', 'Inappropriate or offensive content'),
        ('Spam or Scam', 'Spam, advertising, or scamming'),
        ('No-Show / Unreliable', 'Repeated no-show for scheduled sessions'),
        ('Harassment', 'Harassment or disrespectful behavior'),
        ('Other', 'Other violation')
    ], validators=[DataRequired()])
    details = TextAreaField('Additional Details', validators=[DataRequired(), Length(min=10, max=1000)],
                            render_kw={"rows": 4, "placeholder": "Please provide specific details to help our moderation team investigate..."})
    submit = SubmitField('Submit Report')
