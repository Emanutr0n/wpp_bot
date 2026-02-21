from flask import Blueprint, request
from core.bot_engine import BotEngine
from config.settings import settings
from core.utils.logger import setup_logger






def parse_incoming_message(payload: dict) -> dict | None:
    """
    Extrae información relevante del payload de WhatsApp.
    Retorna None si el evento no es un mensaje de texto.
    """
    try:
        entry = payload["entry"][0]
        change = entry["changes"][0]
        value = change["value"]

        messages = value.get("messages")
        if not messages:
            return None

        message = messages[0]

        if message.get("type") != "text":
            return None

        return {
            "from": message["from"],
            "text": message["text"]["body"],
            "timestamp": message["timestamp"],
        }

    except (KeyError, IndexError, TypeError) as e:
        logger.warning(f"Failed to parse incoming message: {e}")
        return None
    





logger = setup_logger(__name__)
bot_engine = BotEngine()



webhook_bp = Blueprint("webhook", __name__)

@webhook_bp.route("/webhook", methods=["GET"])
def verify_webhook():
    """
    Endpoint usado por Meta para verificar el webhook.
    """
    verify_token = request.args.get("hub.verify_token")
    challenge = request.args.get("hub.challenge")

    if verify_token == settings.META_VERIFY_TOKEN:
        logger.info("Webhook verification successful")
        return challenge, 200

    logger.warning("Webhook verification failed")
    return "Invalid verify token", 403

@webhook_bp.route("/webhook", methods=["POST"])
def receive_message():
    payload = request.get_json()
    logger.info("Incoming webhook event received")

    message = parse_incoming_message(payload)

    if message:
        logger.info(
            f"Message received from {message['from']}: {message['text']}"
        )
        bot_engine.handle_message(message)
    else:
        logger.info("No valid text message found in event")

    return "EVENT_RECEIVED", 200

