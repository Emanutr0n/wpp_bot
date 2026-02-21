from flask import Flask
from integrations.meta.webhook import webhook_bp
from config.settings import settings
from core.utils.logger import setup_logger
from tenants.cafeteria.storage.orders_repository import OrdersRepository
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)

logger = setup_logger(__name__)

app = Flask(__name__)
app.register_blueprint(webhook_bp)

# Inicializamos repositorio y tablas
repo = OrdersRepository()
repo.init_tables()


@app.route("/health", methods=["GET"])
def health_check():
    return {"status": "ok"}, 200


if __name__ == "__main__":
    logger.info("Starting WhatsApp Bot API")
    logger.info(f"Environment: {settings.ENV}")

    app.run(
        host=settings.HOST,
        port=settings.PORT,
        debug=settings.ENV == "development",
    )