from flask import Blueprint, render_template


organization = Blueprint("organization",
                         __name__,
                         template_folder="../templates/organization")

@organization.route('/')
def dashboard():
    return render_template("organization/dashboard.html")

@organization.route("/nieuw-onderzoek-aanmaken")
def new_research():
    return render_template("organization/create_research.html")