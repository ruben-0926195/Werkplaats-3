from flask import Blueprint, render_template, request

admin = Blueprint("admin",
                  __name__,
                  template_folder="../templates/admin")

@admin.route('/')
def dashboard():
    return render_template("admin/dashboard.html")

@admin.route("/user-detail")
def user_detail():
    user_id = request.args.get("id")
    if not user_id:
        return "Geen gebruiker ID opgegeven", 400
    return render_template("admin/users-details.html", user_id=user_id)

@admin.route("/research-detail")
def research_detail():
    research_id = request.args.get("id")
    if not research_id:
        return "Geen onderzoek ID opgegeven", 400
    return render_template("admin/onderzoek-details.html", research_id=research_id)


@admin.route("/organization-detail")
def organization_detail():
    organization_id = request.args.get("id")
    if not organization_id:
        return "Geen organisatie ID opgegeven", 400
    return render_template("admin/organisatie_details.html", organization_id=organization_id)

@admin.route("/subscription_details")
def subscription_detail():
    subscription_id = request.args.get("id")
    if not subscription_id:
        return "Geen registratie ID opgegeven", 400
    return render_template("admin/subscription_details.html", subscription_id=subscription_id)