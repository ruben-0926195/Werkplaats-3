from flask import Blueprint, render_template


admin = Blueprint("admin",
                  __name__,
                  template_folder="../templates/admin")

@admin.route('/')
def dashboard():
    return render_template("admin/dashboard.html")