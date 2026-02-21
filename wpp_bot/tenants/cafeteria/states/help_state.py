from core.services.notification_service import NotificationService
from core.repositories.help_requests_repository import HelpRequestsRepository
from tenants.cafeteria.states.welcome_state import WelcomeState


class HelpState:

    name = "HELP"

    def __init__(self):
        self.help_repo = HelpRequestsRepository()

    def handle(self, context, message: str):

        # 1️⃣ Guardar en DB
        self.help_repo.create_help_request(
            user_id=context.user_id,
            tenant=context.tenant
        )

        # 2️⃣ Notificar al dueño
        NotificationService.notify_owner(context.user_id)

        response = (
            "🙌 Hemos notificado al dueño.\n"
            "Se comunicará contigo lo antes posible.\n\n"
            "Si deseas volver al menú escribe *menu*."
        )

        return response, WelcomeState()