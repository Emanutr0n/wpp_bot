from tenants.cafeteria.states.welcome_state import WelcomeState


class Context:
    def __init__(self, user_id: str, tenant: str = "cafeteria", state=None, order=None):
        self.user_id = user_id
        self.tenant = tenant  # 🔥 agregado
        self.current_state = state or WelcomeState()
        self.is_new = False
        self.order = order or {"products": []}

    def set_state(self, state):
        self.current_state = state