"""Acceso a SQLite. query() es la unica funcion que toca la base de datos."""
import os
import random
import sqlite3

from werkzeug.security import generate_password_hash

from config.config import BASE, Config


def get_db():
    con = sqlite3.connect(Config.DB_PATH)
    con.row_factory = sqlite3.Row
    return con


def query(sql, args=(), one=False, commit=False):
    con = get_db()
    try:
        cur = con.execute(sql, args)
        if commit:
            con.commit()
            return cur.lastrowid
        rows = cur.fetchall()
        return (rows[0] if rows else None) if one else rows
    finally:
        con.close()


def init_db():
    """Crea las tablas y, la primera vez, un admin y reportes de ejemplo."""
    con = get_db()
    with open(os.path.join(BASE, "database", "schema.sql"), encoding="utf-8") as f:
        con.executescript(f.read())
    con.commit()
    con.close()

    if query("SELECT 1 FROM usuarios LIMIT 1", one=True):
        return
    uid = query(
        "INSERT INTO usuarios(nombre,correo,password,tipo) VALUES(?,?,?,?)",
        ("Administrador", "admin@agua.mx", generate_password_hash("admin123"), "admin"),
        commit=True,
    )
    colonias = [("Centro", 17.9895, -92.9475), ("Tabasco 2000", 17.9980, -92.9250),
                ("Atasta", 18.0120, -92.9000), ("Gaviotas", 17.9700, -92.9300),
                ("Indeco", 18.0040, -92.9560)]
    for _ in range(30):
        nombre, lat, lng = random.choice(colonias)
        query(
            "INSERT INTO reportes(descripcion,colonia,lat,lng,id_estado,resultado_ia,id_usuario)"
            " VALUES(?,?,?,?,?,?,?)",
            ("Reporte de ejemplo", nombre, lat + random.uniform(-.006, .006),
             lng + random.uniform(-.006, .006), random.choice([1, 1, 2, 3]),
             "Dato de ejemplo", uid),
            commit=True,
        )
