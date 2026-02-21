import logging

logger = logging.getLogger(__name__)


class NotificationService:

    @staticmethod
    def send_order_to_owner(owner_phone: str, message: str):
        try:
            logger.info("Enviando pedido al dueño")
            logger.info(f"Número: {owner_phone}")
            logger.info(f"Mensaje:\n{message}")

            # Simulación
            print("\n📤 ENVIANDO PEDIDO AL DUEÑO")
            print(f"📱 Número: {owner_phone}")
            print("📩 Mensaje:")
            print(message)
            print("✅ Pedido enviado (simulado)\n")

        except Exception as e:
            logger.error(f"Error en NotificationService: {e}")
            raise
