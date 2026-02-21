import logging
from tenants.cafeteria.storage.orders_repository import OrdersRepository

logger = logging.getLogger(__name__)


class OrderService:

    @staticmethod
    def save_order(customer_id: str, products: list):

        if not products:
            raise ValueError("No se puede guardar un pedido vacío")

        try:
            repository = OrdersRepository()
            return repository.save(customer_id, products)

        except Exception as e:
            logger.error(f"Error en OrderService: {e}")
            raise Exception("No se pudo guardar el pedido")

