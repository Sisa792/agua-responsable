from flask import Flask, redirect, render_template, request, session, url_for

from config.config import Config
from controllers import auth, chatbot, mapa, reportes
from models import init_db

app = Flask(__name__, template_folder="views", static_folder="assets")
app.config.from_object(Config)

for modulo in (auth, reportes, mapa, chatbot):
    app.register_blueprint(modulo.bp)


PAGINAS_CIUDADANO = {"inicio", "consejos", "reportes.reportar", "reportes.mis_reportes"}


@app.before_request
def separar_interfaces():
    """El administrador tiene su propio panel: no ve las pantallas de ciudadano."""
    if session.get("tipo") == "admin" and request.endpoint in PAGINAS_CIUDADANO:
        return redirect(url_for("reportes.admin"))


@app.route("/")
def inicio():
    return render_template("index.html")


@app.route("/consejos")
def consejos():
    return render_template("consejos.html")


init_db()

if __name__ == "__main__":
    app.run(debug=True)
