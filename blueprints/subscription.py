from flask import Blueprint, render_template


subscription = Blueprint("subscription",
                        __name__,
                        template_folder="../templates")

@subscription.route("/<subscription_id>")     
def subscription_details(subscription_id): 
    return render_template("subscription_details.html", subscription_id=subscription_id)