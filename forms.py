from flask_wtf import FlaskForm
from flask_wtf.file import FileAllowed, FileField, FileRequired
from wtforms import (
    IntegerField,
    PasswordField,
    SelectField,
    StringField,
    TextAreaField,
)
from wtforms.validators import DataRequired, Email, NumberRange, Optional, Length

from content.islands import ISLANDS

# The catalogue's service lines ("What we do"), plus a catch-all. The empty
# first option is the "Select…" prompt; DataRequired rejects it.
REQUEST_TYPES = [
    ("Meetings & Incentives", "Meetings & Incentives"),
    ("Retreat", "Retreat"),
    ("Destination Wedding", "Destination Wedding"),
    ("Social Celebration", "Social Celebration"),
    ("Corporate Event", "Corporate Event"),
    ("Something else", "Something else"),
]

# Total programme budget (USD). Starts low enough for weddings and small retreats.
BUDGET_RANGES = [
    ("Under $25k", "Under $25k"),
    ("$25k–50k", "$25k–50k"),
    ("$50k–100k", "$50k–100k"),
    ("$100k–250k", "$100k–250k"),
    ("$250k+", "$250k+"),
    ("Not sure yet", "Not sure yet"),
]

ISLAND_CHOICES = [(isle["name"], isle["name"]) for isle in ISLANDS] + [
    ("More than one island", "More than one island"),
    ("Not sure yet", "Not sure yet"),
]

PROMPT = [("", "Select…")]


class EventBriefForm(FlaskForm):
    contact_name = StringField("Your name", validators=[DataRequired(), Length(max=200)])
    company = StringField("Company or organisation (optional)", validators=[Optional(), Length(max=200)])
    email = StringField("E-mail", validators=[DataRequired(), Email(), Length(max=200)])
    phone = StringField("Phone / WhatsApp", validators=[DataRequired(), Length(max=50)])
    country = StringField("Country", validators=[DataRequired(), Length(max=100)])
    request_type = SelectField("Type of request", choices=PROMPT + REQUEST_TYPES,
                               validators=[DataRequired("Please choose a type of request.")])
    island = SelectField("Preferred island", choices=PROMPT + ISLAND_CHOICES,
                         validators=[DataRequired("Please choose an island, or Not sure yet.")])
    group_size = IntegerField("Number of guests", validators=[DataRequired(), NumberRange(min=1, max=5000)])
    preferred_dates = StringField("Preferred dates", validators=[DataRequired(), Length(max=100)])
    budget = SelectField("Total budget (USD)", choices=PROMPT + BUDGET_RANGES,
                         validators=[DataRequired("Please choose a budget, or Not sure yet.")])
    message = TextAreaField("Tell us about your group and what you're dreaming up", validators=[Optional(), Length(max=4000)])
    # honeypot
    website = StringField("Website", validators=[Optional(), Length(max=0)])


class RfpForm(FlaskForm):
    name = StringField("Your name", validators=[DataRequired(), Length(max=200)])
    email = StringField("E-mail", validators=[DataRequired(), Email(), Length(max=200)])
    company = StringField("Company or organisation (optional)", validators=[Optional(), Length(max=200)])
    rfp_file = FileField(
        "RFP document",
        validators=[FileRequired(), FileAllowed(["pdf", "doc", "docx", "ppt", "pptx"], "PDF, Word or PowerPoint files only.")],
    )
    website = StringField("Website", validators=[Optional(), Length(max=0)])


class CallbackForm(FlaskForm):
    name = StringField("Your name", validators=[DataRequired(), Length(max=200)])
    phone = StringField("Phone / WhatsApp", validators=[DataRequired(), Length(max=50)])
    email = StringField("E-mail", validators=[DataRequired(), Email(), Length(max=200)])
    company = StringField("Company or organisation (optional)", validators=[Optional(), Length(max=200)])
    website = StringField("Website", validators=[Optional(), Length(max=0)])


class AdminLoginForm(FlaskForm):
    username = StringField("Username", validators=[DataRequired(), Length(max=100)])
    password = PasswordField("Password", validators=[DataRequired(), Length(max=100)])
