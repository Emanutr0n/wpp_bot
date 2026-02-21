from abc import ABC, abstractmethod

class BaseState(ABC):
    """
    Contrato base para todos los estados del bot.
    """

    name: str = "BASE"

    @abstractmethod
    def handle(self, context, message: str):
        """
        Procesa el mensaje del usuario y retorna:
        - respuesta (str)
        - next_state (BaseState | None)
        """
        pass
