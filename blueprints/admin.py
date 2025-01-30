from flask import Blueprint, render_template, request, redirect, url_for, flash, session


admin = Blueprint("admin",
                  __name__,
                  template_folder="../templates/admin")

@admin.route('/')
def dashboard():
    return render_template("admin/dashboard.html")