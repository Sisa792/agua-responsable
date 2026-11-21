from models import query

_BASE = ("SELECT r.*, e.nombre AS estado, u.nombre AS usuario FROM reportes r "
         "JOIN estados e ON e.id=r.id_estado JOIN usuarios u ON u.id=r.id_usuario")


def _filtros(estado="", desde="", hasta=""):
    where, args = [], []
    if estado:
        where.append("r.id_estado=?"); args.append(estado)
    if desde:
        where.append("date(r.fecha)>=date(?)"); args.append(desde)
    if hasta:
        where.append("date(r.fecha)<=date(?)"); args.append(hasta)
    return (" WHERE " + " AND ".join(where)) if where else "", args


def crear(descripcion, colonia, lat, lng, foto, resultado_ia, id_usuario):
    return query("INSERT INTO reportes(descripcion,colonia,lat,lng,foto,resultado_ia,id_usuario)"
                 " VALUES(?,?,?,?,?,?,?)",
                 (descripcion, colonia, lat, lng, foto, resultado_ia, id_usuario), commit=True)


def de_usuario(id_usuario):
    return query(_BASE + " WHERE r.id_usuario=? ORDER BY r.fecha DESC", (id_usuario,))


def todos(estado="", desde="", hasta=""):
    w, a = _filtros(estado, desde, hasta)
    return query(_BASE + w + " ORDER BY r.fecha DESC", a)


def puntos(estado="", desde="", hasta=""):
    w, a = _filtros(estado, desde, hasta)
    return query("SELECT r.lat, r.lng FROM reportes r" + w, a)


def cambiar_estado(id_reporte, id_estado):
    query("UPDATE reportes SET id_estado=? WHERE id=?", (id_estado, id_reporte), commit=True)
