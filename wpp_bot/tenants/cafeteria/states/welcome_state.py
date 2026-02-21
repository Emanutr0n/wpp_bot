from core.states.base_state import BaseState
from tenants.cafeteria.states.menu_state import MenuState

class WelcomeState(BaseState):
    name = "WELCOME"

    def handle(self, context, message: str):
        if message.lower() == "menu":
            return None, MenuState()

        return (
            "👋 Hola, bienvenido a la cafetería ☕\n"
            "Escribe *menu* para ver las opciones.",
            self
        )
