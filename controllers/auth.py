from flask import Blueprint, flash, redirect, render_template, request, session, url_for

from models import usuario

bp = Blueprint("auth", __name__)


@bp.route("/registro", methods=["GET", "POST"])
def registro():
    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        correo = request.form.get("correo", "").strip().lower()
        password = request.form.get("password", "")
        if not nombre or not correo or len(password) < 6:
            flash("Llena todo. La contraseña debe tener al menos 6 caracteres.", "danger")
        elif usuario.crear(nombre, correo, password) is None:
            flash("Ese correo ya está registrado.", "danger")
        else:
            flash("Cuenta creada. Ya puedes iniciar sesión.", "success")
            return redirect(url_for("auth.login"))
    return render_template("registro.html")


@bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        u = usuario.verificar(request.form.get("correo", "").strip().lower(),
                              request.form.get("password", ""))
        if u:
            session.update(user_id=u["id"], nombre=u["nombre"], tipo=u["tipo"])
            return redirect(url_for("reportes.admin" if u["tipo"] == "admin" else "inicio"))
        flash("Correo o contraseña incorrectos.", "danger")
    return render_template("login.html")


@bp.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("inicio"))
