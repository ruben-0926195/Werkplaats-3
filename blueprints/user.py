from flask import Blueprint, render_template, request, redirect, url_for, flash, session


user = Blueprint("user",
                 __name__,
                 template_folder="../templates/user")

@user.route('/')
def dashboard():
    return render_template("user/dashboard.html")

@user.route('/profiel')
def profile():
    return render_template("user/profile.html")