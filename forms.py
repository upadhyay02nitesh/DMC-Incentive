from flask_wtf import FlaskForm
from datetime import date, timedelta

from flask_wtf.file import FileAllowed, FileField, FileRequired, FileSize
from wtforms import (
    BooleanField,
    DateField,
    IntegerField,
    PasswordField,
    SelectField,
    StringField,
    TextAreaField,
)
from wtforms.validators import DataRequired, Email, NumberRange, Optional, Length, Regexp, ValidationError

from content.islands import ISLANDS

# The catalogue's service lines ("What we do"), plus a catch-all. The empty
# first option is the "Select…" prompt; DataRequired rejects it.
REQUEST_TYPES = [
    ("Meetings & Incentives", "Meetings & Incentives"),
    ("Corporate Retreat", "Corporate Retreat"),
    ("Destination Wedding", "Destination Wedding"),
    ("Private Celebration", "Private Celebration"),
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

# Vercel rejects request bodies over 4.5 MB before Flask sees them, so the RFP cap
# sits just under that (config.MAX_CONTENT_LENGTH matches; forms.js checks first).
RFP_MAX_BYTES = 4 * 1024 * 1024
RFP_MAX_LABEL = "4 MB"

# Dates more than this far ahead are almost certainly typos (2207 for 2027).
MAX_YEARS_AHEAD = 4


def _one_line(value):
    """Trim and collapse whitespace; drops CR/LF so nothing can reach a mail header."""
    return " ".join(value.split()) if isinstance(value, str) else value


def _trim(value):
    return value.strip() if isinstance(value, str) else value


ONE_LINE = [_one_line]
PHONE = Regexp(r"^\+?[0-9 ()./-]{7,25}$", message="Please enter a phone number with country code, e.g. +1 555 123 4567.")


def _digits_check(form, field):
    if field.data and sum(ch.isdigit() for ch in field.data) < 7:
        raise ValidationError("Please enter a full phone number, including the country code.")


def format_dates(start, end, flexible=False):
    """'12–16 Mar 2027 · 4 nights' style text for mail, WhatsApp and the admin."""
    nights = (end - start).days
    if start.year != end.year:
        span = f"{start.day} {start:%b %Y} – {end.day} {end:%b %Y}"
    elif start.month != end.month:
        span = f"{start.day} {start:%b} – {end.day} {end:%b %Y}"
    elif nights:
        span = f"{start.day}–{end.day} {end:%b %Y}"
    else:
        span = f"{start.day} {start:%b %Y}"
    text = f"{span} · {nights} night{'s' if nights != 1 else ''}" if nights else span
    return text + (" (flexible)" if flexible else "")


class EventBriefForm(FlaskForm):
    contact_name = StringField("Your name", filters=ONE_LINE, validators=[DataRequired(), Length(max=200)])
    company = StringField("Company or organisation (optional)", filters=ONE_LINE, validators=[Optional(), Length(max=200)])
    email = StringField("E-mail", filters=ONE_LINE, validators=[DataRequired(), Email(), Length(max=200)])
    phone = StringField("Phone / WhatsApp", filters=ONE_LINE, validators=[DataRequired(), Length(max=50), PHONE, _digits_check])
    country = StringField("Country", filters=ONE_LINE, validators=[DataRequired(), Length(max=100)])
    request_type = SelectField("Type of request", choices=PROMPT + REQUEST_TYPES,
                               validators=[DataRequired("Please choose a type of request.")])
    island = SelectField("Preferred island", choices=PROMPT + ISLAND_CHOICES,
                         validators=[DataRequired("Please choose an island, or Not sure yet.")])
    group_size = IntegerField("Number of guests", validators=[DataRequired(), NumberRange(min=1, max=5000)])
    # Real date pickers on the site; preferred_dates is the text the rest of the
    # pipeline stores (mail, WhatsApp, database, admin, Excel). The website fills it
    # from the two dates; the chat assistant passes free text instead.
    date_from = DateField("Arrival", validators=[Optional()])
    date_to = DateField("Departure", validators=[Optional()])
    dates_flexible = BooleanField("My dates are flexible")
    preferred_dates = StringField("Preferred dates", filters=ONE_LINE, validators=[Optional(), Length(max=100)])
    budget = SelectField("Total budget (USD)", choices=PROMPT + BUDGET_RANGES,
                         validators=[DataRequired("Please choose a budget, or Not sure yet.")])
    message = TextAreaField("Tell us about your group and what you're dreaming up", filters=[_trim], validators=[Optional(), Length(max=4000)])
    # honeypot
    website = StringField("Website", filters=ONE_LINE, validators=[Optional(), Length(max=0)])

    def validate(self, extra_validators=None):
        ok = super().validate(extra_validators)
        start, end = self.date_from.data, self.date_to.data
        if start or end or not (self.preferred_dates.data or "").strip():
            today = date.today()
            latest = today + timedelta(days=365 * MAX_YEARS_AHEAD)
            if not start:
                self.date_from.errors = list(self.date_from.errors) + ["Please choose an arrival date."]
                ok = False
            elif start < today - timedelta(days=1):  # one day of grace: the server runs on UTC
                self.date_from.errors = list(self.date_from.errors) + ["Arrival can't be in the past."]
                ok = False
            elif start > latest:
                self.date_from.errors = list(self.date_from.errors) + ["Please check the year of your arrival date."]
                ok = False
            if not end:
                self.date_to.errors = list(self.date_to.errors) + ["Please choose a departure date."]
                ok = False
            elif start and end < start:
                self.date_to.errors = list(self.date_to.errors) + ["Departure must be on or after arrival."]
                ok = False
            elif start and (end - start).days > 60:
                self.date_to.errors = list(self.date_to.errors) + ["Programmes run up to 60 nights; tell us more in the message."]
                ok = False
            if ok:
                self.preferred_dates.data = format_dates(start, end, self.dates_flexible.data)
        return ok


class RfpForm(FlaskForm):
    name = StringField("Your name", filters=ONE_LINE, validators=[DataRequired(), Length(max=200)])
    email = StringField("E-mail", filters=ONE_LINE, validators=[DataRequired(), Email(), Length(max=200)])
    company = StringField("Company or organisation (optional)", filters=ONE_LINE, validators=[Optional(), Length(max=200)])
    rfp_file = FileField(
        "RFP document",
        validators=[
            FileRequired("Please attach your RFP document."),
            FileAllowed(["pdf", "doc", "docx", "ppt", "pptx"], "PDF, Word or PowerPoint files only."),
            FileSize(max_size=RFP_MAX_BYTES, message=f"That file is over {RFP_MAX_LABEL}. Please send a smaller copy, or e-mail it to us."),
        ],
    )
    website = StringField("Website", filters=ONE_LINE, validators=[Optional(), Length(max=0)])


class CallbackForm(FlaskForm):
    name = StringField("Your name", filters=ONE_LINE, validators=[DataRequired(), Length(max=200)])
    phone = StringField("Phone / WhatsApp", filters=ONE_LINE, validators=[DataRequired(), Length(max=50), PHONE, _digits_check])
    email = StringField("E-mail", filters=ONE_LINE, validators=[DataRequired(), Email(), Length(max=200)])
    company = StringField("Company or organisation (optional)", filters=ONE_LINE, validators=[Optional(), Length(max=200)])
    website = StringField("Website", filters=ONE_LINE, validators=[Optional(), Length(max=0)])


class AdminLoginForm(FlaskForm):
    username = StringField("Username", validators=[DataRequired(), Length(max=100)])
    password = PasswordField("Password", validators=[DataRequired(), Length(max=100)])
