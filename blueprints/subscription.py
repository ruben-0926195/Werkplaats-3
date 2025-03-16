from flask import Blueprint, render_template, request


subscription = Blueprint("subscription",
                        __name__,
                        template_folder="../templates")

@subscription.route("/")     
def subscription_details():
    onderzoek_id = request.args.get("onderzoek_id")
    gebruiker_id = request.args.get("gebruiker_id")
    return render_template("subscription_details.html", onderzoek_id=onderzoek_id, gebruiker_id=gebruiker_id)