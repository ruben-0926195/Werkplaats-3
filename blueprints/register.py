from flask import Blueprint, render_template, request, redirect, url_for, flash, session


register = Blueprint("auth",
                __name__,
                template_folder="../templates/auth")

@register.route('/')
def dashboard():
    return render_template("auth/register.html")