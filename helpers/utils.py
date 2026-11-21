import os
import uuid
from functools import wraps

from flask import flash, redirect, session, url_for

from config.config import Config


def login_required(f):
    @wraps(f)
    def inner(*a, **k):
        if "user_id" not in session:
            flash("Inicia sesión para continuar.", "warning")
            return redirect(url_for("auth.login"))
        return f(*a, **k)
    return inner


def admin_required(f):
    @wraps(f)
    def inner(*a, **k):
        if session.get("tipo") != "admin":
            flash("Solo el administrador puede entrar ahí.", "danger")
            return redirect(url_for("inicio"))
        return f(*a, **k)
    return inner


def guardar_foto(archivo):
    """Guarda la foto con nombre unico. Devuelve el nombre o None."""
    if not archivo or not archivo.filename:
        return None
    ext = archivo.filename.rsplit(".", 1)[-1].lower()
    if ext not in {"jpg", "jpeg", "png", "webp"}:
        return None
    nombre = f"{uuid.uuid4().hex}.{ext}"
    archivo.save(os.path.join(Config.UPLOAD_FOLDER, nombre))
    return nombre
