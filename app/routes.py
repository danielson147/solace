from flask import Blueprint, request
from app.services.safety import is_high_risk, wants_human
from app.services.llm_service import generate_response
from app.services.handover import handover
from app.services.language import detect_language, translate_output

webhook = Blueprint("webhook", __name__)

@webhook.route("/webhook", methods=["POST"])
def handle():
    msg = request.form.get("Body")

    lang = detect_language(msg)

    # HUMAN HANDOVER
    if wants_human(msg):
        response = handover(msg)
        return translate_output(response, lang)

    # HIGH RISK
    if is_high_risk(msg):
        response = ("I'm really sorry you're feeling this way. "
                    "You are not alone. Would you like me to connect you "
                    "to someone who can help right now?")
        return translate_output(response, lang)

    # NORMAL FLOW
    response = generate_response(msg)
    return translate_output(response, lang)
