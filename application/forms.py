from flask_wtf import FlaskForm
from wtforms import StringField, validators

class EnterDBInfo(FlaskForm):
    dbNotes = StringField(label='Items to add to DB', description="db_enter", validators=[validators.DataRequired(), validators.Length(min=0, max=128, message=u'Enter 128 characters or less')])    

class RetrieveDBInfo(FlaskForm):
    numRetrieve = StringField(label='Number of DB Items to Get', description="db_get", validators=[validators.DataRequired(), validators.Regexp(r'^\d{1}$',message=u'Enter a number between 1 and 10')])
