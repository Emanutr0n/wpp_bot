import os


class Settings:
    """
    Configuración central de la aplicación.
    Todas las variables de entorno se leen aquí.
    """

    # Entorno
    ENV = os.getenv("ENV", "development")

    # Meta / WhatsApp
    META_VERIFY_TOKEN = os.getenv("META_VERIFY_TOKEN", "dev_verify_token")
    META_ACCESS_TOKEN = os.getenv("META_ACCESS_TOKEN", "dev_access_token")
    META_PHONE_NUMBER_ID = os.getenv("META_PHONE_NUMBER_ID", "dev_phone_id")

    # Servidor
    HOST = os.getenv("HOST", "0.0.0.0")
    PORT = int(os.getenv("PORT", 5000))

    # Logging
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")


settings = Settings()