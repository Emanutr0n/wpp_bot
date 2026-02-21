import logging

logger = logging.getLogger(__name__)


class NotificationService:

    OWNER_PHONE = "099905385"  # Cambiar por número real del dueño

    @staticmethod
    def notify_owner(user_id: str):
        """
        En el futuro aquí irá la integración con WhatsApp Cloud API.
        Por ahora simulamos notificación.
        """

        message = (
            f"🔔 Solicitud de ayuda personalizada\n"
            f"Cliente: {user_id}"
        )

        # 🔥 Aquí luego enviaremos mensaje real vía Meta
        logger.info(f"Notificando al dueño: {message}")

        print(f"[NOTIFICACIÓN AL DUEÑO] -> {message}")