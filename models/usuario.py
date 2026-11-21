from werkzeug.security import check_password_hash, generate_password_hash

from models import query


def crear(nombre, correo, password):
    """Devuelve el id nuevo, o None si el correo ya existe."""
    if por_correo(correo):
        return None
    return query("INSERT INTO usuarios(nombre,correo,password) VALUES(?,?,?)",
                 (nombre, correo, generate_password_hash(password)), commit=True)


def por_correo(correo):
    return query("SELECT * FROM usuarios WHERE correo=?", (correo,), one=True)


def verificar(correo, password):
    u = por_correo(correo)
    return u if u and check_password_hash(u["password"], password) else None
