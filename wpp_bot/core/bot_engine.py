import logging
from core.context import Context
from core.repositories.sessions_repository import SessionsRepository
from core.state_factory import StateFactory
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)
SESSION_TIMEOUT_MINUTES = 10


class BotEngine:

    def __init__(self):
        self.sessions_repo = SessionsRepository()
        self.sessions_repo.init_tables()

    def handle_message(self, message: dict):

        user_id = message.get("from")
        text = message.get("text", "").strip()

        context = self._get_or_restore_context(user_id)

        # SALIR
        if text.lower() == "salir":
            self.sessions_repo.delete_session(user_id)
            print("BOT RESPONSE: 👋 Pedido cancelado.")
            return
        
        if text.lower() == "ayuda":
            from tenants.cafeteria.states.help_state import HelpState

            context = self._get_or_restore_context(user_id)
            context.current_state = HelpState()

            response, next_state = context.current_state.handle(context, text)

            self.sessions_repo.save_session(
                user_id=user_id,
                state=next_state.name,
                order_data=context.order
            )

            print("BOT RESPONSE:", response)
            return

        # FLUJO NORMAL
        response, next_state = context.current_state.handle(context, text)

        # Pedido confirmado → reset sesión
        if next_state is None:
            print("BOT RESPONSE:", response)
            self.sessions_repo.delete_session(user_id)
            return

        # Actualizar estado
        context.current_state = next_state

        # Guardar sesión en DB
        self.sessions_repo.save_session(
            user_id=user_id,
            state=context.current_state.name,
            order_data=context.order
        )

        if response is None:
            response, _ = context.current_state.handle(context, "")

        print("BOT RESPONSE:", response)

        logger.info(
            f"User {user_id} | New State: {context.current_state.name}"
        )

    def _get_or_restore_context(self, user_id: str) -> Context:

        session_data = self.sessions_repo.get_session(user_id)

        if session_data:

            updated_at_str = session_data.get("updated_at")

            if updated_at_str:
                updated_at = datetime.strptime(
                    updated_at_str,
                    "%Y-%m-%d %H:%M:%S"
                )

                if datetime.now() - updated_at > timedelta(minutes=SESSION_TIMEOUT_MINUTES):
                    # 🔥 Sesión expirada
                    self.sessions_repo.delete_session(user_id)
                    return Context(user_id)

            context = Context(
                user_id=user_id,
                state=StateFactory.create(session_data["state"]),
                order=session_data.get("order_data", {})
            )

            return context

        return Context(user_id)