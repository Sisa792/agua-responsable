import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "cambia-esto-en-produccion")
    DB_PATH = os.path.join(BASE, "agua.db")
    UPLOAD_FOLDER = os.path.join(BASE, "assets", "uploads")
    MODEL_PATH = os.path.join(BASE, "libraries", "modelo_fugas.keras")
    MAX_CONTENT_LENGTH = 8 * 1024 * 1024  # fotos de hasta 8 MB
