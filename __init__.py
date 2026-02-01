from flask import Flask
from flask_wtf.csrf import CSRFProtect

from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Email

from flask import render_template, send_from_directory

import os
from datetime import datetime

from utils import send_message


class FeefbackForm(FlaskForm):
    name = StringField("Name", validators=[DataRequired()])
    email = StringField("Email", validators=[DataRequired(), Email()])
    data = TextAreaField("Question", validators=[DataRequired()])
    submit = SubmitField()


class Application(Flask):
    def __init__(self, import_name, **kwargs):
        super().__init__(import_name, **kwargs)


app = Application(__name__, template_folder="templates")
app.config["SECRET_KEY"] = "It's not possible! No, it's necessary..."

csrf_protection = CSRFProtect()
csrf_protection.init_app(app)


@app.before_request
def check_csrf():
    """Activation of csrf-protection for all locations"""
    csrf_protection.protect()


@app.route("/", methods=["GET", "POST"])
def homepage():
    # form = FeefbackForm()
    # if form.validate_on_submit():
    #     send_message(form.name.data, form.email.data, form.data.data)
    #     return render_template("homepage.html", form=form, form_is_sent=True)
    # return render_template("homepage.html", form=form, form_is_sent=False)
    return render_template("homepage.html", curr_year=datetime.now().year)


@app.route('/robots.txt')
def get_robots():
    return send_from_directory(app.static_folder, "robots.txt")


if __name__ == "__main__":
    app.run()
