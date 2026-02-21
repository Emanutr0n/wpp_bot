from core.states.base_state import BaseState


class MenuState(BaseState):
    name = "MENU"

    MENU_OPTIONS = {
        "1": {"name": "Café", "price": 1.50},
        "2": {"name": "Capuccino", "price": 2.50},
        "3": {"name": "Latte", "price": 3.00},
    }

    def handle(self, context, message: str):
        message = message.strip().lower()

        # Mostrar menú
        if message == "menu" or not message:
            menu_text = "📋 MENÚ\n"
            for k, v in self.MENU_OPTIONS.items():
                menu_text += f"{k}️⃣ {v['name']} — ${v['price']:.2f}\n"

            menu_text += (
                "\n✍️ Puedes pedir varias opciones separando los números con coma.\n"
                "Ejemplo: 1,2\n\n"
                "Escribe tu elección:\n\n"
                "Si en algun momento necesitas atencion personalisada, solamente escribe ¨ayuda¨ y nos contactaremos contigo"
            )

            return menu_text, self

        selections = [s.strip() for s in message.split(",")]

        valid_products = []

        for option in selections:
            if option in self.MENU_OPTIONS:
                valid_products.append(self.MENU_OPTIONS[option])

        if not valid_products:
            return (
                "❌ Opción no válida.\n"
                "Escribe *menu* para ver las opciones.",
                self
            )

        # Inicializar pedido si no existe
        context.order.setdefault("products", [])

        # Agregar productos UNA SOLA VEZ
        for product in valid_products:
            context.order["products"].append({
                "name": product["name"],
                "price": product["price"]
            })

        from tenants.cafeteria.states.order_state import OrderState
        return None, OrderState()
