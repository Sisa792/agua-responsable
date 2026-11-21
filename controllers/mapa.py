from flask import Blueprint, jsonify, render_template, request, session

from models import reporte

bp = Blueprint("mapa", __name__)


@bp.route("/mapa")
def mapa():
    layout = "base_admin.html" if session.get("tipo") == "admin" else "base.html"
    return render_template("mapa.html", layout=layout)


# MODULO DE IA 3: datos para el mapa de calor (filtrables)
@bp.route("/api/heatmap")
def heatmap():
    f = request.args
    pts = reporte.puntos(f.get("estado", ""), f.get("desde", ""), f.get("hasta", ""))
    return jsonify([{"lat": p["lat"], "lng": p["lng"]} for p in pts])
