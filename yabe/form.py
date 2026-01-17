from wtforms import Form, StringField, DateTimeField, BooleanField, TextAreaField, PasswordField
from wtforms.validators import Length, DataRequired

class AppointmentForm(Form):
    title = StringField('Title', [Length(max=255)])
    start = DateTimeField('Start', [DataRequired()])
    end = DateTimeField('End')
    allday = BooleanField('All Day')
    location = StringField('Location', [Length(max=255)])
    description = TextAreaField('Description')


class LoginForm(Form):
    username = StringField('Username', [DataRequired()])
    password = PasswordField('Password', [DataRequired()])
