from core.states.base_state import BaseState


class OrderState(BaseState):
    name = "ORDER"

    def handle(self, context, message: str):
        message = message.strip().lower()
        products = context.order.get("products", [])

        # Si no hay productos
        if not products:
            from tenants.cafeteria.states.menu_state import MenuState
            return (
                "🛒 Aún no tienes productos en tu pedido.\n"
                "Escribe *menu* para ver las opciones.",
                MenuState()
            )

        # Calcular total
        total = sum(p["price"] for p in products)

        # Construir resumen base
        summary = "🧾 TU PEDIDO ACTUAL:\n"
        for p in products:
            summary += f"• {p['name']} — ${p['price']:.2f}\n"

        summary += f"\n💵 Total hasta ahora: ${total:.2f}\n\n"

        # Volver al menú
        if message == "menu":
            from tenants.cafeteria.states.menu_state import MenuState
            return None, MenuState()

        # Confirmar pedido
        if message == "confirmar":
            from tenants.cafeteria.services.order_service import OrderService
            from tenants.cafeteria.services.notification_service import NotificationService
            from tenants.cafeteria.config import OWNER_PHONE
            from datetime import datetime
            import logging

            logger = logging.getLogger(__name__)

            try:
                order_id = OrderService.save_order(
                    customer_id=context.user_id,
                    products=products
                )
            except Exception:
                return (
                    "❌ Ocurrió un error al guardar tu pedido. Intenta nuevamente.",
                    self
                )

            order_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            owner_message = "☕ NUEVO PEDIDO\n\n"
            owner_message += f"📅 Fecha y hora: {order_time}\n"
            owner_message += f"🆔 Order ID: {order_id}\n"
            owner_message += f"👤 Cliente: {context.user_id}\n\n"
            owner_message += "🧾 Pedido:\n"

            confirmation = "🧾 TU PEDIDO:\n"

            for p in products:
                owner_message += f"• {p['name']} — ${p['price']:.2f}\n"
                confirmation += f"• {p['name']} — ${p['price']:.2f}\n"

            owner_message += f"\nTotal: ${total:.2f}"
            confirmation += f"\n💵 Total: ${total:.2f}\n"
            confirmation += "\n✅ Pedido confirmado. ¡Gracias por tu compra! ☕"

            # Notificación NO crítica
            try:
                NotificationService.send_order_to_owner(
                    OWNER_PHONE,
                    owner_message
                )
            except Exception as e:
                logger.error(f"Error enviando notificación: {e}")

            context.order["products"] = []

            return confirmation, None

        # Mensaje inválido
        summary += (
            "Escribe *menu* para agregar más productos "
            "o *confirmar* para finalizar tu pedido."
        )

        return summary, self

