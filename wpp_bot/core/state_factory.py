from tenants.cafeteria.states.welcome_state import WelcomeState
from tenants.cafeteria.states.menu_state import MenuState
from tenants.cafeteria.states.order_state import OrderState
from tenants.cafeteria.states.help_state import HelpState


class StateFactory:

    @staticmethod
    def create(state_name: str):

        states = {
            "WELCOME": WelcomeState,
            "MENU": MenuState,
            "ORDER": OrderState,
             "HELP": HelpState,
        }

        state_class = states.get(state_name)

        if not state_class:
            return WelcomeState()

        return state_class()