import os

from flask import Blueprint, flash, redirect, render_template, request, session, url_for

from config.config import Config
from helpers.utils import admin_required, guardar_foto, login_required
from libraries import vision
from models import reporte

bp = Blueprint("reportes", __name__)


@bp.route("/reportar", methods=["GET", "POST"])
@login_required
def reportar():
    if request.method == "POST":
        try:
            lat, lng = float(request.form["lat"]), float(request.form["lng"])
        except (KeyError, ValueError):
            flash("Marca la ubicación de la fuga en el mapa.", "danger")
            return redirect(url_for("reportes.reportar"))
        descripcion = request.form.get("descripcion", "").strip()
        if not descripcion:
            flash("Escribe una descripción.", "danger")
            return redirect(url_for("reportes.reportar"))
        foto = guardar_foto(request.files.get("foto"))
        # MODULO DE IA 1: la CNN revisa la foto
        resultado = vision.predecir(os.path.join(Config.UPLOAD_FOLDER, foto)) if foto else "Sin foto"
        reporte.crear(descripcion, request.form.get("colonia", "").strip(), lat, lng,
                      foto, resultado, session["user_id"])
        flash(f"Reporte enviado. Análisis de la IA: {resultado}", "success")
        return redirect(url_for("reportes.mis_reportes"))
    return render_template("reportar.html")


@bp.route("/mis-reportes")
@login_required
def mis_reportes():
    return render_template("mis_reportes.html", reportes=reporte.de_usuario(session["user_id"]))


@bp.route("/admin")
@admin_required
def admin():
    f = request.args
    datos = reporte.todos(f.get("estado", ""), f.get("desde", ""), f.get("hasta", ""))
    return render_template("admin.html", reportes=datos, f=f)


@bp.route("/admin/estado/<int:id_reporte>", methods=["POST"])
@admin_required
def cambiar_estado(id_reporte):
    reporte.cambiar_estado(id_reporte, int(request.form["estado"]))
    flash("Estado actualizado.", "success")
    return redirect(request.referrer or url_for("reportes.admin"))
