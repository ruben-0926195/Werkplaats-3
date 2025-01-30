from flask import Blueprint, render_template, request, redirect, url_for, flash, session


organization = Blueprint("organization",
                         __name__,
                         template_folder="../templates/organization")

@organization.route('/')
def dashboard():
    return render_template("organization/dashboard.html")