from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, TextAreaField, SelectField, DateField, TimeField, FloatField, IntegerField
from wtforms.validators import DataRequired, Email, EqualTo, Length, ValidationError, Optional
from wtforms.ext.sqlalchemy.fields import QuerySelectField
from app.models import User, Category

def get_categories():
    return Category.query.all()

class RegistrationForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired(), Length(min=3, max=80)])
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired(), Length(min=6)])
    confirm_password = PasswordField('Confirm Password', validators=[DataRequired(), EqualTo('password')])
    first_name = StringField('First Name', validators=[DataRequired(), Length(max=100)])
    last_name = StringField('Last Name', validators=[DataRequired(), Length(max=100)])
    phone = StringField('Phone', validators=[DataRequired(), Length(max=20)])
    role = SelectField('Role', choices=[('patient', 'Patient'), ('doctor', 'Doctor')], validators=[DataRequired()])
    submit = SubmitField('Sign Up')
    
    def validate_username(self, username):
        user = User.query.filter_by(username=username.data).first()
        if user:
            raise ValidationError('This username is already taken. Please choose a different one.')
    
    def validate_email(self, email):
        user = User.query.filter_by(email=email.data).first()
        if user:
            raise ValidationError('This email is already registered. Please use a different one.')


class LoginForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired()])
    password = PasswordField('Password', validators=[DataRequired()])
    submit = SubmitField('Login')


class DoctorProfileForm(FlaskForm):
    bio = TextAreaField('Biography', validators=[Optional()])
    education = StringField('Education', validators=[Optional(), Length(max=200)])
    experience_years = IntegerField('Years of Experience', validators=[Optional()])
    consultation_fee = FloatField('Consultation Fee', validators=[Optional()])
    categories = QuerySelectField('Specialties', query_factory=get_categories, allow_blank=True, get_label='name', get_pk=lambda x: x.id)
    submit = SubmitField('Save Profile')


class WorkScheduleForm(FlaskForm):
    date = DateField('Date', validators=[DataRequired()])
    start_time = TimeField('Start Time', validators=[DataRequired()])
    end_time = TimeField('End Time', validators=[DataRequired()])
    submit = SubmitField('Add Schedule')
    
    def validate_end_time(self, end_time):
        if self.start_time.data and end_time.data:
            if self.start_time.data >= end_time.data:
                raise ValidationError('End time must be after start time.')


class AppointmentForm(FlaskForm):
    notes = TextAreaField('Additional Notes', validators=[Optional()])
    submit = SubmitField('Book Appointment')


class MessageForm(FlaskForm):
    content = TextAreaField('Message', validators=[DataRequired(), Length(max=1000)])
    submit = SubmitField('Send')


class CategoryForm(FlaskForm):
    name = StringField('Category Name', validators=[DataRequired(), Length(max=100)])
    description = TextAreaField('Description', validators=[Optional()])
    submit = SubmitField('Save')